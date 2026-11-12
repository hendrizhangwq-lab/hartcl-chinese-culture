# -*- coding: utf-8 -*-
import os
import json
import re
import zhconv
from difflib import SequenceMatcher

def norm_zh(text):
    clean = re.sub(r'[^\u4e00-\u9fff]', '', text)
    return zhconv.convert(clean, 'zh-cn')

def split_zh(text):
    text = re.sub(r"([。！？；]+)\s*", r"\1\n", text)
    sents = [s.strip() for s in text.split("\n") if s.strip()]
    if not sents:
        sents = [text]
    return sents

def split_en(text):
    parts = re.split(r"(?<=[.!?])\s+", text)
    sents = [p.strip() for p in parts if p.strip()]
    if not sents:
        sents = [text]
    return sents

def align_by_anchors(spoken_paras, whisper_segments, initial_start=30.0, final_cutoff=None):
    valid_w = [s for s in whisper_segments if s['start'] >= (initial_start - 3.0)]
    if final_cutoff:
        valid_w = [s for s in valid_w if s['end'] <= (final_cutoff + 5.0)]
        
    w_clean = [norm_zh(s['text']) for s in valid_w]
    
    start_indices = [0]
    curr_seg = 0
    
    for pi in range(1, len(spoken_paras)):
        p_head = norm_zh(spoken_paras[pi])[:20]
        best_sim = -1
        best_idx = curr_seg + 1
        
        for si in range(curr_seg, len(valid_w)):
            accum = ''
            for k in range(si, min(si + 8, len(valid_w))):
                accum += w_clean[k]
                if len(accum) >= len(p_head):
                    break
            sim = SequenceMatcher(None, p_head, accum[:len(p_head)]).ratio()
            if sim > best_sim:
                best_sim = sim
                best_idx = si
                if sim >= 0.82:
                    break
        start_indices.append(best_idx)
        curr_seg = best_idx
        
    boundaries = []
    for i in range(len(spoken_paras)):
        si = start_indices[i]
        if i == 0:
            st = max(round(valid_w[si]['start'], 1), round(initial_start, 1))
        else:
            st = boundaries[-1][1]
            
        if i == len(spoken_paras) - 1:
            et = round(valid_w[-1]['end'], 1)
        else:
            next_si = start_indices[i+1]
            raw_next_start = valid_w[next_si]['start']
            et = max(st + 1.0, round(raw_next_start, 1))
        boundaries.append((st, et))
        
    return boundaries

def build_timed_sentences(text_zh, text_en, start_t, end_t):
    dur = max(0.1, end_t - start_t)
    zh_sents = split_zh(text_zh)
    en_sents = split_en(text_en)
    
    zh_lens = [max(1, len(s)) for s in zh_sents]
    total_zh = sum(zh_lens)
    zh_result = []
    curr_t = start_t
    for i, s in enumerate(zh_sents):
        frac = zh_lens[i] / total_zh
        s_dur = dur * frac
        s_end = start_t + dur if i == len(zh_sents) - 1 else round(curr_t + s_dur, 1)
        zh_result.append({
            "text": s,
            "start": round(curr_t, 1),
            "end": s_end
        })
        curr_t = s_end
        
    en_lens = [max(1, len(s)) for s in en_sents]
    total_en = sum(en_lens)
    en_result = []
    curr_t = start_t
    for i, s in enumerate(en_sents):
        frac = en_lens[i] / total_en
        s_dur = dur * frac
        s_end = start_t + dur if i == len(en_sents) - 1 else round(curr_t + s_dur, 1)
        en_result.append({
            "text": s,
            "start": round(curr_t, 1),
            "end": s_end
        })
        curr_t = s_end
        
    return zh_result, en_result

def assemble_lesson(index, title, folder_name, raw_paras, whisper_file, summary_data, initial_start=30.0, final_cutoff=None):
    wsegs = json.load(open(whisper_file, 'r', encoding='utf-8'))
    
    spoken_only = []
    block_plan = []
    for item in raw_paras:
        if len(item) == 3 and item[2] is True:
            block_plan.append((True, item[0], item[1]))
        else:
            block_plan.append((False, item[0], item[1]))
            spoken_only.append(item[0])
            
    boundaries = align_by_anchors(spoken_only, wsegs, initial_start=initial_start, final_cutoff=final_cutoff)
    
    timed_blocks = []
    spoken_idx = 0
    block_id = 1
    
    for is_head, zh, en in block_plan:
        if is_head:
            h_time = timed_blocks[-1]['end'] if timed_blocks else initial_start
            timed_blocks.append({
                "id": block_id,
                "isHeading": True,
                "start": h_time,
                "end": h_time,
                "zh": zh,
                "en": en,
                "zhSentences": [{"text": zh, "start": h_time, "end": h_time}],
                "enSentences": [{"text": en, "start": h_time, "end": h_time}]
            })
            block_id += 1
        else:
            st, et = boundaries[spoken_idx]
            spoken_idx += 1
            zh_sents, en_sents = build_timed_sentences(zh, en, st, et)
            timed_blocks.append({
                "id": block_id,
                "isHeading": False,
                "start": st,
                "end": et,
                "zh": zh,
                "en": en,
                "zhSentences": zh_sents,
                "enSentences": en_sents
            })
            block_id += 1
            
    full_zh = "\n\n".join([f"### {b['zh']}" if b['isHeading'] else b['zh'] for b in timed_blocks])
    full_en = "\n\n".join([f"### {b['en']}" if b['isHeading'] else b['en'] for b in timed_blocks])
    
    quote_card_path = f"{folder_name}/quote_card.jpg"
    audio_path = f"{folder_name}/audio.m4a"
    duration = timed_blocks[-1]['end']
    
    return {
        "index": index,
        "title": title,
        "folderName": folder_name,
        "audioPath": audio_path,
        "quoteCardPath": quote_card_path,
        "transcriptZh": full_zh,
        "transcriptEn": full_en,
        "duration": int(round(duration)),
        "summary": summary_data,
        "timedTranscript": timed_blocks
    }

print("Updated build_lesson_processor.py with align_by_anchors.")
