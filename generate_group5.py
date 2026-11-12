# -*- coding: utf-8 -*-
import json
import os
from build_lesson_processor import assemble_lesson

# ==========================================
# LESSON 10-02: 两种成功：中国文化的思维重点
# ==========================================
lesson_10_02_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们继续开课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our course."),
    # 1: P2
    ("上次我正在讲中国文化长寿的第六个原因，叫淡化竞争。我们低头一想，我想好多朋友可能都会想到，我们身边的竞争还是蛮多的。那么在这个问题上，怎么来说中国文化是淡化竞争的呢？在官场里边有恶性竞争，在生意场里边有恶性竞争，在名誉场里边有恶性竞争，确实如此。",
     "In our previous lecture, I explored the sixth secret of longevity: de-emphasizing competition. Many of you might ponder: 'We see cutthroat competition all around us in officialdom, business, and vanity.' Indeed, such rivalries exist."),
    # 2: P3
    ("但是在多数情况下，多数中国人实在是不太在乎竞争，所以不管怎么样，最后都会回到大多数。这里我必须要给大家讲一讲一个非常麻烦的概念，叫成功。很多很多年轻人经常会叫我题字，或者叫我给他们写几个字，他们最希望我写的就是祝你成功，或者走向成功。我几乎一次也没有写过，我非常吝啬这两个字。",
     "Yet throughout history, the vast demographic majority of Chinese genuinely disdained cutthroat competition. Here, we must confront an overused modern buzzword: 'Success.' Young students frequently ask me for calligraphic inscriptions wishing them 'Success' or 'Marching Toward Success.' I have almost never written those words; I am exceedingly sparing with that term."),
    # 3: P4
    ("为什么你不写成功呢？有的人说你自己很成功，是不是把成功的秘诀埋下来了？不是。我个人觉得，现在中国社会最大的麻烦或者最大的心理障碍，就是把成功理解错了。成功有两个截然不同的概念，这两个截然不同的概念在我们的社会生活当中，老是被混淆。",
     "Why do I refuse? Not because I hoard some esoteric secret of achievement, but because modern society has fallen victim to a toxic psychological distortion of success. In reality, two fundamentally opposed definitions of 'success' are constantly conflated in social life."),
    # 4: P5
    ("第一个概念是把事情做成功，这是第一个概念。第二个概念是把别人比下去。我所主张的成功或者我所点头的成功，是第一个成功，就是把事情做成功。这也是中国文化所赞许的成功。但是现在我们社会上所流行的、大家天天在追求的、在争夺的成功，是第二个成功，就是把别人比下去。",
     "The first definition is accomplishing a meaningful undertaking—completing a task well. The second definition is defeating and surpassing other people in a zero-sum contest. The only success I endorse, and the only one celebrated by genuine Chinese culture, is the first: bringing worthy tasks to fruition. Tragically, the feverish success pursued in today's rat-race is the second: tearing down and humiliating others to get ahead."),
    # 5: P6
    ("把别人比下去的心理有各种各样，在权位上把别人比下去，在财富上把别人比下去，在名誉上把别人比下去。在这个问题上，中国人有的把它当做成功，其实是违背了中国文化的基本精神，也是我们现在好多人心理疾病的一个重要的根源。中国传统文化认为，把别人比下去这件事情本身，在任何一个领域都是毫无价值的。",
     "This destructive compulsion to outshine others manifests in status, wealth, and vanity. Mistaking this for success violates the core spirit of Chinese culture and serves as the psychological fountainhead of modern anxiety. Classical Chinese wisdom has always recognized that outcompeting others in these superficial realms is entirely devoid of lasting value."),
    # Heading: 乏味的官位
    ("乏味的官位", "The Hollow Vanity of Officialdom", True),
    # 6: P7
    ("譬如对于官位，可能中国社会有很长时间的对于做官的某种崇拜心理，但自己真的去谋求官位，一步步上去的这种人物，数字并不太多。特别是那些大文豪，不仅自己不愿做官，而且留下了大量调侃官场、讽刺官场的名篇名句。如果真正去看那些官场中人的生活，其实是极其乏味的。",
     "Take political rank: while feudal society exhibited bureaucratic careerism, genuine cultural masters almost invariably disdained official posts, leaving behind countless masterpieces lampooning bureaucratic vanity. The daily existence of career bureaucrats is actually intensely tedious."),
    # 7: P8
    ("我看到多少退休的官员，天天在苦恼的就是下属对自己的变脸。其实我比较了解，不是变脸。下属他要工作，新的领导来了，布置了工作，他当然必须把精力放到新领导那儿去，怎么可能天天围着一个退休的人转呢？但是退下来的官员就会觉得人情冷暖，世态炎凉，天天长吁短叹。",
     "I have observed numerous retired officials consumed with bitterness over former subordinates 'turning their backs.' Yet it is natural: subordinates must attend to active duties assigned by incoming leaders; how could they orbit around a retiree? Yet former officials languish in grievance, lamenting the fickleness of worldly favor."),
    # 8: P9
    ("权位不是一件非常好的事情，这一点我一定要劝劝大家。它有很多承担，有很多牺牲，这一点让我们很感动。但是整体说来，它不是衡量人生价值的核心指标。我有一个好朋友，也是一个很高职位的官员，退下来以后天天很郁闷。",
     "Official status is no royal road to happiness. While public service demands sacrifices that merit respect, worldly rank is never a true measure of human value. A close friend who retired from high office spent his post-career years in deep depression."),
    # 9: P10
    ("他跟我讲，他天天在写回忆录，已经写了三年了，退休以后在写回忆录，已经写了三年了。他太太告诉我，他是一边翻着我的书，一边在写自己的回忆录。翻我的书，看到我走到世界各地，那么潇洒，那么自由；而他自己写来写去，全是在哪个会议室里边开会，几点钟念了讲话稿，第二天又到了哪个会场，乏味透顶。",
     "He spent three years drafting memoirs. His wife confided that he kept my travelogues beside him: while he read of my untrammeled journeys exploring world civilizations, his own draft was an endless list of dreary conference rooms, boilerplate speeches, and bureaucratic itineraries—hollow to the core."),
    # 10: P11
    ("理由何在呢？我说我们为大家付出的这个程序，结果不错，但是这个程序本身很乏味。你在回忆录里能写什么呢？你没有打过仗，你没有做过特别壮烈的牺牲，只是天天开会、公文流转。如果把这个当成成功来炫耀，那真是太可怜了。",
     "Bureaucratic routine serves administrative ends, but its internal mechanics are utterly dry. If you never fought historic battles or made dramatic sacrifices, chronicling endless meetings and paperwork as worldly triumph is truly pathetic."),
    # Heading: 财富和名声
    ("财富和名声", "The Illusions of Wealth and Fame", True),
    # 11: P12
    ("至于财富也是一样，中国人都非常明白，它成为好多抢劫、觊觎、期待的对象。而且你看好多有大财富的人，他们年纪还比较轻，但是我看他们的面容，那种焦虑、那种疲惫、那种防范，让人看了心里发酸。他们要防范商业对手，要防范内部的背叛，甚至要防范亲友的算计，他们哪里有什么快乐可言呢？",
     "The same holds true for wealth. Amassing immense fortunes makes one a magnet for predatory envy. Young tycoons I meet wear haggard faces etched with chronic anxiety, suspicion, and exhaustion: guarding against competitors, internal betrayals, and even conniving kin, they know very little genuine joy."),
    # 12: P13
    ("至于名声更是如此了。我专门写过一篇文章讲名声，天底下有多少人后来得到了自己所盼望的名声。不过在名声和它的现实之间，如果产生了一点点落差，你就会被名声所绑架。你天天要维护那个虚妄的光环，别人一句话、一个眼神，就能让你整夜睡不着觉。这种被名声奴役的生活，难道叫成功吗？",
     "Worldly fame is even more tyrannical. Once celebrity is attained, the slightest divergence between public illusion and private reality enslaves you. To maintain an artificial pedestal, an offhand remark or cold glance keeps you awake in terror all night. Can being enslaved by fame ever be deemed success?"),
    # 13: P14
    ("你看，这样的几个特点，说明了要把别人比下去的成功非常没有价值。所以我相信我们今天听课的人，我并不是在做心理的疏解，我只是用中国传统文化的最高思维来告诉大家，不要上当。中国文化之所以能够长寿，就是因为从老子、庄子到陶渊明、苏东坡，他们全都在嘲笑这种把别人比下去的所谓成功。",
     "These realities expose the complete worthlessness of defeating others. I am not offering cheap therapy; I am communicating the supreme wisdom of Chinese philosophy: do not be deceived! Chinese culture endured precisely because masters from Laozi, Zhuangzi, to Tao Yuanming and Su Dongpo laughed at this hollow vanity."),
    # 14: P15
    ("比如老子说的“祸兮福所依，福兮祸所伏”，就是说我们的祸和福是紧紧地依靠在一起的。老子又说，祸莫大于不知足。只要你去竞争的那个平台，只要你去争那个把别人比下去的位置，你立刻就掉进了“不知足”的深渊，你就必然迎来灾祸。这不是封建迷信，这是颠扑不破的生命辩证法。",
     "Laozi warned: 'Misfortune leans upon fortune; fortune slumbers beneath calamity,' and 'No disaster exceeds discontent.' The moment you step into the arena of zero-sum rivalry, you plunge into the abyss of insatiability and court ruin. This is the unyielding dialectic of existence."),
    # 15: P16
    ("这样的例子可以很多很多，这证明中国第一流的哲学家、思想家、文人、诗人，他们在这个问题上取得了一致。我几乎没有在我们中国古代优秀的文人里边，看到哪一个人是在歌颂“把别人比下去”的。他们歌颂的是什么？歌颂的是躬耕南野，歌颂的是明月清泉，歌颂的是围炉夜话，歌颂的是与邻里的安详交往。",
     "Ancient China's greatest thinkers formed an unbroken consensus: not a single master celebrated outshining rivals. Instead, they extolled plowing southern fields, listening to mountain streams under the moon, intimate conversations by a hearth, and gentle neighborly harmony."),
    # 16: P17
    ("有一些不太重要的思维硬块也存在，就是我讲到的“追求输赢成败”也存在，但是它真正的文化重点是在淡化竞争。这个问题我下次还要继续给大家讲，我们要看看中国古代最了不起的那些智者，他们是怎么从这种恶性竞争当中脱身出来，去寻找另外一种生命的安顿的。",
     "While historical sediments of power-seeking existed, the genuine spinal cord of Chinese culture remained the de-escalation of rivalry. In our subsequent lectures, we will examine how the greatest minds liberated themselves from cutthroat games to secure profound spiritual sanctuary.")
]

summary_10_02 = {
    "gistZh": "余秋雨先生尖锐剖析了现代社会对“成功”概念的严重畸变，鲜明提出两种截然相反的成功观：一是“把事情做成功”（建设性成功），二是“把别人比下去”（零和竞争）。讲座指出，中国传统文化始终推崇完成事业与人格修养，而历代大智者对在官位、财富、名声上碾压他人的虚荣嗤之以鼻。从老子“祸福相依”到陶渊明归园田居，中国文化的精神高地永远属于淡化竞争、躬耕自乐与守常安宁。",
    "gistEn": "Professor Yu Qiuyu dissects the modern distortion of 'success,' drawing a sharp distinction between two antithetical definitions: accomplishing meaningful work (constructive success) versus outperforming and humiliating others in zero-sum contests. Drawing on centuries of literary and philosophical wisdom, Yu reveals that classical Chinese civilization celebrated creative achievement while ridiculing bureaucratic climbing, speculative wealth, and vanity. From Laozi's dialectic of fortune and calamity to Tao Yuanming's pastoral retirement, the true crown of Chinese culture rests in de-emphasizing competition and cherishing inner peace.",
    "highlights": [
        "两种成功的根本分野：中国文化赞许“把事情做成功”的踏实创造，坚决摒弃“把别人比下去”的零和内耗与心理畸变。",
        "官场、财富与名声的幻象：官位程序乏味、富豪终日防范、名声异化为奴役枷锁，追逐碾压他人的所谓成就终将招致空虚与灾祸。",
        "老子生命辩证法的告诫：“祸莫大于不知足”，踏入零和博弈的角斗场即陷入欲望深渊，动摇生命的根本安宁。",
        "历代文人智者的共同选择：从庄子、陶渊明到苏东坡，中华第一流哲人无一歌颂击败对手，皆在田园自然与质朴交往中安顿灵魂。"
    ],
    "vocabulary": [
        {
            "word": "两种成功",
            "pinyin": "liǎng zhǒng chéng gōng",
            "en": "Two Definitions of Success",
            "explanationZh": "余秋雨提出的核心概念：区分将事情做成的建设性成就与将他人比下去的排他性虚荣。",
            "explanationEn": "Yu Qiuyu's critical distinction: constructive accomplishment vs. zero-sum superiority over rivals."
        },
        {
            "word": "把别人比下去",
            "pinyin": "bǎ bié rén bǐ xià qù",
            "en": "Outshining/Vanquishing Rivals",
            "explanationZh": "一种以击败、贬损他人为满足的病态竞争心理，是现代人精神焦虑的主要根源。",
            "explanationEn": "A zero-sum psychological compulsion that defines self-worth entirely through dominating and humiliating others."
        },
        {
            "word": "祸福相依",
            "pinyin": "huò fú xiāng yī",
            "en": "Interdependence of Fortune and Calamity",
            "explanationZh": "《老子》辩证法名句，警示福祸转化无常，切勿因暂时胜势而得意忘形。",
            "explanationEn": "Laozi's classical dialectic warning that apparent good fortune and hidden disaster constantly generate one another."
        },
        {
            "word": "不知足",
            "pinyin": "bù zhī zú",
            "en": "Insatiability / Lack of Contentment",
            "explanationZh": "老子指出的最大灾祸之源，指永无止境的权力、财富与胜负贪欲对人性的噬蚀。",
            "explanationEn": "Inordinate greed identified by Laozi as the supreme hazard that destroys human peace and stability."
        },
        {
            "word": "名声绑架",
            "pinyin": "míng shēng bǎng jià",
            "en": "Hostage to Worldly Fame",
            "explanationZh": "过度在意他人评价与社会声名，导致言行受制于虚妄光环的心理异化状态。",
            "explanationEn": "Psychological alienation where one becomes an anxious slave to external applause and public reputation."
        },
        {
            "word": "躬耕南野",
            "pinyin": "gōng gēng nán yě",
            "en": "Plowing Fields in the Countryside",
            "explanationZh": "典出陶渊明诗作，代表中国文人主动从功名角逐脱身、回归自然天地的淡泊风范。",
            "explanationEn": "Classical literary ideal drawn from Tao Yuanming, symbolizing voluntary withdrawal from power politics to cultivate pastoral contentment."
        },
        {
            "word": "围炉夜话",
            "pinyin": "wéi lú yè huà",
            "en": "Intimate Hearthside Evening Conversations",
            "explanationZh": "平民社会中最温馨闲适的生活场景，象征超越名利争夺的真挚人情与心灵安宁。",
            "explanationEn": "A timeless symbol of domestic warmth and genuine human fellowship far removed from worldly rivalry."
        },
        {
            "word": "精神安顿",
            "pinyin": "jīng shén ān dùn",
            "en": "Spiritual Sanctuary and Settledness",
            "explanationZh": "心灵摆脱名缰利锁后获得的终极平静，是中国传统哲人终生探求的人格归宿。",
            "explanationEn": "The profound inner tranquility and spiritual grounding attained once the soul is freed from status anxiety."
        }
    ]
}

# ==========================================
# LESSON 10-03: 善良、健康、快乐：回归守常的平民生态
# ==========================================
lesson_10_03_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们继续开课。",
     "Hello everyone, I am Yu Qiuyu. Today, we continue our course."),
    # 1: P2
    ("我们现在的课程已经进入到了一个非常特殊的阶段，这个阶段就是在中国文化长寿的原因里边，找到我们每一个中国人心头的秘密。现在讲到第六个秘密，就是淡化竞争。淡化竞争我已经讲了好几次了，但是这个问题太重要了，实实在在地关切到我们生活当中每一个人的心理状态，所以我还是要多讲几句。",
     "Our course has reached a profound stage: uncovering within the secrets of civilizational longevity the innermost psychological truths of every Chinese person. I have discussed our sixth secret—de-emphasizing competition—several times, but because it touches everyday emotional well-being so directly, I must elaborate further."),
    # 2: P3
    ("大家记得吗？我昨天讲到中国古代很多的哲学家、思想家、文人、诗人，他们所有的人生归结的描写都放在淡化竞争上。这不是他们装模作样，他们没有理由装模作样，他们一个人在写，一个人在抒情，没有任何表演意识，他们真正地表达了中国文化终点性的一种追求。对这一点，我很想来说一说我自己的感受，来说明这种把别人比下去的竞争是多么无聊，而淡化竞争怎么会在中国的生活当中如此的普及，这也等于是给年轻的朋友讲一讲我们的历史了。",
     "Recall that classical thinkers unreservedly placed their life's spiritual culmination in detaching from rivalry. This was no hypocritical posture: writing in solitude without theatrical pretense, they expressed the ultimate aspiration of Chinese culture. I wish to share personal experiences demonstrating how pointless zero-sum competition is, and how de-emphasizing competition became the natural bedrock of grassroots Chinese life."),
    # Heading: 正教授和老大爷
    ("正教授和老大爷", "The Full Professor and the Gatekeeper", True),
    # 3: P4
    ("大家都知道，我在30年前做了当时中国大陆最年轻的高校校长，这个高校就是出现过很多非常著名的演员的上海戏剧学院。我在做院长的时候，学院的情况非常好，但是我制定了很多非常新的策略，这使得大家有一点跟不上了。",
     "Thirty years ago, I became the youngest university president in mainland China, heading the Shanghai Theatre Academy—an institution famed for nurturing illustrious artists. While the academy flourished, I introduced strict reforms that tested existing habits."),
    # 4: P5
    ("比如我们在评职称或者评教授、副教授的时候，我们非常严格。我记得每一次只要评教授，总会在我的办公桌上出现很多很多控告信，都是几个副教授控告另外一个副教授，有各种各样的问题，学术论文的来源有问题，和女学生关系不正常，或者曾经讲过几句不正确的话呀等等，这样的信有很多。",
     "During professorial tenure evaluations, my desk was invariably flooded with accusatory letters: associate professors relentlessly denounced rivals, citing alleged plagiarism, inappropriate relationships, or political misstatements."),
    # 5: P6
    ("仔细调查一下往往会发现，其实最有可能成为教授竞争对手的那几个副教授互相都在写，他们一个也不漏，他们不会两个人合起来对付两个人。如果有四个竞争对手的话，他肯定是一个人把另外三个人全部告倒，只不过都是用信，有的信是署名的，有的是匿名信。我对这个现象呢非常的感兴趣。",
     "Upon investigation, it emerged that all candidates engaged in circular warfare: if four associate professors competed, each wrote poison-pen letters targeting the other three—some signed, others anonymous. The mutual sabotage was total."),
    # 6: P7
    ("平心而论，他们有写信给院长的权力。我一开始就觉得写信是不好的，但问题是我们也不能因为写信来取消他们评教授的权利。因为他们写的信很可能是真实的，所以我就把它们搁在一边了。我告诉大家，我们不理会这些信，除非你有太大的事情，你可以报警，否则不予理会这些信，我们还是看他的学术成就。评、评、评，终于评出来了。",
     "While they had the right to petition, petty malice should never hijack institutional decisions. Setting the venomous letters aside, I instructed our committee to disregard unsubstantiated smears and evaluate rigorous academic merit alone. Finally, the evaluation concluded."),
    # 7: P8
    ("好，有一个60岁的副教授终于评成了教授。胜败的关系是这样，就是在他的教研室里边，另外三个副教授就成了他的敌人，而他也每时每刻防范着他们。那三个副教授都有自己的学生，学生也可能成了讲师、助教。结果，评上教授的这位60岁的人成了孤家寡人。他几乎不愿意回到教研室，他匆匆忙忙地来到了教室，教完课以后就离开。有的时候中间有很长时间的休息，有的时候中间休息十分钟，有的时候休息20分钟，20分钟到哪去呢？",
     "A sixty-year-old scholar finally won the full professorship. Yet the aftermath was grim: his three department colleagues became bitter enemies against whom he lived in constant paranoia. Isolated and ostracized, the new professor dreaded his own department. During lecture breaks, where could he seek shelter?"),
    # 8: P9
    ("他一般会到我们学院的门房里边去，冬天那儿有个火炉，有个老大爷。这个门房老大爷和他一样也是60岁，文化程度不高，什么职称也没有，工资也比较低。但是，这个门房老大爷太可爱了，他永远开心，他的门房里边总是挤满了各种各样的人。",
     "He invariably took refuge in the campus gatehouse by a warm coal stove tended by our elderly gatekeeper. Also sixty, with humble education and a modest salary, this gatekeeper possessed boundless cheer: his little room was always packed with people seeking warmth and laughter."),
    # 9: P10
    ("我记得在“文革”的时候，我还非常年轻，这个门房老大爷天天站在门口。今天学校里边可能又斗争了，造反派又在斗争哪一个官员了，或者造反派又在批判哪个老师了。官员和老师晚上离开学院回家的时候，总是满脸沮丧，但是这个老大爷听到消息以后总是站在门口，非常快乐地对官员讲，处长你要保重身体啊，你现在样子还挺好，好好地锻炼吧。或者给一个受委屈的老师讲，我最喜欢在做卫生工作的时候，偷偷地听你的课了，你真棒等等。",
     "During the turmoil of the Cultural Revolution, whenever humiliated officials or attacked teachers walked out brokenhearted, this gatekeeper stood at the gate offering radiant solace: 'Director, take care of your health, you look strong!' or telling a slandered scholar: 'While sweeping the halls, I secretly listen to your lectures—you are magnificent!'"),
    # 10: P11
    ("所以经常会出现这个情景，你满脸沮丧地出校门，但遇到这个当时还不是老大爷，而是个门房的工作人员以后，所有的人都开心了。第二天天还没亮呢，他又站在那儿，给大家分信、给大家打水，看到每一个进来的人，他不管职位高低，哪怕是个炊事员，哪怕是保洁的，哪怕是很有名的大艺术家，他都笑脸相迎，热气腾腾地递上一杯热水。几十年如一日，整个学校里边，没有一个人不称赞他。",
     "No matter how devastated one felt leaving campus, encountering this warmhearted man brought instant comfort. Before dawn, he sorted mail, fetched boiling water, and greeted everyone—from celebrity artists to kitchen cooks—with genuine smiles and piping hot tea. For decades, the entire academy revered him."),
    # Heading: 回归平民生态
    ("回归平民生态", "Returning to Grassroots Everyday Sanity", True),
    # 11: P12
    ("所以，这个门房老大爷和那个没地方可去的正教授相比，哪个人的日子过得更好一点？表面上那个正教授是大大的成功了，而这个门房老大爷一辈子没评上任何职称。但是从生命的幸福指数来说，门房老大爷不知比那个正教授高出多少倍！正教授活在防范、嫉恨与孤立中，而门房老大爷活在众人的爱戴、感恩与笑声中。",
     "Comparing this full professor with the gatekeeper, whose life was truly better? In conventional metrics, the professor was an exalted success while the gatekeeper held no title. Yet on the ledger of human happiness, the gatekeeper was infinitely wealthier: one lived in suspicious isolation, while the other lived bathed in love, laughter, and gratitude."),
    # 12: P13
    ("大家知道，一个学校的校长连名教授去世，他也不见得一定要到追悼会去，但是我是认真地出席了他的追悼会，并且在追悼会致悼词的时候，我说了这么一句话：我说我们学院失去了一个最伟大的人格支柱。全场起立鼓掌，泪流满面。因为在大家心目当中，这个门房老大爷，才是真正践行了中国文化最高美德的人。",
     "When this humble gatekeeper passed away, I attended his memorial service as university president and delivered the eulogy: 'Our academy has lost its greatest moral pillar.' The entire hall rose in tearful ovation: in everyone's hearts, this unassuming man embodied the supreme virtues of Chinese culture."),
    # 13: P14
    ("大家现在也就可以理解我所说的成功和不成功的区别，“要把别人比下去”的这种成功我们不要。那个门房老大爷他把事情做好了，他把门看好了，把炉火生旺了，把所有人的心灵安慰好了，他才是真正的成功。这是平民生态的伟大胜利，也是中国文化数千年赖以生生不息的根基。",
     "Now you understand why I reject the hollow vanity of outshining rivals. The gatekeeper succeeded magnificently: guarding the gate, stoking the fire, and consoling wounded souls. This is the triumph of grassroots sanity, the bedrock upon which Chinese civilization thrived across millennia."),
    # 14: P15
    ("中国有一个出版家叫龚曙光先生，我想好多了解出版界的人都应该知道他。他写了一本散文集，回忆自己很年轻的时候在小镇里边的生活，那本书里边写到好多小镇上极其普通的人物，写得非常生动感人。其中有一段话，我读了以后印象极其深刻。",
     "The distinguished publisher Gong Shuguang published a moving collection of essays recalling ordinary townspeople from his youth. One passage left an indelible impression upon me:"),
    # 15: P16
    ("小镇是守常的力量。春秋代序，守四时农事之常；甲子轮回，守生老病死之常。不以丰盈而得意，不以亏损而颓唐。人生的酸甜苦辣，都被小镇悠悠的岁月慢慢地消化掉了。大家守着善良，守着本分，守着日出而作、日落而息的节奏，这就是中国大地上最普遍的平民生态。",
     "'Small towns are the anchors of constancy (*shouchang*). Through seasonal cycles, they preserve agricultural rhythms; through sixty-year cycles, they accept life, aging, and death. Never arrogant in abundance, nor despondent in scarcity, life's fortunes are absorbed by the gentle flow of time. Safeguarding goodness and duty from dawn to dusk, this is China's universal grassroots ecology.'"),
    # 16: P17
    ("这是龚曙光先生所写的一段话，我不能不有点感慨了，我也是从小镇出来的人。这种生态，我后来在汶川大地震的时候，在灾民的心中，我也一次次地看到。面对家园被毁、亲人离散的滔天巨祸，那些普通老百姓在废墟上互相递上一碗热粥，互相拍拍肩膀，没有号啕大哭，没有怨天尤人，而是默默地收拾残砖破瓦，准备重新生活。这种力量，就是守常的力量，就是平民生态的力量。",
     "Coming from a small town myself, I witnessed this same profound resilience during the devastating Wenchuan earthquake: amidst shattered ruins, common folk shared warm porridge, patted shoulders in silent solidarity, and rebuilt without theatrical despair. This is the unshakeable power of constancy."),
    # 17: P18
    ("这样的一种生活，我要告诉大家的是，这其实是中国民间长期以来的最正常的生活。我们可以富裕，我们可以发达，但最终控制我们灵魂的，永远是这种平民生态。在这个生态当中，没有把别人比下去的狂躁，只有守住善良、守住健康、守住快乐的踏实。",
     "This calm constancy has always been the truest heartbeat of Chinese civilization. We may build towering cities, but the bedrock of our soul remains this grassroots peace: no frantic urge to humiliate rivals, only a steadfast commitment to goodness, health, and everyday happiness."),
    # 18: P19
    ("我们如果为了打引号的、没有标准的、没有终点的所谓成功，把巨大的生命消耗在无聊的期盼中，这恰恰和中华文化的基本思路是无关的。大家要记住，生命的核心指标其实非常朴素：第一是善良，第二是健康，第三是快乐。只要拥有了这三条，你的人生就是最高境界的成功。",
     "Squandering life chasing arbitrary, endless worldly benchmarks runs counter to Chinese philosophical genius. The core metrics of human existence are elemental: Goodness, Health, and Happiness. Possess these three, and your life embodies the highest triumph."),
    # 19: P20
    ("谢谢大家。",
     "Thank you all.")
]

summary_10_03 = {
    "gistZh": "余秋雨先生以亲身经历的生动故事，深刻揭示了中华文化长寿秘密在平民生态中的生动体现。讲座通过对比上海戏剧学院某位通过恶性举报胜出却孤立无援的“正教授”，与那位几十年如一日温暖抚慰人心、深受全校爱戴的“门房老大爷”，击碎了“把别人比下去”的虚妄成功观。结合龚曙光对小镇“守常”力量的抒写与汶川废墟上的平民互助，余先生确立了中国文化的真正生命支柱：回归善良、健康与快乐，在守常从容中安顿永恒人生。",
    "gistEn": "Through evocative real-life memoirs, Professor Yu Qiuyu illustrates how civilizational longevity manifests in the quiet dignity of grassroots Chinese life. He contrasts a university professor who attained academic rank through destructive rivalry only to end up isolated and paranoid, with an uncredentialed campus gatekeeper who radiated boundless warmth and became the beloved moral pillar of the academy. Citing Gong Shuguang's reflections on the 'power of constancy' (*shouchang*) in small towns and the selfless solidarity observed amidst the Wenchuan earthquake ruins, Yu reaffirms the authentic Chinese definition of a successful life: goodness, health, and joy rooted in peaceful daily living.",
    "highlights": [
        "正教授与门房老大爷的启示：通过恶性竞争踩倒同侪换来的名位带来的是无休止的防范与孤独，而以善良温暖他人的门房老大爷却拥有崇高的幸福与人格尊严。",
        "平民生态的守常伟力：借由作家龚曙光对江南小镇的描写，阐明中华民族生生不息的核心在于顺应四时、守常知足的平民生存智慧。",
        "废墟上的华夏韧性：余秋雨深情回忆汶川大地震废墟上平民互助的感人场景，指出不怨天尤人、默默重建家园的坚韧正是平民生态的最高展现。",
        "人生三大朴素指标：破除虚幻浮躁的世俗追逐，将“善良、健康、快乐”确立为衡量人生价值与文化长青的至高标准。"
    ],
    "vocabulary": [
        {
            "word": "平民生态",
            "pinyin": "píng mín shēng tài",
            "en": "Grassroots Ecological Living",
            "explanationZh": "广大民间社会自然形成的风俗、人情与生活方式，是中国文化最深厚稳定的生命土壤。",
            "explanationEn": "The natural fabric, everyday values, and customs of ordinary folk that constitute the enduring bedrock of Chinese civilization."
        },
        {
            "word": "守常",
            "pinyin": "shǒu cháng",
            "en": "Preserving Constancy / Living in Accordance with Nature",
            "explanationZh": "坚守自然节律、人伦常道与朴素本分，在时代波澜面前保持从容沉静的生活定力。",
            "explanationEn": "Adhering to natural cycles, ethical constancy, and modest contentment amidst shifting historical upheavals."
        },
        {
            "word": "门房老大爷",
            "pinyin": "mén fáng lǎo dà yé",
            "en": "The Campus Gatekeeper",
            "explanationZh": "余秋雨散文中的典型人物，虽无显赫文凭与官阶，却以真挚仁爱成为抚慰众人心灵的人格支柱。",
            "explanationEn": "An iconic figure in Yu Qiuyu's memoirs whose selflessness and radiant cheer made him a true moral pillar of the academy."
        },
        {
            "word": "恶性竞争",
            "pinyin": "è xìng jìng zhēng",
            "en": "Vicious Destructive Rivalry",
            "explanationZh": "以抹黑、倾轧、踩倒对手为手段的病态角逐，往往导致交战双方人际断裂、两败俱伤。",
            "explanationEn": "A toxic mode of competition focused on smearing and subjugating rivals, leaving all participants psychologically damaged."
        },
        {
            "word": "春秋代序",
            "pinyin": "chūn qiū dài xù",
            "en": "Alternation of Spring and Autumn",
            "explanationZh": "岁月四时依序交替流转，象征大自然不可抗拒的生命法则与守常节律。",
            "explanationEn": "The natural succession of seasons, reflecting the eternal cosmic rhythms of agricultural and domestic life."
        },
        {
            "word": "甲子轮回",
            "pinyin": "jiǎ zǐ lún huí",
            "en": "The Sixty-Year Calendrical Cycle",
            "explanationZh": "中国传统干支纪年的六十年循环，借指人生与历史生老病死的从容更迭。",
            "explanationEn": "The traditional Chinese sexagenary cycle, symbolizing the rhythmic recurrence of generational life and history."
        },
        {
            "word": "龚曙光",
            "pinyin": "gōng shǔ guāng",
            "en": "Gong Shuguang",
            "explanationZh": "当代著名出版家与散文家，其作品生动描摹了中国南方小镇深厚的平民生存哲学与守常精神。",
            "explanationEn": "Renowned contemporary publisher and essayist whose memoirs capture the serene wisdom of everyday Chinese townspeople."
        },
        {
            "word": "朴素指标",
            "pinyin": "pǔ sù zhǐ biāo",
            "en": "Elemental Metrics of Well-Being",
            "explanationZh": "衡量人生成功的最基本真谛：善良的心地、健康的体魄与快乐的精神境界。",
            "explanationEn": "The elemental standards of a genuinely fulfilled life: moral goodness, physical vitality, and authentic joy."
        }
    ]
}

# ==========================================
# LESSON 10-04: 归去来兮：开辟你的精神空间
# ==========================================
lesson_10_04_paras = [
    # 0: P1
    ("大家好，我是余秋雨。我们快要结束这一个段落了，就是中国文化的一个特点叫淡化竞争。古代的名人和当代的文人，他们所写的文章当中，经常有大量的内容在抒发着一种超越竞争的情怀。但是我知道，在现实生活当中要做到这一点是多么困难。",
     "Hello everyone, I am Yu Qiuyu. We are drawing toward the conclusion of our unit on de-emphasizing competition. Classical sages and modern writers constantly expressed ideals transcending rivalry, yet I know how formidable putting this into practice can be in daily life."),
    # 1: P2
    ("我相信我们在听课的朋友，你们一定会遇到很多很多麻烦，遇到麻烦的时候，你们一定会觉得你讲是这么讲，实际的东西比我们想的痛苦多了，复杂的多了，我完全理解。因为我们生活在一个由各种各样的利益关系交织成的社会网络当中，我们经常会被裹挟进去，身不由己。",
     "Many listeners might reflect: 'That sounds sublime in theory, but reality is vastly more painful and entangled.' I understand completely: living within complex societal webs of vested interest, we are easily swept along against our will."),
    # 2: P3
    ("大家想想我们在大学的宿舍里边，晚上睡觉的时候可能几个同宿舍住在一起的朋友，由于一些具体的问题产生了口舌之争，有的时候争得不可开交，甚至于几十年以后聚会的时候，还在为当年的那几句话耿耿于怀。你看，仅仅是宿舍里边的几句口角，就能在人心里边留下那么深的伤痕，更何况我们在社会上遇到的那些名利争夺呢？",
     "Think of college dormitories: roommates quarreling over trivial matters, holding grudges even decades later at reunions. If petty dorm spats leave such scars, how much deeper do professional rivalries cut?"),
    # 3: P4
    ("我们把这件事情扩大以后，我们生活当中也是这样，我们要看穿这一点。 你看《红楼梦》里的《好了歌》，还有《三国演义》开头的那首词，“滚滚长江东逝水，浪花淘尽英雄。是非成败转头空，青山依旧在，几度夕阳红。”大家看，中国最伟大的文学名著，它的开头和核心，全都是在引导我们从这种狭隘的输赢成败当中彻底超脱出来。",
     "We must see through these illusions. The *Dream of the Red Chamber* opens with the 'Song of All Good Things Ended' (*Hao Le Ge*), and the *Romance of the Three Kingdoms* begins with that immortal lyric: 'The surging Yangtze rolls eastward, its waves washing away all heroes; triumph and defeat turn to void in the blink of an eye; green mountains remain as always, through how many crimson sunsets?' China's supreme masterpieces guide us to transcend the petty quagmire of winning and losing."),
    # Heading: 不计输赢
    ("不计输赢", "Indifference to Winning and Losing", True),
    # 4: P5
    ("我个人有一个体会，比如我为什么年纪也不小了，做了那么多事，走了那么多路，写了那么多书，其实恰恰被人家看成是最成功的地方，全是我当年完全不计输赢、甚至于准备全盘皆输的时候做出来的抉择。我在“文革”灾难最深重的时候，躲到浙江奉化半山腰的一个破庙里边，没有任何资料，靠着一点微弱的油灯，写出了几百万字的《世界戏剧学》。",
     "From my own journey—writing books, traveling widely, and accomplishing diverse endeavors—what onlookers deem most successful emerged from decisions made when I was completely indifferent to winning, prepared even for total failure. During the darkest days of the Cultural Revolution, sheltering in a derelict mountain temple in Fenghua, Zhejiang, with no libraries and only a dim oil lamp, I penned the million-word treatise *World Dramaturgy*."),
    # 5: P6
    ("谁能够想得到这本书在“文革”结束以后马上出版，获得了全国优秀教材一等奖，到现在为止有30年了，还没有其他著作能够替代它。当时我写这本书的时候，根本不知道明天自己是不是还能活着，更谈不上什么版税、稿费、名声、地位，完全没有。我只是觉得，在浩瀚的人类文明面前，我必须留下自己的思考，这就是把事情做成功，而不是把别人比下去。",
     "Remarkably, after the Cultural Revolution, it was published, won the National First-Prize for Outstanding Textbooks, and remains irreplaceable thirty years later. When writing it, I had no certainty of surviving until tomorrow—let alone royalties, fame, or professorships. I simply felt that before human civilization, I must record my deepest insights: accomplishing the work itself, with zero thought of outshining others."),
    # 6: P7
    ("然后大家想想看，我辞职这也是不计输赢的。谁也不知道我能写出一些文章来，谁也不知道我最后能够做什么事，都不知道。但是我觉得当时我要穿越中国文化的百年苦难，去寻找中国文化的千年辉煌，也并没有想到一定要出几本很畅销的书。结果，反而慢慢地就把什么事情都做好了。",
     "My resignation from the university presidency was made with equal disregard for worldly winning. No one could foresee that I would write bestselling books; I merely sought to traverse a century of national suffering to uncover millennia of cultural splendor. Unburdened by calculating success, things fell into place beautifully."),
    # 7: P8
    ("中间也有一些人千方百计让你输，我这点想劝告大家，千方百计让你输，这样的一个力量好像很大，但实际上你真正把握住了，就不可能输掉。如果输了的话，你对输也看穿了。对输也看穿了以后，你人就完全超脱了，你变成了一个真正自由的人，自在的人。",
     "Opponents often conspire to make you lose. That malevolent pressure feels formidable, but if your soul remains grounded, you can never truly be defeated. And if you see through worldly defeat, you attain supreme detachment, becoming genuinely free and untrammeled."),
    # 8: P9
    ("曾经好多人对我有过一点点诬陷，比如我刚才讲到写《世界戏剧学》，有好多人诬陷，说这个人好像在“文革”中写过东西，这一下子好像名声完全破坏了，文革当中写过东西，那一定是很不好的东西吧。但是，我“文革”当中写的东西就是那本《世界戏剧学》。他们再写文章，再写上千篇的文章，也讲不出我写的不好的任何一个字，这本书还不断地在再版。这本我在“文革”当中写的书，还在不断地成为教材。",
     "Critics invented smears, alleging that having written during the Cultural Revolution implied ideological wrongdoing. Yet what I wrote was *World Dramaturgy*. Despite thousands of smear essays, detractors could never point to a single flawed sentence in that book, which continues to be reprinted as a standard textbook."),
    # 9: P10
    ("所以在这个问题上，好像名声上输了，但是你不要辩，一辩以后你就累了。也有好多人说你为什么不出来辩一辩呢？比如当时地震的时候我捐献了几个小学，我也没多讲，花的钱是相当不少了，但是有的人说可能这是诈捐，结果闹了几个月。不要生气，也不要辩论，因为小学的图书馆实实在在的放在那。你不要在乎是不是诈捐，事实是不可能被一些东西所动摇的。如果真的动摇了也无所谓，我可以做别的事情。我这一点比较透彻，我不把名声看得那么重要。",
     "Though superficially damaged, never waste energy debating: arguing merely exhausts you. When I donated libraries to schools after the Sichuan earthquake, detractors fabricated absurd rumors of 'fraudulent donations' that raged online for months. I refused to argue: the brick-and-mortar libraries stood there for children to read. Concrete facts outlast malicious gossip."),
    # 10: P11
    ("有的人看到怎么你也输不了，就在一件事情上让你输一输，就是每隔三个月网站上就有那几个人，成天地说我和我的妻子离婚了，妻子不断地发表离婚声明，声泪俱下，非常非常的痛苦。对这个照理应该生气吧？我和我的妻子也不生气。所以在这个意义上，我们不要去竞争，不要为这个事情耗费精力。",
     "When detractors realized they could not defeat me, they circulated fabricated rumors every few months claiming my wife and I had divorced amidst bitter tears. We laughed it off together. Refusing to enter the arena of rivalry saves your precious life energy."),
    # Heading: 归去来兮
    ("归去来兮", "Return to the Spiritual Homeland", True),
    # 11: P12
    ("无数的事实证明，我如果在任何一点上为了输赢去竞争的话，我的精力将会没完没了地渗透在黑洞当中，一个黑洞接着第二个黑洞，第二个黑洞接着第三个黑洞，结果你就写不出我现在那么多书，走不了我现在走过的那么多路，我也不会成为现在这么一个非常健康的、快乐的人。",
     "Had I squandered energy contesting worldly scores, my vitality would have vanished into black holes. I would never have written the books I wrote, walked the paths I traversed, nor grown into the joyful, healthy person I am today."),
    # 12: P13
    ("所以一个非常重要的告诫是，当任何的诬陷攻击都过来的时候，你当然也可以生气，但千万不要在乎，你一在乎你就提高了它的身价，你让它和你一起成了人们关注的对象，而你很长时间，至少有一两年的时间，就悬在官司里边，你又何苦呢？即使官司赢了，其实你也是输了。疲惫地从法院里边出来，你是胜诉者，我想问你真的是胜诉者吗？你这两年的岁月到哪里去了？你这两年的快乐都到哪里去了？如果这一切都没有的话，意味着你其实也没有赢。",
     "When slandered, do not engage. The moment you react, you elevate the slanderer's profile and embroil yourself in draining lawsuits. Even if you prevail in court, you exit exhausted, having lost two years of creative joy. Have you truly won?"),
    # 13: P14
    ("还有一些作家为了回答人家对自己的不友好的语言，用新的文章来表示自己不会光写这个也能写那个，结果很对不起，你的辉煌的写作生涯就被几个非常提不起来的、我们所说的文痞左右了。你被文痞左右了，那是多么可悲。你好像已经有效地还击了他们，有效还击那么重要吗？",
     "Some authors waste their gifts composing reactive polemics to prove they can write differently, allowing literary hooligans to hijack their artistic destiny. Is scoring a petty counterattack worth poisoning your creative wellspring?"),
    # 14: P15
    ("所以，我们把这些都隔断，安安静静地做我们自己觉得重要的事，重要的事里选自己喜欢的事，在喜欢的事里再选自己力所能及的事。这样的话，快快乐乐地在自己家人的笑声当中，把各种各样的事情做完，门外发生什么都不在乎。",
     "Sever these distractions entirely. Focus quietly on what you deem important; among important things, choose what you love; among what you love, pursue what lies within your power. Working joyfully surrounded by family laughter, outside clamor ceases to matter."),
    # 15: P16
    ("这样的一种心态，就是中国古代的哲学家、思想家、文人、诗人，他们所追求的心态，我在辞职的那一天专门读了陶渊明的《归去来兮辞》这篇文章，来告诉上上下下我辞职的原因，其实陶渊明就开辟了一个非常好的精神空间。归去来兮，我们总得回去，回到哪里？回到我们的精神故乡。此岸说的是田园，这个叫田园之乐，彼岸他说的是桃花源，是他的一个理想境界。在那个理想境界当中过日子，这是多么的快乐，这是一种归去。",
     "This serene detachment was the supreme ideal of ancient philosophers and poets. On the day I resigned, I recited Tao Yuanming's *Return Home* (*Gui Qu Lai Xi Ci*). Tao opened a magnificent spiritual sanctuary: 'Return! Return home!' Return to what? To our true spiritual homeland—the pastoral joys of this shore and the utopian Peach Blossom Spring on the far shore."),
    # 16: P17
    ("陶渊明都那么清晰了，很多很多的思想家都一样清晰了，所以我们不必要背离了中国文化的主脉，在恶性地把别人比下去的竞争当中，耗费我们的生命，耗费我们的善良，耗费我们的友情，耗费我们的一切，这完全没有必要了。所以在这个问题上，我要站在我的立场上喊一声：“归去来兮，回来吧。”",
     "Tao Yuanming mapped the way with crystalline clarity. We must never betray the grand artery of Chinese civilization by squandering life, benevolence, and friendship in malicious rivalry. Standing firmly upon our cultural roots, I call out with all my heart: 'Return! Return to your spiritual home!'"),
    # 17: P18
    ("谢谢。",
     "Thank you.")
]

summary_10_04 = {
    "gistZh": "作为“淡化竞争”大单元的压轴总结，余秋雨先生结合自身历经政治风暴、学术构陷与网络谣言的数十年人生体悟，给所有被世俗竞争困扰的心灵开出了一剂豁达良药。讲座从《红楼梦》《三国演义》的超脱诗境讲起，深情回忆自己在逆境中不计输赢撰写《世界戏剧学》与毅然辞去大学校长的生命抉择。余先生大声呼唤重温陶渊明《归去来兮辞》，拒绝将生命消耗在与宵小之徒的缠斗与官司黑洞中，退回宁静的家庭与田园，在宽广深邃的精神空间中安顿真正的自我。",
    "gistEn": "In this inspiring culmination of the unit on de-emphasizing competition, Professor Yu Qiuyu draws from his own decades of navigating political turbulence, academic smears, and media storms to offer a liberating antidote for souls trapped in modern rivalry. Evoking the transcendent poetry of *Dream of the Red Chamber* and *Romance of the Three Kingdoms*, he recalls writing his landmark *World Dramaturgy* amidst peril without regard for worldly success, as well as his voluntary resignation from high institutional office. Yu passionately invokes Tao Yuanming's *Return Home* (*Gui Qu Lai Xi Ci*), urging listeners never to squander life energy in black holes of litigation and petty polemics, but to return to family, pastoral joy, and the boundless sanctuary of the spirit.",
    "highlights": [
        "名著开卷的超脱密码：《三国演义》“是非成败转头空”与《红楼梦》“好了歌”，共同奠定了中华文学洞穿功名输赢的宏阔精神底色。",
        "不计输赢成就传世之作：余秋雨在“文革”破庙孤灯下撰写《世界戏剧学》与毅然辞去校长职位，印证了放下输赢算计方能成就真正的大事业。",
        "拒绝跌入缠斗的黑洞：面对诽谤与谣言，辩论与诉讼只会让生命精力陷入无休止的内耗；无视宵小、专注文明建设才是最彻底的胜利。",
        "“归去来兮”的精神归宿：重温陶渊明辞官归隐的文化选择，在此岸的田园常乐与彼岸的桃花源理想中，重塑宁静、自在的中国人精神故乡。"
    ],
    "vocabulary": [
        {
            "word": "归去来兮",
            "pinyin": "guī qù lái xī",
            "en": "Return Home! (Gui Qu Lai Xi)",
            "explanationZh": "晋代陶渊明著名辞赋名句，指决然摆脱官场利禄与功名束缚，回归质朴自然与心灵精神家园。",
            "explanationEn": "Iconic phrase from Tao Yuanming's poetic masterpiece, signifying joyful withdrawal from bureaucratic vanity to spiritual authenticity."
        },
        {
            "word": "不计输赢",
            "pinyin": "bù jì shū yíng",
            "en": "Indifference to Winning and Losing",
            "explanationZh": "超越成败得失的达观人生态度，专注于事物本身的创造与价值，而非世俗胜负。",
            "explanationEn": "A philosophical posture of inner detachment from triumph and defeat, channeling energy into creative fulfillment alone."
        },
        {
            "word": "世界戏剧学",
            "pinyin": "shì jiè xì jù xué",
            "en": "*World Dramaturgy*",
            "explanationZh": "余秋雨在文革艰难岁月里撰写的戏剧理论经典巨著，后获全国首届优秀教材一等奖，长销数十年。",
            "explanationEn": "Yu Qiuyu's magnum opus on world dramatic theory, written in secret isolation during the Cultural Revolution and awarded China's highest academic prize."
        },
        {
            "word": "是非成败转头空",
            "pinyin": "shì fēi chéng bài zhuǎn tóu kōng",
            "en": "Triumph and Defeat Turn to Void",
            "explanationZh": "明代杨慎《临江仙》（《三国演义》卷首词）名句，以宏大历史沧桑感劝诫世人超脱一时得失。",
            "explanationEn": "Yang Shen's immortal lyric opening *Romance of the Three Kingdoms*, underscoring the fleeting nature of historical conquest and rivalry."
        },
        {
            "word": "好了歌",
            "pinyin": "hǎo le gē",
            "en": "The 'Song of All Good Things Ended'",
            "explanationZh": "《红楼梦》第一回跛足道人所唱警世名曲，深刻剖析功名、金银、娇妻、儿孙之虚妄执念。",
            "explanationEn": "The prophetic warning chant in *Dream of the Red Chamber* satirizing humanity's tragic infatuation with ephemeral glory and wealth."
        },
        {
            "word": "黑洞效应",
            "pinyin": "hēi dòng xiào yīng",
            "en": "The Black Hole Drain",
            "explanationZh": "余秋雨比喻与小人、谣言和无休止官司纠缠所造成的巨大精神消耗，会吞噬一切宝贵生命与创造力。",
            "explanationEn": "Yu Qiuyu's metaphor for the vortex of endless litigation and polemics that drains away irreplaceable creative vitality."
        },
        {
            "word": "桃花源",
            "pinyin": "táo huā yuán",
            "en": "The Peach Blossom Spring",
            "explanationZh": "陶渊明笔下宁静祥和、与世隔绝、民风淳朴的理想社会，成为后世中国人心灵的精神乌托邦。",
            "explanationEn": "Tao Yuanming's legendary pastoral utopia representing harmonious community and spiritual peace away from earthly corruption."
        },
        {
            "word": "精神故乡",
            "pinyin": "jīng shén gù xiāng",
            "en": "Spiritual Homeland",
            "explanationZh": "心灵摆脱世俗纷扰后获得的终极安顿之所，由家庭温情、良善人格与浩瀚文化记忆所共同筑就。",
            "explanationEn": "The ultimate inner refuge composed of loving domestic warmth, moral goodness, and civilizational memory."
        }
    ]
}

# Assemble group 5 lessons
lesson_10_02_obj = assemble_lesson(
    "10-02", "两种成功：中国文化的思维重点",
    "lessons/10-02_两种成功：中国文化的思维重点",
    lesson_10_02_paras,
    "lessons/10-02_两种成功：中国文化的思维重点/whisper_segments.json",
    summary_10_02, initial_start=30.0, final_cutoff=826.0
)

lesson_10_03_obj = assemble_lesson(
    "10-03", "善良、健康、快乐：回归守常的平民生态",
    "lessons/10-03_善良、健康、快乐：回归守常的平民生态",
    lesson_10_03_paras,
    "lessons/10-03_善良、健康、快乐：回归守常的平民生态/whisper_segments.json",
    summary_10_03, initial_start=30.0, final_cutoff=768.0
)

lesson_10_04_obj = assemble_lesson(
    "10-04", "归去来兮：开辟你的精神空间",
    "lessons/10-04_归去来兮：开辟你的精神空间",
    lesson_10_04_paras,
    "lessons/10-04_归去来兮：开辟你的精神空间/whisper_segments.json",
    summary_10_04, initial_start=30.4, final_cutoff=743.4
)

group5_lessons = [lesson_10_02_obj, lesson_10_03_obj, lesson_10_04_obj]
with open("group5_processed.json", "w", encoding="utf-8") as f:
    json.dump(group5_lessons, f, ensure_ascii=False, indent=2)

print("Group 5 successfully assembled and saved to group5_processed.json.")
