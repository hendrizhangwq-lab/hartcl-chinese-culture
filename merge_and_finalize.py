# -*- coding: utf-8 -*-
import json
import os
import sys

def main():
    base_dir = "/Users/hendrizhang/Desktop/HartCL"
    os.chdir(base_dir)

    print("=== Step 1: Loading Original Dataset ===")
    with open("lessons_data.json", "r", encoding="utf-8") as f:
        orig_data = json.load(f)

    print(f"Loaded {len(orig_data)} lessons from lessons_data.json")

    preserved_lessons = orig_data[:12]
    print(f"Preserved {len(preserved_lessons)} lessons (01 to 04-04)")

    print("\n=== Step 2: Loading 15 New Lessons (05 through 10-04) ===")
    group_files = [
        "group1_processed.json",
        "group2_processed.json",
        "group3_processed.json",
        "group4_processed.json",
        "group5_processed.json"
    ]

    new_lessons = []
    for gf in group_files:
        with open(gf, "r", encoding="utf-8") as f:
            items = json.load(f)
            new_lessons.extend(items)

    print(f"Loaded {len(new_lessons)} new lessons from group JSONs")

    with open("episodes_raw_aligned.json", "r", encoding="utf-8") as f:
        raw_aligned = json.load(f)

    english_titles = {
        "05": "Vitality Advantage: Eight Reasons for the Longevity of Chinese Culture",
        "05-01": "Grand Spiritual Scale within a Vast Space",
        "05-02": "The Great Cultural Migration: Chinese Culture Thriving in Mobility",
        "06": "Non-Expeditionary and Non-Aggressive Chinese Civilization",
        "06-01": "Internal Integration: Contending for Cultural Dominance",
        "06-02": "The Philosophical Logic of Chinese Culture: Threatening Others Is Threatening Oneself",
        "07": "Two Great Rivers: The Ecological Foundation of Chinese Civilization",
        "07-01": "Unified Script: An Indestructible Cultural Gene",
        "08": "Isomorphism of Family and State: Macro-Order and Micro-Order Are Distinct",
        "09": "Imagined Conspiracies: Performing Subtraction for Culture",
        "10": "De-emphasizing Competition: Taking Virtue as the Banner",
        "10-01": "Holding the World with Broad Virtue: A Magnificent Cultural Choice",
        "10-02": "Two Kinds of Success: The Key Focus of Chinese Cultural Thought",
        "10-03": "Kindness, Health, and Happiness: Returning to the Common Ecology of Steadfast Normalcy",
        "10-04": "Return to the Homeland: Opening Up Your Spiritual Space"
    }

    processed_new_lessons = []
    for item in new_lessons:
        idx = item["index"]
        title = item["title"]
        folder = item["folderName"]

        track_id = None
        if idx in raw_aligned:
            track_id = raw_aligned[idx].get("trackId")

        en_title = english_titles.get(idx, title)

        raw_zh = item["transcriptZh"]
        raw_en = item["transcriptEn"]

        # Build clean markdown transcripts with standard headers
        md_zh = f"# {title}\n\n"
        md_zh += f"- **课程专辑**: 《余秋雨·中国文化必修课》\n"
        if track_id:
            md_zh += f"- **喜马拉雅 Track ID**: {track_id}\n"
            md_zh += f"- **音频在线地址**: `https://www.ximalaya.com/sound/{track_id}`\n"
        md_zh += f"\n---\n\n{raw_zh}\n"

        md_en = f"# {en_title}\n\n"
        md_en += f"- **Course Album**: 《余秋雨·中国文化必修课》\n"
        if track_id:
            md_en += f"- **Ximalaya Track ID**: {track_id}\n"
            md_en += f"- **Audio Online URL**: `https://www.ximalaya.com/sound/{track_id}`\n"
        md_en += f"\n---\n\n{raw_en}\n"

        # Write markdown transcript files
        zh_path = os.path.join(folder, "transcript.md")
        en_path = os.path.join(folder, "english_transcript.md")
        with open(zh_path, "w", encoding="utf-8") as fzh:
            fzh.write(md_zh)
        with open(en_path, "w", encoding="utf-8") as fen:
            fen.write(md_en)

        lesson_obj = {
            "index": idx,
            "title": title,
            "trackId": track_id,
            "folderName": folder,
            "audioPath": f"./{folder}/audio.m4a",
            "quoteCardPath": f"./{folder}/quote_card.jpg",
            "transcriptZh": md_zh,
            "transcriptEn": md_en,
            "duration": item["duration"],
            "summary": item["summary"],
            "timedTranscript": item["timedTranscript"]
        }
        processed_new_lessons.append(lesson_obj)
        print(f"  Processed new lesson {idx}: {title} (Track ID: {track_id})")

    print("\n=== Step 3: Processing 16 Shifted Legacy Lessons (11 through 26) ===")
    repurposed_titles = {
        "家国同构：大秩序和小秩序是不一样的",
        "统一文字：难以消灭的文化基因",
        "两种成功：中国文化的思维重点",
        "文化大迁徙：在移动中活得更好的中国文化"
    }

    legacy_pool = orig_data[12:]
    filtered_legacy = [l for l in legacy_pool if l["title"] not in repurposed_titles]
    print(f"Found {len(filtered_legacy)} legacy lessons to shift.")

    legacy_index_map = {
        "07": "11",
        "08": "12",
        "09": "13",
        "10": "14",
        "11": "15",
        "12": "16",
        "14": "17",
        "15": "18",
        "16": "19",
        "17": "20",
        "18": "21",
        "19": "22",
        "20": "23",
        "21": "24",
        "23": "25",
        "24": "26"
    }

    processed_legacy_lessons = []
    for l in filtered_legacy:
        old_idx = l["index"]
        new_idx = legacy_index_map[old_idx]
        title = l["title"]
        new_folder = f"lessons/{new_idx}_{title}"

        l["index"] = new_idx
        l["folderName"] = new_folder
        l["audioPath"] = f"./{new_folder}/audio.m4a"
        l["quoteCardPath"] = f"./{new_folder}/quote_card.jpg"

        processed_legacy_lessons.append(l)
        print(f"  Shifted legacy {old_idx} -> {new_idx}: {title}")

    print("\n=== Step 4: Assembling Full 43-Lesson Dataset ===")
    final_lessons = preserved_lessons + processed_new_lessons + processed_legacy_lessons
    print(f"Total merged lessons: {len(final_lessons)}")

    assert len(final_lessons) == 43, f"Expected 43 lessons, got {len(final_lessons)}"

    print("\n=== Step 5: Comprehensive Validation ===")
    for i, lesson in enumerate(final_lessons):
        idx = lesson["index"]
        title = lesson["title"]
        folder = lesson["folderName"]
        audio = lesson["audioPath"].replace("./", "")
        quote = lesson.get("quoteCardPath", "").replace("./", "")

        if not os.path.isfile(audio):
            raise FileNotFoundError(f"Missing audio file: {audio} in lesson {idx}")
        if quote and not os.path.isfile(quote):
            raise FileNotFoundError(f"Missing quote card file: {quote} in lesson {idx}")

        sum_data = lesson.get("summary")
        if not sum_data or not sum_data.get("gistZh") or not sum_data.get("highlights"):
            raise ValueError(f"Incomplete summary in lesson {idx}: {title}")

        # Check gapless alignment across spoken blocks for the 15 new lessons
        if i >= 12 and i < 27:
            timed = lesson.get("timedTranscript", [])
            if not timed:
                raise ValueError(f"Empty timedTranscript in new lesson {idx}")
            spoken_blocks = [b for b in timed if not b.get("isHeading")]
            for bi in range(len(spoken_blocks) - 1):
                curr_end = spoken_blocks[bi]["end"]
                next_start = spoken_blocks[bi + 1]["start"]
                diff = abs(curr_end - next_start)
                if diff > 0.05:
                    print(f"  WARNING: Timing gap in {idx} block {bi}->{bi+1}: {curr_end} != {next_start} (diff={diff})")

    print("All 43 lessons passed file existence, summary, and timedTranscript validation!")

    print("\n=== Step 6: Saving lessons_data.json ===")
    with open("lessons_data.json", "w", encoding="utf-8") as f:
        json.dump(final_lessons, f, ensure_ascii=False, indent=2)
    print("Successfully wrote updated lessons_data.json with 43 lessons!")

if __name__ == "__main__":
    main()
