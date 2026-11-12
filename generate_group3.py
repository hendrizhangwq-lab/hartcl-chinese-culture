# -*- coding: utf-8 -*-
import json
import os
from build_lesson_processor import assemble_lesson

# ==========================================
# LESSON 07: 两条大河：中华文明的生态基础
# ==========================================
lesson_07_paras = [
    # 0: P1
    ("大家好，我是余秋雨。",
     "Hello everyone, I am Yu Qiuyu."),
    # 1: P2
    ("我们前几次的课程讲了中国文化长寿的第一个和第二个原因。第一个原因，地大人多；第二个原因，从不远征。这两点虽然矛盾却被我们做到了，所以我们创造了奇迹。现在我要讲第三个原因，叫追求统一。这是中国文化长寿的一个重要原因。",
     "In our previous lectures, we discussed the first two secrets of Chinese cultural longevity: vast territory with a massive population, and never embarking on distant conquests. Though seemingly paradoxical, our civilization achieved both, creating a miracle. Today, I introduce the third crucial reason: the relentless pursuit of unity."),
    # 2: P3
    ("它的起点是这样的：由于我们的文化大，大的特点是容易分裂，任何大的东西都非常容易分裂，而历史上所谓大的文化的分裂，它总是有一个必然性，它并不是在一夜之间灰飞烟灭的，它总是首先出现了裂痕，裂痕慢慢地扩大，扩大、扩大、扩大到一定的时候就土崩瓦解。它总是有一个分裂的过程，由分裂到土崩瓦解的过程。所以裂痕是伟大文明最常见的墓地，你如果分裂了，你离这个文明的葬送就不太远了，至少是靠近墓地。",
     "Its historical starting point is this: precisely because our cultural scale was vast, it was inherently prone to fragmentation—any immense entity naturally tends to fracture. In world history, the disintegration of great cultures was never an instantaneous collapse; it always began with subtle fissures that gradually widened until the entire structure collapsed. Fissures are the most common graveyard of great civilizations: once fractured, civilization edges ever closer to its doom."),
    # 3: P4
    ("大体量最容易分裂，如果长期分裂，你们知道会出现什么情景吗？本来是大体量造成了大能量，那么大能量和大能量之间就会互相地损毁，它们的能量不构成合力了，就变成互相损毁的力量。中国历史上也很悲哀地出现过很多这样的情景。就是分裂的时候互相内战、互相拉扯、互相损害，但幸好中国总有一股强劲的力量，把江山拉回到统一的版图。中华文化的长寿与这个有关。",
     "Vast scale is most vulnerable to schism. If prolonged fragmentation occurs, the immense energy born of continental scale turns inward, mutating into mutually destructive forces rather than a unified synergy. Sadly, Chinese history witnessed such harrowing eras—civil wars, internecine tearing, and mutual devastation. Yet remarkably, a formidable counter-force always pulled the realm back into a unified domain. Chinese cultural longevity owes everything to this dynamic."),
    # Heading: 一个德国人
    ("一个德国人", "A German Sociologist", True),
    # 4: P5
    ("为什么会有一种强大的力量，把江山拉回到统一的版图呢？理由何在呢？我们的历史学家常常会从朝廷的意念、文人的意念来说，其实这个都说不通，因为分裂的语言也非常的强劲，也非常的有逻辑性。而且一个大的国家在治理不好的时候，能不能从局部的角度来更好的治理一下呢？有的时候也铿锵有力，很能蛊惑人，为什么最后总是统一的力量占上风呢？",
     "Why did such an irresistible force repeatedly reunite our realm? What was the underlying rationale? Traditional historians often attributed it to imperial will or literati ideals, yet these explanations ring hollow. The rhetoric of separatism was often equally persuasive, and during times of misrule, regional autonomy sounded appealing. Why, then, did the centripetal pull of unity invariably prevail in the end?"),
    # 5: P6
    ("我一直在寻找这种逻辑的现代答案。在我们的历史书和我们古代的史料当中，很难找到。幸好，最后说服我的居然不是中国人，是一个德国人。这个德国人是个德国的社会学家，他叫马克斯·韦伯。我倒是希望我的学员们记记这个人，我很喜欢这个人。他是德国的社会学家、历史学家、经济学家，他毕业于海德堡大学。",
     "I searched for a modern sociological explanation across classical dynastic chronicles, but found none compelling. Ultimately, the thinker who convinced me was not Chinese, but a German: the great sociologist, historian, and economist Max Weber, an alumnus of Heidelberg University. I encourage my students to remember him, for his insights remain profound."),
    # 6: P7
    ("因为他我去了海德堡，在大学里边转悠，大家可能看到我的文集里边专门写到海德堡大学的文章，其中写到有学生监狱，他们的校长把学生关在那，出现了很多非常有喜剧性的事情。但是我对那些海德堡大学里边快乐的学生，我问他们，你们还记得马克斯·韦伯吗？因为他是社会学系的。学生们听起来觉得在讲他们的曾祖父一样，非常陌生、非常遥远了。",
     "Because of Weber, I traveled to Heidelberg. As I wrote in my essays, wandering past its famed Student Prison where university authorities once detained rowdy scholars, I asked the joyful students whether they still remembered Weber. To them, he sounded like an ancient great-grandfather—distant and faintly unfamiliar."),
    # 7: P8
    ("我告诉他们，我就是冲着他来的。他对世界很重要，他对中国也很重要。他写过很多书，譬如有一本书非常著名，叫《新教伦理与资本主义精神》。他认为资本主义的起源和宗教改革有关，只有把富裕不当作罪恶以后，把富裕当作一种能力以后，这种新教伦理建立以后，资本主义就起来了，它说明资本主义这样一种经济形态是和意识形态的转变有关。他的另外一个观点，我也觉得很好玩，他认为所谓法律不断地从非理性向理性转变，因为法律在很长时间也只是一种非理性的报复手段而已。",
     "I told them I had made the pilgrimage specifically for him. In masterworks like *The Protestant Ethic and the Spirit of Capitalism*, Weber demonstrated that capitalism emerged only after the Reformation redefined wealth from sinful indulgence into a virtue of capability and calling. He also brilliantly traced how law evolved from primal, irrational vengeance into structured, rational jurisprudence."),
    # Heading: 中华文明的生态基础
    ("中华文明的生态基础", "The Ecological Foundation of Chinese Civilization", True),
    # 8: P9
    ("我对马克斯·韦伯特别感兴趣的是，你知道他怎么来说中国必须统一吗？他说中国文化的生态基础是两条大河，一条叫黄河，一条叫长江。这两条大河都流进很多省份，任何一个省份如果要凭借着黄河和长江来坑害上游或者下游的某个省份，轻而易举。坑害不完全是放毒，譬如堵塞一下等等。这两条大河要经历十几个省，只要一个省由于各种原因要坑害一下下游或者上游的省份，那是轻而易举。",
     "What fascinated me most was Weber's insight into why China had to unify. He observed that the ecological foundation of Chinese culture rests upon two continental river systems: the Yellow River and the Yangtze. Each flows across dozens of regional provinces. If any province chose to weaponize the river—diverting channels, damming floodwaters, or releasing torrents—it could effortlessly devastate upstream or downstream neighbors."),
    # 9: P10
    ("所以，黄河和长江如果要治河、管河，所有的省份必须统一在同一个政府之下，才能管得起来。而且，这个政府还必须有高度的权威，才能把这两条河管住，而这两条河是中华文明的母亲河，这两条河是中华文明的生态基础。他这个逻辑非常的强悍。",
     "Consequently, effective river management and flood prevention demanded that all riparian provinces submit to a single, overarching government vested with supreme administrative authority. Because these two mother rivers constituted the literal ecological lifeline of Chinese civilization, this geopolitical imperative was unyielding."),
    # 10: P11
    ("他没有来过中国，他说我不懂中文，但是我问了好几个在中国传过教的传教士，他们告诉我，在中文里边统治的“治”和治水的“治”是同一个字。他这个发现使他非常高兴，他觉得他的理由成立了，中国为什么要统一呢？和这两条大河的治理有关。要治理这两条大河，没有一个统一的政权就没法治理，这个统一的政权必须能够管得住沿河的十几个省份，而这十几个省份必须对上面绝对服从。",
     "Weber never visited China and knew no Chinese, yet he consulted European missionaries who revealed a startling linguistic clue: in Chinese, the word for political governance (*zhi* 治) is the very same character used for water harness and river control (*zhi shui* 治水). This linguistic revelation confirmed his thesis: political unity was born from hydraulic necessity."),
    # 11: P12
    ("所以，我觉得他是从地理生态学上找到了政治生态学的理由，大生态其实是大理由的所在。大家记住，好多文化理由、政治理由、军事理由，它的基本理由是大生态的理由。感谢马克斯·韦伯，他在那么远的德国，而且没来过中国，找到了中国必须统一的理由。",
     "Thus, Weber grounded political ecology within macro-geographical ecology. Primary drivers in world history—cultural, political, or military—are frequently rooted in foundational ecology. We owe deep gratitude to Weber for identifying this profound truth from afar."),
    # 12: P13
    ("这理由居然是，中国的生态基础是两条大河，而两条大河历经了很多省份，他们要破坏上游、下游都非常容易，所以必须要有一个超越这所有省份的统一政权，而且是有效管理，有效到这些省份必须绝对服从，这两条大河才存在。这两条大河存在，中华文化才存在，因为这是他们的生态基础。",
     "To recap this compelling logic: China's ecological bedrock comprises two massive rivers traversing numerous provinces. Because uncoordinated regional rivalry would invite catastrophic flooding or sabotage, an authoritative centralized regime capable of commanding absolute regional obedience was indispensable for survival. Only when these rivers were secured could Chinese civilization endure."),
    # 13: P14
    ("由于这个逻辑，使我认为马克斯·韦伯不仅仅是社会学家，而且是第一流的文化学者，他为文化找到了生态理由。我前面的很多课，都是从生态上开始来讲解他们的文化的，这个受到很多人的影响，其中一个就是受到了马克斯·韦伯的影响，他是我心中的一个非常重要的西方导师。",
     "Through this profound insight, Weber proved himself not merely a sociologist, but a first-rate cultural philosopher who uncovered the ecological foundations of human culture. My own methodology of analyzing civilizations through an ecological lens owes a tremendous debt to Weber as an intellectual mentor."),
    # 14: P15
    ("他已经在1920年去世了，他是老一代的文化学者，怪不得现在的海德堡大学的学生已经记不得他了。大家旅游的时候，我建议到马克斯·韦伯的母校去看看，我认为那是世界上最美丽的大学之一了，有非常美丽的文化风光，整个城市就是这所大学。",
     "Having passed away in 1920, Weber belonged to a bygone generation of grand thinkers, which explains why contemporary students may feel distant from his era. When traveling abroad, I warmly encourage you to visit Heidelberg—one of the world's most enchanting university towns, where city and academy blend seamlessly."),
    # 15: P16
    ("好，马克斯·韦伯提供了我们中国文化必须主张统一的理由，这个理由我们从《尚书》、《公羊传》、墨子、孟子、申不害等那里，就一再地看到“一统天下”、“大一统”这样的概念；从秦始皇、韩非子、李斯这些政治家开始，订立了很多很多的规范，他们最大的实践，就是我上一次花不少时间给大家讲的文字的统一，这真是了不得的一件事情。大家想想看，中国的地方那么大，中国的方言那么多，中国的生态如此的不同，居然文字被统一了，这是非常难以想象的一件事情。",
     "Max Weber illuminated the material imperative behind China's relentless drive toward unity—a conviction echoed from the *Book of Documents* and *Gongyang Commentary* to Mozi, Mencius, Shen Buhai, the First Emperor of Qin, Han Feizi, and Li Si in their institutionalization of 'Grand Unification' (*Dayitong*). Their crowning practical achievement was the unification of the written script across vast, dialect-divided terrain."),
    # 16: P17
    ("文字统一为什么重要呢？明天再讲。",
     "Why was script unification so decisive for cultural survival? That is our topic for tomorrow.")
]

summary_07 = {
    "gistZh": "余秋雨先生深入剖析了中华文明长寿的第三个核心秘密——“追求统一”。借由德国社会学巨擘马克斯·韦伯的宏大视野，讲座揭示了中国大一统政治并非源于帝王私欲或文人空想，而是深植于长江与黄河这两大母亲河的宏观生态基础。治河即治国，流域生态的整体性决定了中国必须维系高度协调的中央集权，从而构筑起中华文明历经数千年而不解体的生态与制度基石。",
    "gistEn": "Professor Yu Qiuyu investigates the third secret behind the extraordinary endurance of Chinese civilization: the relentless drive toward political and cultural unity. Drawing upon German sociologist Max Weber's pioneering insights, the lecture demonstrates that Chinese unification was not an imperial vanity or literati fancy, but an existential imperative rooted in the ecological dynamics of the Yellow and Yangtze river basins. Harnessing these shared waterways required centralized administrative authority, forging the enduring geopolitical architecture of Grand Unification.",
    "highlights": [
        "裂痕是伟大文明最常见的墓地：大体量文化一旦长期分裂，内部巨大能量将反噬自身、酿成灭顶之灾，因此必须拥有强大的整合力量。",
        "马克斯·韦伯的独特洞见：这位西方学术巨擘从两条大河的宏观水利生态切入，破解了中国历史必须追求“大一统”的地理与政治密码。",
        "“治国”与“治水”的同一性：中文里治理与治水的同一字根，生动印证了统筹跨省大河流域水利是中国必须维系权威中央政府的生态刚需。",
        "生态理由高于政治与军事表象：大河流域上中下游休戚与共的生存现实，铸就了中华民族根深蒂固、不可动摇的统一心理与制度认同。"
    ],
    "vocabulary": [
        {
            "word": "大一统",
            "pinyin": "dà yī tǒng",
            "en": "Grand Unification (Dayitong)",
            "explanationZh": "中国古代政治与文化的核心理念，强调领土、政权、思想与制度的全国性统一与高度整合。",
            "explanationEn": "The classical Chinese political ideal emphasizing comprehensive territorial, institutional, and cultural unity across the entire realm."
        },
        {
            "word": "马克斯·韦伯",
            "pinyin": "mǎ kè sī · wéi bó",
            "en": "Max Weber (1864–1920)",
            "explanationZh": "德国著名社会学家、历史学家和经济学家，现代社会学三大奠基人之一，代表作《新教伦理与资本主义精神》。",
            "explanationEn": "Renowned German sociologist, historian, and political economist regarded as a founding architect of modern social science."
        },
        {
            "word": "生态基础",
            "pinyin": "shēng tài jī chǔ",
            "en": "Ecological Bedrock",
            "explanationZh": "文明或社会生存繁衍所依托的自然地理环境、水土资源及生态共生系统。",
            "explanationEn": "The fundamental natural geographic and environmental conditions that underpin civilizational survival and sociopolitical development."
        },
        {
            "word": "海德堡大学",
            "pinyin": "hǎi dé bǎo dà xué",
            "en": "Heidelberg University",
            "explanationZh": "德国最古老的著名大学，建于1386年，马克斯·韦伯曾在此执教并从事深具影响的学术研究。",
            "explanationEn": "Germany's oldest university, founded in 1386, where Max Weber studied and produced seminal sociological works."
        },
        {
            "word": "治水与统治",
            "pinyin": "zhì shuǐ yǔ tǒng zhì",
            "en": "Hydraulic Management and Governance",
            "explanationZh": "韦伯在汉字中发现的深层关联，指出中国治理（治）的起点正是对黄河、长江两大水系的大规模统筹治理。",
            "explanationEn": "The profound semantic and historical link Weber observed in Chinese, where river regulation and political rule share the same character (治)."
        },
        {
            "word": "土崩瓦解",
            "pinyin": "tǔ bēng wǎ jiě",
            "en": "Collapse into Total Disintegration",
            "explanationZh": "比喻庞大事物因内部裂痕不断扩大而彻底瓦解崩溃的状态。",
            "explanationEn": "Describing an empire or immense institution falling apart completely from unresolved internal fissures."
        },
        {
            "word": "非理性向理性",
            "pinyin": "fēi lǐ xìng xiàng lǐ xìng",
            "en": "Evolution from Irrationality to Rationality",
            "explanationZh": "韦伯社会学关于人类制度（如法律与管理）从盲目报复、神谕转变为系统化、理性化规范的历史进程。",
            "explanationEn": "Weberian sociological theory tracing how social institutions and legal systems evolve from primal retribution toward rational codification."
        },
        {
            "word": "休戚与共",
            "pinyin": "xiū qī yǔ gòng",
            "en": "Intertwined Destinies",
            "explanationZh": "彼此关系极度密切，福祸祸福紧紧相依、同甘共苦的共生格局。",
            "explanationEn": "Sharing mutual fortunes, joys, and hardships in an inseparable collective destiny."
        }
    ]
}

# ==========================================
# LESSON 07-01: 统一文字：难以消灭的文化基因
# ==========================================
lesson_07_01_paras = [
    # 0: P1
    ("大家好，我是余秋雨。",
     "Hello everyone, I am Yu Qiuyu."),
    # 1: P2
    ("上次我从德国社会学家马克斯·韦伯的论述里边，分析了中国文化强调统一的生态原因。他从两条大河流进十几个省的角度谈起，认为这十几个省如果没有统一的政府的领导，他们可以随意坑害上游和下游的任何其他省。他以此作为中国必须大一统的理由，只要这两条大河还在流，只要这两条大河还是中国的生态基础，中国文化的统一思维就不会断绝，这说得很好。",
     "In our last session, we examined Max Weber's analysis of the ecological foundation behind China's drive for unity. Because the Yellow and Yangtze rivers traverse numerous provinces, absent a unified central authority, regional states could weaponize or neglect waterways to ruin neighbors upstream or downstream. As long as these two great rivers flow as our ecological bedrock, the civilizational imperative for unity will endure."),
    # 2: P3
    ("那么今天我要重复一下曾经讲起过的，秦始皇他们做的一件非常重要的事情，就是他们在很早的时候，就用统一文字的重要实验来告诉大家，统一是能够做到的，这是一件非常了不起的事情。",
     "Today, I wish to revisit a momentous milestone accomplished by the First Emperor of Qin and his contemporaries: their historic initiative to standardize the written script, demonstrating definitively that grand unification was not an abstract ideal, but an achievable reality."),
    # Heading: 追求统一
    ("追求统一", "The Pursuit of Script Unification", True),
    # 3: P4
    ("大家想想看，中国地方那么大，方言那么多，人口那么密，流转那么快，文字居然统一了，这简直是难以想象的事情。世界上很难有国家在比较早的时候就做到这一点，因为当时各种统治的手段还不齐备，居然都做到了。大家知道这对中国文化的延续有什么价值吗？“统一”猛一听，好像是对我们中国这个国家很重要，其实严格讲起来，是对文化非常重要，对中国文化非常重要。",
     "Reflect on this: across such vast territory, teeming populations, rapid migrations, and myriad incompatible spoken dialects, the written characters were comprehensively unified! Ancient states rarely achieved this with rudimentary administrative tools. While 'unification' sounds like a political achievement, its profoundest beneficiary was culture—specifically the immortal preservation of Chinese culture."),
    # 4: P5
    ("我说一个最通俗的例子，如果我们的文字不统一，那么我们设想一下，如果文字不统一的话，一定会产生文化的自我消灭。怎么会这么说呢？我举个例子，如果哪一年山西和山东打仗，山西把山东打败了，打败以后要做一件事，让山东人停止用山东的文字，全部改用山西的文字，任何胜利者都会做这件事。",
     "To illustrate this simply: had the script remained fragmented, Chinese culture would inevitably have devoured and eradicated itself. Imagine if Shanxi went to war with Shandong: upon victory, Shanxi would naturally compel Shandong to abandon its regional script and adopt Shanxi's—a standard practice among conquerors throughout world history."),
    # 5: P6
    ("但是，这个事情很容易成功，为什么呢？因为从世界历史看，要改变一个地方的文字很方便。只要把识字的人学校改变，只要把那个识字的人赶走，如果不赶走的话，让那个识字的人老死以后，新一代再也不认识这些字了，这些字就变成天书了，我们在埃及、在其他地方都能看到这种情景。",
     "Such cultural eradication succeeded easily across global history: expel literate scholars, shut down traditional schools, and within a generation as older literati die off, ancestral scripts become undecipherable hieroglyphs. We observed this exact tragedy in ancient Egypt and elsewhere."),
    # 6: P7
    ("但是，山东用了山西的文字，问题是山西难道不会被别的省份打败吗？好，别的身份来了，河南把山西打败了，结果剩下了河南的文字。大家知道吗？这样结果是，当山东的文字消失以后，山东的历史也消失了。当山西的文字消失以后，山西的历史也消失了，当河南的文字消失以后，河南的历史也消失了。如果文字不统一的话，那么每一种文字都想成为凌驾于别人的文字，别人的文字在消灭的时候，就把中华文化的历史一块一块地消灭了。",
     "Now imagine Shanxi in turn being defeated by Henan, which forces its own script upon the vanquished. The catastrophic result: when Shandong's script perished, Shandong's history vanished; when Shanxi's script died, its historical memory died too. Fragmented regional scripts would continually devour each other, amputating chunk after chunk of civilization's shared memory."),
    # 7: P8
    ("统一文字就成了通码，大家共用的通码。即使这个省把那个省打败了，它也无法消灭这个省的文字，它可以收缴它的某一种史籍是可能的，但文字不消灭的话，文化的基因就没有消灭，一切记忆就没有消灭，很多潜藏的史料都可以复活。所以，在中国这么一个内战还是不少的一个国家里，文字统一对于文化的流传起的作用太大了。",
     "A unified script served as a universal linguistic code across the entire realm. Even when one state conquered another, it could never destroy the conquered people's written heritage. Dynastic chronicles might be confiscated, but because the foundational linguistic code was identical, the cultural genome remained indestructible, allowing dormant historical archives to resurrect at any moment."),
    # 8: P9
    ("我们现在有一个成语，我们叫同文同宗。大家注意同文放在同宗前面，这一点非常重要，正是这种同样的文字、统一的文字，保证了我们心理文化的统一，否则的话，同宗也没用。尽管你也是黑头发、黑眼珠、黄皮肤，但是当文化不同的时候，几代文化不同的时候，其实血缘真的不能转化成文化。中华文化不灭的一个非常重要的原因，就是一种统一的文字使它成了很难灭的文化基座。这个文化就一直延续下去了。",
     "We have a traditional idiom: 'Same Script, Same Ancestry' (*Tongwen Tongzong*). Notice that sharing the same script comes before shared ancestry! A unified script preserved psychological and cultural cohesion; bloodlines alone cannot sustain civilization once cultural memory diverges across generations. The unified script became the impregnable cultural bedrock that guaranteed China's immortality."),
    # 9: P10
    ("文字是这样，其他方面也同样是这样。我曾经讲过很多这样的话，在中国历史上，大一统对中国文化带来了毛病很多，但是唯独对于文字的统一，对于文化的统一，我一直给予非常正面的评价，因为这是一种伟大的留存，这是一种非常正面的、民族的、精华的延续，所以我们没有理由在这方面有任何错误的想法。",
     "While centralized imperial rule certainly produced administrative defects, script and cultural unification deserves our highest praise: it was an unmatched act of preservation, safeguarding the distilled essence of our civilization across millennia."),
    # 10: P11
    ("这个一统或者说这个统一，首先是我们非常追求统一的思维，毫无疑问地延续着我们的中华文化。在这我必须讲这么一段话，就是在中国几千年历史上，出现了很多追求统一的人，也出现了很多追求分裂的人。",
     "This persistent ethos of unity sustained Chinese civilization through every historical crisis. Across thousands of years, history witnessed brilliant advocates for unity alongside brilliant champions of regional autonomy."),
    # 11: P12
    ("我们必须要明白，无论是追求统一的人，还是追求分裂的人，两方面都有很多极为聪明，极为能干的政治家和军事家。他们就个人的智能上都非常优秀，理由也非常充分。但是硬要把他们比一比的话，我们就会发现主张统一的人往往更有远见，因此也更得人心。他们因为大气而握着大脉，掌控的大局，他们是统、裂之间的大者。",
     "Both camps featured exceptionally brilliant statesmen and military tacticians. Yet when weighed on the scales of history, champions of unification consistently possessed grander foresight and won broader public consensus: through expansive vision, they grasped the primary artery of civilizational destiny."),
    # 12: P13
    ("我再讲一遍，统一和分裂之间，有大者和小者，有大道和小智。我们追求的是大者和大道，而追求统一在我看来是大道和大智。正是由于这些人，中国一次次由分裂走向统一，也正是由于他们，多数中国人在文化基座上养成了自己作为大国国民的心理适应。正是这种心理适应，指引着历史的步履，使中国始终没有在分裂的泥潭当中沉没。",
     "Between unity and partition lies the gulf between the Great Way and petty cleverness. Pursuit of unification represents supreme wisdom. Thanks to these visionary pioneers, China repeatedly emerged from fragmentation into reunion, imbuing its people with the broad psychological resilience of citizens of a grand civilization, never sinking into the quagmire of permanent division."),
    # Heading: 保持秩序
    ("保持秩序", "Preserving Societal Order", True),
    # 13: P14
    ("大家能够明白吗？追求统一，是中国文化延续的第三个原因。下面讲第四个原因。第四个原因顺着我们的逻辑来讲，统一有可能产生一个弊病，统一是统一了，但是很散，我们叫一盘散沙，一盘散沙就谈不上整体生命力了。世界上也有这样的国家，被淡淡地、散散地统治着，但是统治没有效，国家也没有什么进步，生产也永远是滞后，文明也永远停留在原始的基础上，这样的国家也看到过不少，“统”不见得是力量的源泉。",
     "Pursuing unity was the third secret of cultural longevity. This leads logically to our fourth secret: unity without internal structure degenerates into a loose sheet of sand lacking organic vitality. World history contains many loosely united realms where ineffective governance stagnated production and left civilization primitive."),
    # 14: P15
    ("所以在这个问题上，就产生了要建立一种秩序的强烈的欲望，而这个欲望是中国古人非常机智的文化选择。在非常早的时候，古人觉得这个国家最需要的是秩序。所以在非常遥远的古代，当巴比伦人在研究天文学和数学的时候，当埃及人在墓道里刻画一连串的生和死的图景的时候，当印度人在山间洞窟里一批批苦修的时候，中国人在干什么呢？中国人却花费极大的精力在排练着维系秩序的礼仪，礼仪的目的是为了把秩序保持下来。",
     "Hence arose an urgent cultural drive to erect rigorous order—a shrewd civilizational choice. In deep antiquity, while Babylonians studied astronomy, Egyptians painted tomb frescoes of life and death, and Indians meditated in remote caves, what occupied the ancient Chinese? They devoted immense intellect to refining ritual systems (*li* 礼) whose primary purpose was upholding societal order."),
    # 15: P16
    ("孔子他奔波大半辈子，主要目的是为了恢复周礼，重建西周时候的社会秩序。其实比起西周的社会秩序，他还有更多的设想，这是他的一个非常重要的想法。所以前不久有个地方恢复古迹，是我们一个重要的文明故地，有一条道路叫什么大道，我建议改成周礼大道，因为这是孔子的梦想，也是我们中华文化的一个非常重要的一个特征。就是追求从朝廷到家庭，从集市到街情，都秩序井然、上下归附。",
     "Confucius spent much of his life traversing states to restore the Rites of Zhou and reconstruct societal order. A quintessential trait of Chinese civilization has been this aspiration: ensuring that from the imperial court down to the household, market, and neighborhood, all interactions exhibit harmonious order and reciprocal duty."),
    # 16: P17
    ("秩序哪一个文明不向往呢？但是在所有文明的主宰者里边，只有中国人把秩序当作治理的第一要务。因此其他文明，好多都因为失序而破败，只有中国让秩序成为社会的经纬。",
     "Every civilization desires order, yet only the Chinese elevated structural order into the supreme priority of statecraft. While other civilizations disintegrated into chaos, China wove order into the very warp and woof of society."),
    # 17: P18
    ("在中国古代，秩序是由统治者来设计的，而且严格管理，它变成了一种礼仪分级，在社会上形成了半强制性的整体结构。有了秩序，不管是社会还是人，都有了前后左右、上下尊卑，这既保持了统治的充分有效，又避免了无序所带来的杂乱互伤。",
     "In ancient China, order was designed and enforced through graded rituals, establishing an overarching societal architecture. With clear roles, mutual obligations, and hierarchical respect, society secured administrative efficacy while avoiding the self-destructive carnage of lawlessness."),
    # 18: P19
    ("我所说的这种秩序，当然也会产生很多负面效应。譬如有一种时时需要顾盼周际的不自由，还有我们时时需要无奈地服从权势的不情愿，我们甚至于还有一种必须蜷曲于一大堆规则中的不舒畅。因此，长期生活在有序社会中的人士，常常要区分什么是老秩序，什么是新秩序，什么是正秩序，什么是负秩序，并且努力的要去弊立正，除旧布新。",
     "Of course, such order generated drawbacks: oppressive conformity, involuntary deference to hierarchy, and discomfort under suffocating regulations. Consequently, thinkers constantly strove to reform antiquated constraints and establish enlightened order."),
    # 19: P20
    ("但是无序会怎么样呢？这个我要给我同学们讲一讲了。我们这一代人，我们一直生活在要破除旧秩序、建立新秩序的激动当中，我们脑子当中天天想着新秩序如何建立，如何立新破旧，如何除旧布新，我们年轻的时候想的全是这个。",
     "Yet what happens in total disorder? Our generation grew up consumed by revolutionary zeal to shatter old orders and erect new ones; our youthful minds revolved around breaking and rebuilding."),
    # 20: P21
    ("作为中国的智者们，从来没有一个人想过一件事，无序将是什么样的？没想过。至少我是这样，我脑子当中想的是新秩序、旧秩序，没想过无秩序。所以我下堂课要给大家讲一讲，无秩序将会给文明带来多大的损害。",
     "Remarkably, classical Chinese thinkers rarely contemplated what absolute, unmitigated disorder would look like. We debated old versus new order, never imagining the void of total disorder. In our next lecture, I will show you the devastating civilizational catastrophe that disorder brings."),
    # 21: P22
    ("谢谢。",
     "Thank you.")
]

summary_07_01 = {
    "gistZh": "本讲以秦始皇“书同文”的伟大历史实践为核心，深刻阐述了统一文字如何成为中华文明最顽强的文化基因。余秋雨先生指出，文字统一建立起跨方言、跨地域的“全民族通码”，彻底阻断了古代战争导致的文化自相残杀与历史消亡。同时，讲座由“统一”自然过渡到中华长寿的第四大秘密——“严于秩序”，揭示了中国古人将礼仪秩序作为文明第一要务的超前智慧。",
    "gistEn": "Professor Yu Qiuyu illuminates how script standardization enacted by the Qin Dynasty became the most resilient genetic code of Chinese civilization. By establishing a universal linguistic code across dialects and warring states, unified writing prevented the self-cannibalization and erasure of regional memories that doomed other civilizations. Furthermore, the lecture transitions to the fourth secret of civilizational longevity—a strict commitment to societal order—demonstrating why ancient Chinese philosophy prioritized ritual structure as the supreme safeguard against civilizational decay.",
    "highlights": [
        "秦始皇“书同文”的历史伟力：在方言繁杂、地域辽阔的大陆上统合文字，为中华文明打造了永不解体的文化基因基座。",
        "阻断文化的自我消灭：若无统一文字，古代诸侯征战必将以胜者语言强行取缔败者文字，导致各地域历史记忆被逐个抹杀。",
        "“同文”重于“同宗”：共同的文字心理认同远超单纯的血缘纽带，数千年不绝的方块字是维系大国国民心理的决定性力量。",
        "严于秩序的文化自觉：从周公制礼到孔子周游，中国先贤将“礼仪秩序”视作社会存续第一要务，有效规避了无序动荡对文明的毁灭。"
    ],
    "vocabulary": [
        {
            "word": "书同文",
            "pinyin": "shū tóng wén",
            "en": "Standardization of the Written Script",
            "explanationZh": "秦始皇统一中国后推行的制度，以小篆为标准统一全国六国异体文字，奠定两千年中华文化交流与典籍传承的基石。",
            "explanationEn": "The Qin Dynasty policy standardizing written characters into Small Seal script across China, establishing the eternal bedrock of Chinese literary continuity."
        },
        {
            "word": "通码",
            "pinyin": "tōng mǎ",
            "en": "Universal Code",
            "explanationZh": "比喻全国各地域、各方言群体均能无障碍解读的通用信息编码与文字载体。",
            "explanationEn": "A universal semiotic code understood across diverse spoken dialects and regional cultures without linguistic barriers."
        },
        {
            "word": "同文同宗",
            "pinyin": "tóng wén tóng zōng",
            "en": "Shared Script and Shared Ancestry",
            "explanationZh": "传统成语，强调共同的文字与文化认同甚至优先于单纯的宗族血缘纽带。",
            "explanationEn": "Classical idiom emphasizing that shared literacy and cultural identification precede and cement common ancestral ties."
        },
        {
            "word": "周礼",
            "pinyin": "zhōu lǐ",
            "en": "Rites of Zhou",
            "explanationZh": "西周时期确立的一整套政治制度、道德规范与礼节仪轨，孔子终生为之呼吁复兴。",
            "explanationEn": "The institutional rituals and moral codes formulated in the Western Zhou dynasty that Confucius sought lifelong to restore."
        },
        {
            "word": "社会经纬",
            "pinyin": "shè huì jīng wěi",
            "en": "Warp and Woof of Society",
            "explanationZh": "织物的经线和纬线，比喻维系社会结构稳定、秩序井然的根本法则与组织网络。",
            "explanationEn": "The foundational rules and ethical framework that form the structural fabric and stability of human society."
        },
        {
            "word": "礼仪分级",
            "pinyin": "lǐ yí fēn jí",
            "en": "Hierarchical Ritual Grading",
            "explanationZh": "古代通过冠、婚、丧、祭等礼仪规范，界定社会长幼尊卑与权责归属的制度化设计。",
            "explanationEn": "Systematized ritual grading regulating social roles, family seniority, and mutual obligations in traditional China."
        },
        {
            "word": "大道与小智",
            "pinyin": "dà dào yǔ xiǎo zhì",
            "en": "The Grand Way versus Petty Cleverness",
            "explanationZh": "统摄全局、顺应历史大势的宏观远见与局限于一隅、营营逐利的短期谋略之对比。",
            "explanationEn": "The stark contrast between visionary historical foresight for collective unity and short-sighted parochial maneuvering."
        },
        {
            "word": "一盘散沙",
            "pinyin": "yī pán sǎn shā",
            "en": "A Loose Sheet of Sand",
            "explanationZh": "比喻人多却没有组织纪律和制度纽带，涣散缺乏凝聚力与整体战斗力的状态。",
            "explanationEn": "Idiom describing a fragmented, unorganized populace lacking cohesion, discipline, and unifying collective institutions."
        }
    ]
}

# ==========================================
# LESSON 08: 家国同构：大秩序和小秩序是不一样的
# ==========================================
lesson_08_paras = [
    # 0: P1
    ("大家好，我是余秋雨。",
     "Hello everyone, I am Yu Qiuyu."),
    # 1: P2
    ("我上次讲到秩序的问题，我们要严于秩序，这是我们祖先在很早很早的时候的一种构想。孔子奔波了那么长的时间，都在呼唤建立一种类似于周朝的秩序，它的秩序是以礼仪的方式来体现的。我上次讲到，各种文明都在追求秩序，但只有中国把秩序的建设当作了第一要务，秩序在我们生活当中有好多负面效应，我们怎么显得不自由、不情愿、不舒畅，因此我们老是要推倒旧秩序、建立新秩序。",
     "In our previous lecture, I spoke of the paramount importance of order. Ancient Chinese visionaries prioritized social order very early on: Confucius spent decades striving to restore Zhou-style order expressed through ritual. While all civilizations value order, only China made its construction the supreme imperative of governance. Though order imposes restrictions on freedom, prompting generations to reform old structures, order remains vital."),
    # 2: P3
    ("但是像我这样的人，在年轻时候开始总想着要建立新秩序，完全没想到没秩序是怎么回事，而世界性的考察给了我很大的启发。我出去考察的时候，中国当时的社会情况还是不太好，还是非常贫困落后，还是脏乱差，到处都有这样的情况。也有很多地方没有秩序，但是我们真的没看到一个地方彻底的没有秩序将会是怎么样。",
     "In my youth, I dreamed constantly of overturning antiquated rules to erect new orders, never imagining what absolute lawlessness looked like. My worldwide travels across ancient civilizations proved deeply sobering: although China had experienced poverty and localized chaos, I had never witnessed total, systemic anarchy until I traveled abroad."),
    # Heading: 一整套的秩序
    ("一整套的秩序", "An Integrated System of Order", True),
    # 3: P4
    ("我去到一个国家的时候，他们的首都的公共汽车不停站，老的、少的、男的、女的，看到车开过来，就像猴子一样跳上跳下。对这我就非常非常惊讶了，怎么会不停站。 墓地就在城市的最当中，好多流浪汉甚至于越狱出来的人都住在那儿，警察没有权力去查，因为这是墓地。所有的建筑至少三分之一都没有封顶，钢筋都露在外面，已经十年了还是这样。你问他们，他们会说这样才让我们感觉到住在新房子里。这是乱说，实际上是为了避税。",
     "In one capital city, buses never came to a halt: men and women, young and old, leapt on and off moving vehicles like monkeys. Graveyards sprawled in the downtown center, inhabited by homeless squatters and escaped convicts whom police had no jurisdiction to inspect. Over a third of buildings stood unfinished with exposed rebar for a decade—not out of architectural taste, but to evade completed-property taxes."),
    # 4: P5
    ("这就叫做很无序了，但是我们又看到了更无序的情景。就是我刚才讲到那么一个国家里边，听说我们这几个人要去闯伊拉克，他们还开了隆重的欢送会欢送我们，欢送中国英雄，他们觉得我们怎么会到那些地方去？我说你们已经乱到这个程度了，里边又会乱到什么程度呢？老人家笑着说，你进去看看吧。后来大家看我的书就知道了，我们看到的情景确实是很恐怖了。",
     "That was sheer disorder, yet far grimmer spectacles awaited. When local elders learned we were entering war-torn Iraq, they held a grand send-off for us 'Chinese heroes.' I asked them: 'If conditions here are already so chaotic, how perilous must it be inside?' The elders smiled knowingly: 'Go see for yourself.' What we witnessed there was truly terrifying."),
    # 5: P6
    ("但是很多似乎实际上是很友好的国家，我们也看到难以想象的情景。譬如火车上、车窗上、车门上，吊着几千个游客，几千个乘客。好好的客车，买来以后就改装，改装成三层楼。最上的一层摇摇晃晃，坐的全是小学生。每天的车祸无穷无尽，这是严重的无序了。",
     "Even in friendly countries, startling sights abounded: trains with thousands of commuters clinging precariously to windows and roofs; regular passenger cars modified into precarious three-tiered contraptions with school children swaying atop, resulting in endless daily accidents."),
    # 6: P7
    ("这种无序会有一种非常快的蔓延程度，很难得到整治。我在南亚和西亚的一些历史国家考察的时候，经常看到这样的情景。那些城市里边到处都是灰尘，从十三四岁到七十几岁的男性，站在垃圾堆上，这垃圾堆大得你一看就是几十年没有清理了。站在垃圾队上的男人也都是灰尘，只有眼白和牙齿是白的。一批批站在那，他们在干什么？没干什么，只是互相看。你看我、我看你，也不多讲话，偶尔讲几句。",
     "Such disorder spreads like wildfire and resists reform. Traveling through ancient South and West Asian cities, I frequently saw dusty urban heaps decades uncollected. Multitudes of men from teenagers to septuagenarians stood idle atop gargantuan garbage mounds, covered in grime with only the whites of their eyes and teeth gleaming, doing nothing but staring mutely at one another."),
    # 7: P8
    ("我们到了以后，他们觉得今天的好事情来了，都看着我们了。我问他们吃的是什么？他们说，有的时候政府和市长为了选举会发给他们一些粮食，发给他们一些饼啊什么的。他们都身强力壮，七十几岁还直挺挺地站在垃圾堆上，十三四岁年纪那么轻，身体当然非常好。和我一起去的同伴就想了一个问题，如果有一个市长或者一个区长让这些人弯下腰去，清理脚下几十年的垃圾，这块土地就属于他们了，让他们来耕种，那不就好了吗？我相信我们中国人都会有这个想法，我也有这个想法，把垃圾运走，填在一个什么地方，然后这块土地耕种一下，种上当地所需要的农产品，不就好了吗？",
     "When we arrived, they gazed at us as if a novelty had appeared. Inquiring about their sustenance, they told us mayoral candidates occasionally distributed bread before elections. Seeing able-bodied men standing idly, my Chinese traveling companion asked instinctively: 'Why doesn't a local mayor organize them to clear this waste and cultivate the soil for food?' Any Chinese mind would immediately propose this solution."),
    # 8: P9
    ("但是，接下来的问题就来了，如果要耕种这块土地的话，那么农具来自于何方？种子来自于何方？灌溉来自于何方？运输来自于何方？一切都没有。所以，仅仅是要清理一块小土地、种农作物，我们面对的是一整套的秩序，这个秩序就是系统工程，哪一个环节一脱落，整个系统全部垮台。",
     "Yet immediately the underlying dilemma emerges: where would farm implements come from? Whence seeds, irrigation canals, and transportation networks? None existed. Even clearing and tilling a small plot requires an intricate, functioning web of systemic order. If a single link snaps, the entire apparatus collapses."),
    # 9: P10
    ("所以，我们现在在过一种比较正常的生活的时候，大家知道吗？每一种正常生活后面都躲藏着大量严密的秩序，只要一个螺丝扣不对，这个秩序就不存在了。所以建立秩序是多少年辛辛苦苦的积累，才能够支撑起来。所以凭这一点，我们一定要对我们的祖先表示某种感谢了。我看着外国那一批批站在垃圾堆上的男人，从十几岁到七十几岁的男人，只有眼白和牙齿是白的，我不能不一次次感谢我们华夏前辈的辛劳和守护。",
     "Whenever we enjoy ordinary, peaceful daily life, we must realize that vast unseen frameworks of order hum beneath the surface. If one screw loosens, systemic functionality evaporates. Erecting civilization's order requires centuries of painstaking labor. Witnessing those disenfranchised men standing upon garbage mountains abroad, I felt deep gratitude toward our Chinese forebears for steadfastly constructing and protecting order."),
    # Heading: 大秩序和小秩序
    ("大秩序和小秩序", "Macro-Order versus Micro-Order", True),
    # 10: P11
    ("但是要建立秩序，这些站在垃圾堆上的人，和我们中国古代的一般的老百姓一样，他们是建立不起强有力的欲望的。为什么要建立秩序呢？你们建立秩序以后多麻烦啊，这也不行、那也不行，我还要服从你。那么在老百姓没有这种自觉性的时候，中国古代是怎么来建立秩序的呢？",
     "Yet building order cannot rely on spontaneous grass-roots desire: ordinary folk often resist order because rules impose onerous restrictions. How did ancient Chinese visionaries succeed in establishing societal order when ordinary individuals lacked spontaneous enthusiasm?"),
    # 11: P12
    ("在这种情况下面，孔子有了一个非常好的构想，他这个构想就是大的秩序一定要用一个小的秩序来说服，用一个小的秩序来做示范，由一个小的秩序来进行试点。这个小的秩序是什么呢？就是家庭。每个人不管怎么样，他总有一个家庭。不管是穷的还是富的，总有一个家庭。那么家庭里边的秩序，是不可避免的。即使没有任何规矩，家庭里边也有天然的秩序。",
     "Confucius devised a genius structural strategy: macro-societal order must be modeled upon, demonstrated by, and calibrated against an intimate micro-order. That micro-order is the family. Everyone, rich or poor, belongs to a household where relational hierarchy arises naturally."),
    # 12: P13
    ("家庭的秩序是由血缘、辈分、长幼、排行、婚嫁来逐一设定的，所以非常清晰。从这种秩序派生出来的礼仪、规矩也是人所共知的。那么如果把这些家庭秩序逐步逐步推向社会，推向国家，那么国家和社会秩序不也就建立起来了吗？这在文化学上叫“家国同构”。",
     "Family order is unambiguously organized by blood ties, generational hierarchy, seniority, and marital bonds. From these arise universally recognized etiquette and mutual respect. Projecting this intimate family blueprint outwards to the community and empire established societal cohesion—a doctrine known as 'Isomorphism of Family and State' (*Jiaguo Tonggou*)."),
    # 13: P14
    ("这就使建立社会秩序和国家秩序的一条逻辑的桥梁搭建起来了。搭建这个桥梁的人开始很可能只是爱家、爱亲人，但是慢慢地衍生开去，从自己的老人想到外面的老人，从自己的小孩想到外面的小孩。孟子所说的“老吾老以及人之老，幼吾幼以及人之幼”，就成了这座桥梁的铺路石。",
     "This constructed a bridge of moral logic between domestic life and imperial governance. Beginning with instinctive love for parents and children, empathy naturally expanded outwards. Mencius captured this ethos: 'Treat our own aged with respect, and extend it to other elders; love our own children, and extend it to other youth.'"),
    # 14: P15
    ("有天地，然后有万物；有万物，然后有男女；有男女，然后有夫妻；有夫妻，然后有父子；有父子，然后有君臣；有君臣，然后有上下；有上下，然后礼仪有所错。大家听听《易经·序卦传》里面这段话，写得多好。",
     "Consider the profound cosmology in the *I Ching*: 'Heaven and Earth exist, whereupon all things come into being; all things exist, whereupon men and women appear; men and women exist, whereupon husband and wife unite; husband and wife exist, whereupon father and son arise; father and son exist, whereupon ruler and minister follow; ruler and minister exist, whereupon upper and lower stations emerge; upper and lower stations exist, whereupon ritual propriety is established.'"),
    # 15: P16
    ("它是把天地万物的秩序、家庭的秩序、性别的秩序、父子的秩序和君臣的秩序连在一起了。这个连接有个好处是，把天地的秩序和家庭的秩序放在前面，把君臣的秩序放在后面。大家注意，父子在君臣的前面，夫妻在父子的前面，这个是很有意思的。就是君臣也是夫妻、父子关系的衍生，这就叫做“家国同构”，这个是儒家思想的一个重要命脉。",
     "This continuum beautifully chains cosmic nature, marital union, filial affection, and civic duty together. Notice that cosmic and domestic bonds precede imperial relations—the state is conceived as an extension of the family, embodying the living pulse of Confucian social philosophy."),
    # 16: P17
    ("但是这种家国同构的工程，确实也存在着很多问题。那问题在于哪呢？就是社会正义不能混同于家庭的内规，政治的理性不可能出自于家长的判断。明末清初那些思想家，顾炎武、黄宗羲都曾经批判过这种现象，就是把整个国家当做皇帝一家的产业，把万民当做皇帝一个人的奴仆，这就是家国同构的最大弊病。",
     "However, this isomorphism harbored severe defects: civic justice cannot simply mirror domestic hierarchy, nor can political rationality equate to patriarchal whim. Late Ming thinkers like Huang Zongxi and Gu Yanwu fiercely denounced its fatal flaw: reducing an entire commonwealth into an emperor's private estate and treating citizens like household servants."),
    # 17: P18
    ("在中国古代确实是这样，“家国同构”的“国”主要是指朝廷，和我们现在讲的祖国什么不太一样，他们很少考虑到公共空间。在古代讲到国的时候，这个国主要是皇帝的国，是统治者的国。既然是皇帝的国，在普通老百姓的概念里，国是别人的，家才是自己的。这样一来，儒家所构想的“家国同构”里边就产生了一个非常大的裂痕，就是社会的大秩序和家庭的小秩序是不一样的。",
     "In antiquity, 'state' meant the ruling court rather than a modern public sphere. To ordinary peasants, the state belonged to the emperor, whereas the family belonged to oneself. Thus emerged a profound rupture in Confucian design: macro-civic order differed intrinsically from micro-familial order."),
    # 18: P19
    ("我过去经常到上海的一些房子里边，看到上海好多小市民都这样，家里边那真叫做非常干净，也非常美观。但是就在一扇门之外，所有的垃圾都扔在那儿，所有的破烂都扔在那儿，互相之间都不管。公共空间要踮着脚走，敲开门以后，里面才是美丽的私人空间。所以家国同构其实只是象征，很难说完全解决了问题。原因很简单，因为在古典社会、在封建社会里边，国的概念是不具体的，它不是我们现在理解的公共空间。当国只是理解成朝廷的话，你的“家国同构”只是要求人们像对自己的家长一样去面对皇帝，如果是这样的一个思维，关于公共秩序的建立的问题就非常大了。",
     "I often saw this in old Shanghai alleys: within the apartment door, the home was immaculately polished; yet an inch past the threshold, hallways were clogged with discarded rubbish that nobody cared to clean. Private domains were exquisite, while public space was neglected. Because 'state' was historically viewed as the emperor's property rather than a collective public sphere, family virtue failed to generate civic responsibility automatically."),
    # 19: P20
    ("在中国古代，儒家有温馨的“家国同构”的想法，但是法家就不一样了，它要建立社会秩序的话，用的是非常厉害的手段，它用的是防范天下。当然，它的手段是很有效。尽管好多统治者口头上用的是儒家的话语，但实际上使用的却是法家的权术。后来，秩序虽然建立了，文明虽然延续了，但是这种秩序却打上了某种不好的朝廷的烙印，并且这种烙印也同样长寿，所以这个就是多年以来我们要来纠正中华文明的各种各样弊病的时候，需要注意的。它确实带来了中国文明的延续，带来了中国文化的长寿，但是他也同时带来了和它有关的另一种不良因素的长寿，这是中国文化需要不断改进的内容。",
     "While Confucianism envisioned benevolent family-state harmony, Legalism forged state order through stern surveillance and draconian deterrence. Imperial dynasties often disguised Legalist realpolitik behind Confucian rhetoric. Though order was maintained and civilization endured, it carried despotic scars that also persisted across centuries. As we inherit our heritage, recognizing both sides of this order is essential."),
    # Heading: 简化思维
    ("简化思维", "Simplifying Thought: A Lean Cultural Traveler", True),
    # 20: P21
    ("我现在已经讲了四个秘密了，地大人多，从不远征，追求统一，严于秩序，这几个都是比较大的方面，但这几个大的方面还没有完全涉及到我们的文化本体。我们讲的是一个宏观的选择，中华文化在宏观的历史上、在宏观的社会走向上，做了刚才讲的这种选择、这种定位。有的不是选择，确实是自己存在，比如地大人多；不远征、求统一、求秩序，这是我们认真的选择。",
     "We have now explored four secrets: vast territory with huge population, absence of distant conquest, relentless pursuit of unity, and strict commitment to order. These reflect macro-societal orientations. What intrinsic philosophical attributes sustained the cultural core itself?"),
    # 21: P22
    ("但是这一切落实在文化本体上，就会产生哪一些很好的特长，使中华文化长寿下去呢？这也是中华文化的优势，这个本体上的特点我上次宣布过，我现在再讲一下，一个就是简化思维，另外一个是淡化竞争，还有个是防范极端，最后一个是实行科举，这些我慢慢地一点点讲下去。",
     "When translated into the internal fabric of thought, four essential qualities ensured cultural longevity: simplified thinking, de-emphasized competition, prevention of fanaticism, and the civil service examination system. Today, I turn to the first: simplified thinking."),
    # 22: P23
    ("现在我先讲一点就是简化思维，因为这一点一定会引起一些人的不理解。因为我们现在好多学者喜欢把中国古代的那些典籍说得非常复杂、非常艰深，就像我前面讲到的那些总裁国学班，拉了厚厚的窗帘，一讲讲几个月，慢慢地在讲，好像里边有多少极复杂的秘密需要在这个黑屋子里边，不能让大家偷听到，需要一点一点的破解。其实中国文化能够长寿的本体原因，一打头上来就是简明。",
     "Many scholars wrap ancient classics in impenetrable obscurity, as though esoteric secrets must be hoarded in dim rooms. Yet the supreme philosophical secret of Chinese endurance has always been luminous simplicity."),
    # 23: P24
    ("中华文化一直保持着一种瘦精精、乐呵呵的行者的形象，什么叫行者的形象呢？大家还记得我前面讲过活到很高寿很高寿的那个黄宗羲吗？直刺那个杀害自己父亲的仇人，然后组织游击队抗清，然后讲学，做那么多、那么多的事情，又活到高寿。还有那个更让我佩服的顾炎武，骑着马、骑着骡子，全中国的走，越是艰难的地方越是去，把书挂在牛角上，自己一个人在那慢慢走，写了那么多书，为中国文化留下了那么好的东西，这就是一个瘦精精的行者形象。中国文化的基本形象从来没有脑肥肠满、大腹便便，从来没有过。",
     "Chinese culture traveled light—embodying the lean, cheerful vigor of a lifelong wanderer. Recall Huang Zongxi avenging his father, fighting guerrilla campaigns, teaching, and living to a ripe old age; or Gu Yanwu trekking across provinces on horseback, hanging classics upon cattle horns, and writing timeless works. Chinese culture was never an overfed, sluggish pedant; it was a resilient traveler."),
    # 24: P25
    ("非常重要的原因就是，我们中国文化一上来就需要简单。千言万语要抓住命脉，譬如《周易》里边说中华文化的命脉就是人文，观乎人文以化成天下。“观乎人文化成天下”指的是什么呢？就是对鬼神的传说，中国文化敬而远之，讲鬼讲神和中国文化本体无关。万物争奇，疏而蔽之，玩物伤志，对于非常奇怪的东西、非常珍贵的东西，远远地看一眼就避开了。对于高谈玄论，笑一笑，听而过之。",
     "At its foundation, Chinese philosophy focused sharply on the human realm: 'Observe human culture to transform the world.' It kept gods and spirits at a respectful distance, brushed aside supernatural omens, and smiled at convoluted metaphysics, focusing entirely on living wisdom."),
    # 25: P26
    ("它和其他文明相比，中国文化不知道省了多少口舌，省了多少一卷一卷的高谈阔论，没有鬼神的传说，没有对珍奇的深入的破析，没有对高谈玄论的一厚本的发挥。一下子就走向了简易，上来就是如此。我们的典籍之首《周易》，这个“易”字，第一含义就是简易，第二含义就是变易。以简易的方式来研究变易和不易，研究的方式又不抽象，而是用卜卦的概率来呈现，这居然是中国文明的首领之作。",
     "Compared to other civilizations, Chinese thought spared endless metaphysical wrangling. Its foremost classic, the *I Ching* (Book of Changes), derives its name *Yi* primarily from 'Simplicity' (*Jianyi*), alongside 'Change' (*Bianyi*). To decode eternal changes through simple, intuitive symbols became the supreme philosophical hallmark of our civilization."),
    # 26: P27
    ("由此可见，简易是我们非常重要的一个文化特征。",
     "Thus, simplicity was never a flaw, but our greatest cultural asset.")
]

summary_08 = {
    "gistZh": "余秋雨先生深入探讨了中华文化长寿的第四个支柱——“严于秩序”，并剖析了其核心机制“家国同构”的功与过。讲座从全球考察中目睹的无序惨状切入，盛赞华夏先祖建立精密社会秩序的苦心与智慧；同时深刻揭示以家庭伦理（小秩序）推衍国家政治（大秩序）在公共意识与公共空间构建上的历史局限性与法家权术异化。最后，讲座引入文化本体的第五大长寿秘密——“简化思维”，勾勒出中华文化如轻装行者般质朴通达的生命气象。",
    "gistEn": "Professor Yu Qiuyu probes the fourth pillar of civilizational longevity—a strict commitment to societal order—and critiques its foundational Confucian mechanism, the 'Isomorphism of Family and State' (*Jiaguo Tonggou*). Drawing contrasts from the harrowing urban squalor and anarchy witnessed during his global journeys, he celebrates the ancient Chinese genius for erecting an interconnected system of social stability. However, he also exposes how conflating domestic hierarchy with imperial governance stunted public-sphere awareness. Finally, the lecture introduces the fifth secret—'Simplified Thinking'—illustrating how ancient Chinese philosophy traveled light like an unencumbered pilgrim.",
    "highlights": [
        "秩序是文明存续的生命线：余秋雨结合中东及南亚考察见闻，指出缺乏精密系统支撑的社会必陷入瘫痪，秩序是人类文明最宝贵的基石。",
        "“家国同构”的制度发明：孔子与儒家巧妙以人人熟知的家庭血缘伦理（小秩序）为模板，推衍构建出超大规模帝国的政治与社会架构（大秩序）。",
        "大秩序与小秩序的历史断层：古代“国”常被狭隘理解为皇帝朝廷，导致民众重私人居所而轻公共空间，暴露出传统伦理向公共理性转型的困境。",
        "文化本体的“简化思维”：作为文明长寿的第五大原因，中国文化摒弃繁琐神学玄论，《周易》开篇以“简易”驭繁复，展现出轻灵精悍的行者风貌。"
    ],
    "vocabulary": [
        {
            "word": "家国同构",
            "pinyin": "jiā guó tóng gòu",
            "en": "Isomorphism of Family and State",
            "explanationZh": "中国古代政治伦理结构的核心特征，将家庭宗法伦理机制放大并移植为国家政治治理结构。",
            "explanationEn": "The foundational Chinese sociopolitical doctrine where the state structure is conceptualized as an organic projection of family patriarchal order."
        },
        {
            "word": "严于秩序",
            "pinyin": "yán yú zhì xù",
            "en": "Strict Commitment to Societal Order",
            "explanationZh": "中华文化长寿的第四个大支柱，强调通过礼仪规范与制度设计维持社会运行的稳定与协调。",
            "explanationEn": "The fourth foundational pillar of Chinese longevity, emphasizing rigorous ritual norms and institutional stability to prevent societal chaos."
        },
        {
            "word": "系统工程",
            "pinyin": "xì tǒng gōng chéng",
            "en": "Systemic Engineering",
            "explanationZh": "比喻社会正常运转背后涉及农具、种子、灌溉、交通、治安等多环节紧密咬合的有机整体。",
            "explanationEn": "A complex, interrelated societal apparatus where all logistic, agricultural, and civic components must function seamlessly together."
        },
        {
            "word": "老吾老以及人之老",
            "pinyin": "lǎo wú lǎo yǐ jí rén zhī lǎo",
            "en": "Extending Filial Care to All Elders",
            "explanationZh": "孟子名言，主张将关爱自己长辈的天然亲情，推己及人拓展到关爱全社会的年长者。",
            "explanationEn": "Mencius's famous maxim advocating that the natural devotion shown to one's own elderly relatives be extended to all elders across society."
        },
        {
            "word": "序卦传",
            "pinyin": "xù guà zhuàn",
            "en": "Treatise on the Sequence of the Hexagrams",
            "explanationZh": "《易传·十翼》之一，系统阐释六十四卦排列次第，揭示天地自然到家庭伦理、再到君臣治道的演进逻辑。",
            "explanationEn": "Classical commentary in the *I Ching* outlining the cosmic progression from heaven and earth to marital bonds, familial filial piety, and civic order."
        },
        {
            "word": "黄宗羲与顾炎武",
            "pinyin": "huáng zōng xī yǔ gù yán wǔ",
            "en": "Huang Zongxi and Gu Yanwu",
            "explanationZh": "明末清初著名大儒，深刻反思封建君主专制与空洞理学，倡导经世致用与独立人格。",
            "explanationEn": "Eminent early Qing philosophical giants who critiqued autocratic imperial abuses and championed practical scholarship and intellectual independence."
        },
        {
            "word": "简化思维",
            "pinyin": "jiǎn huà sī wéi",
            "en": "Simplified Thinking (Occam's Simplicity)",
            "explanationZh": "中华文化在思维本体上的鲜明特质，提倡直契本质、化繁为简，拒绝冗长晦涩的神学玄辩。",
            "explanationEn": "A defining characteristic of Chinese thought that cuts through superfluous metaphysical obscurity to focus directly on core human realities."
        },
        {
            "word": "周易简易",
            "pinyin": "zhōu yì jiǎn yì",
            "en": "The Simplicity of the *I Ching*",
            "explanationZh": "《周易》之“易”所蕴含的三大内涵之一（简易、变易、不易），指以极其简明扼要的符号系统洞察世间万象规律。",
            "explanationEn": "One of the three cardinal meanings of *Yi* in the *Book of Changes*, referring to deciphering cosmic dynamics through clear, accessible principles."
        }
    ]
}

# Assemble group 3 lessons
lesson_07_obj = assemble_lesson(
    "07", "两条大河：中华文明的生态基础",
    "lessons/07_两条大河：中华文明的生态基础",
    lesson_07_paras,
    "lessons/07_两条大河：中华文明的生态基础/whisper_segments.json",
    summary_07, initial_start=30.0, final_cutoff=722.0
)

lesson_07_01_obj = assemble_lesson(
    "07-01", "统一文字：难以消灭的文化基因",
    "lessons/07-01_统一文字：难以消灭的文化基因",
    lesson_07_01_paras,
    "lessons/07-01_统一文字：难以消灭的文化基因/whisper_segments.json",
    summary_07_01, initial_start=30.0, final_cutoff=850.0
)

lesson_08_obj = assemble_lesson(
    "08", "家国同构：大秩序和小秩序是不一样的",
    "lessons/08_家国同构：大秩序和小秩序是不一样的",
    lesson_08_paras,
    "lessons/08_家国同构：大秩序和小秩序是不一样的/whisper_segments.json",
    summary_08, initial_start=30.0, final_cutoff=1298.0
)

group3_lessons = [lesson_07_obj, lesson_07_01_obj, lesson_08_obj]
with open("group3_processed.json", "w", encoding="utf-8") as f:
    json.dump(group3_lessons, f, ensure_ascii=False, indent=2)

print("Group 3 successfully assembled and saved to group3_processed.json.")
