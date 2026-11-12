# -*- coding: utf-8 -*-
import json
import os
from build_lesson_processor import assemble_lesson

# ==========================================
# LESSON 05
# ==========================================
lesson_05_paras = [
    # 0: P1
    ("大家好，我是余秋雨，我们继续讲课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our lecture."),
    # 1: P2
    ("昨天我做了一个过渡性的讲述，就是从上一个大单元过渡到这个大单元。这个大单元的题目叫做《中国文化的长寿原因》。这个内容是我最早于2013年10月18号，在美国纽约的联合国总部的大厦演讲的时候，建立的一个框架。那天演讲以后，我上次讲过，成了联合国网站的第一新闻。",
     "Yesterday I gave a transitional lecture, moving from the previous major module to this new one. The title of this module is 'Reasons for the Longevity of Chinese Culture'. The framework for this content was first established when I delivered a keynote lecture at the United Nations Headquarters in New York on October 18, 2013. Following that lecture, as I mentioned last time, it became the headline news on the official UN website."),
    # 2: P3
    ("当时我心里还有点高兴，因为这几天世界上发生那么多的事情，各国的政要讲了那么多话，怎么会让一场文化演讲成了联合国的第一要闻？我想这不是因为我，而是因为这个讲题。为什么呢？全世界都想知道中国文化为什么长寿，但是实在有点搞不清楚，因为这个题目的重要性使我的演讲受到了那么大的影响。",
     "At the time, I felt quite gratified. Amid so many global events and numerous speeches delivered by international dignitaries during those days, why would a cultural lecture become the top news at the UN? I realized it was not because of me personally, but because of the topic itself. Why? The entire world desires to understand why Chinese culture has endured so long, yet few can comprehend it clearly. It was the paramount significance of this inquiry that gave my lecture such widespread resonance."),
    # 3: P4
    ("联合国的会议经常是会议很大，演讲者也很重要，但是座位总是只有1/3，甚至于1/4，但是我那次的演讲，四边的墙壁前都站满了人，位子是占不到了，可见中国文化这个命题实在是非常重要。它为什么长寿？大家都知道中国文化那么早、那么早，而那么早、那么早的文化，世界上有很多，它们都已经不在了，只有中国文化还在，所以不仅是长寿，而且是唯一长寿。",
     "UN conferences are often grand in scale with distinguished speakers, yet attendance frequently fills only one-third or one-fourth of the hall. But during my lecture, people stood packed against all four walls after every seat was occupied. This demonstrated how deeply vital this inquiry into Chinese culture truly is. Why has it lived so long? Everyone knows Chinese culture emerged in deep antiquity, yet among the many civilizations from that remote dawn, all the others have vanished; only Chinese culture remains alive today. Hence, it is not merely long-lived, but uniquely enduring."),
    # 4: P5
    ("这个唯一长寿从现在的样子看，好像还要好好地活下去的样子，所以这个长寿就成了一个重大的文化悬念，文化研究这个、那个，哪有一个悬念这么大呢？横跨了几千年，似乎还要跨越下去，这个悬念落在中国身上。",
     "Judging from its current vitality, this unique longevity appears poised to continue vigorously into the future. Thus, this longevity constitutes a tremendous civilizational enigma. Among all the various topics in cultural studies, which enigma could rival this one? Spanning millennia and destined to journey onward, this extraordinary mystery rests upon China."),
    # Heading: 亲自讲述中国文化
    ("亲自讲述中国文化", "Narrating Chinese Culture Firsthand", True),
    # 5: P6
    ("中国文化人应该自己来讲述中国文化。但是遗憾的是，我们中国文化人过去讲述的时候，也有人在世界上讲过，虽然也花了很多力气，但是永远在讲那些大概念。我曾经提过的那些大概念，譬如我们刚健有为，我们自强不息，所以我们活得那么长，但是哪一个民族不是刚健有为、自强不息呢？",
     "Chinese intellectuals should narrate Chinese culture firsthand. Regrettably, however, when Chinese scholars presented our culture to the world in the past, despite expending immense effort, they invariably spoke in sweeping, abstract concepts. Consider those grand slogans I mentioned before: claiming we are vigorous and proactive, or that we unceasingly strive for self-improvement, and therefore survived so long. But which enduring people in the world has not been vigorous, proactive, and committed to self-improvement?"),
    # 6: P7
    ("我们经常会讲我们是英雄无畏啦，我们是不断创新啦，这些概念其实国外都有，所以就遇到了一个大问题，就是逻辑上不能自洽。当人家问你，这些优点别的地方也有，但为什么他们灭亡了，你们却活下来了呢？这就很难回答了。所以我说，在做国际演讲的时候，中国文化学者一定要寻找自己特有的原因，不能把大家都有的原因，说成是自己独有的优点。",
     "We frequently declare that we are fearless heroes or continuous innovators, but foreign civilizations embody these concepts as well. This encounters a major dilemma: the argument lacks logical coherence. When others ask, 'Other civilizations possessed those very same virtues, yet they perished while you survived—why?' it becomes impossible to answer. Therefore, when speaking on the global stage, Chinese cultural scholars must uncover our unique attributes rather than claiming universal virtues as our exclusive domain."),
    # 7: P8
    ("这一点很重要了。大家可能猛一听，还没有觉得我讲的这个问题如何重要，但是我可以举个例子。这一年来好多省、好多地区、好多城市都在搞城市定位，经常会请一些海内外的专家去帮忙做论证。我有时候不得不参加一些这样的论证会，结果我就发现一个非常可笑的问题。",
     "This point is extraordinarily important. Listening to this at first, you might not fully appreciate how vital this issue is, so allow me to provide an example. Over the past year, many provinces, regions, and municipalities in China have been developing regional cultural identities, often inviting domestic and foreign scholars to assist in consultations. On occasion, I have participated in these panels, only to observe a rather comical phenomenon."),
    # 8: P9
    ("他们一开始总有个概括，诸如他们那个省那个地区的文化是什么特征，这个特征照理周围地方应该是没有的，他们独有的。但是听来听去，他们概括出来的那几条，放在周围哪个省、哪个地区其实全合适。你说你们这块土地钟灵毓秀、物华天宝，隔壁那个省难道就不是钟灵毓秀、物华天宝了吗？",
     "At the start, they invariably present an overarching summary, asserting the unique cultural essence of their particular province or region—an essence that surrounding areas supposedly lack. Yet as you listen, the attributes they propose would fit virtually any neighboring province or region just as well. When you claim your homeland is blessed with spiritual brilliance and natural abundance, is your neighboring province not equally blessed with brilliance and abundance?"),
    # 9: P10
    ("然后讲到我们的文化品格的时候，好多省或者好多地区都讲，我们是既豪迈又温和，既朴实又深思，既忠孝又仁义，世界上哪有一种文化品格把所有的好词都占全了呢？不仅把好词占全了，而且把互相对立的好词也占全了，又豪迈又温和，又朴实又精明，这就毫无特征可言了，这就变成了语言的泡沫。",
     "Furthermore, when defining their cultural temperament, many regions claim: 'We are both heroic and gentle, both unadorned and deeply reflective, both loyal and benevolent.' What culture in the world could monopolize every flattering adjective? Not only do they claim every virtue, but they simultaneously claim mutually contradictory virtues—both wildly heroic and sweetly gentle, both rustic and shrewd. This possesses zero distinctiveness; it dissolves into sheer verbal foam."),
    # 10: P11
    ("所以，我们在国际上讲述中国文化的时候，也要避免这些东西。我们要讲我们特有的东西，我为什么在这个问题上那么自信？因为联合国是全世界最高级的一个国际机构，在那里面对全世界的外交官、学者、文化人，你不能讲大话，你不能讲空话，你必须用非常严密的逻辑，拿出让人心服口服的硬道理来。",
     "Therefore, when explaining Chinese culture internationally, we must steer clear of such clichés. We must articulate what is uniquely ours. Why was I so confident on this subject? Because the United Nations is the world's foremost international body. Facing diplomats, scholars, and intellectuals from across the globe, you cannot indulge in hyperbole or empty platitudes; you must present rigorous logic and persuasive, incontrovertible truths."),
    # Heading: 长寿的八个原因
    ("长寿的八个原因", "Eight Reasons for Civilizational Longevity", True),
    # 11: P12
    ("我们能够长寿，是因为我们的文化优势，这个文化优势按照我的定义，其实就是人格优势，就是我们集体人格的优势。这种优势不是虚无缥缈的口号，而是实实在在体现在我们几千年来的生存方式、思维方式和制度选择当中。经过长期深入的研究与对比，我提炼出了八大原因。",
     "Our longevity stems from our cultural advantage—which, according to my definition, is fundamentally an advantage of personality, the collective personality of our people. This advantage consists not of airy slogans, but of tangible realities embodied in our ways of living, modes of thinking, and institutional choices over thousands of years. Through sustained comparative research, I crystallized eight fundamental reasons."),
    # 12: P13
    ("我简单地概括一下。本来我想用另外一个方式让大家猜，一条一条产生悬念，也作为一个大的文化游戏。但是这样的话就没有必要了，我在北京大学曾经做过这样的游戏，学生们都非常高兴。但是我们这个因为听课的范围实在太大了，所以我现在就想宣布一下我当时是这么告诉外国人的，就是中国文化为什么能够变成唯一的长寿者。有这么八个原因：",
     "Let me summarize them directly. Originally, I thought about having everyone guess them one by one to create suspense as a cultural intellectual game. I once played that game at Peking University and the students thoroughly enjoyed it. But given our immensely wide audience today, there is no need for delay. I wish to announce directly how I explained to the world why Chinese culture became the sole survivor among ancient civilizations, through these eight reasons:"),
    # 13: P14
    ("第一个原因是地大人多；第二个原因是从不远征；第三个原因是追求统一；第四个原因是严于秩序；第五原因是简化思维；第六原因是淡化竞争；第七个原因是防范极端；第八个原因是实行科举。",
     "The first reason is vast land and large population; the second reason is never launching distant expeditions; the third reason is pursuing enduring unification; the fourth reason is strict adherence to order; the fifth reason is simplifying modes of thinking; the sixth reason is downplaying aggressive competition; the seventh reason is guarding against extremes; and the eighth reason is practicing the civil service examination."),
    # 14: P15
    ("现在我用很快的速度在把这八个原因讲一遍。第一，地大人多；第二，从不远征；第三，追求统一；第四，严于秩序；第五，简化思维；第六，淡化竞争；第七，防范极端；第八，实行科举。",
     "Now let me recite these eight reasons once more in rapid succession: First, vast land and large population; second, never launching distant expeditions; third, pursuing unification; fourth, strict adherence to order; fifth, simplifying thinking; sixth, downplaying competition; seventh, guarding against extremes; eighth, practicing the civil service examination."),
    # 15: P16
    ("现在我开始要讲第一个原因，中国文化长寿的秘密——地大人多。一种文化所占据的地理体量，也是从最原始的意义上决定了这种文化的能量。地理体量变成文化能量，请大家记一记。照理说小体量也能滋生出优秀的文化雏形，当这种雏形发育长大的时候，小体量就会变成他的一种限制、一种束缚。中华文化的体量实在是足够庞大，如果与它同时存世的其他文化相比，这个体量的对比就非常明显了。",
     "Now I begin exploring the first reason, the secret to Chinese cultural longevity: vast land and large population. The geographical volume occupied by a civilization fundamentally determines its cultural energy in the most primal sense. 'Geographical volume transforms into cultural energy'—please bear this concept in mind. In theory, a small territory can nurture excellent embryonic cultures; however, as that embryonic culture matures and expands, a small volume turns into a constraint and an impediment. The geographical volume of Chinese culture was immense, and when compared to other contemporary ancient civilizations, the contrast in scale is astonishing."),
    # 16: P17
    ("根据一些专家集中的统计是这样的，埃及文明它的活动的地域大概是4万平方公里，这其中就包括了上埃及和下埃及。两河文明，就是美索不达米亚文明，它活动的地域伸伸缩缩，总共就几万平方公里。印度文明它活动的地域，从印度河流域一直扩展到恒河流域，加在一起算来算去，大概20多万平方公里吧。希腊文明的活动地域一直很小，一直没超过1万平方公里。如果把这些古文明的地域全部加在一起，估计30万平方公里。",
     "According to consolidated statistics from specialists: Egyptian civilization spanned roughly 40,000 square kilometers, including both Upper and Lower Egypt. Mesopotamian civilization in the Tigris-Euphrates river valley expanded and contracted, totaling only several tens of thousands of square kilometers. Ancient Indian civilization expanded from the Indus River to the Ganges River valley, totaling around 200,000 square kilometers. Greek civilization occupied a very small territory, never exceeding 10,000 square kilometers. Even if you combined all these ancient civilizations together, their aggregate territory amounted to barely 300,000 square kilometers."),
    # 17: P18
    ("那么中华文化活动的地域有多大呢？光是黄河流域就有70万平方公里，而且文明是延续的。加上其他众多的文明的滋生地，我们加上长江、加上珠江、加上辽河流域，加在一起，总面积接近于五百万平方公里。这就说明中国文化的活动面积比世界上其他所有重要文化的活动面积的总和还要大出十几倍，甚至20倍。",
     "How extensive was the realm of Chinese culture? The Yellow River valley alone encompassed 700,000 square kilometers, maintaining unbroken civilizational continuity. Adding other cradle regions—the Yangtze River, the Pearl River, and the Liao River basins—the total cultural territory approached five million square kilometers. This reveals that the active geographic footprint of Chinese culture was ten to twenty times greater than that of all other ancient civilizations combined."),
    # 18: P19
    ("请注意，大并不一定都是好的。不少文明的精致化、成熟化的过程，往往是在一个不大的领域里边完成的。但是文明它有个本性，就是一定会开疆拓土。在格局初定的起点上逐步伸展的时候，地盘的大小，对于体格的大小就显得至关重要，而体格的大小对于生命力的强弱又至关重要。",
     "Please note: sheer size is not inherently beneficial. The refinement and maturation of many civilizations were often accomplished within modest geographic confines. However, civilization possesses an innate drive to expand its frontiers. As an emerging order expands from its initial base, territorial scale becomes decisive for civilizational stature, and stature in turn proves crucial to enduring vitality."),
    # 19: P20
    ("如果把古代的文明的地域和四周的蛮荒的地域相比，就像绿洲和沙漠的对比。绿洲的规模如果很小，不管它一时多么滋润，都非常容易干枯。干枯在水系的变迁，干枯于一夜的风尘暴。但如果反过来，绿洲的面积很大，情况就不一样了。水流的变迁就可能发生在它的范围之内，它本身已经自成气候，构成了一个比较完整的生态链。它当然也会遇到各种各样的问题，但是要它完全消亡就比较困难了。",
     "Comparing ancient civilizational territories to their surrounding wild frontiers is akin to contrasting oases with deserts. If an oasis is tiny, no matter how verdant it appears momentarily, it easily desiccates—perishing from shifting waterways or an overnight sandstorm. Conversely, if an oasis spans vast territories, the reality is entirely transformed: hydrological shifts occur within its own boundaries, it fosters its own macroclimate, and it builds a comprehensive self-sustaining ecological chain. While it undoubtedly confronts perils, complete annihilation becomes exceedingly difficult."),
    # 20: P21
    ("同样的道理，文明的地盘大，就可能成了它生命的重要的秘密。多出几十倍的地域优势，转化成了几千年的延续优势。如果要用现在的一句话来概括，就是空间和时间出现了能量转换，空间变成了生命延续的能量。",
     "By the same logic, a civilization's territorial expanse becomes a vital secret of its longevity. A geographic advantage ten to twenty times larger transformed into an unbroken continuity spanning thousands of years. To summarize in modern terms: an extraordinary energy conversion occurred between space and time—sheer physical space was transformed into the sustaining energy of civilizational life."),
    # 21: P22
    ("好，今天讲到这。",
     "Alright, that concludes our lecture for today.")
]

summary_05 = {
    "gistZh": "在联合国演讲的国际视野下，余秋雨先生跳出空洞的道德口号，以严密逻辑提出中华文化长寿的八大核心原因（地大人多、从不远征、追求统一、严于秩序、简化思维、淡化竞争、防范极端、实行科举），并首次系统阐释“地大人多”如何将辽阔的地理体量转化为几千年生生不息的文明延续能量。",
    "gistEn": "Speaking from the global platform of the United Nations, Professor Yu Qiuyu moves beyond empty ethical platitudes to present a rigorous, logical framework of the Eight Causes of Chinese Cultural Longevity. He explores the first pillar—Vast Land and Large Population—demonstrating how China's enormous geographic volume transformed directly into sustainable temporal energy, enabling unbroken civilizational survival.",
    "highlights": [
        {
            "zh": "联合国演讲的轰动：2013年余秋雨在联合国总部开讲“中国文化长寿原因”，全场爆满并登顶联合国要闻，揭示了全球对中华文明唯一幸存之谜的深切关注。",
            "en": "UN Keynote Impact: In 2013, Yu Qiuyu's address at the UN Headquarters on the longevity of Chinese culture filled the hall and led UN headline news, highlighting worldwide fascination with China's unique survival."
        },
        {
            "zh": "摒弃抽象口号与自相矛盾：批判以往学者用“自强不息、英雄无畏”等普世概念解释中国特性的逻辑漏洞，强调必须寻找中华民族独有的硬核原因。",
            "en": "Transcending Empty Slogans: Refuting vague claims of 'perseverance' common to all peoples, emphasizing that explaining China's endurance demands identifying exclusive, structural civilizational causes."
        },
        {
            "zh": "八大长寿原因总览：地大人多、从不远征、追求统一、严于秩序、简化思维、淡化竞争、防范极端、实行科举，构成中华集体人格与制度选择的宏大体系。",
            "en": "The Eight Pillars of Longevity: Vast land, no distant conquest, seeking unity, strict order, simplified thinking, downplaying competition, avoiding extremes, and civil service exams."
        },
        {
            "zh": "体量对比与绿洲效应：黄河流域（70万平方公里）及中华主要水系（近500万平方公里）数十倍于古埃及、巴比伦与希腊之和；大绿洲自成气候生态链，使空间转化为时间维度的生存能量。",
            "en": "Oasis Metaphor & Energy Conversion: China's 5 million km² active cultural basin dwarfed other ancient lands combined; like a massive oasis forming its own climate ecosystem, spatial scale became temporal longevity."
        }
    ],
    "vocabulary": [
        {
            "word": "生命优势",
            "pinyin": "shēng mìng yōu shì",
            "en": "Civilizational Vitality Advantage",
            "explanationZh": "指中华文明在同龄古文明悉数消亡的背景下，依靠独特的地理、思维与制度结构所展现出的唯一跨越数千年连续生存的生命力量。",
            "explanationEn": "The unique survival vitality that allowed Chinese civilization to persist unbroken across millennia while all contemporary ancient civilizations collapsed."
        },
        {
            "word": "地理体量",
            "pinyin": "dì lǐ tǐ liàng",
            "en": "Geographical Volume / Territorial Scale",
            "explanationZh": "文明活动所依托的物理国土与生态广度。余秋雨强调地理体量能够转化为文明生存的抗风险韧性与内在能量。",
            "explanationEn": "The physical territorial scale underpinning a civilization, which converts directly into resilience and defensive buffers against collapse."
        },
        {
            "word": "绿洲效应",
            "pinyin": "lǜ zhōu xiào yìng",
            "en": "The Oasis Effect (Civilizational Ecosystem)",
            "explanationZh": "比喻小型文明如脆弱的小绿洲易因风沙干涸，而超大体量文明如辽阔大绿洲自成水汽循环与生态链，难以被突发灾变彻底消灭。",
            "explanationEn": "Metaphor illustrating that tiny civilizations easily perish from natural shocks, whereas a continental-scale oasis generates internal weather cycles and survives crises."
        },
        {
            "word": "能量转换",
            "pinyin": "néng liàng zhuǎn huàn",
            "en": "Energy Conversion (Space into Time)",
            "explanationZh": "哲学性历史洞察：中华民族所占据的巨大地理空间，直接转化为抵御战乱、瘟疫和水土变迁的时间延续能量。",
            "explanationEn": "Philosophical historical thesis: China's vast geographical expanse transformed into enduring temporal survival energy across thousands of years."
        },
        {
            "word": "集体人格",
            "pinyin": "jí tǐ rén gé",
            "en": "Collective Cultural Personality",
            "explanationZh": "中华文化在数千年优胜劣汰中积淀而成的全民族共同心理结构、行为准则与道德取向，是文明得以长存的最终载体。",
            "explanationEn": "The overarching psychological structure and behavioral ethos forged by a populace across millennia, acting as the ultimate vessel of cultural continuity."
        },
        {
            "word": "从不远征",
            "pinyin": "cóng bù yuǎn zhēng",
            "en": "Never Launching Distant Military Expeditions",
            "explanationZh": "中华文化长寿的第二大原因，指以农耕自足与内部凝聚为重，避免如亚历山大或罗马帝国般因盲目扩张而耗尽国力解体。",
            "explanationEn": "The second longevity cause: focusing on agricultural defense and internal coherence, avoiding the imperial overreach that destroyed Alexander or Rome."
        },
        {
            "word": "家国同构",
            "pinyin": "jiā guó tóng gòu",
            "en": "Isomorphism of Family and State",
            "explanationZh": "中国古代政治与伦理结构的核心，将家庭伦理与国家政治秩序紧密交织，形成层层维稳的宏大秩序体系。",
            "explanationEn": "The foundational Chinese social architecture linking familial filial duty directly with state governance and institutional stability."
        },
        {
            "word": "科举制度",
            "pinyin": "kē jǔ zhì dù",
            "en": "Imperial Civil Service Examination System",
            "explanationZh": "通过诗书经义全国统考选拔文官的制度创新，打破贵族血缘垄断，为大一统国家源源不断注入平民文化精英。",
            "explanationEn": "The meritocratic civil examination system that replaced aristocratic birthright with literary talent, injecting commoner vitality into imperial administration."
        }
    ]
}

print("Lesson 05 prepared.")

# ==========================================
# LESSON 05-01
# ==========================================
lesson_05_01_paras = [
    # 0: P1
    ("大家好，我是余秋雨，我们继续讲课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our lecture."),
    # 1: P2
    ("上次我讲到中华文化长寿的第一个秘密，就是地大人多。地大还没讲完，刚开始讲。很重要的地方是，它一定要和人类的其他文化的滋生地相对比，他们全部加起来，还不到我们的几十分之一。所以对于这么一个大体量来说，实在是造成我们长寿的一个能量转换了。",
     "Last time, I introduced the first secret of Chinese cultural longevity: vast land and large population. We have only begun to explore the dimension of vast land. The crucial perspective is comparative: when contrasted with the cradle regions of all other ancient civilizations, their combined area was less than a fraction of ours. For such an immense territorial volume, this constituted an extraordinary energy conversion fueling our civilizational longevity."),
    # 2: P3
    ("中华文化由于辽阔的地域，地形地貌气候物产都非常丰富，差异特别多，按照我的说法叫做永远是山重水复，又永远是柳暗花明。和其他的地方相比，它们就显得比较单调，我们到一个地方就像进入另外一个世界。",
     "Owing to this vast territory, Chinese culture embraces extraordinarily diverse topography, climates, and natural resources. In my words, it is a landscape where 'mountains multiply and streams double,' yet 'willows brighten and blossoms bloom anew.' Compared to other ancient lands that often appear monotonous, traveling to another corner of China feels like entering an entirely different world."),
    # 3: P4
    ("这里出现了一个非常奇怪的现象，就是我们的祖先尽管交通很不方便，信息也不畅通，但是对自己的环境体量很有感觉。早在2000多年前，我们的地理学著作《山海经》已经表达了对文化体量的认知。",
     "Here emerges a fascinating phenomenon: despite primitive transportation and scarce communication, our ancestors possessed an acute intuitive awareness of their geographical scale. More than two thousand years ago, our ancient geographic work, the Classic of Mountains and Seas (Shan Hai Jing), already articulated a sweeping consciousness of this cultural expanse."),
    # Heading: 空间里的生命力
    ("空间里的生命力", "Spiritual Vitality within Spatial Expanse", True),
    # 4: P5
    ("后来很多中国文化人自己待的地方很狭小，也没有走过多少路，也可能听说过外面有一种科举考试等等，但是他们笔下的大气度、大空间感，却像神话一样普遍存在。",
     "Later, many Chinese scholars lived within modest hamlets, traveled little, and merely heard of the imperial exams held far away. Yet the majestic magnanimity and boundless spatial sense in their writing existed everywhere like an enduring myth."),
    # 5: P6
    ("他们这些东西哪来的呢？其实是从我们的文化传统里边来的。在中国文化里边，底盘之大、体格之大，变成了精神尺度之大。我们习惯于用“大”来赞美一切美好的东西：大度、大气、大节、大义、大方、大器晚成。",
     "Where did this expansive spirit come from? It originated within our deep cultural tradition. In Chinese culture, the colossal geographic bedrock and physical stature transformed directly into a grand spiritual scale. We customarily praise virtues through the prefix 'Da' (Great): great magnanimity (dadu), great presence (daqi), great integrity (dajie), great righteousness (dayi), great generosity (dafang), and late-blooming greatness (daqi wancheng)."),
    # 6: P7
    ("相反，中国民间只要说这个人不太行，往往是以“小”来作为象征，小鼻子、小眼、小家子气、小鸡肚肠，鼠目寸光，这全是贬义词。这就证明，“大”已经深入到了我们全体国民的潜意识里边。",
     "Conversely, folk culture signals moral inadequacy through the term 'Xiao' (Small): petty features, petty demeanor, narrow pettiness, small chicken intestines (petty jealousy), and rat-like shortsightedness—all derogatory idioms. This demonstrates how deeply 'greatness of scale' has penetrated the subconscious of the entire populace."),
    # 7: P8
    ("李白就不必说了，他一直生活在大空间当中，即使像杜甫这样看上去很本分的文人，他也总是生活在非常辽阔的精神空间里。“窗含西岭千秋雪，门泊东吴万里船”，他坐在草堂这么小的窗户前，一抬眼就是千秋雪，门前停泊的就是准备航行到万里的东吴之船。",
     "Li Bai naturally lived across vast geographic spaces; yet even a scholar as modest and grounded as Du Fu dwelled within an immense mental horizon. 'My window frames the thousand-year snows of the Western Range; at my gate are moored the ten-thousand-li boats of Eastern Wu.' Sitting before the modest window of his thatched cottage, his gaze took in millennial snows, while outside his door were ships embarking on journeys spanning ten thousand miles."),
    # 8: P9
    ("他的心理结构已经到了千里万里之外，所以我们大概不必怀疑可以得出的结论，就是中华文化确实在辽阔的生存空间当中，培育出了宏大的精神规模。",
     "His psychological architecture stretched across thousands and tens of thousands of miles. Thus, we can conclude without doubt that within this expansive living environment, Chinese culture cultivated a truly grand spiritual magnitude."),
    # Heading: 大空间产生的效果
    ("大空间产生的效果", "Effects of a Grand Mental Horizon", True),
    # 9: P10
    ("我自己有个感受，我因为到过很多很多地方，到过很多很多国家，有的地方我还待过很久，待过好几年。我有个感受，就是小空间里边出来的人，哪怕他很有才华，有时候思维的气场却往往显得有点局促。",
     "I have a personal observation from having traveled to countless places and nations, living in some for years. People raised within tiny, insular spaces—even when immensely talented—often possess a mental aura that feels somewhat cramped and constrained."),
    # 10: P11
    ("除了少数例外，小空间里边也有大思维，这个我举过好多例子，比如像小的国家里边也会产生大的政治家，像李光耀先生等等，这当然是例外。但整体说来，空间大小对人的思维习惯产生着潜移默化的影响。",
     "Apart from rare exceptions—where tiny states occasionally produce great visionaries, such as Mr. Lee Kuan Yew—the physical scale of an environment exercises a profound, imperceptible influence upon cognitive habits as a whole."),
    # 11: P12
    ("我现在经常看到中国和其他国家在各种问题上的一点点矛盾的时候，就感觉到思维气场的区别。好多小空间的人就会在一些非常具体的小细节上拼命纠缠，而中国人哪怕是在穷乡僻壤的一个普通老百姓，心胸也可能非常豁达。",
     "Today, observing minor disputes between China and other nations, I keenly perceive differences in mental field. Those from cramped quarters tend to obsess endlessly over trivial particulars, whereas a Chinese commoner living in a remote rural village often harbors an intuitive, broad-minded equanimity."),
    # 12: P13
    ("首席是指大空间决定了它底子里边的心胸很大，有的时候甚至于不受学历、不受财富、不受经历的限制，可能他们没有多少文化，但是他们的精神规模却很宏大。",
     "By this I mean vast territory endows a fundamentally generous heart, unconstrained by formal education, wealth, or pedigree. Even without extensive literacy, their instinctive spiritual scale remains remarkably expansive."),
    # 13: P14
    ("那么，这种大空间造成的具体结果，如果从理论上讲，它产生了这么几个效果：",
     "Theoretically speaking, this immense spatial horizon generated several concrete civilizational effects:"),
    # 14: P15
    ("第一，如果把万里装在自己的心里，这样的精神规模就不相信天下马上就会灭亡，不会因为自己遭到了一点小小的挫折，就以为天塌地陷了。辽阔的空间给了我们一种深沉的定力。",
     "First, holding ten thousand miles within one's heart produces a spiritual magnitude immune to apocalyptic dread; one does not believe the sky is falling because of localized setbacks. Vast space imparts a profound historical composure."),
    # 15: P16
    ("第二，这种很大的精神规模，又会构成各个地方力量的一种默契，使得不同地点、不同时间的文化伦理责任，变成了一种互相应答的生命网络。大难临头的时候，四面八方总会自然聚合起来。",
     "Second, this vast spiritual scale builds a tacit ethical understanding among dispersed communities, weaving regional responsibilities into an interconnected living web. In moments of national catastrophe, support coalesces naturally from every quarter."),
    # 16: P17
    ("第三，这种精神规模又有天人合一的色彩，当他们抬起头来的时候，看到大天大地、看到名山大川，都认为这是中华民族的共同家园，从而产生了极强的文化向心力。",
     "Third, this mental scale embodies the harmony of Heaven and humanity (Tian Ren He Yi). Gazing upon majestic peaks and mighty rivers, people behold a shared ancestral home, forging an irresistible cultural centripetal pull."),
    # 17: P18
    ("所以我说出的“大”至少在这几个方面，让精神力量非常充分。这里我还需要说明的是，空间大还有一个重大的功能，就是给文化的流动和迁徙提供了无限可能，使文化绝不会一头撞死在死胡同里。",
     "Thus, 'greatness of scale' nourishes immense spiritual stamina in these key dimensions. Furthermore, vast space possesses another decisive civilizational function: providing endless pathways for cultural mobility and migration, ensuring culture never collides into a fatal dead end."),
    # 18: P19
    ("中华文化的第一个秘密就是地大人多，我还没有讲完，我们明天接着讲，谢谢！",
     "The first secret of Chinese culture—vast land and large population—is not yet exhausted. We shall continue tomorrow. Thank you!")
]

summary_05_01 = {
    "gistZh": "辽阔的地理空间孕育了中华民族宏大的精神尺度与思维气场。余秋雨先生指出，“大”已成为中华文化赞美美德的集体潜意识（如大度、大气、大节）；即便身处草堂的杜甫也能坐拥“万里船”的苍茫胸怀，赋予国人抵御局部灾变、处变不惊的深沉历史定力与天人合一的向心力。",
    "gistEn": "Vast physical geography nurtured a correspondingly magnificent spiritual horizon and cognitive aura in the Chinese populace. Professor Yu Qiuyu demonstrates that 'Greatness' (Da) became a collective subconscious ideal honoring virtue (dadu, daqi, dajie). Even within a humble cottage, poets like Du Fu held a continent in their hearts, endowing the culture with unshakeable historical composure, mutual regional solidarity, and centripetal unity with Heaven and Earth.",
    "highlights": [
        {
            "zh": "地理底盘向精神尺度的升华：古人虽交通闭塞，却在《山海经》等典籍中流露对天地尺度的敏感，使自然山川的体格直接转化为文明心理的气派。",
            "en": "Sublimation into Mental Scale: Despite isolated ancient transit, texts like Classic of Mountains and Seas revealed an acute sensitivity to cosmic dimensions, translating physical scale into civilizational breadth."
        },
        {
            "zh": "“大”与“小”的文化潜意识：中华文化崇尚大度、大气、大义、大方，而民间贬义词则以小气、小鸡肚肠、鼠目寸光为戒，彰显全民族对宏大气度的追求。",
            "en": "Subconscious of 'Great' vs 'Small': Chinese ethics celebrate grandeur (dadu, daqi, dayi) while condemning petty insularity (xiaoqi, rat-like vision), illustrating a deep-rooted civilizational ethos."
        },
        {
            "zh": "杜甫草堂的“万里”胸怀：“窗含西岭千秋雪，门泊东吴万里船”，即使足不出户的文人，其思维气场与时空跨度也横贯千秋万里，决非狭窄一隅所能拘囿。",
            "en": "Du Fu's Continental Horizon: Through 'millennial snows' and 'ten-thousand-li boats,' sedentary scholars commanded a cosmic temporal and spatial vista that transcended local confinements."
        },
        {
            "zh": "宏大精神规模的三大抗危效果：心怀万里而不信天塌地陷的历史定力；四方互相应答的生命网络；以及仰观山川、天人合一的强大文化向心力。",
            "en": "Three Virtues of Vast Horizon: Immunity to apocalyptic panic amid localized disaster; a resilient nationwide web of ethical solidarity; and an enduring centripetal devotion to the shared ancestral realm."
        }
    ],
    "vocabulary": [
        {
            "word": "精神规模",
            "pinyin": "jīng shén guī mó",
            "en": "Spiritual Horizon / Mental Scale",
            "explanationZh": "指一个民族在其生存空间与历史沉淀中形成的心理容量、格局视野与气度，决定了其对挫折与苦难的承受力。",
            "explanationEn": "The psychological capacity, visionary breadth, and magnanimity forged by a people's vast habitat, determining resilience in crises."
        },
        {
            "word": "思维气场",
            "pinyin": "sī wéi qì chǎng",
            "en": "Cognitive Field / Mental Aura",
            "explanationZh": "群体或个体在考虑问题时展现的宏观全局观与包容性，大空间孕育豁达大局观，而小空间易陷入细节纠缠。",
            "explanationEn": "The macro-level breadth and tolerance framing a society's worldview, contrasting holistic perspective with narrow insularity."
        },
        {
            "word": "大度大气",
            "pinyin": "dà dù dà qì",
            "en": "Magnanimity and Grand Presence",
            "explanationZh": "中华集体人格高度推崇的道德品格，代表如大地山川般宽容宽厚、不拘小节的高贵精神风范。",
            "explanationEn": "Highly prized Confucian virtue reflecting majestic breadth of character and generous tolerance akin to nature itself."
        },
        {
            "word": "鼠目寸光",
            "pinyin": "shǔ mù cùn guāng",
            "en": "Short-sighted / Mouse-eyed Pettiness",
            "explanationZh": "比喻目光短浅、心胸狭窄，中国民间用来贬斥缺乏宏观格局与长远眼光的思维局限。",
            "explanationEn": "Derogatory idiom characterizing narrow-mindedness and an inability to perceive long-term horizons or grand frameworks."
        },
        {
            "word": "山海经",
            "pinyin": "shān hǎi jīng",
            "en": "Classic of Mountains and Seas",
            "explanationZh": "先秦古籍，记述中华大地奇异山川与神话，展现了华夏先民对辽阔空间与神秘自然的大胆想象与整体感知。",
            "explanationEn": "Ancient pre-Qin mythological and geographic classic illustrating early ancestors' vivid imagination and grasp of continental scale."
        },
        {
            "word": "草堂秋雪",
            "pinyin": "cǎo táng qiū xuě",
            "en": "Millennial Snows from the Thatched Cottage",
            "explanationZh": "典出杜甫名句，象征中国文人即使身处陋室，心中依然饱含千秋时空与万里江山的宏大气魄。",
            "explanationEn": "Symbol derived from Du Fu's verse, showing how Chinese scholars in humble dwellings embraced millennial time and vast space."
        },
        {
            "word": "天塌地陷",
            "pinyin": "tiān tā dì xiàn",
            "en": "Collapse of the Sky and Earth (Catastrophic Despair)",
            "explanationZh": "形容灾难来临时的绝望恐慌心态。余秋雨指出，中华民族因底盘宏大，从不因一时一地的逆境而陷入末日绝望。",
            "explanationEn": "Metaphor for apocalyptic panic; mitigated in Chinese culture by vast geographic buffers that prevent localized crises from becoming existential doom."
        },
        {
            "word": "文化向心力",
            "pinyin": "wén huà xiàng xīn lì",
            "en": "Cultural Centripetal Cohesion",
            "explanationZh": "共同地理家园与价值认同在全民族心中形成的凝聚力量，无论身在何方均心系华夏母体。",
            "explanationEn": "The gravitational bonding force uniting dispersed communities toward the shared civilizational motherland."
        }
    ]
}

# ==========================================
# LESSON 05-02
# ==========================================
lesson_05_02_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们继续讲课，讲中国文化长寿的原因之一，就是地大人多。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our lecture exploring one of the reasons for Chinese cultural longevity: vast land and large population."),
    # 1: P2
    ("地大还没有讲完，我讲到了地大和我们的心大有关，而心大不是贬义词，是个非常非常好的词汇。我们和好多其他国家的人交往的时候，经常在这个地方产生了差距，我们可以谦虚一点。但是我们不要以为我们的眼界、我们的气度大，是我们的缺陷，不要这么认为。",
     "We have not yet finished discussing vast territory. I previously addressed how a large land fosters a large heart—and having a large heart is not a defect, but an extraordinary virtue. Interacting with individuals from other nations, differences in horizon often become apparent; we can remain modest, but should never consider our expansive vision and broad magnanimity as shortcomings."),
    # 2: P3
    ("空间大，除了前面所说的能够构成一种力量，在我们中国遇到艰难的时候，这种力量就会慢慢地组合起来，即使在穷乡僻壤，它也能够承担自己对于整体的伦理责任，这在其他国家是很少的。",
     "Beyond generating collective strength, a vast spatial realm enables societal power to gradually coalesce when China faces adversity. Even in the most remote hamlets, communities uphold their moral responsibility toward the whole—a phenomenon rarely seen elsewhere."),
    # Heading: 文化的流动
    ("文化的流动", "The Dynamic Mobility of Culture", True),
    # 3: P4
    ("空间大除了精神规模那么大，除了在危难时刻产生了力量，还有一个特点就是它给文化的流动提供了巨大的可能，使任何文化在任何时候都不可能一头扎在死胡同里。",
     "In addition to fostering grand spiritual horizons and assembling resilience in crises, a vast territory provides immense possibilities for cultural circulation, ensuring culture never dead-ends in an insurmountable cul-de-sac."),
    # 4: P5
    ("我们到世界各地去旅游的时候，经常会见到这样的一种文明，它时间很早，文明也很不错，但是完全不知道这个文明为什么突然消失了，是一种传染病吗？还是遇到了战争？但是遇到战争应该有一些战争的遗迹，应该有一些武器的残留，应该有一些尸体的遗迹，都没有。那他们到哪里去了呢？不清楚。但有一点是肯定的，这种文明灭亡了。",
     "Traveling across the globe, one often encounters ancient civilizations that emerged early with admirable sophistication, yet vanished abruptly without explanation. Was it an epidemic, or warfare? Warfare typically leaves remnants of weaponry, fortifications, or skeletal remains, yet none are found. Where did they go? No one knows. But one fact is indisputable: the civilization perished."),
    # 5: P6
    ("不知道到了哪里，不知道怎么就陨灭了，陨灭在一个不知道在哪里的泥潭里。但是，从某种意义上只是说，它缺少可以逃避的地方，或者说它选择的路太少，所以只能一头走在一个泥潭里边就出不来了，它找不到泥潭之外的其他路了。",
     "They vanished into some unknown mire. In a profound sense, this simply reveals they lacked refuge or alternative pathways: having too few routes of escape, they stepped into a quagmire with no way out, incapable of finding dry ground beyond."),
    # 6: P7
    ("中华文化由于底盘实在太大，这样的情况就比较少的发生。一个地方文化如果遇到了生存危机的时候，它转移的路很多，转移的往往是一个大地方，而且转移的地方由于体量大，本来也属于中华文化滋生的范围，所以要生根也比较容易。",
     "Because Chinese culture possessed a continental bedrock, such total extinction rarely occurred. Whenever a regional culture confronted an existential crisis, numerous avenues of relocation remained open. Relocation invariably led to another expansive expanse within the familiar orbit of Chinese civilization, where taking root again was remarkably natural."),
    # 7: P8
    ("从汉代到宋代，中华文化从北方向南方迁徙过程当中，这就是一个很大的例证。中华文化重心由西北向东南迁移，有很大的原因是气候，以及和气候有关的水土流失。当然也有战乱，比如像永嘉之乱，安史之乱等等。除了这种大的由于自然原因和战乱原因之外，也有一些小规模的意图性移民，政府有意图，一种开发性的意图，还是人口条件的意图，不管哪一种迁徙都给人口众多的国家带来了新的生路。",
     "From the Han to the Song dynasties, the sustained migration of Chinese culture from north to south serves as prime evidence. The shift of cultural gravity from northwest to southeast was driven largely by climate cooling, ecological desiccation, and soil erosion, as well as cataclysmic warfare such as the Disaster of Yongjia and the An Lushan Rebellion. Alongside these major natural and military disruptions were state-directed developmental and demographic migrations, all opening new paths of renewal for a vast populace."),
    # 8: P9
    ("据统计，西汉的时候，北方和南方的人口的比例是8:2，北方是8，南方是2，到了唐代就平分秋色了；到了南宋，北方和南方的人口比例已经是3:7了，北方少，南方多。这是大迁徙所带来的大流通，而大流通使人口在新的地方发展繁荣起来了。",
     "Statistically, during the Western Han dynasty, the population ratio between north and south was 8 to 2 (80% north, 20% south). By the Tang dynasty, it had balanced into an even split. By the Southern Song dynasty, the ratio stood at 3 to 7—the south now overwhelmingly populous. This was the great demographic circulation propelled by continental migration, enabling the population to flourish and revitalize in newly opened lands."),
    # Heading: 文化重心的挪移
    ("文化重心的挪移", "The Geographical Shift of Cultural Gravity", True),
    # 9: P10
    ("比人口挪移范围小一点，但是在我看来也比较重要的是文化重心的挪移。人口多不一定完全是文化重心所在，但是这和人口又有关系，所以我们把人口这个概念缩小成文化人这个概念。",
     "Slightly narrower than demographic movement, yet even more significant in my view, was the shift of the cultural center of gravity. A large population does not automatically guarantee a cultural center, though the two correlate; therefore, let us refine the concept of population into the distribution of cultural elites."),
    # 10: P11
    ("在我的印象当中，西汉的时候，中国文化教育的中心是在山东；东汉的时候，到了河南；隋唐以后，有了科举制度，科举资料中留下了很多我们可以参考的一些数字。科举当然不是全部文化，但是由于全民都在为科举而努力，也能够称得上一个坐标。",
     "In the Western Han, the epicenter of Chinese education rested in Shandong; during the Eastern Han, it moved to Henan. After the Sui and Tang dynasties, the imperial examination system emerged, leaving behind empirical records for our analysis. While the exams did not constitute the entirety of culture, the nationwide pursuit of civil degrees provides a reliable coordinate."),
    # 11: P12
    ("从资料来看，唐宋的时候，北方籍的状元是68名，南方籍的状元是44名，显然北强南弱。有的时候南方人说我们人杰地灵，我们历史悠久，我们文化非常强大，不是这样的。你看一看唐诗和宋词的作者们，他们的籍贯那一定是北方人多，南方人少。",
     "Data reveals that during the Tang and Northern Song, northern-born top scholars (zhuangyuan) numbered 68, compared to 44 from the south—a clear northern dominance. Southerner boasts of ancient literary superiority during that early era are misplaced: examining the natal origins of Tang and Northern Song poets, northerners decisively outnumbered southerners."),
    # 12: P13
    ("北宋的时候，进士最多的还是现在的河南省。但是到了元明清三代，情况就不一样了。北方出的状元是26名，南方出的是168名，完全跌倒过来了。这就是由于人口迁徙、由于风土的变化，人口迁徙造成了文化中心的一个变化。",
     "During the Northern Song, Henan produced the largest share of imperial graduates (jinshi). However, across the Yuan, Ming, and Qing dynasties, the reality completely reversed: northern top scholars dropped to 26, while southern scholars soared to 168. Demographic migration and ecological evolution decisively relocated the intellectual heartland."),
    # 13: P14
    ("如果说，科举制度还不能说是实质性的文化变化的话，那我们来说说文学家的分布吧。情况也是这样，譬如在魏晋南北朝之前，文学家一直是北方多南方少，到了魏晋南北朝，北方南方的比例就倒了过来，南方就变得比较多了，你看王羲之等等，他们都在南方了。到了隋唐年间，由于政治中心的确立，北方文化又复苏了，比例还是倒了过来，变成北方六、南方四。",
     "If exam results are deemed inconclusive, consider the distribution of distinguished literary figures. Prior to the Wei-Jin era, eminent writers were overwhelmingly northern. During the Southern and Northern Dynasties, the balance tipped south—exemplified by Wang Xizhi in Jiangnan. In the Sui and Tang, reunification around the northern political capitals restored northern literary primacy to a 6 to 4 ratio."),
    # 14: P15
    ("宋代以后，文学家的比例就偏重于南方了。但是到了元代，我前面讲到过元杂剧，那是一个还看不太懂汉文的、马背上的民族所喜欢的杂剧，所以北方的比例还是压过了南方。到了清代的情况就不一样了，北方文学家的比例降低为1.5，南方升为8.5，这个差距就很大了。",
     "After the Song, literary prominence tilted permanently southward. While the Yuan era saw northern drama (Zaju) surge due to equestrian court tastes, by the Qing dynasty, northern writers constituted only 15% against 85% in the south—a monumental geographical realignment."),
    # 15: P16
    ("我看到有一个叫廖世红的先生，他除了文学家和科举之外，把整个社会各个领域作出杰出贡献的专家的分布，做了个统计，这也非常有意思。在唐代的排列是河南、陕西、河北、江苏；在宋代的排列是浙江、江西、河南；在明代的排序是浙江、江苏、安徽、江西；在清代的排序是江苏、浙江、安徽。在现代的排列是江苏、浙江、湖南、北京、天津、福建、四川。",
     "A scholar named Liao Shihong compiled a fascinating statistical survey mapping distinguished figures across all societal disciplines: in the Tang, the leading provinces were Henan, Shaanxi, Hebei, and Jiangsu; in the Song, Zhejiang, Jiangxi, and Henan; in the Ming, Zhejiang, Jiangsu, Anhui, and Jiangxi; in the Qing, Jiangsu, Zhejiang, and Anhui; and in modern times, Jiangsu, Zhejiang, Hunan, Beijing, Tianjin, Fujian, and Sichuan."),
    # 16: P17
    ("对于这个排列，平心而论，说明了中国文化迁徙的程度之高，也就是说大空间造成了大迁徙，而大迁徙造成了文化的大更新和大留存，在移动过程当中活下来了，而且在移动过程当中由于更新活得更好。",
     "Fairly speaking, this progression demonstrates the immense degree of Chinese cultural migration. Vast spatial expanse allowed continental migration; continental migration in turn sparked civilizational renewal and preservation. Moving preserved life, and through dynamic renewal on the march, culture lived even better."),
    # 17: P18
    ("为什么一个地方待不下去了？因为堵塞了，因为生病了。人会生病，文明也会生病，文化也会生病。生病以后，医生给病人总是有个建议叫异地疗养。但是很多病人没有这个条件，也就是说很多文化没有这个条件，他们没法异地，中国文化却充满这个条件。",
     "Why does a civilization find a homeland uninhabitable? Because it becomes congested and sick. Just as individuals fall ill, civilizations and cultures suffer maladies. When disease strikes, physicians recommend a change of climate: recuperating in another land (yidi liaoyang). Most ancient cultures lacked the geography to do so; Chinese culture, however, was richly blessed with alternative refuges."),
    # 18: P19
    ("诗人的暖风，治好了高原的风寒，后代，在那就可以繁殖下去了。后代也可能感受到异地疗养以后的弊病，所以回到北方又取得另一种强悍的生命。",
     "The gentle breezes of southern poets cured the chilling frost of northern plateaus, allowing lineage and culture to multiply warmly. In later centuries, descendants might recognize the enervating softness of southern luxury, returning north to reclaim another wave of rugged, martial vigor."),
    # 19: P20
    ("好，我们下次再讲。",
     "Alright, we will continue next time.")
]

summary_05_02 = {
    "gistZh": "文明如人体，久处一地必生闭塞与重疾。余秋雨先生深入论述中国超大版图所赋予的“文化大迁徙”奇迹：从汉唐至宋清，人口重心与文化重心（如状元、文人、各领域专家分布）由黄河向长江渐次南移；这种“异地疗养”般的流动机制，不仅让中华文化避开覆灭泥潭，更在南北互补的流动中实现了文明的自我更新与强悍再生。",
    "gistEn": "Like human bodies, civilizations succumb to sickness and congestion when confined indefinitely to a single terrain. Professor Yu Qiuyu explores the miracle of Great Cultural Migration facilitated by China's continental expanse: from Han to Qing, demographics, civil exam laureates, and literary masters shifted southward. This civilizational 'convalescence in a new climate' (yidi liaoyang) spared Chinese culture from extinction, endlessly revitalizing it through dynamic north-south complementation.",
    "highlights": [
        {
            "zh": "绝境中的退路与生机：许多古文明因缺乏回旋余地在孤立泥潭中猝然消亡；中华大地辽阔底盘为文化危机提供了无限迁徙通道，使之绝不撞死于死胡同。",
            "en": "Refuge from Extinction: Many ancient cultures vanished without trace when trapped in isolated geography; China's massive land provided multiple avenues of retreat and survival."
        },
        {
            "zh": "人口重心的历史倒转：西汉时期南北人口比例为8:2，唐代平分秋色，至南宋彻底倒转为3:7，大规模人口南迁开辟了南方广阔的生存与生产空间。",
            "en": "Demographic Inversion: The north-to-south population ratio evolved from 8:2 in the Western Han, to 5:5 in the Tang, and finally 3:7 in the Southern Song, opening fertile southern frontiers."
        },
        {
            "zh": "文化重心与状元文人分布的迁移：北宋前状元文人多出北方，明清两代南方状元达168名（北方仅26名），文人比例达85%，展现了文化核心的南渡生根。",
            "en": "Migration of Cultural Elites: While northern scholars dominated early eras, Ming and Qing southern top graduates surged to 168 vs 26 from the north, marking the southern flowering of literature."
        },
        {
            "zh": "“异地疗养”的文明再生论：文明患病时需换地调养；江南诗性温润治愈了北地风寒，而后代又重返北方吸收金戈铁马的强悍生机，完成南北互济的永续循环。",
            "en": "Civilizational Convalescence: Sickness requires changing climates; southern gentle warmth healed northern rigidity, while subsequent return north injected martial vitality, sustaining eternal renewal."
        }
    ],
    "vocabulary": [
        {
            "word": "文化大迁徙",
            "pinyin": "wén huà dà qiān xǐ",
            "en": "Great Cultural Migration",
            "explanationZh": "指中国历史上因战乱、气候与开发引发的由北向南的大规模人口与文化重心转移，是中华文明化解生存危机、推陈出新的关键动能。",
            "explanationEn": "The sweeping historical migration of Chinese population and cultural institutions from north to south, revitalizing the civilization across crises."
        },
        {
            "word": "异地疗养",
            "pinyin": "yì dì liáo yǎng",
            "en": "Convalescing in Another Climate / Relocated Recuperation",
            "explanationZh": "余秋雨用于比喻文化流动机制的名词：文明在一个区域陷入僵化或重病时，通过迁移到新地理水土中养精蓄锐、重新焕发活力。",
            "explanationEn": "Metaphor describing how a stagnating culture relocates to a fresh ecological and cultural environment to rejuvenate its vital energies."
        },
        {
            "word": "永嘉之乱",
            "pinyin": "yǒng jiā zhī luàn",
            "en": "The Disaster of Yongjia (311 CE)",
            "explanationZh": "西晋末年中原战乱事件，导致洛阳陷落与西晋灭亡，引发中原汉族政权与士族历史上第一次大规模衣冠南渡。",
            "explanationEn": "The 311 CE catastrophe ending the Western Jin dynasty, triggering the first mass southward migration of northern aristocratic culture to Jiangnan."
        },
        {
            "word": "安史之乱",
            "pinyin": "ān shǐ zhī luàn",
            "en": "An Lushan Rebellion (755–763 CE)",
            "explanationZh": "唐代由盛转衰的转折性叛乱，中原遭受重创，加速了北方士民南迁与经济文化重心向江南移动的步伐。",
            "explanationEn": "Devastating Tang mid-dynastic revolt that disrupted northern China and accelerated the irreversible shift of economic and cultural gravity southward."
        },
        {
            "word": "状元分布",
            "pinyin": "zhuàng yuán fēn bù",
            "en": "Geographical Distribution of Top Scholars (Zhuangyuan)",
            "explanationZh": "科举殿试第一名的地理籍贯变迁，唐宋北多南少，明清南强北弱，成为度量中华文化重心南移的精确历史坐标。",
            "explanationEn": "The shifting geographic origins of imperial exam laureates, serving as an empirical barometer of southern cultural dominance after the Song."
        },
        {
            "word": "死胡同",
            "pinyin": "sǐ hú tòng",
            "en": "Blind Alley / Civilizational Dead End",
            "explanationZh": "比喻某些古文明因地域封闭、缺少腾挪空间而在遭遇灾难时无可挽回地走向消亡。",
            "explanationEn": "Metaphor for closed, tiny geographies where civilizations hit catastrophic dead ends without avenues of strategic retreat."
        },
        {
            "word": "水土流失",
            "pinyin": "shuǐ tǔ liú shī",
            "en": "Soil Erosion and Ecological Desiccation",
            "explanationZh": "黄河流域在漫长历史上因过度开垦与气候变迁出现的生态退化，促使华夏先民探索开拓南方湿润水乡。",
            "explanationEn": "Ecological degradation in the Yellow River cradle that prompted migrations toward the fertile and well-watered Yangtze basin."
        },
        {
            "word": "南北互补",
            "pinyin": "nán běi hù bǔ",
            "en": "North-South Civilizational Complementation",
            "explanationZh": "北方文化的厚重雄健、严谨理性与南方文化的温婉灵动、精细创新相互交融，共同构成中华文明刚柔相济的生命体魄。",
            "explanationEn": "The symbiotic fusion of northern martial fortitude with southern literary lyricism, forging a resilient civilizational balance."
        }
    ]
}

print("Lessons 05-01 and 05-02 prepared.")

lesson_05_obj = assemble_lesson("05", "生命优势：中国文化长寿的八个原因", "lessons/05_生命优势：中国文化长寿的八个原因", lesson_05_paras, "lessons/05_生命优势：中国文化长寿的八个原因/whisper_segments.json", summary_05, initial_start=30.0, final_cutoff=781.0)
lesson_05_01_obj = assemble_lesson("05-01", "大空间里的宏大精神规模", "lessons/05-01_大空间里的宏大精神规模", lesson_05_01_paras, "lessons/05-01_大空间里的宏大精神规模/whisper_segments.json", summary_05_01, initial_start=31.0, final_cutoff=665.0)
lesson_05_02_obj = assemble_lesson("05-02", "文化大迁徙：在移动中活得更好的中国文化", "lessons/05-02_文化大迁徙：在移动中活得更好的中国文化", lesson_05_02_paras, "lessons/05-02_文化大迁徙：在移动中活得更好的中国文化/whisper_segments.json", summary_05_02, initial_start=30.0, final_cutoff=630.0)
group1_lessons = [lesson_05_obj, lesson_05_01_obj, lesson_05_02_obj]
with open("group1_processed.json", "w", encoding="utf-8") as f: json.dump(group1_lessons, f, ensure_ascii=False, indent=2)
print("Group 1 successfully saved.")
