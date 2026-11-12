# -*- coding: utf-8 -*-
import json
import os
from build_lesson_processor import assemble_lesson

# ==========================================
# LESSON 06: 不远征、非侵略的中华文明
# ==========================================
lesson_06_paras = [
    # 0: P1
    ("大家好，我是余秋雨，我现在继续讲，中国文化的体量之大给它自己带来的生命力的旺盛。",
     "Hello everyone, I am Yu Qiuyu. Today, I continue discussing how the immense territorial scale of Chinese culture endowed it with vigorous vitality."),
    # 1: P2
    ("我前面讲到，体量大造成了生命力的强大，眼界和气度的强大增加了他们在危难时候的整合能力和自信心。空间大又给文化的流动创造了条件，使文化遇到困难的时候可以随时转移，不至于走投无路。",
     "I previously noted that vast scale created immense resilience, while expansive vision and magnanimity fortified integrative capacity and confidence in times of peril. Furthermore, vast space enabled dynamic cultural mobility, allowing civilization to relocate flexibly whenever facing crisis rather than becoming trapped in a dead end."),
    # 2: P3
    ("中国文化不会这样，这个草丛当中有可能活不下去了，很快就看到了草丛外面的一条路。这条路看看不行了，另外还有好几条大路在等待着它。所以文化的流动性，成了文化长寿的一个重要的保证。",
     "Chinese culture avoided fatal paralysis: when survival proved precarious within one thicket, a pathway beyond immediately revealed itself. If one road closed, several grand avenues waited to welcome it. Thus, cultural circulation became a crucial guarantee of longevity."),
    # Heading: 全方位的爆发
    ("全方位的爆发", "An All-Round Nationwide Cultural Flowering", True),
    # 3: P4
    ("今天我要讲的是，这种辽阔的空间给中国文化还带来了另外一个效果，就是全方位的爆发，使得文化本身具有了交响乐般的宏大结构。",
     "Today, I wish to discuss another profound effect that vast spatial expanse conferred upon Chinese culture: an all-round nationwide flowering, endowing civilization with the majestic architecture of a grand symphony."),
    # 4: P5
    ("其实，中国文化的发展和现在一些社会学家分析的情况完全不同。比如我们在讲到理学的时候，一开始是在洛阳，叫洛学；后来到了陕西，叫关学；再后来到了湖南，叫湖湘学派；到了江西，叫江西学派；到了四川，叫蜀学；最后在福建集大成，叫闽学，朱熹就在那里。",
     "The historical development of Chinese culture contradicts the simplistic models of modern sociologists. Consider Song Neo-Confucianism: it originated in Luoyang as the 'Luo School'; expanded to Shaanxi as the 'Guan School'; flourished in Hunan as the 'Huxiang School'; blossomed in Jiangxi as the 'Jiangxi School'; developed in Sichuan as the 'Shu School'; and finally culminated in Fujian as the 'Min School' through Zhu Xi."),
    # 5: P6
    ("大家算一算，仅仅一个哲学门类，居然出现了那么多和自己的地域紧紧相连的派别，九州大地几乎都在共振。这就是大空间带来的气象，而不是在某一个书斋里边、由两三个学者自言自语完成的。",
     "Consider this: within a single philosophical discipline, numerous vibrant traditions intertwined intimately with distinct regional soils across the entire realm. This grandeur was born of vast continental space—never confined to an isolated study where two or three scholars conversed in insular whispers."),
    # 6: P7
    ("中华文化在哲学上是这样，在其他领域中，也在辽阔的空间里出现了交响乐章。学过文学史、艺术史的人都知道，诗歌、散文、书法、绘画、戏曲，往往在不同的地方同时开花。",
     "What was true in philosophy was equally true across all other cultural domains, harmonizing like a nationwide symphony. Students of literary and art history know that poetry, prose, calligraphy, landscape painting, and theatrical opera blossomed simultaneously across far-flung provinces."),
    # 7: P8
    ("到处开花，皇帝再不好、太监再坏，也不能干扰这些艺术文化的大发展。除了我刚才讲的这个派那个派，民间的工艺、建筑、刺绣、饮食，甚至于陶瓷，都在各自的土壤里生根发芽。",
     "Blooming everywhere, even corrupt emperors or eunuchs could not derail this unstoppable cultural flourishing. Beyond formal scholarly schools, folk craftsmanship, regional architecture, silk embroidery, culinary traditions, and porcelain kilns took deep root across their native terrains."),
    # 8: P9
    ("我的好朋友马未都先生，他们做的考古栏目里边，讲到陶瓷的时候，你看他要讲多少地域、讲多少窑，定窑、汝窑、官窑、哥窑、钧窑，南方的景德镇、龙泉窑、建窑、吉州窑，五彩纷呈。这就是大体量所赋予的生命力和创造力。",
     "In archaeology programs hosted by my dear friend Mr. Ma Weidu, discussing ancient ceramics requires mapping dozens of regions and historic kilns: the Ding, Ru, Guan, Ge, and Jun kilns of the north, alongside Jingdezhen, Longquan, Jian, and Jizhou kilns of the south. This dazzling kaleidoscope reflects the inexhaustible vitality bestowed by continental scale."),
    # 9: P10
    ("如果我们把这个特点和其他文化相比，差别就非常明显。其他文化产生过的文化项目，一般都是集中在一两个中心城市，一旦这个城市遭到毁灭，这种文化就彻底失传了。中国文化却像散落在浩瀚大地上的星辰，东方不亮西方亮。",
     "Contrasting this with other ancient civilizations, the distinction is striking. Their cultural achievements were typically concentrated in one or two capital cities; once that metropolis fell, the culture vanished forever. Chinese culture, however, was strewn like stars across a continental firmament—if the east went dark, the west shone bright."),
    # 10: P11
    ("文化由于体量大，产生了如此大的流转和如此大的全面跨地域的迸发之外，不管流转还是迸发，它有一个基本的前提，就是人多。人多构成了文化的受众群体，也构成了文化的创造主体。",
     "Beyond continental circulation and cross-regional flourishing, this immense scale rested upon a fundamental demographic pillar: a vast population. Millions formed both the receptive audience and the fertile creative bedrock of civilization."),
    # 11: P12
    ("大概是这样的，我们中国的人口，先秦的时候就已经有2000多万了，到西汉末年有6000万，唐代全盛时期有8000万，到了宋代突破一亿，到了明清更是达到几亿。人口基数如此庞大，使得任何天灾人祸都不可能把文化精英一网打尽。",
     "Historically, China's population reached over 20 million in the pre-Qin era, 60 million by the late Western Han, 80 million during the peak Tang, surpassed 100 million in the Song, and climbed to hundreds of millions in the Ming and Qing. With such an enormous demographic base, no catastrophe could ever extinguish the entire cultural elite."),
    # 12: P13
    ("由于这样的一个背景，为中国文化的长寿提供了第一种可能。大家听明白没有？人又那么多，地方又那么大，这就构成了中国文化长寿的第一个秘密——地大人多。",
     "This provided the foundational prerequisite for civilizational endurance. A massive population dwelling across a vast land formed our first secret of longevity: vast territory and large population."),
    # Heading: 第二个长寿的秘密
    ("第二个长寿的秘密", "The Second Secret: Never Launching Distant Expeditions", True),
    # 13: P14
    ("中华文化的这个特征，也就是它的地域体量、人群体量转化成了巨大的能量，这种巨大的能量很可能变成对外扩张的动力。如果变成了对外扩张，情况就会发生剧变。但是奇迹出现了：中国文化在拥有如此巨大体量的情况下，从不远征，非侵略！",
     "When immense geographic and demographic scale converted into colossal civilizational energy, it might easily have fueled aggressive foreign conquest. Had China embarked on imperial expansionism, history would have taken a catastrophic turn. Yet a miracle occurred: despite commanding overwhelming power, Chinese civilization never launched distant military expeditions and remained inherently non-aggressive!"),
    # 14: P15
    ("大体量、大能量却非侵略、不远征，两个组合在一起就变成了一个很大的奇迹。我上次讲到过，欧洲的汉学家们常常对此感到不可思议。他们问：你们那么强大，为什么不去远征？为什么不去开疆辟土占领全世界？",
     "Vast scale combined with non-aggression constitutes a world-historical miracle. European Sinologists have often expressed astonishment, asking: 'Possessing such immense strength, why did you never embark on distant conquests to subjugate the globe?'"),
    # 15: P16
    ("首先当然是和我们的文明的方式有关。我多次曾经讲过，中国文明是农耕文明，和世界上的游牧文明、航海文明有本质的区别。",
     "First and foremost, this was determined by our mode of civilization. As I have often emphasized, Chinese civilization is an agrarian civilization, fundamentally distinct from nomadic and maritime cultures."),
    # 16: P17
    ("游牧文明和航海文明都非常伟大，却都具有一种天然的侵略性。他们的马蹄常常忘了起点在何处，又不知终点在哪里；他们的帆樯总是渴望征服未知的海岸，掠夺异邦的财富。移动和抢夺，是他们生存的基本逻辑。",
     "Both nomadic and maritime civilizations are magnificent, yet both harbor an intrinsic impulse toward expansion. Nomadic hooves easily forget their origin and know no final destination; maritime sails yearn constantly to conquer uncharted shores and seize foreign wealth. Mobility and conquest form their primal survival logic."),
    # 17: P18
    ("与它们相反，农耕文明要完成从春种到秋收的一系列复杂的生产程序，必须聚族而居，固守热土，这就产生了一种天然的重土安迁的文化心态。土地是命根子，只要自家的田地风调雨顺，谁也不愿意抛家舍业去远方杀戮。",
     "Conversely, agrarian civilization requires a demanding sequence of labor from spring planting to autumn harvest, compelling families to live in settled kinship clans rooted to ancestral soil. This forged an instinctive love for the native hearth. Land is the lifeline; as long as harvest thrives at home, no one desires to abandon family and farm to commit bloodshed in far-off lands."),
    # 18: P19
    ("这是我写的一段话。我现在再具体地说一下，不远征为什么会和寿命有关？照理你不断地远征，得到了更多的土地、更多的奴隶、更多的财富，你的生命力应该更强才对，怎么反而会短命呢？",
     "Allow me to analyze this directly: why is refraining from distant expeditions inextricably linked to civilizational longevity? Conventional intuition assumes that endless conquests—yielding more land, captives, and plunder—should strengthen an empire. Why did conquest invariably lead to premature civilizational collapse?"),
    # 19: P20
    ("我的解释的重点是一个我非常注意的希腊战争中神话般的人物，叫亚历山大大帝。在古代任何远征其实都是文明的自杀，亚历山大就是一个典型的例证。",
     "My explanation centers on a legendary figure of classical warfare whom I have studied closely: Alexander the Great. In the ancient world, distant conquest was civilizational suicide, and Alexander stands as the prime historical archetype."),
    # 20: P21
    ("我在希腊的时候，对这个问题考虑最多。我一次次路过希波战争的战场，有的是陆地，有的是海边，希腊城邦为了保卫自己的自由，曾经进行过多么悲壮的抵抗。但是当他们反过来去征服世界的时候，悲剧就发生了。",
     "During my travels across Greece, I contemplated this issue deeply. Traversing the battlefields of the Greco-Persian Wars on land and coast, I saw the heroic resistance Greek city-states mounted to defend their liberty. Yet the moment they reversed roles to conquer the wider world, tragedy struck."),
    # Heading: 被肢解的文明
    ("被肢解的文明", "A Dismembered Civilization: The Fate of Imperial Overreach", True),
    # 21: P22
    ("在波斯战争结束一百多年以后，希腊的哲学家，也是我特别佩服的一个希腊哲学家亚里士多德，他的一个学生，就是大名鼎鼎的马其顿国王亚历山大。亚历山大率领着希腊联军，开始了人类历史上最惊心动魄的一次远征。",
     "A century after the Persian Wars, the great philosopher Aristotle—whom I revere—tutored a young Macedonian prince who became Alexander the Great. Alexander marched his armies eastward, launching one of the most breathtaking military expeditions in human history."),
    # 22: P23
    ("我一直研究亚历山大的这个壮阔的远征和希腊文明破碎之间的关系。是啊，他是世界古代史上最神奇的军事统帅，横扫波斯、埃及，一直打到印度河流域，建立了地跨欧亚非三洲的庞大帝国。但是结果呢？",
     "I have long investigated the causal link between Alexander's sweeping conquest and the fragmentation of Greek civilization. He was indeed an extraordinary military genius, crushing Persia, annexing Egypt, and driving all the way to the Indus River to forge an empire across three continents. But what was the ultimate consequence?"),
    # 23: P24
    ("请注意，出发征战时的那个英雄的队伍，看上去非常的豪迈，但实际上他把这个民族最优秀的男性都带走了，而且把最优秀的青年都耗死在异国他乡的荒漠和泥泞里。不仅如此，希腊本土由于精壮男丁的丧失，迅速陷入空虚与衰落。",
     "Notice: the army setting forth looked splendidly heroic, but Alexander took away the finest male youth of his people, exhausting their lives across foreign deserts and marshes. Deprived of its vigorous sons, the Greek homeland rapidly decayed into demographic depletion and cultural exhaustion."),
    # 24: P25
    ("他死了以后，他的帝国很快就瓦解了。后来，马其顿很快就被罗马所灭。对这个灭绝他是一点办法也没有，因为他的精锐部队、他的文化精粹，在远征路上早就被消耗殆尽了。",
     "Upon Alexander's sudden death at 32, his empire shattered instantly into warring factions, and Macedonia was soon subjugated by Rome. He was helpless to prevent this extinction, because his elite soldiers and cultural vanguard had long been squandered along the expeditionary trail."),
    # 25: P26
    ("这里边有两个原因。第一个原因就是侵略战争基本行为是非理性的。比如亚历山大这么一个文明人，当他征服了波斯波利斯以后，居然在醉酒之后下令把那座举世闻名的波斯王宫付之一炬。远征会唤醒人性中最残暴的魔鬼，把原有的文明教养撕得粉碎。",
     "Two fatal factors explain this ruin. First, wars of foreign conquest are fundamentally irrational. Even a cultured pupil of Aristotle like Alexander, upon conquering Persepolis, ordered the glorious Persian palace burned to ashes in a drunken frenzy. Distant conquest awakens humanity's most savage demons, tearing civilizational refinement to shreds."),
    # 26: P27
    ("第二，亚历山大为了对被占领的土地进行有效的统治，他不得不装扮出对当地的文化十分尊重。譬如他在埃及宣称自己是阿蒙神的儿子，在波斯穿起波斯国王的服装，实行波斯的跪拜礼，甚至强令自己的部将迎娶波斯贵族女子。",
     "Second, to govern conquered territories, Alexander was forced to adopt alien rituals. In Egypt he proclaimed himself the son of the god Ammon; in Persia he donned Persian royal robes, demanded prostration (proskynesis), and compelled his Macedonian generals to marry Persian noblewomen."),
    # 27: P28
    ("这一来，他身上的希腊文明在战争当中，实际上被肢解掉了。大家想得到吗？一会儿肢解在埃及阿蒙神殿的香烟里，一会儿肢解在波斯奢华的宫廷礼仪里，原来的雅典民主、理性精神与哲学思考荡然无存。",
     "In doing so, the Greek civilization he carried was dismembered during the march. Can you imagine? Dismembered within the incense of Egyptian shrines and Persian court rituals, the original Athenian ethos of civic debate and philosophical inquiry dissolved into thin air."),
    # 28: P29
    ("他的肢解实际上也是以亚里士多德为代表的希腊文明的肢解。军事征服看似辉煌，但希腊文明本身却在此过程中丧失了纯正性与根基，沦为无根的浮萍。",
     "His personal transformation mirrored the tragic dismemberment of the Hellenic civilization Aristotle championed. While military triumph dazzled briefly, Greek civilization lost its soil and purity, reduced to rootless flotsam across foreign seas."),
    # 29: P30
    ("好，今天讲到这。",
     "Alright, that concludes our lecture for today.")
]

summary_06 = {
    "gistZh": "拥有超大体量与能量的中华文明，在历史上展现出“从不远征、非侵略”的伟大奇迹。余秋雨先生对比游牧与航海文明的掠夺性扩张，指出农耕文明重土安迁的基因避免了帝国的穷兵黩武；更以亚历山大大帝远征波斯与埃及的悲剧为例，深刻揭示古代远征本质上是文明的自杀——军功看似辉煌，实则不仅耗尽母国精英，更导致自身文明在异乡被稀释肢解。",
    "gistEn": "Endowed with immense continental scale and energy, Chinese civilization achieved the world-historical wonder of remaining non-aggressive and never launching distant military expeditions. Contrasting agrarian settlement with the expansionist nature of nomadic and maritime societies, Professor Yu Qiuyu demonstrates how Alexander the Great's conquest of Persia and Egypt proved to be civilizational suicide: military glory exhausted Greece's demographic elite and fatally dismembered its philosophical soul.",
    "highlights": [
        {
            "zh": "全方位的跨地域交响：宋代理学由洛学、关学、湖湘学延展至蜀学与闽学，各省陶瓷名窑与民间工艺百花齐放，超大体量造就了东方不亮西方亮的文化抗灾韧性。",
            "en": "Continental Symphony: Neo-Confucianism flowered across regional schools (Luo, Guan, Min), mirrored by ceramic kilns nationwide; decentralized scale ensured culture survived metropolitan crises."
        },
        {
            "zh": "文明长寿的第二大秘密（从不远征）：巨大体量转化出的能量没有变为对外侵略，而是克制收敛；农耕文明聚族而居、固守热土，形成了深沉的重土安迁传统。",
            "en": "Second Secret (No Distant Conquest): Immense civilizational energy was channeled into internal cultivation; agrarian kinship stability resisted the imperialist hubris that toppled ancient empires."
        },
        {
            "zh": "亚历山大远征的历史教训：征服波斯与印度的赫赫战功，将希腊本土最优秀青年耗死异乡；帝国随其猝死而瓦解，终致马其顿被罗马吞并。",
            "en": "Alexander's Tragic Lesson: Conquering Persia to the Indus exhausted Greece's finest youth; the empire collapsed upon his early death, leaving Macedonia defenseless against Rome."
        },
        {
            "zh": "远征对文明的“肢解效应”：为统治被占领土，亚历山大拜阿蒙神、穿波斯服、纳妾拜跪，使希腊理性精神在异域香烟与宫廷奢靡中被肢解殆尽。",
            "en": "The Dismemberment Effect: To appease subjects, Alexander adopted Egyptian cults and Persian despotism, dismembering Hellenic philosophical purity into hollow imperial mimicry."
        }
    ],
    "vocabulary": [
        {
            "word": "从不远征",
            "pinyin": "cóng bù yuǎn zhēng",
            "en": "Never Launching Distant Military Expeditions",
            "explanationZh": "中华文化长寿的第二大支柱。指中国历代政权立足本土防御与内部治理，不将国力与人口消耗于脱离生态根基的海外远征扩张。",
            "explanationEn": "The second pillar of Chinese longevity: focusing on territorial defense and domestic cohesion rather than exhausting national lifeblood on overseas empire-building."
        },
        {
            "word": "非侵略性",
            "pinyin": "fēi qīn lüè xìng",
            "en": "Non-Aggressive Civilizational Essence",
            "explanationZh": "农耕文明自给自足生态所决定的和平防守特质，追求内部秩序安宁而非掠夺他族土地财产。",
            "explanationEn": "The peaceful, defensive disposition rooted in self-sustaining agrarian life, prioritizing social order over foreign plunder."
        },
        {
            "word": "全方位爆发",
            "pinyin": "quán fāng wèi bō fā",
            "en": "All-Round Nationwide Cultural Flowering",
            "explanationZh": "指中国文化在广袤大地上多点并发、百花齐放，哲学、艺术、手工艺在不同地域形成丰富交响，增强了整体抗灾韧性。",
            "explanationEn": "Multi-regional flowering of thought, literature, and craft across vast geography, creating decentralization that resists localized collapse."
        },
        {
            "word": "重土安迁",
            "pinyin": "zhòng tǔ ān qiān",
            "en": "Attachment to the Native Soil / Aversion to Migration",
            "explanationZh": "中国农民世世代代依恋故土、聚族而居的心理传统，视土地为命脉，缺乏对外扩张掠夺的冒险动力。",
            "explanationEn": "The traditional agrarian ethos anchoring people to ancestral soil and kinship harmony, dampening aggressive expansionism."
        },
        {
            "word": "肢解文明",
            "pinyin": "zhī jiě wén míng",
            "en": "Civilizational Dismemberment",
            "explanationZh": "余秋雨对古代远征后果的深刻洞察：征服者在扩张中为了统治异邦被迫妥协异化，导致本土核心价值被稀释瓦解。",
            "explanationEn": "Insight showing conquerors dilute and compromise their cultural soul to rule alien territories, resulting in spiritual self-destruction."
        },
        {
            "word": "亚历山大大帝",
            "pinyin": "yà lì shān dà dà dì",
            "en": "Alexander the Great (356–323 BCE)",
            "explanationZh": "古代马其顿国王、亚里士多德的学生，率军征服波斯、埃及并东征印度，其庞大帝国因远征过甚在其死后迅速解体。",
            "explanationEn": "King of Macedonia who conquered the Persian Empire, whose imperial overreach exhausted Hellenic demographic stamina and led to imperial collapse."
        },
        {
            "word": "波斯波利斯",
            "pinyin": "bō sī bō lì sī",
            "en": "Persepolis (Ancient Persian Capital)",
            "explanationZh": "波斯阿契美尼德王朝的宏伟都城，被亚历山大远征军攻占后焚毁，象征远征中非理性暴戾对人类文明成果的毁灭。",
            "explanationEn": "Ceremonial capital of the Achaemenid Empire burned by Alexander's army, symbolizing how imperial conquest unleashes irrational cultural vandalism."
        },
        {
            "word": "东方不亮西方亮",
            "pinyin": "dōng fāng bù liàng xī fāng liàng",
            "en": "If the East Goes Dark, the West Shines Bright",
            "explanationZh": "形容大体量文化的多支柱安全机制：某一区域遭遇战乱或灾害，其他区域仍能保持文化薪火代代相传。",
            "explanationEn": "Idiom illustrating regional redundancy: when one province faces ruin, other regions preserve the civilizational flame intact."
        }
    ]
}

# ==========================================
# LESSON 06-01: 内部整合：争夺文化的主导权
# ==========================================
lesson_06_01_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们今天继续开课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our lecture."),
    # 1: P2
    ("我上次讲到了在古代社会，远征和侵略有可能是造成自身文明破败的原因。我举的是最有文化的亚里士多德的学生亚历山大的例子。",
     "Last time, I discussed how in the ancient world, foreign expeditions and conquest often precipitated a civilization's own downfall. I cited Alexander the Great, the student of the profoundly cultured philosopher Aristotle, as our prime historical example."),
    # 2: P3
    ("对这个问题，其实他的老师亚里士多德已经有所感觉了，所以他曾经好几次给自己的学生写文章送去。亚历山大在远征的路上，也不断收到老师的文章，但那时候他的马蹄已经停不下来了。",
     "Aristotle himself foresaw this peril, repeatedly composing essays and dispatching them to his royal pupil. Marching along the trail of conquest, Alexander received these philosophical treatises, yet by then his warhorses could no longer be reined in."),
    # Heading: 文明与野蛮
    ("文明与野蛮", "Civilization and Barbarism: The Paradox of Conquest", True),
    # 3: P4
    ("像这样的两篇文章现在都找不到了，但是这两篇文章的线索却可以考证出来一个大概。亚里士多德是担心希腊文明被野蛮民族同化，他提醒亚历山大，你要把希腊人当成领导者，而把野蛮人当成植物和动物。",
     "Although both essays are lost to history, scholarly research reconstructs their overarching thesis: Aristotle feared Hellenic civilization would be swallowed and diluted by barbarian peoples. He urged Alexander to treat Greeks as masters and non-Greeks as beasts and flora."),
    # 4: P5
    ("亚里士多德的这个观念我们是很难同意的了。但是他的担忧我们能够理解，等于你远征到最后反而使自己变成了野蛮人，这就可怕了。你把希腊文明的种子带出去，结果在异国荒漠中长出的却是专制与暴政的毒刺。",
     "While we find Aristotle's chauvinism distasteful today, his underlying dread remains comprehensible: distant conquest ultimately transforms the conqueror into a barbarian. You set forth carrying the seeds of Greek civilization, only to reap the thorns of oriental despotism in alien deserts."),
    # 5: P6
    ("历史学家终于指出，希腊文化在那些被征服的国家里有点渗透，但这个渗透不是整体性的，只是技术性的、零碎的，而且很快就烟消云散了。反倒是希腊文明的核心精髓，在连年征伐中凋零殆尽。",
     "Historians have concluded that while Hellenic culture superficially touched conquered lands, this diffusion was fragmented and ephemeral, rapidly evaporating. Conversely, the living marrow of Greek civilization withered away amid uninterrupted warfare."),
    # 6: P7
    ("我曾经写过这么一句话，从亚里士多德和他的学生亚历山大之间的关系写起，我说：老师学问高深，交由学生的马蹄去播撒，结果老师叹息了，学生失踪了，他们几乎同时死去。",
     "I once wrote this reflection contemplating the tragic bond between teacher and student: 'The teacher possessed profound learning, entrusting it to the hooves of his pupil's steed to disseminate; in the end, the master sighed, the disciple vanished, and both died virtually together.'"),
    # 7: P8
    ("这就是在古代远征会产生的一个结果。这里边有一个道理希望大家能够明白，就是文明为什么成为文明？文明是一套精密的精神价值与生态系统，它绝不是靠铁骑和刀剑所能强行移植的。",
     "This was the inevitable harvest of ancient imperial conquest. We must grasp an essential truth: why does a civilization earn its name? Civilization is a delicate spiritual ecosystem, incapable of being forcibly transplanted at the tip of swords and iron hooves."),
    # 8: P9
    ("我在巴比伦多次看到这样的情景，当时的导游告诉我，这块土地是被外来的侵略者放水冲掉的，冲掉了一切，什么都没有了。古巴比伦王国的空中花园、宏伟宫殿，在一轮又一轮异邦军队的铁蹄蹂躏下彻底化为尘土。",
     "Visiting Babylon, local guides showed me plains where conquerors diverted river currents to wash away imperial foundations until nothing remained. The Hanging Gardens and majestic palaces of ancient Babylon were utterly ground into dust beneath successive waves of foreign conquerors."),
    # 9: P10
    ("所以我得出个结论，在古代很多军事上的胜利者，恰恰是文化上的失败者。当他们用挖土、用水淹、用屠杀把一个灿烂的文明消灭掉的时候，他们自己也丧失了成为文明人的机会，陷入了更深的黑暗。",
     "I drew a somber conclusion: in antiquity, military conquerors were almost invariably cultural losers. In obliterating radiant civilizations through arson, flooding, and massacre, they destroyed their own opportunity to embrace civilizational refinement, sinking deeper into darkness."),
    # Heading: 有趣的文化心理
    ("有趣的文化心理", "An Intriguing Cultural Psychology: Internal Integration", True),
    # 10: P11
    ("当时，中国在干什么呢？中国它在进行着大量的内部整合，内部整合过程当中也有大量残酷的战争。春秋战国、秦汉相争、三国魏晋，内战打得惊天动地，甚至十分残酷。",
     "What was China doing during those same centuries? China was engaged in massive internal integration. This integrative process also involved fierce warfare—the Spring and Autumn, the Warring States, the Chu-Han contention, and the Three Kingdoms—battles waged with terrifying intensity."),
    # 11: P12
    ("非常重要的一点是，中国的各种内战不是为了消灭主导性的中心文化，而恰恰是为了争夺文化的主导权。不管是楚霸王还是汉高祖，不管是曹操还是刘备，谁都不想把华夏文化付之一炬，每个人都宣称自己代表着正统的道义与礼乐。",
     "Yet observe this critical difference: Chinese civil conflicts were never fought to obliterate the civilizational core, but precisely to contest the leadership of that shared culture! Whether Xiang Yu or Liu Bang, Cao Cao or Liu Bei, none sought to incinerate Huaxia civilization; each claimed to champion dynastic legitimacy, Confucian propriety, and moral mandate."),
    # 12: P13
    ("这就造成了我们中国一个非常有趣的文化心理，内战虽然多，但是对外部的战争一点兴趣也没有。中国人觉得，世界那么大，管好自家九州就足够了，跑到天边去杀人抢地，既不合礼义，又毫无意义。",
     "This fostered a fascinating collective psychology: civil wars abounded, yet interest in foreign conquest remained non-existent. Chinese people felt the continental realm of the Nine Provinces was vast enough; venturing to the ends of the earth to slaughter foreigners and seize strange lands was morally repugnant and utterly pointless."),
    # 13: P14
    ("所以，我曾经做过一个有趣的实验，来考察中国文化的这种心理，这就是“有内战，但是不远征”的这种深层心理。我考察了中国民间的戏剧演变史。",
     "To investigate this profound ethos—enduring internal strife yet rejecting distant conquest—I conducted an intriguing cultural experiment, analyzing the historical evolution of traditional folk drama."),
    # 14: P15
    ("大家猜猜看，在中国历史上民间被演得最多的是哪一台戏？我经过对很多省、很多历史、很多戏曲界和文学界的统计，演得最多的一出戏，不是才子佳人，也不是征战沙场，而是《孟姜女》。",
     "Guess which theatrical drama was performed most frequently in Chinese folk history? Surveying historical records across numerous provinces and theatrical genres, the most widely performed play was neither a romance of scholars and beauties nor martial heroics, but The Story of Meng Jiangnü."),
    # 15: P16
    ("《孟姜女》的故事大家都知道了，为了反抗外国的侵略，我们要造长城，这个家庭的丈夫就被拉去造长城，死在长城脚下。孟姜女千里迢迢送寒衣，最后哭倒了长城八百里。",
     "Everyone knows the legend of Meng Jiangnü: to resist foreign incursions, the empire erected the Great Wall. Her husband was conscripted as forced labor and perished beneath the ramparts. Meng Jiangnü traveled thousands of miles on foot delivering winter garments, weeping until eight hundred li of the wall collapsed."),
    # 16: P17
    ("这里边有两件事情很值得重视，首先它是反侵略的，造长城是反侵略，但是为了造长城必须让男劳动力离散，这就给家庭带来了巨大的痛苦。老百姓同情孟姜女，实际上是用眼泪来表达对征戍、对徭役、对战争的深刻厌恶。",
     "Two themes here demand attention: First, building the Great Wall was defensive anti-aggression. Yet constructing defenses separated husbands from wives, inflicting immense human sorrow. The populace's deep empathy for Meng Jiangnü was fundamentally an expression of visceral revulsion against military conscription and warfare through their tears."),
    # 17: P18
    ("这种心态居然变成一个戏，以后在全国各省的民间演的最多，就反映了我们民族的深沉心理。我们不想打仗，我们不想离开家园，我们宁可安安稳稳地过日子，这种反远征的民间共识构成了中国文化的强大免疫力。",
     "That this sorrowful tale became the single most performed folk opera across all provinces reflects the profoundest subconscious of our nation. We desire no foreign conquest, we wish never to abandon our hearths; we cherish peaceful everyday life. This popular consensus against foreign war endowed Chinese culture with an unshakeable moral immunity."),
    # 18: P19
    ("今天讲到这。",
     "That concludes today's lecture.")
]

summary_06_01 = {
    "gistZh": "在剖析亚里士多德与亚历山大“老师叹息、学生失踪”的文明悲剧后，余秋雨先生深入对比了中华文明独特的“内部整合”道路：中国历史上内战频繁，但所有战争皆非为了摧毁华夏文明，而是为了“争夺文化主导权”；民间上演最多的戏剧不是沙场凯歌，而是反思战争苦难的《孟姜女》，揭示了全民族深恶远征、渴望守常安宁的集体文化心理。",
    "gistEn": "Reflecting on Aristotle's sigh and Alexander's ruinous march, Professor Yu Qiuyu contrasts Western imperial conquest with China's path of 'Internal Integration.' While Chinese history experienced frequent civil strife, wars were fought never to destroy Huaxia civilization, but to contest leadership over it. The most widely performed folk opera was neither martial triumph nor romance, but Meng Jiangnü, proving that deep aversion to distant war and longing for domestic peace formed the collective moral subconscious of the Chinese people.",
    "highlights": [
        {
            "zh": "亚里士多德的叹息：亚里士多德曾撰文警告亚历山大勿被野蛮同化，但战车一旦启动便无法勒马，最终精锐耗尽、师徒陨落，征服者沦为文化废墟上的失败者。",
            "en": "Aristotle's Sighed Warning: Aristotle warned Alexander against barbarian assimilation, yet imperial conquest could not be stopped; armies were exhausted and both died virtually together."
        },
        {
            "zh": "军事胜利者常是文化失败者：古代蛮族军队用决水、焚城消灭古巴比伦等灿烂古国，在毁灭文明的同时自身也陷入更深蛮荒，印证远征掠夺实为文明毒药。",
            "en": "Military Victors as Cultural Losers: Invaders destroying ancient Babylon through flooding and slaughter extinguished civilization, plunging themselves into deeper barbarism."
        },
        {
            "zh": "内战的本质是“争夺文化主导权”：春秋战国至楚汉三国，中国内战虽烈，但各方皆自命正统、遵循道义礼乐，内战不仅未断裂文脉，反促成了高度向心力的内部整合。",
            "en": "Civil War as Cultural Contestation: Internal wars in China never sought civilizational obliteration; rivals fought to uphold Confucian propriety, ultimately deepening cohesive integration."
        },
        {
            "zh": "《孟姜女》折射的反战集体潜意识：全国民间上演最频繁的戏曲不是金戈铁马，而是哭倒长城的《孟姜女》，民众以泪水寄托对兵燹徭役的痛绝与对家园安宁的祈愿。",
            "en": "Meng Jiangnü & Collective Pacifism: China's most performed folk opera was the tragic lament of Meng Jiangnü, demonstrating folk tears repudiating foreign war in favor of hearth and home."
        }
    ],
    "vocabulary": [
        {
            "word": "内部整合",
            "pinyin": "nèi bù zhěng hé",
            "en": "Internal Civilizational Integration",
            "explanationZh": "指中华文明将主要政治军事力量用于统一本土九州、整合多元地域与族群，而非向外盲目扩张殖民的历史进程。",
            "explanationEn": "The historical process channeling national resources toward integrating domestic regions and diverse ethnic groups rather than external empire-building."
        },
        {
            "word": "争夺文化主导权",
            "pinyin": "zhēng duó wén huà zhǔ dǎo quán",
            "en": "Contesting Cultural Leadership / Orthodoxy",
            "explanationZh": "中国历代政权更替的核心动力：各方逐鹿中原均以奉行华夏礼乐伦理、维护大一统为合法性基石，使文脉在动荡中历久弥新。",
            "explanationEn": "The driving motivation of dynastic transitions: rival powers competed to embody Confucian moral orthodoxy, preserving cultural continuity amid civil strife."
        },
        {
            "word": "孟姜女哭长城",
            "pinyin": "mèng jiāng nǚ kū cháng chéng",
            "en": "Meng Jiangnü Weeping Down the Great Wall",
            "explanationZh": "中国四大民间传说之一，讲述孟姜女千里送寒衣、悲哭哭倒长城的凄美故事，凝聚了民间对徭役、远戍与军国主义的深切痛恨。",
            "explanationEn": "Famous Chinese folk legend of a wife weeping down the Great Wall over her conscripted husband's death, expressing popular antipathy toward militarism."
        },
        {
            "word": "军事胜利与文化失败",
            "pinyin": "jūn shì shèng lì yǔ wén huà shī bài",
            "en": "Military Victory vs Cultural Defeat",
            "explanationZh": "历史哲学悖论：古代军事强权以暴力毁灭异族文明后，往往因脱离文化滋养、国力耗竭而在历史上迅速瓦解失传。",
            "explanationEn": "Historical paradox wherein brutal conquerors who annihilate refined civilizations exhaust their own vital energies and vanish into obscurity."
        },
        {
            "word": "礼乐道义",
            "pinyin": "lǐ yuè dào yì",
            "en": "Propriety, Music, and Moral Rectitude",
            "explanationZh": "华夏文明核心政治伦理体系，强调道德感化与秩序规约，成为历代内争各方一致尊奉的最高精神判准。",
            "explanationEn": "The classical Confucian ethical matrix of ritual propriety and moral righteousness, revered as the ultimate source of political legitimacy."
        },
        {
            "word": "文明自杀",
            "pinyin": "wén míng zì shā",
            "en": "Civilizational Suicide",
            "explanationZh": "余秋雨对古代无序远征的定性：劳师远征必然导致本土人口空心化与文化本色被异化解构，无异于文明自我毁灭。",
            "explanationEn": "Thesis asserting that aggressive foreign conquest inevitably hollows out domestic demographic strength and dilutes civilizational essence."
        },
        {
            "word": "徭役与远戍",
            "pinyin": "yáo yì yǔ yuǎn shù",
            "en": "Corvée Labor and Distant Frontier Conscription",
            "explanationZh": "古代国家强加于农民的劳役与兵役，历史上常导致家破人亡，成为中国平民文化中最为警戒和厌恶的社会创伤。",
            "explanationEn": "Imperial forced labor and military drafts that fractured families, leaving a permanent trauma in Chinese commoner consciousness."
        },
        {
            "word": "文化免疫力",
            "pinyin": "wén huà miǎn yì lì",
            "en": "Cultural Moral Immunity",
            "explanationZh": "全民族在漫长苦难中凝结而成的拒绝好战狂热、崇尚和平家园的集体自律机制，使中华文明免受军国扩张之毒。",
            "explanationEn": "The collective moral antibodies forged across centuries that protect society from intoxicating militarism and foreign adventurism."
        }
    ]
}

# ==========================================
# LESSON 06-02: 中国文化的思想逻辑：威胁别人就是威胁自己
# ==========================================
lesson_06_02_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我继续讲课。",
     "Hello everyone, I am Yu Qiuyu. Today, I continue our lecture."),
    # 1: P2
    ("我上次讲到，中国文化反对远征，它实际上不是一个皇帝的命令，也不是一些学者的理念。恰恰相反，它是全民族共同的文化选择，甚至变成了乡村里边老百姓用戏曲来表达的生死寄托。",
     "Last time, I emphasized that Chinese culture's aversion to distant conquest was neither an imperial decree nor merely scholarly philosophy. On the contrary, it was a collective civilizational choice of the entire populace, embedded in rural folk operas as their deepest existential yearning."),
    # 2: P3
    ("你们知道吗？好多戏在演出的时候，当孟姜女要出发到北方去寻找丈夫的时候，舞台就延伸到了村庄里。台下好多乡亲会拿着干粮、拿着布鞋送上戏台，一边抹着眼泪一边叮嘱演员路上小心。",
     "During performances of Meng Jiangnü, as the heroine embarked on her northward journey to seek her husband, the boundary of the stage vanished into the village: weeping villagers climbed onto the stage offering dried provisions and handmade cloth shoes, imploring the actress to take care on the road."),
    # 3: P4
    ("他们也知道这是演戏，但是他们愿意投入，用投入的方式来表达自己的意向。据记载，当时有的剧团演这出戏，演到孟姜女哭长城的时候，整个村子哭声震天。这种强大的民间共识，就是最深沉的文化防线。",
     "They knew perfectly well it was theatrical fiction, yet participated earnestly to express their profound convictions. Historical records note that when Meng Jiangnü wept down the wall, entire villages sobbed aloud. This overwhelming popular consensus formed an unbreakable cultural bulwark against warmongering."),
    # Heading: 远征带来的报复
    ("远征带来的报复", "The Inevitable Retribution of Imperial Conquest", True),
    # 4: P5
    ("一种强大的文化心理变成了一种文化选择，然后由文化选择变成了自己的战争选择和外交选择，这就是为什么中国几千年来从不远征的根本原因。因为我们深知，远征必定招致毁灭性的历史报复。",
     "A deep psychological ethos hardened into civilizational choice, which in turn dictated military strategy and foreign diplomacy. This is why China refrained from distant conquest for thousands of years: our civilization understood that aggressive expansion invariably invites catastrophic historical retribution."),
    # 5: P6
    ("我一次次地在维也纳的和平宫里看两幅壁画，是西班牙的画家画的壁画，一幅叫《失败》，一幅叫《胜利》。平心而论，你站在这两幅壁画前，你分不清哪一幅是胜利，哪一幅是失败，因为两边全是累累白骨，全是母亲在哭泣，全是一片焦黑的废墟。",
     "In the Peace Palace in Vienna, I repeatedly studied two frescoes painted by a Spanish master—one titled 'Defeat,' the other 'Victory.' Standing before them, one cannot distinguish triumph from disaster: both portray fields littered with skeletons, weeping mothers, and smoldering ruins."),
    # 6: P7
    ("但事实确实如此，一场远征必然带来民族性的报复，而这个报复不仅仅是获得战争的胜利，目的是为了把原先的征服者彻底消灭。被侵略的民族哪怕忍耐百年，复仇的种子也会在地下生根发芽，直到将昔日的征服者送入墓穴。",
     "History confirms this truth: an expedition of conquest inevitably breeds generational vengeance. The victimized people, even if subjugated for centuries, harbor seeds of revenge until they extinguish the conqueror in turn."),
    # 7: P8
    ("这两方面在打的时候，还会引来第三方的觊觎。第三方看的眼红了，不管你胜利了还是失败了，他又会扑上来把你们两个一起收拾掉。罗马灭了希腊，蛮族又灭了罗马，世界上所有的远征帝国几乎无一例外都陷入了这种自食其果的死循环。",
     "Moreover, mutual warfare between conqueror and conquered inevitably invites predators: a third empire observes hungrily, waiting for both sides to bleed out before pouncing to annihilate both. Rome conquered Greece, then barbarians overran Rome. Virtually every expansionist empire in world history plunged into this self-cannibalizing spiral."),
    # 8: P9
    ("所以我可以告诉大家，我走了世界上那么多古文明的废墟，得出的一个结论是，所有的文明的灭亡，差不多都与他们过度扩张、远征侵略所招致的致命报复直接相关。他们不是死于衰老，而是死于贪婪与杀戮。",
     "Having explored the ruins of ancient civilizations worldwide, I arrived at an unmistakable conclusion: the extinction of almost every ancient civilization was directly linked to the fatal retribution invited by imperial overexpansion. They did not perish of old age; they died of hubris, greed, and slaughter."),
    # 9: P10
    ("中国历史上也有过异族入侵，比如魏晋南北朝的五胡内迁，或者后来的辽金元清。但是这些少数民族入主中原以后，并没有消灭汉文化，反而全部被博大精深的汉文化所化育，最终融为了中华民族大家庭的一部分。",
     "China also suffered invasions—such as the Northern nomad migrations during the Six Dynasties, or the Liao, Jin, Yuan, and Qing. Yet upon entering the Central Plains, these nomadic rulers did not extinguish Chinese culture; instead, they were nurtured and integrated by its wisdom, becoming inseparable parts of the greater Chinese family."),
    # Heading: 威胁别人就是威胁自己
    ("威胁别人就是威胁自己", "Threatening Others Means Threatening Oneself", True),
    # 10: P11
    ("我在联合国总部演讲的时候，我反复地讲到，这不仅仅是你们想象当中的一个和平命题。“我们热爱和平”，这只是一句口号，而中国文化的底层逻辑是一套严密的生存辩证法：威胁别人就是威胁自己！",
     "Addressing the United Nations, I emphasized that this transcends ordinary pacifist rhetoric. 'We love peace' is merely a sentiment; the underlying philosophy of Chinese culture is a rigorous dialectic of survival: Threatening others means threatening oneself!"),
    # 11: P12
    ("平心而论，我演讲的对象多数是海洋文明和游牧文明的后裔，他们有一点听不懂农耕文明的这个思想逻辑。在他们的历史经验里，强大就意味着征服，安全建立在消灭一切潜在对手的基础上。但农耕文明知道，邻居的田地着火了，自家的麦垛迟早保不住。",
     "Honestly speaking, my audience at the UN consisted largely of heirs to maritime and nomadic cultures, who initially struggled to grasp agrarian logic. In their historical paradigm, strength equals conquest, and security requires destroying potential rivals. Agrarian civilization, however, knows that when a neighbor's field catches fire, one's own granary cannot long survive."),
    # 12: P13
    ("我前面讲到，欧洲的传教士利玛窦来到中国30年，就破解了他们这个逻辑，他看到了一个特例，强大得不得了，军队多得不得了，兵器好得不得了，但是居然几十年、几百年不出去打仗，安居乐业。利玛窦在日记里惊叹：这是一个真正懂得守护生命的文明。",
     "As I mentioned earlier, Matteo Ricci spent thirty years in China during the Ming dynasty, deciphering this civilizational paradox. He witnessed a colossal empire with a massive army and advanced weaponry, yet maintaining peace for decades and centuries without foreign adventurism. Ricci marveled in his journals: 'This is a civilization that truly understands how to protect life.'"),
    # 13: P14
    ("所以我们还要不断地向世界各地讲述中华文化的这个特征，就是我们非远征、不侵略的这么一个本性，这是人类命运在经历了无数次战争浩劫之后，唯一值得汲取的生存智慧。",
     "Therefore, we must continually share this defining virtue of Chinese civilization with the world: our non-aggressive, non-expeditionary essence is the most precious survival wisdom for humanity after centuries of catastrophic wars."),
    # 14: P15
    ("那次在联合国，既有原子弹受害者的代表，那是日本人，又有那个扔原子弹的美国的代表，又有世界和平组织的代表。当他们听懂了中国文化“威胁别人就是威胁自己”的逻辑时，全场起立鼓掌。因为在核武器时代，这一古老的东方智慧正是解开全球自毁困局的唯一钥匙。",
     "In that UN audience sat representatives of atomic bomb victims from Japan, alongside American delegates whose nation dropped the bomb, and envoys from world peace organizations. When they grasped China's insight—'threatening others is threatening oneself'—the entire assembly gave a standing ovation. In the nuclear age, this ancient Eastern wisdom offers the sole antidote to global self-destruction."),
    # 15: P16
    ("好，讲到这。",
     "Alright, that concludes our lecture for today.")
]

summary_06_02 = {
    "gistZh": "“威胁别人就是威胁自己”是中华文化历经数千年提炼出的生存哲学与外交辩证法。余秋雨先生指出，维也纳和平宫壁画上《胜利》与《失败》的焦黑废墟揭示了扩张必遭报复的铁律；唯有如明代利玛窦所惊叹的那样，拥有巨量武力却恪守防御、非侵略底线，才能跳出帝国竞逐霸权相继毁灭的死循环，为核武时代的全球和平提供至高智慧。",
    "gistEn": "'Threatening others means threatening oneself' represents the ultimate survival dialectic distilled by Chinese culture across millennia. Highlighting frescoes in Vienna where 'Victory' and 'Defeat' look equally catastrophic, Professor Yu Qiuyu illustrates that foreign conquest invariably invites existential retribution. As Matteo Ricci observed during the Ming dynasty, possessing supreme military might while practicing defensive restraint breaks the tragic cycle of imperial rise and fall, offering vital wisdom for global peace in the nuclear age.",
    "highlights": [
        {
            "zh": "孟姜女送寒衣的民间共情：乡村演戏时村民携干粮布鞋上台相赠、全村恸哭，表明反战厌战并非帝王旨意，而是深植于亿万百姓血脉的文化共识。",
            "en": "Folk Empathy for Meng Jiangnü: Villagers climbing onstage with food and shoes amid tears demonstrated that anti-war conviction was an indelible grassroots consensus."
        },
        {
            "zh": "《胜利》与《失败》的维也纳壁画：两幅壁画同为白骨与焦土，揭示了侵略战争必然引发代际复仇并引来第三方吞并的自毁死循环。",
            "en": "Vienna Frescoes: Identical smoldering ruins in 'Victory' and 'Defeat' illustrate that conquest triggers generational revenge and third-party predation."
        },
        {
            "zh": "古代文明灭亡的根本死因：世界上多数古文明并非死于自然衰老，而是过度扩张招致致命报复；中华文明因守常自足而在数千年风雨中屹立不倒。",
            "en": "Root Cause of Ancient Collapses: Empires perished not from old age, but from hubristic overexpansion; China survived by cultivating self-sufficient defensive restraint."
        },
        {
            "zh": "“威胁别人就是威胁自己”的联合国共鸣：跳出空洞的和平口号，向全球阐释农耕文明深刻的安全辩证法，赢得广岛幸存者与各国代表的全场起立致敬。",
            "en": "UN Standing Ovation: Transcending empty slogans, explaining that 'threatening others threatens oneself' resonated with atomic survivors and diplomats worldwide."
        }
    ],
    "vocabulary": [
        {
            "word": "威胁别人就是威胁自己",
            "pinyin": "wēi xié bié rén jiù shì wēi xié zì jǐ",
            "en": "Threatening Others Means Threatening Oneself",
            "explanationZh": "中华文化对安全与战争本质的深刻洞察：对他国的武力威胁必然招致对抗与报复，最终反噬自身生存。",
            "explanationEn": "Foundational Chinese security dialectic: projecting threats onto neighbors inevitably sparks counter-retaliation, compromising one's own survival."
        },
        {
            "word": "维也纳和平宫壁画",
            "pinyin": "wéi yě nà hé píng gōng bì huà",
            "en": "Vienna Peace Palace Frescoes",
            "explanationZh": "西班牙画家绘制的《胜利》与《失败》两幅名画，因均充斥焦黑废墟与白骨而无法分辨，揭示战争无真正赢家的哲学真谛。",
            "explanationEn": "Symbolic frescoes in Vienna where 'Victory' and 'Defeat' look identical, illustrating that warfare ultimately leaves only death and ruin for both sides."
        },
        {
            "word": "民族性报复",
            "pinyin": "mín zú xìng bào fù",
            "en": "Generational National Retribution",
            "explanationZh": "侵略远征在被征服民族心中埋下的刻骨仇恨，常历经数代演化为摧毁帝国统治的毁灭性反击力量。",
            "explanationEn": "The deep-seated historical vengeance sparked by foreign conquest that eventually erupts to destroy the conquering empire."
        },
        {
            "word": "利玛窦",
            "pinyin": "lì mǎ dòu",
            "en": "Matteo Ricci (1552–1610)",
            "explanationZh": "明末来华的意大利耶稣会传教士，深研中华典籍，在日记中高度赞叹中国拥有强大军事力量却数百年从不远征侵略的和平智慧。",
            "explanationEn": "Italian Jesuit missionary who spent 30 years in Ming China, marvelling at an empire possessing immense military might yet refraining from foreign conquest."
        },
        {
            "word": "第三方觊觎",
            "pinyin": "dì sān fāng jì yú",
            "en": "Third-Party Opportunistic Predation",
            "explanationZh": "帝国之间两败俱伤的战争往往为周边潜伏的第三股势力提供乘虚而入的契机，致使交战双方同归于尽。",
            "explanationEn": "Geopolitical hazard where exhausting wars between rival empires leave both vulnerable to annihilation by opportunist third parties."
        },
        {
            "word": "死循环",
            "pinyin": "sǐ xún huán",
            "en": "Vicious Self-Destructive Cycle",
            "explanationZh": "比喻以暴易暴、征服与反征服交替升级的毁灭性怪圈，古代扩张型帝国皆因无法摆脱这一怪圈而归于湮灭。",
            "explanationEn": "The fatal loop of conquest, subjugation, and revenge that caused the collapse of expansionist ancient empires."
        },
        {
            "word": "安居乐业",
            "pinyin": "ān jū lè yè",
            "en": "Living in Peace and Working with Contentment",
            "explanationZh": "中华平民社会千百年来最崇尚的生存理想，以安宁的乡土秩序为重，视轻起战端、劳民伤财为大患。",
            "explanationEn": "The cherished Chinese social ideal of domestic tranquility and productive harmony, valuing peaceful living far above military conquest."
        },
        {
            "word": "生存辩证法",
            "pinyin": "shēng cún biàn zhèng fǎ",
            "en": "The Dialectic of Civilizational Survival",
            "explanationZh": "植根于农耕文明的哲学思维，认识到生命、安全与繁衍休戚与共，克制扩张欲望方能获得永久安宁。",
            "explanationEn": "Agrarian philosophical insight understanding that sustainable security requires restraint, mutual coexistence, and avoidance of aggressive excess."
        }
    ]
}

# Assemble group 2 lessons
lesson_06_obj = assemble_lesson(
    "06", "不远征、非侵略的中华文明",
    "lessons/06_不远征、非侵略的中华文明",
    lesson_06_paras,
    "lessons/06_不远征、非侵略的中华文明/whisper_segments.json",
    summary_06, initial_start=30.0, final_cutoff=1207.0
)

lesson_06_01_obj = assemble_lesson(
    "06-01", "内部整合：争夺文化的主导权",
    "lessons/06-01_内部整合：争夺文化的主导权",
    lesson_06_01_paras,
    "lessons/06-01_内部整合：争夺文化的主导权/whisper_segments.json",
    summary_06_01, initial_start=31.0, final_cutoff=712.0
)

lesson_06_02_obj = assemble_lesson(
    "06-02", "中国文化的思想逻辑：威胁别人就是威胁自己",
    "lessons/06-02_中国文化的思想逻辑：威胁别人就是威胁自己",
    lesson_06_02_paras,
    "lessons/06-02_中国文化的思想逻辑：威胁别人就是威胁自己/whisper_segments.json",
    summary_06_02, initial_start=30.0, final_cutoff=709.0
)

group2_lessons = [lesson_06_obj, lesson_06_01_obj, lesson_06_02_obj]
with open("group2_processed.json", "w", encoding="utf-8") as f:
    json.dump(group2_lessons, f, ensure_ascii=False, indent=2)

print("Group 2 successfully assembled and saved to group2_processed.json.")
