# -*- coding: utf-8 -*-
import json
import os
from build_lesson_processor import assemble_lesson

# ==========================================
# LESSON 09: 想象中的阴谋：为文化做减法
# ==========================================
lesson_09_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们继续开课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our course."),
    # 1: P2
    ("我现在讲的是中国文化在本体上的一个重大的原因，就是它的简易思维。由于简易思维，就像个老人一样瘦瘦精精的，它容易长寿，一个大腹便便的人很难长寿。中国文化的长寿和这个瘦瘦精精的形象大有关系。",
     "I am currently discussing a crucial intrinsic attribute of Chinese culture: its commitment to simplified thinking. Like a lean, wiry traveler who lives to a ripe old age while an overfed, bloated figure struggles, Chinese civilization owes its extraordinary longevity to this lean and agile disposition."),
    # 2: P3
    ("我上次讲到《周易》的“易”，它就是用一种简易的方式来面对世界的易和不易，这个方式也是用排列组合构成的一种概率，显得非常精简、非常直接。我们在说诸子百家的时候，我们不能忘了诸子百家的第一号人物应该是老子。",
     "As I mentioned, the *Yi* of the *I Ching* confronts cosmic flux and constancy through intuitive simplicity—deciphering eternal probabilities through straightforward trigram combinations. When surveying the Hundred Schools of Thought, Laozi unquestionably stands as our primary trailblazer."),
    # 3: P4
    ("《老子》就是那5000个字，从内容到形式都在倡导着极简主义。几年前，我在向北京大学各系的学生讲中国文化史的时候曾经说，老子是中国文化史上的第一清道夫。我再说一遍，他是中国文化史上的第一清道夫。他的三个字、四个字像刀斩斧劈一样的简洁文句，显示了中国哲学不肯多添一笔、多发一声的极致状态。",
     "The *Daodejing*, spanning barely five thousand characters, championed minimalism in both style and substance. When lecturing at Peking University, I described Laozi as the supreme road-sweeper of Chinese intellectual history: his incisive, aphoristic phrases cut like blade strokes, refusing to utter a single superfluous word."),
    # 4: P5
    ("由于老子用那么简化的方式，白头发、白胡须默默寡言的在前面走着，跟在他后面的诸子百家，谁也不好意思把话讲多了、把书写长了，这个非常重要。这个白发白须的领头人，他就是简约、极简主义的典范。清道夫的意义在于把道路扫干净，干净的道路方便走路，于是也就可以走远了，走远就是长寿。",
     "With Laozi striding ahead in taciturn brevity, subsequent philosophers felt ashamed to indulge in bloated verbosity. By sweeping away philosophical clutter, this elder cleared a clean, unencumbered highway upon which civilization could trek far into the future—and to travel far is to achieve longevity."),
    # 5: P6
    ("我们再来看看最有名的孔子，他传世的《论语》，其实就是一段一段简短、随性、通俗的谈话，一点没有摆什么理论架势，一点没有呈现什么高深的形态。至于那个我们都喜欢的庄子，干脆就在写散文诗了。他写的那么轻便，又那么优美，用一种预言的创作，只是不小心踏入了经典，但是这个经典受到百世的敬仰。",
     "Consider Confucius: his *Analects* comprises brief, conversational dialogues completely free of pretentious theoretical posturing. And Zhuangzi crafted lyrical prose-poems of breathtaking lightness and beauty, accidentally stepping into classic status to be revered across millennia."),
    # 6: P7
    ("我曾经把他和诸子百家做了个对比，诸子百家在教育别人，他像孩子一样睁大了眼睛从下面往上看，提出了很多很多有关人世的问题，好像是孩童的问题，却是世界本源的问题。提问题、谈感慨，儿童般的思维、儿童般的语言却是如此的美丽，使中国的经典也受他的影响，变得永远带有天真、天籁和优美的特点。",
     "While other thinkers pontificated, Zhuangzi looked up with wide-eyed childlike wonder, posing fundamental ontological questions about existence. His childlike clarity and poetic music imbued Chinese classics with timeless innocence, celestial resonance, and aesthetic grace."),
    # 7: P8
    ("所以后来连一些端庄的学者也反复地表明，儒家所说的“易”和“乐”是一种重要的归结。所以我的朋友李泽厚先生，曾经使用理性和乐感文化来阐述中华文化，我觉得很有见地，所以我也写了一部《极品美学》来呼应。在根子上，中华文化是简易的、轻快的、朦胧的、优美的，这种特点使它便于接受、便于传授、便于延续。长寿就和这个有关。",
     "Eminent scholars have noted that Confucianism ultimately converges upon 'Ease' (*Yi*) and 'Joy' (*Le*). My late friend Li Zehou insightfully defined Chinese civilization as an 'aesthetic culture of practical rationality and joy'—an idea I echoed in my book *Supreme Aesthetics*. At its roots, Chinese culture is simple, light, poetic, and accessible, enabling seamless transmission across millennia."),
    # Heading: 善择大道
    ("善择大道", "Choosing the Great Way", True),
    # 8: P9
    ("在我们中国学术界总有一些人士在抱怨，中华文化缺少像亚里士多德和康德这样的深度和广度，就是以西方的学术标准来强求华夏风范。我从青年时代开始花了几十年的时间，精力完全投在西方的哲学上，研究亚里士多德、黑格尔和康德，而且都有专著出版，那么我可以明确的说，我对他们是有发言权的。我就知道，不能用他们的学术标准来强求华夏风范，华夏风范是另外一种美丽。而且可以断言，把这两种特点比较以后就会知道，应该是华夏风范更有生命力、更有广泛性。",
     "Some scholars complain that Chinese culture lacks the dialectical complexity of Aristotle or Kant, misapplying Western academic criteria to judge Chinese civilization. Having spent decades publishing treatises on Western philosophy, I can state with certainty that China embodies a different kind of beauty—one possessing far greater grassroots vitality and cultural endurance."),
    # 9: P10
    ("我前面还讲到过，有人说唐代没有像样的哲学家，因此唐代是一个没有重量的朝代，这就更错了。如果我们把唐诗放在天平的一侧，又把那些哲学放在一侧，按照中国文化的天平来说，唐诗比当时有可能出现的任何哲学都要重要百倍。宋明理学就把事情搞得有点复杂了，它的心啊、性啊、理啊，虽然惊到了学术界，但在社会学上却没有产生什么影响。原因是那么庞大艰深的方式不符合中华文化的性格，这点非常重要。",
     "To claim the Tang Dynasty lacked intellectual weight because it had few formal metaphysicians is absurd. Balanced upon the scale of civilization, Tang poetry proved a hundred times more transformative than abstract dialectics. Song-Ming Neo-Confucianism became overly convoluted with debates on Mind, Nature, and Principle, remaining an insular scholarly game that failed to resonate with the broader populace."),
    # 10: P11
    ("我们好多学者不了解中华文化的基本性格，它不被接受，你再优秀，也不起什么作用。对于“接受美学”我非常希望大家能够更好的了解一下，从接受美学到文化人类学，文化是一种被人们广泛接受而改变了自己的人格结构的状态，这一点非常重要。光是你说了我在哪本书里讲过就重要了，这完全是空洞的重要，其实在我们看起来是一点都不重要。",
     "Many scholars fail to grasp that without widespread societal reception, arcane theories remain sterile. Viewed through reception aesthetics and cultural anthropology, genuine culture is that which is embraced by millions to transform collective character—not pedantic assertions buried in forgotten volumes."),
    # 11: P12
    ("明代灭亡以后，好多人批评我们曾经有过的一个逆流，那个逆流和中国文化史本性是不相同的，就是空泛、高调、重复、玄奥。顾炎武认为，这些学风只能祸害神州社稷。朱舜水，也是我们余姚人，他说明朝的灭亡是中国士大夫的自取。对于简便上路的中国文化，一旦压上了很多很多的包袱，一定是步履维艰。步履维艰的结果是气息奄奄。",
     "Following the fall of the Ming, thinkers lamented the hollow, pompous pedantry that betrayed China's natural simplicity. Gu Yanwu warned that such scholastic vanity devastated the realm, while Zhu Shunshui declared that literati hypocrisy brought down the empire. When burdened with excessive baggage, culture stumbles and suffocates."),
    # 12: P13
    ("我一定要告诉大家，在我们要行走远路的时候，我们的包袱里边藏着很多很多东西，哪怕这些东西都是好东西，甚至于是珍宝，压得太重、压的太多，它也是死亡之兆。我们一定要把文化想象成一个远行者，它是个行动体，行动体的上面压着太多过去的珍宝，那一定是气息奄奄。",
     "When journeying across vast distances, overloaded burdens—even if filled with precious gems—portend exhaustion and death. Culture is an active voyager; weigh it down with too much ancestral baggage, and its breath grows faint."),
    # 13: P14
    ("幸好，我们中华文化一直有一种行者和智者的自省，总是在受苦受累之后，把包袱卸除，舒一舒气、揉一揉肩。希望大家记住我所说的这两句话，叫做大道至易至简，小道至繁至密，邪道至玄至晦。再讲一遍，大道至易至简，小道至繁至密，邪道至玄至晦。中华文化，善择大道，因而轻松，因而得寿。",
     "Fortunately, Chinese civilization possessed the wisdom of a seasoned pilgrim: periodically shedding unnecessary deadweight to breathe freely. Remember these words: The Great Way is simple and direct; minor paths are intricate and congested; perverse paths are obscure and deceptive. By choosing the Great Way, Chinese culture moved lightly and attained longevity."),
    # Heading: 为文化做减法
    ("为文化做减法", "Subtracting Weight from Culture", True),
    # 14: P15
    ("近几年来，中华文化又被强加了一个更低劣的负担，这个负担就是不少人极力地夸大它的阴谋的重量，而且加以炫耀。很多书籍、电视、讲座总是密密麻麻的充满阴谋、陷阱、心机，却美其名曰智慧、高策、韬略。我在国外讲课的时候，经常遇到一些对中国文化有兴趣的人士，他们经常跟我讲，他们想了解中国文化就去看这些东西的译本，看了以后总觉得很困惑，怎么中国人从皇上、宫女到平民都是浑身阴谋，中国人怎么会阴险到这个样子？",
     "Recently, a tawdry burden has been imposed on our heritage: glorifying dark conspiracies and schematics as 'profound ancient wisdom.' Foreigners reading translated court dramas ask me in bewilderment: 'Were the Chinese, from emperors to palace maids, truly this scheming and insidious?'"),
    # 15: P16
    ("对此我总是这样回答他们，我说中国古代朝廷里边确实会有不少阴谋，老是被下一代的宫廷史学家加油添醋、穿凿附会，但是这一切不管是真是假，与中国的广大民众没有什么关系。历史上广大民众多数都是文盲，连浏览这些技术的可能也没有，因此不会受到影响。我说中国人确实没有那么阴险，我自己早年长期在农村居住，我知道中国农民几乎没什么人懂得阴谋。他们身上最常见的弊病，就是比较吝啬，比较保守，不讲卫生，我看来看去就是这三点。这样的农民在中国古代占人口的绝大多数，因此我可以由他们身上来推至绝大多数中国人身上，并没有负载过沉重的阴谋文化。",
     "I explain to them that while imperial palaces harbored intrigue—subsequently sensationalized by court chroniclers—this had nothing to do with ordinary people. Most Chinese were agrarian peasants completely unfamiliar with such machinations. Having lived in rural villages, I know peasants possessed shortcomings like frugality or conservatism, but never calculated malice. Representing the vast demographic majority, their lives prove that Chinese culture was never an intrigue culture."),
    # 16: P17
    ("我经常给他们讲，就是中国人比你们想象的其实要好得多，你们不能以我们这些阴谋文化的东西，当作读解中国人的一个入门的课本。我在法国遇到一个建筑学家，他给我讲三个等级，他最喜欢的是中国人，不太喜欢的是中国的装潢，它指的是那些大红大绿的建筑，更不喜欢的是中国人自己写的书翻成法文以后所表现出来的阴谋。",
     "I emphasize that ordinary Chinese are far kinder than lurid dramas portray. A French architect once shared his three impressions: he loved Chinese people, disliked gaudy imperial decor, and despised the palace conspiracies depicted in translated literature."),
    # 17: P18
    ("我说，你的判断是对的。中国人是可爱的，中国的装潢是由于后来慢慢沦落的那些审美结构的影响而被败坏了；至于中国的阴谋，确实是少数文人把它夸张了，而且那些文人本身也不会玩这些阴谋，是他们想象中的阴谋，想象之中的阴谋总是比实际呈现的阴谋还更显阴谋。按照我的说法是严重地影响了中国的国际形象，中国人其实不是如此。",
     "I replied that his discernment was accurate: Chinese people are warm and candid; gaudy aesthetics were late-dynastic corruptions; and sensationalized conspiracies were armchair fantasies invented by frustrated literati that damaged China's global reputation."),
    # 18: P19
    ("现在背很多古诗、背很多古书，这一点也要获得控制。我上次讲过了，我曾经用唐代比较保守的一个韩愈的说法，说“惟陈言之务去”，他意思也是老套话都必须要去掉，让自己的文笔和身心保持着轻松和干净。所以这些年来，我在国内演讲最多的题目叫《为文化做减法》，请注意，不是加法，是减法。大家都以为做加法是好的，或者有人说我先做加法然后再减，其实搞错了。",
     "Even rote memorization of classics requires restraint. As Han Yu advised, 'Purge all clichéd expressions' to keep language and spirit clean. For years, my most frequent lecture topic has been 'Subtracting Weight from Culture'—not endless addition, but decisive pruning."),
    # 19: P20
    ("从一开始就要学会选择，从一开始就要懂得重要和不重要的区别。如果小孩很小的时候，重担已经压在他们身上了，他们一大就不知分辨了。而且要分辨的时候，也已经被头昏脑胀的东西把分辨的标准压歪了。",
     "From the outset, we must cultivate discerning taste. If young minds are weighed down with uncurated scholastic clutter, they lose the capacity to separate the vital from the trivial."),
    # 20: P21
    ("请大家注意，死而体重，活而体轻。只有瘦身方见筋骨，只有减重方有生机。我们中国文化几千年的生命脉络，千万不要迷失了，所以我特别为此写过一部书叫《中国文脉》，希望大家走过密密层层的文化的多余的部位，走向文化的主脉。",
     "Remember: corpses are heavy, while living bodies are light. Only through trimming excess weight do bones and sinews show; only through shedding baggage does vitality flourish. To prevent us from straying within the overgrowth of cultural clutter, I wrote *The Artery of Chinese Culture* (*Zhongguo Wenmai*) to guide you directly to our civilizational lifeline.")
]

summary_09 = {
    "gistZh": "余秋雨先生深入解析了中华文化长寿的第五大根本原因——“简化思维”，并大声疾呼“为文化做减法”。从《周易》之“简易”到老子“五千言”以至庄子的诗意寓言，华夏先哲皆以极简主义扫清思想赘疣，赋予文明行者般轻灵长寿的体魄。讲座痛陈以西方哲学体系生搬硬套中国传统的迷思，痛斥当下把厚黑阴谋装点成“传统智慧”的劣质潮流，提倡卸下冗赘包袱，紧紧把握明澈灵动的中国文脉。",
    "gistEn": "Professor Yu Qiuyu decodes the fifth foundational secret of Chinese civilizational longevity: 'Simplified Thinking', issuing a passionate call to 'subtract weight from culture.' From the intuitive simplicity of the *I Ching* and Laozi's minimalist five thousand words to Zhuangzi's luminous parables, ancient masters pruned away intellectual overgrowth, endowing Chinese culture with the lean, agile constitution of an unencumbered pilgrim. Yu passionately refutes the misapplication of Western dialectics to Chinese wisdom and denounces the popular obsession with palace intrigues, urging contemporary readers to shed cultural clutter and reconnect with the luminous artery of genuine heritage.",
    "highlights": [
        "老子是文化史上的第一清道夫：以五千言树立极简主义典范，洗去繁复神学，奠定后世思想家言简意赅的行者气象。",
        "华夏风范的独特美学：不应以西方繁复晦涩的哲学体系生搬硬套中国文化，唐诗胜于玄奥理学，文化的生命力在于广泛的心灵接受。",
        "大道至易至简，小道至繁至密：真正的大智慧通达精炼，过度堆砌概念与考据往往是走向文化窒息的征兆。",
        "为文化做减法与廓清阴谋文化：破除电视剧对宫廷勾心斗角的虚妄吹嘘，还中国老百姓淳朴善良的原貌，轻装前行方能长寿生辉。"
    ],
    "vocabulary": [
        {
            "word": "文化清道夫",
            "pinyin": "wén huà qīng dào fū",
            "en": "Cultural Road-Sweeper",
            "explanationZh": "比喻扫除思想障碍与玄学赘疣、为文明开辟清爽大道的大哲学家，余秋雨特指老子。",
            "explanationEn": "A philosophical pioneer who clears away intellectual clutter and metaphysical dogma, establishing a clean path for civilizational progress."
        },
        {
            "word": "极简主义",
            "pinyin": "jí jiǎn zhǔ yì",
            "en": "Philosophical Minimalism",
            "explanationZh": "提倡化繁为简、去粗取精，在思维和艺术中以最凝练形式传达最深邃内涵的理念。",
            "explanationEn": "The aesthetic and philosophical principle of paring down thought and expression to its most vital, luminous essence."
        },
        {
            "word": "乐感文化",
            "pinyin": "yuè gǎn wén huà",
            "en": "Aesthetic Culture of Joy and Practical Reason",
            "explanationZh": "哲学家李泽厚提出的著名理论，指中华文化立足于现实人生幸福与乐观从容的心理积淀。",
            "explanationEn": "Philosopher Li Zehou's concept characterizing Chinese cultural psychology as grounded in earthly affirmation, harmony, and poetic joy."
        },
        {
            "word": "接受美学",
            "pinyin": "jiē shòu měi xué",
            "en": "Reception Aesthetics",
            "explanationZh": "西方现代美学理论，强调作品的意义与价值最终取决于读者的接受、体验与群体转化。",
            "explanationEn": "A literary and aesthetic theory positing that a work's true value and meaning are realized through reader reception and social integration."
        },
        {
            "word": "为文化做减法",
            "pinyin": "wèi wén huà zuò jiǎn fǎ",
            "en": "Subtracting Weight from Culture",
            "explanationZh": "余秋雨倡导的重要学术主张，强调卸除文化发展过程中积淀的繁琐、玄奥和伪诈负担，回归轻盈纯净的文脉本原。",
            "explanationEn": "Yu Qiuyu's intellectual thesis urging modern society to prune pedantic excess and toxic conspiracies, allowing culture to remain lean and vital."
        },
        {
            "word": "死而体重，活而体轻",
            "pinyin": "sǐ ér tǐ zhòng, huó ér tǐ qīng",
            "en": "Dead Weight vs. Living Lightness",
            "explanationZh": "生动比喻生命力在于轻灵与代谢，僵化死亡之物才笨重沉浊；文化只有瘦身减负方能生机盎然。",
            "explanationEn": "A metaphor stating that vitality requires lightness, flexibility, and agility, whereas rigidity and deadweight mark decline."
        },
        {
            "word": "惟陈言之务去",
            "pinyin": "wéi chén yán zhī wù qù",
            "en": "Purging Clichés and Decaying Expressions",
            "explanationZh": "唐代韩愈名言，主张写作与立论必须坚决荡涤陈词滥调，保持语言与精神的清新创造力。",
            "explanationEn": "Tang master Han Yu's literary principle insisting that all stale clichés and redundant phrases be excised from thought and writing."
        },
        {
            "word": "中国文脉",
            "pinyin": "zhōng guó wén mài",
            "en": "The Artery of Chinese Culture",
            "explanationZh": "中华数千年文学与美学发展中最核心、最精粹的生命脊梁，超越了枝节性的文化杂质。",
            "explanationEn": "The central literary, aesthetic, and spiritual spinal cord running unbroken through millennia of Chinese civilizational development."
        }
    ]
}

# ==========================================
# LESSON 10: 淡化竞争：以德作为旗帜
# ==========================================
lesson_10_paras = [
    # 0: P1
    ("大家好，我是余秋雨。",
     "Hello everyone, I am Yu Qiuyu."),
    # 1: P2
    ("上次，我非常完整地讲了中国文化的一个特点叫简化思维，我认为这是中国文化长寿的一个非常重要的原因。瘦精精的一个人不断地走下去，走在一条健康的路上，身上没有太重的包袱，还没有太多的肌肉，没有太多的肚腩，轻轻松松地走下去，这是中国文化长寿的重要秘密。",
     "In our last lecture, I elaborated on simplified thinking as a decisive reason for Chinese cultural longevity. Walking lightly upon a healthy path without heavy burdens or cumbersome excess, this lean agility is the supreme secret of our endurance."),
    # 2: P3
    ("这一点一定改变了我们学术界的好多迷思，认为应该这样、应该那样，其实都搞错了，所以我很多时候都认为，我们的教育和研究经常是在增加中华文化的不必要的负担，我们要尽量地做减法，让中国文化变得可爱起来。生活当中也是这样，那些身体比较轻盈、肌肉比较显现、筋骨比较精干的人，显得比较可爱，他们自己也获得轻松。",
     "This corrects scholastic dogmas that constantly burden culture. Our education and research too often pile unnecessary baggage upon our heritage. We must subtract weight to restore its natural charm, just as a fit, nimble person radiates health and ease."),
    # 3: P4
    ("中国文化也应该是这个样子，而不要陷于不断地吃，不断地加料，不断地补充营养，造成一个肥硕的、挪不动身子的样子，实在是让人家也很难接近，我们自己也很难再走得下去，这一点千万得注意。特别是年轻的生命，我们不要为了文化的一些已经过时的不重要的部位，把我们美好的青春的生命全部耗费进去，我们要的是甩脱很多很多的负担，投入我们当下的创造。",
     "Chinese culture must avoid becoming an overfed, sluggish entity unable to move. Young people especially should never squander precious vitality memorizing obsolete scholastic trivia; instead, shed burdens and channel energy into contemporary creativity."),
    # Heading: 永远让人仰望的坐标
    ("永远让人仰望的坐标", "An Eternal Guiding Star of Virtue", True),
    # 4: P5
    ("好，这个讲完了，接下来我们来讲中国文化长寿的第六个原因，叫淡化竞争。这个话可能会引起另外一种思维，这个思维我后面要讲到。中国文化历史上总体说来是淡化竞争的，尽管现在我们的社会上为了财富、为了名利，还有不少人不断地在竞争，竞争的样子也不好看。但严格讲起来，因为长久淡化竞争，使得我们现在补课时的乱竞争变得不像样子。",
     "Having concluded that, we arrive at the sixth secret of longevity: de-emphasizing competition. Throughout history, Chinese civilization de-escalated zero-sum competition. The chaotic rat-race for wealth and fame today is merely an awkward overreaction born of a sudden modern catch-up."),
    # 5: P6
    ("在历史上，平心而论，中国的竞争有，特别是官场里边有一些恶性的竞争，这个范围很小，老百姓也不知道。而整个民间竞争比较少，大家总的说来都是守土为安，都是安分守己，都是过着平常的日子，安安静静地和周围的关系、和同事保持着一种良好的交往，没有搞得生死予夺，绝大多数人都是如此。",
     "Historically, vicious competition was largely confined to imperial officialdom, far removed from ordinary folk. Among the populace, agrarian tranquility prevailed: people cherished peaceful roots, lived law-abiding daily lives, and maintained harmonious ties without cutthroat malice."),
    # 6: P7
    ("那么在这个问题上，牵涉到一个理论问题了，这个理论问题是什么呢？淡化竞争它有一个基本思维，这个思维就是以德作为旗帜，就是把“仁”、“德”这两个字放在最前面，淡化输赢，把“输赢”这两个字放在后面，而且真正的君子是瞧不起输赢这两个字，而非常瞧得起“仁”、“德”这两个字，你当然可以说他们是伪君子、是虚假，但是实际上这面仁德的旗帜一代一代都举在那儿，使得大多数的中国人受到了正面感染。",
     "The philosophical core of de-emphasizing competition was hoisting the banner of Virtue: placing Benevolence (*Ren*) and Virtue (*De*) foremost while downplaying winning and losing. True exemplars disdained winning at the expense of character. For generations, this banner of virtue uplifted the moral fabric of society."),
    # 7: P8
    ("而对于竞争过于激烈的这个状态，不管是家长，不管是兄弟姐妹，不管是邻居，都会劝说不要去挣得一个青红皂白、你死我活，大家都会劝说。它成为一个习惯思维，这个和欧美的近代思维的区别非常非常大。",
     "Whenever rivalry grew overly bitter, parents, siblings, and neighbors consistently intervened, counseling against destructive conflicts. This collective instinct for reconciliation differs markedly from modern Western competitive ethos."),
    # 8: P9
    ("我们中国有三个字，希望引起大家注意，叫仁者寿。就是仁德的人，他的寿命会比较长。我其实指的不完全是个人的寿命，世界上一切的文化现象，只要和仁德有关的，它的生命力就会比较的延长。对这个问题，我需要做一个说明。",
     "Recall the ancient proverb: 'The Benevolent Enjoy Long Life' (*Ren Zhe Shou*). This applies not only to individual longevity, but to cultural institutions: any civilizational phenomenon grounded in benevolence endures far longer."),
    # 9: P10
    ("韩非子在他的一本书里边讲到，就是古代的人是讲道德的，但是到了后来，大家就强调智慧、智谋。当智谋不行了的话，就强调力气了。大家注意韩非子的这个分别，他说越是古代越讲究道德，后来道德管不上了，大家就玩智谋，后来智谋也管不上了，就玩力气了。他就把人类的历史做了非常悲观的划分，所以他觉得到最后就不能讲道德了，只能讲智慧了；智慧也讲不了了，只能出拳头了，只能靠腿脚的功夫了。",
     "In his writings, Han Feizi posited a pessimistic devolution of human history: ancient humanity relied on Virtue; later eras degenerated into Cunning Intellect; and when cunning failed, society devolved into raw Physical Force. He concluded that morality was obsolete and only brute power prevailed."),
    # 10: P11
    ("但是他所谓的道德是这样的：讲道德的时候，人口少，构不成竞争；人口一多，只能产生竞争；竞争得再激烈一点，智慧也谈不上了，那么只能靠力气。所以他分了三个台阶，这三个台阶严格讲起来，是让人们由善变恶的三阶梯。根据这个三阶梯，会不断地对人类产生非常悲观主义的想法。",
     "Han Feizi argued that small populations allowed morality, while surging populations triggered fierce competition that inevitably led to violence. This three-stage devolution represents a deeply cynical descent from goodness into savagery."),
    # 11: P12
    ("在这里边，平心而论，智谋和前面讲过的阴谋有点不一样，确实可以成为道德号召之外的另外一个号召。有人分析，说中华文化是一种德性文化，西方文化是一种智性文化，这当然是后话了。但是中国古人既然连韩非子也讲了，其他各子都讲了，在德和智之间，他曾经进行了艰难的选择。智性文化后来在西方发展成为了科学思维，对人类的进步作出了重大贡献，也反射出中国文化的弱点，这我后面要讲到。",
     "Some contrast Chinese civilization as an 'Ethical Culture' (*Dexing Wenhua*) and Western civilization as an 'Intellectual Culture' (*Zhixing Wenhua*). Western intellect developed into scientific rationality, generating monumental progress and highlighting Chinese weaknesses."),
    # 12: P13
    ("但是文化的先进性和持久性是另外一件事情，文化的实用性和感召性也是另外一回事情。也就是说，文化的先进性有的时候被智性文化所占据，但是它的恒久性却一直被德性文化受掌握；文化的实用性经常被智性文化占用，但是文化的感召性也一直被德性文化所掌握。这里边，德性文化在时间长度上一定会超过智性文化。",
     "Yet technological advancement differs from civilizational durability. Intellectual culture dominates utilitarian efficacy, but ethical culture commands timeless moral inspiration. In temporal endurance, ethical culture consistently outlasts intellectual utility."),
    # 13: P14
    ("智性文化它所产生的先进性和实用性，虽然也可以被我们称道，但是在时间上是相对的，过一阵它就改变了，先进性和实用性都会改变。这一点，我们的老师和我们的家长都要注意，我们现在不断地给孩子们灌输的往往是智性文化，智性文化所造成功的那种有效性、实用性、先进性，其实都是相对的。先进性很快地过去，有效性很快地过去，实用性也很快地过去。在这个意义上，你怎么追赶都感到非常劳累，所以智性文化的投入者一定是非常劳累的一群，而且往往会面临着自己的失望。",
     "Technological superiority is inherently fleeting—today's breakthrough is tomorrow's relic. Parents who push children relentlessly into purely utilitarian competition trap them in an exhausting race that leads to disillusionment."),
    # 14: P15
    ("在这个意思上，我们中国文化永远标志着有种德性文化的存在，尽管德性文化现在老是被文化界的一些人所嘲笑，认为没有什么价值。但是在我看来，德性文化一定要在我们的中华文化的整体的构架上面，像旗帜一样一直飘扬。这是一个永远让人仰望的坐标，也是中华文化能够不断延续下去的关键。",
     "Chinese civilization steadfastly upheld ethical virtue. Though scoffed at by cynical modernists, ethical character must flutter like a banner atop our cultural edifice—an eternal guiding star ensuring civilizational continuity."),
    # Heading: 大善与大爱
    ("大善与大爱", "Supreme Goodness and Universal Love", True),
    # 15: P16
    ("韩非子所说的第三面旗帜就是力气了，他讲的是一个是道德，一个是智谋，一个是气力。那么这个气力也可以讲成是力气，它又降低了一个层次。如果单独的把它拉出来讲述的话，证明它是一个摆脱了道德，也摆脱了智谋以后的存在。也就是说，它是不道德、不智谋的存在，它让人恐惧，让人服从，却很难从心灵深处让人长久地表示佩服和尊敬。大家都明白，所谓气力实际上是把他人比输，把他人比输以后，也就是把气力和成功划上了等号，所以在中国的道德的意义上，成功这个词汇出现得非常少。",
     "Han Feizi's third tier was brute Force (*Qili*). Devoid of virtue and wisdom, raw coercion compels fear but never genuine reverence. Equating brute dominance with 'success' is why the concept of success rarely appeared in classical Chinese ethics."),
    # 16: P17
    ("希望我们的老师和家长注意了，我们听众们也要注意，就是不要过多的谈论成功，因为这和中国文化的本意距离比较大。成功和输赢有关，输赢和前面讲到的气力有关。中国文化比较高的坐标是和德性文化有关的，与人为善，成人之美，以及墨子所讲的兼爱非攻。",
     "I urge parents and educators: do not obsess over worldly success, for it runs counter to Chinese philosophical essence. Success implies vanquishing others through brute force. China's sublime ideals were benevolence, helping others fulfill virtues, and Mozi's universal love and non-aggression."),
    # 17: P18
    ("为什么中国文化对于成功、对于赢没有表示很大的兴趣呢？中国人最普通的状态就是，一家团聚，平常喝点酒，下下棋，说说笑话，为什么是这样呢？因为中国文化有一个根本的哲学思想获得了普及，那就是《周易》告诉我们的祸福相依、凶吉互融、输赢无定的旋转系统。这个旋转系统在几千年前已经成为一个全民的预测，就是祸和福永远在旋转，凶和吉也永远在旋转，输和赢也永远在旋转。这个旋转落在每个人身上都是不定的，都是逆反的，都是快速的会转变的。",
     "Why did traditional Chinese society favor quiet family gatherings, sharing wine, and casual chess over ruthless conquest? Because the *I Ching* taught that fortune and misfortune, auspiciousness and calamity, victory and defeat exist in a perpetual, unpredictable rotating wheel."),
    # 18: P19
    ("只有当一个因素出现，这个旋转就会停止，这个因素就是德。所以如果能够让智谋和气力服从于德，让成功服从于大善，那么这种轮番的恶性转变的情况就会停止，一切就会改观。德为什么能够长存呢？因为它显示了人和禽兽之间的区别，这是人类一个起点性的坐标，但又是最高坐标。什么叫最高坐标呢？就是儒家所说的四个字，叫做止于至善。到了至善，一切都停止了。止于至善，我们的脚步停止了，我们的东张西望停止了，最关键的是那个祸福相依、凶吉互融、输赢无定的旋转也停止了。",
     "Only one power can halt this turbulent wheel: Virtue (*De*). When intellect and force submit to moral character and success yields to supreme goodness, the vicious cycle ceases. Virtue marks the boundary separating humans from beasts: it is our starting point and our ultimate destination—'Resting in the Highest Good' (*Zhi Yu Zhi Shan*)."),
    # 19: P20
    ("所以一切都应该止于至善，也就是说“止于”这两个字，提出了别无选择的精神归集。至于至善，它指的是善良的最高形态。这在中国文化当中，只要有人写中国文化的格言，往往是逃不掉“止于至善”这四个字，平常有人叫我写书法作为座右铭，我写的最多的也往往是止于至善，它成为一个终结性的坐标，因为它恰恰在于“止于”这两个字。",
     "'Resting in the Highest Good' posits the ultimate spiritual resting place. When asked for calligraphic mottos, I write this phrase most often: it defines the supreme harbor where restless vanity stops."),
    # 20: P21
    ("所以，中国文化由于有大善和大爱的光辉一直在笼罩着，它能够长寿。尽管在这个笼罩下面，也有很多恶的存在，也有很多让我们不愉快的存在，但是这个大善的光辉一直没有失去过，一直是整个社会行进的最高坐标。所以让它延续，就是结束了这种轮盘转的短促命运，让中国文化能够一直绵延下去。因为“德”这个字它是永久的，“爱”这个字它也是永久的。",
     "Bathed in the enduring radiance of Supreme Goodness and Universal Love, Chinese culture attained longevity. Beneath this light, evils certainly existed, yet the moral compass was never lost. By elevating virtue above transient victory, civilization broke free of ephemeral rise-and-fall cycles, for Virtue and Love are eternal."),
    # 21: P22
    ("谢谢，今天讲到这。",
     "Thank you, that concludes our lecture for today.")
]

summary_10 = {
    "gistZh": "余秋雨先生系统阐发了中国文化长寿的第六大秘密——“淡化竞争”，并确立了“以德作为旗帜”的核心命题。讲座辨析了西方“智性文化”与中华“德性文化”的本质差异：智性虽带来技术的暂时领先与实用效益，但唯有德性文化能赋予文明超越兴亡周期的恒久生命力。通过反思韩非子“德、智、力”的历史三阶段，余先生指出中国传统以《周易》祸福循环与儒家“止于至善”为归宿，将善与爱作为终极精神坐标，从而彻底超越了零和博弈的短命命运。",
    "gistEn": "Professor Yu Qiuyu investigates the sixth secret of civilizational longevity: de-emphasizing zero-sum competition and upholding 'Virtue as the Supreme Banner.' He distinguishes Western 'Intellectual Culture' from Chinese 'Ethical Culture': while intellect drives fleeting technological breakthroughs and material utility, moral character endows civilization with enduring vitality. Analyzing Han Feizi's devolution of 'Virtue, Intellect, and Force,' Yu demonstrates how Chinese philosophy halted the unpredictable wheel of fortune through the Confucian ideal of 'Resting in the Highest Good' (*Zhi Yu Zhi Shan*), anchoring human destiny in eternal benevolence and universal love.",
    "highlights": [
        "淡化竞争的民间底色：历史上的中华平民社会安居守土，排斥你死我活的零和争斗，追求平淡从容的生活生态。",
        "德性文化与智性文化的辩证：西方智性文化注重功利与技术赶超，具有相对性与易逝性；中华德性文化注重恒久道义与精神感召，更具时间跨度。",
        "批判韩非子“德智力”的悲观蜕化：韩非子认为人多必争、终归拳力，中国主流文化则坚持以道德规训智谋与力量，避免沦为丛林蛮荒。",
        "“止于至善”作为终极坐标：《周易》揭示祸福输赢皆如轮盘无常，唯有崇高的大善大爱方能平息动荡，成就文明千古绵延的福祚。"
    ],
    "vocabulary": [
        {
            "word": "淡化竞争",
            "pinyin": "dàn huà jìng zhēng",
            "en": "De-emphasizing Zero-Sum Competition",
            "explanationZh": "中华文化长寿的第六个重要秘密，主张超越你死我活的功利角逐，以守常和谐维系社会稳定。",
            "explanationEn": "The sixth secret of Chinese civilizational longevity, favoring mutual accommodation and inner contentment over cutthroat rivalry."
        },
        {
            "word": "德性文化",
            "pinyin": "dé xìng wén huà",
            "en": "Ethical/Moral Culture",
            "explanationZh": "以伦理道德、人格修炼和仁爱互助为最高价值取向的文化形态，中华文明之核心。",
            "explanationEn": "A cultural paradigm prioritizing moral integrity, benevolence, and spiritual cultivation as the ultimate coordinates of existence."
        },
        {
            "word": "智性文化",
            "pinyin": "zhì xìng wén huà",
            "en": "Intellectual/Utilitarian Culture",
            "explanationZh": "以逻辑理性、科学技术和功利效益为主要驱动力的文化形态，近代西方文明之特征。",
            "explanationEn": "A cultural paradigm emphasizing logical rationality, scientific innovation, and utilitarian efficacy, characteristic of the modern West."
        },
        {
            "word": "仁者寿",
            "pinyin": "rén zhě shòu",
            "en": "The Benevolent Enjoy Longevity",
            "explanationZh": "《论语》名言，指出心怀仁爱宽厚之人不仅身体寿命长久，依托仁爱的文化体系更具永久生命力。",
            "explanationEn": "Confucian maxim asserting that individuals and cultures grounded in benevolence achieve enduring longevity and resilience."
        },
        {
            "word": "止于至善",
            "pinyin": "zhǐ yú zhì shàn",
            "en": "Resting in the Highest Good",
            "explanationZh": "《大学》开篇纲领，指个人修养与社会治理以达到至高无上、圆融纯粹的仁善境界为终极依归。",
            "explanationEn": "The ultimate Confucian aim from *The Great Learning*: anchoring personal character and governance in the purest state of supreme goodness."
        },
        {
            "word": "兼爱非攻",
            "pinyin": "jiān ài fēi gōng",
            "en": "Universal Love and Non-Aggression",
            "explanationZh": "先秦墨家学派的核心思想，主张无等级差别的博爱，坚决反对大国攻伐小国的不义战争。",
            "explanationEn": "Core Mohist tenets advocating impartial, universal love for all humanity and resolute opposition to offensive military conquest."
        },
        {
            "word": "祸福相依",
            "pinyin": "huò fú xiāng yī",
            "en": "Interdependence of Fortune and Calamity",
            "explanationZh": "《周易》与道家共同揭示的辩证法则，指灾祸与幸福互为因果、相互依存并处于不断流转转化之中。",
            "explanationEn": "Classical dialectical wisdom stating that good fortune and disaster are inextricably linked and constantly transforming into each other."
        },
        {
            "word": "韩非子三阶梯",
            "pinyin": "hán fēi zǐ sān jiē tī",
            "en": "Han Feizi's Three Evolutionary Tiers",
            "explanationZh": "法家法理学家韩非子提出的历史退化论，认为人类社会由上古讲道德、退化至中古玩智谋，终至近世拼气力拳头。",
            "explanationEn": "Han Feizi's cynical model of human degeneration, arguing that society devolved from ancient morality to strategic cunning, and finally to brute violence."
        }
    ]
}

# ==========================================
# LESSON 10-01: 厚德载物：一个了不起的文化选择
# ==========================================
lesson_10_01_paras = [
    # 0: P1
    ("大家好，我是余秋雨。",
     "Hello everyone, I am Yu Qiuyu."),
    # 1: P2
    ("我们继续开课。我们现在要说中国文化为何长寿，这个题目也可以改成一个非常明确的标题叫《中国耐力》。中国耐力非常重要，但是这个问题重要在哪呢？尽管我讲到半道上，我还必须给大家说明一下，就是中国文化这个耐力，说到底，也就是我们绝大多数中国人人格中的耐力。就是我所说的每一个特点其实都和你有关。",
     "Today we continue our course on why Chinese culture achieved such longevity—a topic that can be aptly titled 'Chinese Endurance.' This endurance matters profoundly because, at its core, civilizational stamina is identical to the personal stamina living within our collective character: every trait I describe is embedded within each of you."),
    # 2: P3
    ("譬如我第一条讲到，地大人多这个特点，你只要到比较小的国家和地区生活一段时间，你就会感觉到我这个人虽然是普通人，但是地大人多，这个东西简直是植入了我的生命。我很难给一些其他国家的朋友在大的问题上说的那么明白；我们在关注苍生的概念上，也不能说得那么明白。原因很简单，因为这已经进入到我们的灵魂深处了，就是地大人多，这是一个文化特点，它也成了你的特点了，成了我们每个人的特点了。",
     "Take our first secret: vast land and teeming population. Residing in small nations abroad, you immediately realize that vast spatial consciousness is woven into your very soul. Our innate concern for the multitude of common people (*cangsheng*) springs directly from this continental reality."),
    # Heading: 严于秩序和淡化竞争
    ("严于秩序和淡化竞争", "Commitment to Order and Moderation in Competition", True),
    # 3: P4
    ("还有我说的从不远征，我们很希望到远远的地方旅游，甚至于去做企业，但是一点不想要那儿的土地，这从我们的曾祖父、祖父、爸爸，我们的兄弟姐妹，我们都有着一种中国人的人格，所以这严格讲起来并不是哪个皇帝的政策。政策是谁的政策？就是我们的人格政策，其实我们每个中国人没有这个本能和欲望。",
     "Consider our second secret: never embarking on distant conquests. We love traveling or establishing commerce abroad, but we never covet foreign territory. This was never merely imperial state policy; it was an ingrained policy of the Chinese soul, utterly devoid of predatory territorial instincts."),
    # 4: P5
    ("这一点呢，很多外国人，特别是欧美人是不太能够理解的，认为你们肯定要来占领我们的什么，其实我们真的不想占领什么，就是我们的文化长寿的原因和我们人格深处很长久的埋伏着的原因是紧紧相连的。",
     "Westerners often struggle to comprehend this, projecting fears of conquest upon us. Yet we genuinely harbor no desire for foreign territory. The reasons for our cultural longevity are intimately bound to the deepest instincts of our character."),
    # 5: P6
    ("还有追求统一,是我们老是觉得我们是一个大国，国民是个统一的国家的国民，我们追求统一的过程当中，我们不管在哪里，我们都会把很多遥远的省份都当做自己的一个成分，不仅是地图上的成分，也是生命当中的一个成分。我们在中国任何地方走来走去都觉得非常亲切，这就是和统一有关。",
     "Our commitment to unity makes us feel kinship across all provinces: no distant frontier is alien; all form living arteries of our identity, making every corner of this land feel warmly familiar."),
    # 6: P7
    ("严于秩序也是这样。严于秩序就是我多次有过这个经验，我们讲过新秩序、旧秩序，但是作为中国人来说，很难想象没秩序是什么样的。我后来到了世界很多地方，去了以后我才明白什么叫做没有秩序，那是大吃一惊的情景，所以严于秩序已经植入到我们的血液当中了。",
     "Our commitment to order is equally visceral: until I witnessed anarchic squalor overseas, I could never fathom how terrifying absolute disorder could be. The instinct for order runs deep in our bloodstream."),
    # 7: P8
    ("上次我讲到的中国文化还有一个特点叫简化思维，也是和我们心里的想法一样。我们绝大多数中国人即使文化程度不低的情况下，也不可能埋头去看那些非常厚的、非常复杂的学理著作，这不是我们的缺点，是我们的特点。",
     "Our fifth secret, simplified thinking, reflects this same common-sense practicality: even highly educated Chinese naturally shy away from convoluted, impenetrable scholastic treatises—a virtue of clarity, not a defect."),
    # 8: P9
    ("让中国学术简单的第一个示范者叫老子，他是中国文化的第一个清道夫，他在前面走着，我们的思路都比较简单了，你用最简单的语言说明白，你不要给我做一些非常啰嗦的、像德意志民族所擅长的那种哲学架构，搞得那么庞大，推理得那么精密，我们很佩服你，但是我很难成为这样的人。",
     "Laozi led the way as our first intellectual road-sweeper: explain truth in the clearest words, rather than erecting titanic, labyrinthine dialectics of Germanic philosophy. We admire such intricate architecture, but our genius flows differently."),
    # 9: P10
    ("像我这样的人是研究德国哲学研究了很久，德国哲学和德国美学，我最后确认我能够讲这个课，但是我自己不能够成为这样格局的人。上次已经讲到后面的特点叫淡化竞争。我们现在抬头看起来好像所有的人都在竞争，爸爸妈妈都希望自己的孩子不要输在起跑线上，这个“输”字那就是竞争里边派生出来的一个概念。但是我一定要告诉大家，中国文化恰恰在这个问题上，它获得了一种平静的长寿。",
     "Having spent decades researching German philosophy and aesthetics, I can teach it, but I would never structure my life around its pedantry. Regarding our sixth secret—de-emphasizing competition: modern parents panic about 'losing at the starting line,' yet Chinese culture attained immortality precisely through serene detachment from zero-sum games."),
    # 10: P11
    ("竞争各个地方都有，但是中国对这个问题上的竞争看的比较穿。我们有太多太多竞争的领域，竞争的时机，但是说到最后，我们又回归到了一个平静状态，而这个平静状态确实是中华文化长寿的原因，也是中国式的快乐所取得的原因。",
     "Competition exists everywhere, yet Chinese wisdom sees right through it: after striving across diverse arenas, we invariably return to a state of inner calm—the fountainhead of both civilizational durability and authentic happiness."),
    # 11: P12
    ("这个问题我上次讲了，其实我没讲完，因为这个问题太大了，有利于我们重新认识中国文化，也有利于重新认识中国人这个族群，也有利于我们进一步认识我们自己的心底。所以我还需要讲一讲，淡化竞争的问题是中国文化研究当中的一个非常重大的问题。",
     "I must expand further upon de-emphasizing competition, for it unlocks a profound re-evaluation of Chinese civilization, the Chinese people, and our own inner psyche."),
    # 12: P13
    ("你可以讲出一千个中国人竞争的表象，但是我想告诉你，最终和好多重要的民族相比，我们的竞争是比较淡化的。我一点点来说明，我们在这一二十年当中，我们拼命进行某种竞争游戏，恰恰是因为过去很长时间不喜欢竞争所造成的一个特殊的补课。但这个补课当然有点奇怪了，你等着吧，以后慢慢的我们又会出现一个比较平和的时期。",
     "You could cite a thousand examples of modern rivalry, but compared to other major civilizations, Chinese competition is historically subdued. The frantic competition of the past few decades is merely an awkward catch-up; in time, a calmer, more balanced era will return."),
    # Heading: 德智力和止于至善
    ("德智力和止于至善", "Virtue, Intellect, Force, and the Highest Good", True),
    # 13: P14
    ("这里我非常感谢中国的先秦诸子，他们把三个等级分开来了，一个是德，一个是智，一个是力。这说起来很奇怪，我们现在希望年轻人全面发展，我们说德智体全面发展，全面发展这是没有错的。如果说这三个是互相排斥的命题，那么中国文化没有太多的犹豫，就选择了第一个字“德”。",
     "I am deeply indebted to the pre-Qin masters for delineating three evolutionary tiers: Virtue (*De*), Intellect (*Zhi*), and Force (*Li*). While modern education promotes all-round development, if forced to choose between mutually exclusive paths, Chinese philosophy unhesitatingly chose Virtue."),
    # 14: P15
    ("“智”当然很重要，如果它互相排斥的话，就是我不要“德”的“智”。那我们宁可要一个智力不高的，但道德水平很不错的。我们所说的好人，我们也不要他智力水平不错，但是道德上有很多疑问。",
     "Intellect is valuable, but stripped of morality, it becomes dangerous. We prefer a good-hearted person of modest intellect over a brilliant mind of dubious morals."),
    # 15: P16
    ("所以在这个意义上，中国文化在选择有一点艰难的“德”和“智”的问题上，当然毫无疑问，德、智最好能够合在一起。事实证明，西方后来的科学主义在智上大大发展，把我们中国比过去了。但是平心而论，我们中国古代的智者，把德放在第一位，厚德载物这一点是相当了不起的一个文化选择。",
     "Ideally, virtue and intellect unite. Western scientism surged ahead in intellect, eclipsing China technologically. Yet placing Virtue foremost under the creed 'Great Virtue Sustains All Things' (*Hou De Zai Wu*) was a magnificent, immortal civilizational choice."),
    # 16: P17
    ("我们的祖先告诉我们，智是没完没了的，很快被超越！这几年我们更清楚了，我们现在有许许多多高科技，一代一代马上被超越了，你以为最聪明的东西，可能今天晚上就有一种新的发明出现了，两个月以后就有一种新的工艺出现了，就把你完全超越了，这是没完没了的。所以你固守着一个“智”，你就觉得自己非常劳累，也非常狼狈，是个只知察言观色、东看西看的跑步者。",
     "Our forebears understood that intellectual and technological superiority is an endless, exhausting treadmill: inventions are eclipsed within months. Anchoring identity solely in cleverness leaves one anxious, breathless, and constantly vulnerable to being overtaken."),
    # 17: P18
    ("那么我们的先秦诸子认为，当德和智都不行的时候，我们只能讲“力”了，那就不行了。如果纯粹来炫耀自己的力的时候，如果离开了德、离开了智，而炫耀力的时候，我们已经和野蛮紧紧靠在一起了。关于这一点，我一点不否定力量的重要性。但是按照我们中国的哲学，它一定在德的控制下，那个力量才有价值。这是我们中国先秦诸子对德智体或者说德智力的一个排列。",
     "When both virtue and intellect collapse, raw Force takes over—bordering immediately upon barbarism. Strength has utility, but in Chinese philosophy, force only possesses moral legitimacy when subordinated to virtue."),
    # 18: P19
    ("请大家记住了，我认为这三者如果能够全面发展，你就是个健全的人，当然这几年我们又加入了蔡元培先生提倡的美，过去也说德智体美，这是非常了不起的。但是如果当这三个概念我们只取其一，而且让这几个概念都互相排斥的话，那么，我们中国古代的选择是对的。我所说的诸子百家不完全，比如我多次讲到过我们的孔子、孟子，还有我非常喜欢的墨子，他们非常强调德的重要性。",
     "A fully realized human integrates virtue, intellect, physical health, and aesthetic appreciation (as Cai Yuanpei advocated). Yet if forced to prioritize one cornerstone above all, ancient China's choice of moral virtue remains supremely correct."),
    # 19: P20
    ("那么，我们要感谢《易经》，这里边给普通中国人传达一个观念叫祸福相依、凶吉互融、输赢无定的旋转圈，旋转到最后只有一个力量才可能把这个旋转停止。什么力量呢？叫善。所以中国有个成语，我非常希望我们每一个听课的朋友一定要记住，叫止于至善。",
     "We must thank the *I Ching* for imparting the concept of the rotating wheel of fluctuating fortune, danger, and winning. Only one force brings this dizzying rotation to peaceful rest: Goodness (*Shan*). Remember this phrase: 'Resting in the Highest Good' (*Zhi Yu Zhi Shan*)."),
    # 20: P21
    ("旋转——输赢的旋转，凶吉的旋转，祸福的旋转，终于停止了，停止在哪里？停止在至善。所谓至善就在我们都是固守大善的时候，这个循环圈对于我们的杀伤、对于社会的杀伤就会消除。所以止于至善是我们中国文化非常重要的一个归结性概念。",
     "The turbulent wheel of triumph and defeat finally stops when anchored in Supreme Goodness, disarming the destructive cycle that tears societies apart."),
    # 21: P22
    ("我把前面的课程等于简单梳理一下，但是《淡化竞争》这个题目太重要了，我下次再讲。",
     "I have summarized our journey so far, but because de-emphasizing competition is so vital, I shall delve into it once more in our next session.")
]

summary_10_01 = {
    "gistZh": "余秋雨先生将中国文化长寿的根本归结为“中国耐力”，并指出这种文明耐力完全投射于每个中国人的集体人格之中。通过对“地大人多、从不远征、追求统一、严于秩序、简化思维、淡化竞争”六大秘密的系统串联，讲座升华至《周易》“厚德载物”与儒家“止于至善”的核心境界。面对西方以“智”见长的科技浪潮，华夏先哲坚决将“德”置于首位，超越技术迭代的焦虑，为中华文明确立了沉稳从容、历久弥新的精神定盘星。",
    "gistEn": "Professor Yu Qiuyu synthesizes the secrets of civilizational longevity under the concept of 'Chinese Endurance,' revealing that this endurance is imprinted upon the collective personality of every Chinese person. Connecting the six pillars—vast territory, no distant conquests, pursuit of unity, commitment to order, simplified thought, and de-emphasized competition—the lecture ascends to the philosophical heights of 'Great Virtue Sustains All Things' (*Hou De Zai Wu*) and 'Resting in the Highest Good' (*Zhi Yu Zhi Shan*). While Western scientism leads in transient intellectual ingenuity, ancient China anchored human destiny in moral virtue, securing an immovable moral compass that outlasts technological revolutions.",
    "highlights": [
        "文化耐力即人格耐力：中华文明的宏观长寿特征并非虚无飘渺的帝王策论，而是深深融化在每个普通中国人血液里的心理基因。",
        "无侵略基因的人格证明：中华民族自古安居乐土，热衷商旅交流却毫无掠夺别国领土的本能，彻底打破西方“国强必霸”的偏见。",
        "“厚德载物”的伟大选择：智力与科技发明永无休止且极易被颠覆超越，唯有将“德”置于首位，才能避免陷入筋疲力竭的追赶焦虑。",
        "“止于至善”破除恶性循环：面对《周易》揭示的祸福输赢无定之轮，以仁德与大善为归宿，方能让颠簸的人心与社会寻得永久安顿。"
    ],
    "vocabulary": [
        {
            "word": "中国耐力",
            "pinyin": "zhōng guó nài lì",
            "en": "Chinese Civilizational Endurance",
            "explanationZh": "余秋雨对中华文化数千年不曾中断的韧性与生命力的高度概括，体现为历史韧性与国民人格耐力的合一。",
            "explanationEn": "Yu Qiuyu's overarching term for the millennia-long resilience, patience, and survival capacity embedded within Chinese culture and character."
        },
        {
            "word": "厚德载物",
            "pinyin": "hòu dé zǎi wù",
            "en": "Great Virtue Sustains All Things",
            "explanationZh": "《周易·坤卦》名句，指以深厚博大的德行包容万物、承载天下，是中国文化最崇高的伦理品格。",
            "explanationEn": "Profound classical idiom from the *I Ching*, signifying immense moral virtue capable of sustaining, nurturing, and harmonizing the universe."
        },
        {
            "word": "定盘星",
            "pinyin": "dìng pán xīng",
            "en": "The Anchor / Determining Scale-Mark",
            "explanationZh": "比喻能稳定大局、决定方向的最关键原则，在中国文化中即指不可动摇的“德性”。",
            "explanationEn": "Metaphor for the decisive anchor or guiding principle that stabilizes society amidst chaotic change—specifically, moral virtue."
        },
        {
            "word": "科学主义",
            "pinyin": "kē xué zhǔ yì",
            "en": "Scientism",
            "explanationZh": "近代西方兴起的将自然科学实证方法视作衡量一切知识与价值唯一标准的思潮，促生技术繁荣却也带来功利焦虑。",
            "explanationEn": "The modern epistemological stance exalting natural science as the sole measure of reality, producing technological mastery alongside utilitarian anxiety."
        },
        {
            "word": "察言观色",
            "pinyin": "chá yán guān sè",
            "en": "Anxious Observation of Shifting Winds",
            "explanationZh": "比喻在无休止的智力与功利角逐中，人们精神紧绷、疲于奔命、时刻担心被对手超越的狼狈状态。",
            "explanationEn": "Describing the exhausting, anxious vigilance of competitors perpetually terrified of being eclipsed in a utilitarian rat-race."
        },
        {
            "word": "德智体美",
            "pinyin": "dé zhì tǐ měi",
            "en": "Morality, Intellect, Physique, and Aesthetics",
            "explanationZh": "近代教育家蔡元培先生倡导的健全人格培育体系，在传统德智体之外特别加入美育陶冶。",
            "explanationEn": "The fourfold model of comprehensive personal cultivation championed by educator Cai Yuanpei, elevating aesthetic education alongside virtue and intellect."
        },
        {
            "word": "苍生",
            "pinyin": "cāng shēng",
            "en": "The Multitude of Common People",
            "explanationZh": "中国古代对天下广大黎民百姓的慈悲通称，展现出大国国民胸怀苍生、心系天下的宏阔精神情怀。",
            "explanationEn": "Classical term denoting the vast multitude of common people, reflecting the expansive moral compassion intrinsic to Chinese consciousness."
        },
        {
            "word": "归结性概念",
            "pinyin": "guī jié xìng gài niàn",
            "en": "Ultimate Teleological Concept",
            "explanationZh": "指整个文化思想体系最终收拢、安歇并达到完满境界的核心概念，如儒家之“止于至善”。",
            "explanationEn": "The culminating, foundational concept toward which an entire civilizational philosophy converges and finds ultimate resolution."
        }
    ]
}

# Assemble group 4 lessons
lesson_09_obj = assemble_lesson(
    "09", "想象中的阴谋：为文化做减法",
    "lessons/09_想象中的阴谋：为文化做减法",
    lesson_09_paras,
    "lessons/09_想象中的阴谋：为文化做减法/whisper_segments.json",
    summary_09, initial_start=30.0, final_cutoff=854.0
)

lesson_10_obj = assemble_lesson(
    "10", "淡化竞争：以德作为旗帜",
    "lessons/10_淡化竞争：以德作为旗帜",
    lesson_10_paras,
    "lessons/10_淡化竞争：以德作为旗帜/whisper_segments.json",
    summary_10, initial_start=30.4, final_cutoff=876.8
)

lesson_10_01_obj = assemble_lesson(
    "10-01", "厚德载物：一个了不起的文化选择",
    "lessons/10-01_厚德载物：一个了不起的文化选择",
    lesson_10_01_paras,
    "lessons/10-01_厚德载物：一个了不起的文化选择/whisper_segments.json",
    summary_10_01, initial_start=30.0, final_cutoff=719.0
)

group4_lessons = [lesson_09_obj, lesson_10_obj, lesson_10_01_obj]
with open("group4_processed.json", "w", encoding="utf-8") as f:
    json.dump(group4_lessons, f, ensure_ascii=False, indent=2)

print("Group 4 successfully assembled and saved to group4_processed.json.")
