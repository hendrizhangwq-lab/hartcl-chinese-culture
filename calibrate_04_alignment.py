import os
import json
import re

lesson_dir = "lessons/04_中庸之道：数千年的集体选择"

zh_blocks = [
    # 1: P1
    "上一次，我终于把中国文化长寿的第六原因淡化竞争讲完了，现在我要进入到第七个原因，叫防范极端。这个原因是中国文化长寿最重要的原因。我讲了八个原因，但是最重要的原因就是这第七个原因。我现在光这么一讲，大家还不明白，我细细地讲下去大家就清楚了。",
    # 2: P2
    "中国文化在所有同龄的文化一一凋零之后，它还能够磕磕绊绊的一直走下来，走到今天，还会不断走下去的一个非常重要的原因，就是我们这种文化在基本思路上防范极端。实际上知道的人都明白，我就是在讲中庸之道。对于中庸之道我讲过很多次，但是在课堂当中我要非常明确地讲，这是我对中国文化的一个核心价值的把握，我觉得中国文化非常重要的一点就是中庸之道。",
    # 3: Heading 1
    "中庸之道和极端主义",
    # 4: P3
    "“中”是中间值的意思；“庸”指的是寻常态，也就是普通老百姓的状态，也可以理解为平庸状态。因为寻常状态，其实也就是普通的延续状态。我再讲一遍，“中庸”两个字，“中”指的是中间值，“庸”指的是寻常态和延续态。这个清楚了以后，我们就知道中国文化非常长寿的原因就是，它在一切大的问题上都取中间值，都取寻常态，然后求得延续。这个看起来只是一种工作方法，其实它是一种重要的思维选择。",
    # 5: P4
    "表面上看，它是一种办事方式，我们在做事情的时候总是要向前看，把事情做成功。但是，要把事情真的做成功，就要回过头来看一看比较正常的一般情形，要设法找一条合适的路、恰当的路、可行的路，多数人能够接受的路。我再讲一遍，你要办成事情，当然要往前看。你在往前看的时候，你又要把头回过来，看一看比较正常的一般情形，找一条合适的路、恰当的路、可行的路，多数人都能接受的路。",
    # 6: P5
    "要做到这样，你就不应该扮演激烈，不应该哗众取宠。在哲学上说的高深一点，这种弹性哲学是一种灵活的松软状态，一种平静的两相妥协，一种灰色的宽厚地带，这是中华文化几千年来的精神主轴和行为主轴。",
    # 7: P6
    "所以，我对“中庸”这两个字在中国文化史上的地位非常看重，而且我认为就是这种弹性哲学，就是这种松软状态，就是这种宽厚地带，把中国文化一直引下来，走过了几千年，一直走到今天，还会不断地走下去。",
    # 8: P7
    "中国文化历史那么长，遭受的灾祸那么多，在很多时候好像走不下去了，那就像世界上其他伟大的文明终于在那一天倒地不起一样。但奇怪的是，中国却一次一次的都走通了，越过了灾难，越过了灭亡，一步一步地存活下来。仔细地看，他在每一个生死关口到底是怎么样转变过来的？中庸起到了很重要的作用。",
    # 9: P8
    "中庸为什么能够避祸呢？这一点我在世界各地一讲，往往会迎来掌声。我说，中庸你们光以为是中国的一个哲学概念，我告诉你，中庸最根本的思路是反对一切极端主义。",
    # 10: P9
    "我想告诉大家的是，极端主义非常有魅力，极端主义它的可怕就可怕在它非常有魅力。如果极端主义从里到外都是很丑陋的话，那它就不可怕了。它可怕的是，它往往像站在悬崖峭壁上的普罗米修斯，往往像一个不怕牺牲的好汉，浑身散发着英雄的光辉，他们的口号是那么的响亮，那么的爽利，令人感动。因此，极端主义总是拥有大量的追随者、崇拜者、死忠者，劝也劝不回。",
    # 11: P10
    "我们也曾经历过这样的极端主义，比如近代有义和团，在当代有“文革”。极端主义的这些代表人物，当他刚刚出现的时候，确实让人感觉到是站在悬崖峭壁边上的好汉，讲的话是那么的响亮，那么的动听，那么的让人忍不住想喊口号。但是对于广大民众来说，口号不是路标，好汉不是向导，悬崖不是大道。对于这些在悬崖峭壁边上的好汉来说，其实已经没路。为什么站在悬崖峭壁边上呢？因为他已经没地方可以走了，他们还会闹腾一阵子，但是事情本质上已经结束。",
    # 12: P11
    "这是一种响亮的短命，激烈的速朽。极端主义者不但会隔断时间速朽了，而且会隔断空间。他们迟早连那些追随者、劝告者、谏言者、修正者也无法容忍，而且把这些人都当作叛逆者一一驱逐，孤苦伶仃地固守着越来越狭小的所谓原教旨主义。于是，他们空间的局促又加剧了时间的局促，所以灭亡是不可避免的。",
    # 13: Heading 2
    "文化本能",
    # 14: P12
    "中庸和他们一比，就没有那么让人感动的好汉形象了。中庸总是那么平淡、那么家常、那么低调，引不来任何喝彩和欢呼。中庸只是在轻脚慢步地四处探问，只是在轻声慢语地商量劝说，但是过不久，一条小路找到了，一种谅解达成了，一番口舌省掉了，一场恶斗躲过了。看起来好像什么也没有发生，只不过大家可以活下去了，而且是以平顺快乐的方式活下去了。",
    # 15: P13
    "中华文化在整体上拒绝极端主义，信奉中庸。我在《君子之道》这本书当中，曾经介绍了古代经典在这个问题上反复的教导，这一教导非常有效，几千年来已经深入到了大地人心。结果即使那些很容易陷入极端主义的外来宗教，一融入中华文化，就马上减去了杀伐之气，增添了圆融的风范。",
    # 16: P14
    "中国也有一段时间一些人物，受到极端主义的蛊惑，但是这无法改变全体民众数千年的集体选择。所以极端主义在中国由于老被反对，一旦冒出来的时候，方式可能更加极端。但是再极端也没用，它只是过眼云烟。因为数千年的集体选择，沉淀成了集体人格。结果，中庸不是一种权宜之计，而是一种文化本能。",
    # 17: P15
    "那么在各大文明当中，为什么中国能够全方位地实践中庸呢？说到底这还是和农耕文明有点关系。农耕文明是靠天吃饭，服从四季循环。你问乡下农民都知道，就是天气冷冷不到极端，冷到极端，春色已开；夏天热也热不到极端，热到极端，秋风又起。这种天人合一的思维经过《周易》的提升，又经过孔子他们的总结，就变成了一种文化共识。《礼记》里边更明确地做出了“君子中庸，小人反中庸”的经典宣判，这也就是在集体人格上道出了中国文化的基本准则，就是你如果反中庸的话，在人格上就不是真正的中国人。",
    # 18: P16
    "世界上有一些其他宗教和哲学，也有过中庸的道理。比如像印度一个非常著名的龙树，我们有的时候叫龙树菩萨，他提出过中道，我在研究佛教的时候经常用到他的观念。但是，只有在中国中庸变成世俗生活当中的长久普及，变成了一个谁也无法忽略的实践状态。请记住，不是理论状态，而是实践状态。而且不是少数人的实践，是绝大多数中国普通百姓的世俗生活中的实践。",
    # 19: P17
    "谢谢，我下次再讲下去。"
]

en_blocks = [
    # 1: P1
    "Last time, I finally finished talking about the sixth reason for the longevity of Chinese culture, downplaying competition. Now I want to move on to the seventh reason: guarding against extremes. This is the single most important reason for the longevity of Chinese culture. I have discussed eight reasons in total, but the most important one is this seventh reason. It may not seem obvious when I just state it, but as I explain it in detail, it will become very clear to everyone.",
    # 2: P2
    "After all the civilizations of its age withered away one after another, Chinese culture was able to stumble along, survive to this day, and continue moving forward. A very important reason for this is that our culture guards against extremes in its fundamental way of thinking. In fact, those in the know understand that I am talking about the Doctrine of the Mean. I have talked about the Doctrine of the Mean many times, but in this lecture I want to state very clearly: this is my grasp of a core value of Chinese culture. I believe a paramount feature of Chinese culture is the Doctrine of the Mean.",
    # 3: Heading 1
    "The Doctrine of the Mean and Extremism",
    # 4: P3
    "\"Zhong\" (中) means the middle value; \"Yong\" (庸) refers to the ordinary state—that is, the everyday state of common people, which can also be understood as a modest, steady state. An ordinary state is essentially a state of normal continuity. Let me say it again: in the term \"Zhongyong\", \"Zhong\" refers to the middle value, and \"Yong\" refers to the ordinary and continuing state. Once this is clear, we realize the reason Chinese culture has endured so long is that on all major issues, it takes the middle value and adopts the ordinary state, thereby seeking continuation. This might seem like merely a method of working, but in fact it is a profound choice of thought.",
    # 5: P4
    "On the surface, it is a way of handling affairs. When we do things, we always have to look ahead and strive for success. But to truly succeed, one must also look back at the normal, ordinary state of things, trying to find an appropriate path, a fitting path, a feasible path—a path that the majority can accept. Let me repeat: to accomplish something, you must naturally look ahead. But while looking ahead, you must also turn your head back to examine the normal general situation, finding an appropriate path, a fitting path, a feasible path, and a path acceptable to the majority.",
    # 6: P5
    "To achieve this, you should not act extreme, nor play to the gallery to court popularity. To put it more philosophically, this resilient philosophy is a flexible and pliable state, a calm mutual compromise, and a generous gray buffer zone. This has been the spiritual and behavioral main axis of Chinese culture for thousands of years.",
    # 7: P6
    "Therefore, I attach tremendous importance to the status of the Doctrine of the Mean in Chinese cultural history. I believe it is precisely this elastic philosophy, this pliable state, and this broad buffer zone that has guided Chinese culture across thousands of years to the present day, and will continue to carry it forward.",
    # 8: P7
    "Chinese cultural history is so long and has suffered so many disasters. On numerous occasions, it seemed impossible to carry on, just as other great ancient civilizations collapsed and never rose again. Yet miraculously, China made it through time and again, overcoming disaster, surviving extinction, and persevering step by step. If you look closely at how it turned things around at every life-or-death juncture, the Doctrine of the Mean played a crucial role.",
    # 9: P8
    "Why is the Doctrine of the Mean able to ward off disaster? Whenever I speak of this around the world, it is met with warm applause. I tell them: you might think the Doctrine of the Mean is merely an abstract Chinese philosophical concept; but in truth, its most fundamental rationale is the rejection of all extremism.",
    # 10: P9
    "What I want to tell you is that extremism is extremely seductive. What makes extremism so terrifying is precisely how attractive it appears. If extremism were ugly through and through, it wouldn't be dangerous at all. What makes it terrifying is that it often looks like Prometheus standing on a cliff edge, or like a valiant hero unafraid of sacrifice, radiating heroic radiance. Their slogans sound so resounding, crisp, and emotionally stirring. Consequently, extremism always attracts hordes of followers, devotees, and diehards who cannot be dissuaded.",
    # 11: P10
    "We too have experienced such extremism—for instance, the Boxer Rebellion in modern history, and the \"Cultural Revolution\" in contemporary times. When these representatives of extremism first appear, they truly strike people as heroic figures standing on the precipice; their words sound so loud, rousing, and stirring that people cannot help but chant slogans along with them. But for the general public, slogans are not signposts, brave fighters are not guides, and a cliff edge is not a highway. For those figures on the cliff edge, there is actually nowhere left to go. Why are they standing on the precipice? Because they have nowhere else to advance. They may kick up a storm for a while, but essentially, the matter is already finished.",
    # 12: P11
    "This is a loud short-lived existence, an intense rapid decay. Extremists not only decay rapidly across time, but they also isolate themselves in space. Sooner or later, they cannot even tolerate their own followers, advisors, remonstrators, and moderates; they brand them all as traitors and expel them one by one, lonely and stubbornly clinging to an ever-narrowing so-called fundamentalism. Thus, their confinement in space aggravates their brevity in time, making extinction inevitable.",
    # 13: Heading 2
    "Cultural Instinct",
    # 14: P12
    "Compared to them, the Doctrine of the Mean possesses no such emotionally stirring heroic posture. The Mean is always so plain, everyday, and low-key, evoking neither cheers nor applause. It merely walks with quiet, gentle steps to inquire around, conferring and persuading in gentle, soft tones. Yet before long, a modest path is found, a mutual understanding is reached, endless disputes are spared, and a brutal brawl is averted. On the surface, nothing seems to have happened; except that everyone is able to live on, and live on in a peaceful and joyful way.",
    # 15: P13
    "As a whole, Chinese culture rejects extremism and embraces the Mean. In my book *The Way of the Gentleman*, I introduced the repeated admonitions of ancient classics on this topic. This teaching has been remarkably effective, sinking deep into the earth and into the hearts of the people over millennia. Consequently, even foreign religions prone to extremism immediately lost their bellicose edge and gained a demeanor of harmonious inclusivity upon integrating into Chinese culture.",
    # 16: P14
    "There have also been times in China when certain figures were seduced by extremism, but this could never alter the thousands of years of collective choice made by the entire populace. Because extremism has always been opposed in China, when it does occasionally flare up, its expression may appear even more extreme. Yet no matter how extreme, it is futile—it is merely a passing cloud. Thousands of years of collective choice have crystallized into a collective personality. Thus, the Doctrine of the Mean is not an expedient tactic, but a cultural instinct.",
    # 17: P15
    "Why, then, among all major civilizations, was China able to practice the Doctrine of the Mean in all dimensions? Ultimately, this is tied to its agrarian civilization. Agrarian civilization relies on nature and obeys the cycle of the four seasons. If you ask farmers in the countryside, they all know that the weather never gets cold beyond limits—when cold reaches its peak, spring has already opened; summer heat never gets hot beyond limits—when heat reaches its peak, autumn breezes rise again. This philosophy of the unity of nature and humanity, elevated by the *I Ching* (Book of Changes) and synthesized by Confucius and his successors, crystallized into a cultural consensus. The *Book of Rites* declared even more unequivocally: \"The gentleman embodies the Doctrine of the Mean; the petty person acts contrary to the Doctrine of the Mean.\" In terms of collective personality, this articulates the fundamental benchmark of Chinese culture: if you oppose the Doctrine of the Mean, you are not genuinely Chinese in character.",
    # 18: P16
    "There are other religions and philosophies around the world that also feature teachings of the middle way. For instance, the renowned Nagarjuna of India (often revered as Bodhisattva Nagarjuna) proposed the Middle Way, a concept I frequently referenced while researching Buddhism. However, only in China did the Doctrine of the Mean become enduringly ubiquitous in secular daily life, turning into an undeniable lived reality. Please remember: not an abstract theoretical state, but a living practice. And not the practice of a privileged few, but the everyday lived practice of the vast majority of ordinary Chinese people.",
    # 19: P17
    "Thank you. I will continue next time."
]

assert len(zh_blocks) == len(en_blocks) == 19, f"Mismatch: {len(zh_blocks)} ZH vs {len(en_blocks)} EN"

block_times = [
    (30.0, 72.0, False),    # 1: P1
    (72.0, 118.0, False),   # 2: P2
    (120.0, 120.0, True),   # 3: Heading 1
    (120.0, 188.0, False),  # 4: P3
    (188.0, 233.0, False),  # 5: P4
    (233.0, 263.0, False),  # 6: P5
    (263.0, 290.0, False),  # 7: P6
    (290.0, 329.0, False),  # 8: P7
    (329.0, 354.0, False),  # 9: P8
    (354.0, 403.0, False),  # 10: P9
    (403.0, 459.0, False),  # 11: P10
    (459.0, 504.0, False),  # 12: P11
    (504.0, 504.0, True),   # 13: Heading 2
    (504.0, 553.0, False),  # 14: P12
    (553.0, 593.0, False),  # 15: P13
    (593.0, 636.0, False),  # 16: P14
    (636.0, 704.0, False),  # 17: P15
    (704.0, 749.0, False),  # 18: P16
    (749.0, 752.0, False)   # 19: P17
]

def split_zh(text):
    parts = re.split(r"([。！？])", text)
    sents = []
    for i in range(0, len(parts)-1, 2):
        s = parts[i].strip() + parts[i+1].strip()
        if s: sents.append(s)
    if len(parts) % 2 == 1 and parts[-1].strip():
        sents.append(parts[-1].strip())
    return sents

def split_en(text):
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]

aligned = []
timed = []

for idx in range(19):
    start, end, is_heading = block_times[idx]
    zh_text = zh_blocks[idx]
    en_text = en_blocks[idx]
    
    aligned_item = {
        "id": idx + 1,
        "isHeading": is_heading,
        "start": start,
        "end": end,
        "zh": zh_text,
        "en": en_text
    }
    aligned.append(aligned_item)
    
    if is_heading:
        timed_item = {
            "id": idx + 1,
            "isHeading": True,
            "start": start,
            "end": end,
            "zh": zh_text,
            "en": en_text,
            "zhSentences": [{"text": zh_text, "start": start, "end": end}],
            "enSentences": [{"text": en_text, "start": start, "end": end}]
        }
    else:
        zh_sents = split_zh(zh_text)
        en_sents = split_en(en_text)
        
        duration = end - start
        
        total_zh_len = sum(len(s) for s in zh_sents)
        zh_timed = []
        cur_t = start
        for i, s in enumerate(zh_sents):
            s_dur = (len(s) / total_zh_len) * duration
            s_end = round(cur_t + s_dur, 1) if i < len(zh_sents) - 1 else end
            zh_timed.append({"text": s, "start": round(cur_t, 1), "end": s_end})
            cur_t = s_end
            
        total_en_len = sum(len(s) for s in en_sents)
        en_timed = []
        cur_t = start
        for i, s in enumerate(en_sents):
            s_dur = (len(s) / total_en_len) * duration
            s_end = round(cur_t + s_dur, 1) if i < len(en_sents) - 1 else end
            en_timed.append({"text": s, "start": round(cur_t, 1), "end": s_end})
            cur_t = s_end
            
        timed_item = {
            "id": idx + 1,
            "isHeading": False,
            "start": start,
            "end": end,
            "zh": zh_text,
            "en": en_text,
            "zhSentences": zh_timed,
            "enSentences": en_timed
        }
    timed.append(timed_item)

# Save aligned_paragraphs.json
with open(os.path.join(lesson_dir, "aligned_paragraphs.json"), "w", encoding="utf-8") as f:
    json.dump(aligned, f, ensure_ascii=False, indent=2)

# Save timed_transcript.json
with open(os.path.join(lesson_dir, "timed_transcript.json"), "w", encoding="utf-8") as f:
    json.dump(timed, f, ensure_ascii=False, indent=2)

# Write standardized transcript.md
zh_md_content = """# 中庸之道：数千年的集体选择

- **课程专辑**: 《余秋雨·中国文化必修课》
- **喜马拉雅 Track ID**: 120315418
- **音频在线地址**: `https://www.ximalaya.com/sound/120315418`

---

""" + "\n\n".join(zh_blocks) + "\n"

with open(os.path.join(lesson_dir, "transcript.md"), "w", encoding="utf-8") as f:
    f.write(zh_md_content)

# Write standardized english_transcript.md
en_md_content = """# The Doctrine of the Mean: Thousands of Years of Collective Choice

- **Course Album**: 《余秋雨·中国文化必修课》
- **Ximalaya Track ID**: 120315418
- **Audio Online URL**: `https://www.ximalaya.com/sound/120315418`

---

""" + "\n\n".join(en_blocks) + "\n"

with open(os.path.join(lesson_dir, "english_transcript.md"), "w", encoding="utf-8") as f:
    f.write(en_md_content)

# Also update transcript_zh.txt and transcript_en.txt
with open(os.path.join(lesson_dir, "transcript_zh.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(zh_blocks) + "\n")

with open(os.path.join(lesson_dir, "transcript_en.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(en_blocks) + "\n")

print(f"Successfully generated alignment and standardized transcripts for Lesson 04 ({len(timed)} blocks).")
