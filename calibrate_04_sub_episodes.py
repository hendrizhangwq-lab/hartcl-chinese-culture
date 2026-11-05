# -*- coding: utf-8 -*-
import os
import json
import re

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

# Lesson 04-01
data_04_01 = {
    "folder": "lessons/04-01_中国文化的优势：避开宗教极端主义",
    "track_id": "120514075",
    "title_zh": "中国文化的优势：避开宗教极端主义",
    "title_en": "The Advantage of Chinese Culture: Steering Clear of Religious Extremism",
    "blocks": [
        # 1: P1
        ("大家好，我是余秋雨。我们继续讲中国文化严防极端的一个基本思路，叫中庸之道。中庸你说起来好像很简单，我们取个中间值、取个寻常态就可以了。但在一切问题当中，你怎么知道中间值在哪里？寻常态在哪里？所以儒家认为要达到中庸，必须经历五个步骤。",
         "Hello everyone, I am Yu Qiuyu. Today, we continue our discussion on a fundamental mindset of Chinese culture in guarding against extremes—the Doctrine of the Mean (Zhongyong). Speaking of the Mean, it sounds simple enough: taking the median value and maintaining an ordinary state. But in confronting all manner of complex issues, how do you know where the median value lies, or where the ordinary state is? Therefore, Confucianism maintains that achieving the Mean requires undergoing five essential steps.",
         (31.0, 66.0, False)),
        # 2: H1
        ("中庸之道的五个步骤",
         "Five Steps of the Doctrine of the Mean",
         (70.0, 70.0, True)),
        # 3: P2
        ("儒家认为第一，博学。第二，审问，就是到处不耻下问。第三，深思，非常周密的思考。第四，明辨。第五，笃行。就是这个中庸之道还要施行的，就是你如果没有博学，没有审问，没有深思，没有明辨的话，你就不知道在无数的方案当中，哪一个是中间值？哪一个是寻常态？哪一个值、哪一个态可以延续，这就不知道了，所以必须要经历这个非常复杂的步骤。最后是笃行，笃行就是认真地执行，在执行过程当中，再来不断地纠正自己。",
         "Confucianism posits: first, broad study (Boxue); second, thorough inquiry (Shenwen)—which means inquiring humbly everywhere without shame; third, deep contemplation (Shensi)—thinking with meticulous rigor; fourth, clear discernment (Mingbian); and fifth, earnest practice (Duxing). This Doctrine of the Mean must be put into action. Without extensive learning, rigorous inquiry, careful contemplation, and sharp discernment, how could you know, out of myriad possible proposals, which one is the true golden mean? Which one is the ordinary state, and which stance can be sustainably carried forward? You would have no idea. Hence, one must undergo this demanding and complex process. Finally comes earnest practice: putting principles into action conscientiously, and constantly correcting oneself throughout the execution.",
         (70.0, 126.0, False)),
        # 4: P3
        ("要洗掉任何一种极端主义的痕迹，这五个步骤很难做到。所以世界上进入极端主义的那些人，他们不是没有听到过中庸，是因为他们达不到这五个步骤。这就像走路一样，中庸之道并不是像走在大路中间那么简单，不是；而是在非常险峻的一种条件下，你走上了一条平衡木。路可能有很多险峻，而且很容易失去平衡，但是你保持了平衡，这就了不起。由于你保持平衡，又启动了整个社会的平衡，这就是中庸之道的价值。",
         "To cleanse oneself of every trace of extremism, these five steps are extraordinarily difficult to fulfill. Those throughout the world who fall into extremism have not necessarily failed to hear about the Mean; rather, they simply cannot achieve these five steps. It is like walking: the Doctrine of the Mean is not as simple as strolling down the center of an open highway. Rather, amid treacherous conditions, you are walking across a balance beam. The terrain is perilous and balance is easily lost, yet you maintain your poise—that is what is truly remarkable. By maintaining your own balance, you set into motion the equilibrium of the entire society. Therein lies the true value of the Doctrine of the Mean.",
         (126.0, 180.0, False)),
        # 5: P4
        ("这里呢我特别需要说一说，我们中国文化和世界上其他古文化相比，和其他重要的文化相比，它能够接受中庸之道的一个非常重要的理由，就是它避开了宗教极端主义。",
         "Here, I particularly need to emphasize that compared with other ancient and significant civilizations of the world, a paramount reason Chinese culture was able to embrace the Doctrine of the Mean is that it steered clear of religious extremism.",
         (182.0, 204.0, False)),
        # 6: H2
        ("宗教极端主义",
         "Religious Extremism",
         (208.0, 208.0, True)),
        # 7: P5
        ("我需要讲讲宗教的问题了。任何伟大的宗教，在创立的阶段都不会过于极端。因为如果过于极端，它就不可能在千家万户的日常生活当中，来扩充自己的体量，来扩充自己的信仰者。但是宗教在以后的发展过程当中，又很容易走向极端。大家记住，我说在它创立阶段，不太可能极端，因为它要扩充自己的信仰群体。但在以后发展时，它很有可能走向极端，因为有这么几个原因：",
         "I must address the question of religion. In its founding phase, no great religion tends to be overly extreme. If it were too extreme, it could never expand its reach or swell the ranks of its believers across the everyday households of ordinary folk. However, in the course of its subsequent historical evolution, a religion can easily veer into extremism. Remember: during its inception, extremism is unlikely because it needs to broaden its communion; yet in subsequent developments, it frequently lapses into extremism for several reasons:",
         (208.0, 250.0, False)),
        # 8: P6
        ("第一，一个大宗教很可能构成一个精神封闭体，自足自享。成为封闭体以后，就有可能产生极端主义。",
         "First, a major religion is prone to coalescing into a self-enclosed spiritual entity, entirely self-sufficient and inwardly focused. Once it becomes a closed ecosystem, it easily breeds extremism.",
         (250.0, 264.0, False)),
        # 9: P7
        ("第二，很多宗教为了生存设定过异教徒的概念。它为了维护自己的纯净性，把敌人说成是异教徒。有的时候不是敌人，由于说到异教徒以后，也就成了敌人，不仅是敌人，而且是魔鬼，极端性分裂的思维就开始了。",
         "Second, to survive and preserve its dogmatic purity, many religions formulate the concept of the \"heretic\" or \"infidel.\" In branding rivals as heretics, even those who were originally not enemies are cast into opposition. Once labeled as infidels, they become enemies, and not just enemies, but demons—sparking a polarizing, binary mindset.",
         (264.0, 291.0, False)),
        # 10: P8
        ("第三，任何宗教都有团队，而团队的成员，又会心甘情愿地把自己的思维选择权利，交给宗教领袖，结果就造成了一个人数很多，却缺少思考者、辨析者的信徒群体，这就让极端更加极端。",
         "Third, every religion has an organizational hierarchy, and its members willingly surrender their faculty of independent choice and critical reflection to the religious leadership. This creates a vast congregation devoid of thinkers and critical analyzers, thereby propelling extremism into even greater fanaticism.",
         (291.0, 313.0, False)),
        # 11: P9
        ("第四，宗教极端主义一旦形成以后，它就把极端主义当作宗教了，这就增加了更大的盲目性和危险性。请大家注意，就是宗教极端主义形成以后，它的宗教没别的了，就是极端主义了，这样的话呢，就产生了更大的盲目性和危险性。",
         "Fourth, once religious extremism takes root, extremism itself replaces religion. Please take note: once religious extremism forms, the religion contains nothing else except sheer extremism, resulting in vastly magnified blindness and peril.",
         (313.0, 336.0, False)),
        # 12: P10
        ("世界上很多地方、很多国家，为什么永远也不能从恶性竞争当中拔身而出，为什么不能从战壕和战火当中，让老百姓日子过得更好一点？一个非常重要的原因，就是宗教极端主义。你们的宗教的创立过程当中，不是提出过很美好的理想吗？但这个理想为什么老是不能实现呢？极端主义害了你们，害了你们的过程当中又害了宗教。害了你们，害了宗教，倒过来又把世界坑害了。",
         "Why is it that so many regions and countries around the world can never extricate themselves from vicious cycles of rivalry, or deliver their people from the trenches and flames of warfare to live a better life? A critically important reason is religious extremism. During the founding of your faith, didn't you put forth radiant, noble ideals? Why can these ideals never come to fruition? Extremism harms you, and in doing so, it corrupts the religion itself. It harms your people, corrupts your faith, and ultimately brings ruin upon the entire world.",
         (337.0, 376.0, False)),
        # 13: P11
        ("奇怪的是，任何宗教到了中国，它就磨损了极端主义的锋棱。我首先可以讲讲我自己很崇敬的佛教。我曾经到尼泊尔、印度的各个地方，很虔诚地考察过释迦牟尼从出生到创教，再到传教的大部分行迹，还到过他创教前修行了多年的那个洞窟。那个修行方式，现在看起来呢，明显地带有极端主义的倾向。你看，每天吃一粒米，变得骨瘦如柴，肋骨都看得清清楚楚。这种做法虽然让所有的人都震惊和感动，但是却缺少大宗教的气象。大宗教的气象就是要被大家广泛接受的气象，广泛的老百姓怎么可能这样骨瘦如柴地在洞窟里边待个多少年呢？",
         "Strangely enough, whenever any religion entered China, its extremist sharp edges were gradually ground away and softened. Let me first speak of Buddhism, which I hold in deep reverence. I have traveled reverently across Nepal and India, tracing the footsteps of Shakyamuni Buddha from his birth to his enlightenment and preaching. I even visited the cave where he engaged in ascetic practices for years before founding the faith. Looked at today, that form of mortification clearly carried an ascetic extremist inclination. Eating only a single grain of rice a day, he became emaciated, every rib visibly protruding. While such resolve astonished and moved onlookers, it lacked the broad resonance required of a great universal faith. A great religion must possess a stature accessible to the populace; how could common people endure years of emaciation in remote caves?",
         (377.0, 454.0, False)),
        # 14: P12
        ("后来释迦牟尼下山了，在尼连河边吃了东西，洗了澡，就向那棵菩提树走去了。我呢，按照他的路线走了一遍，就知道这是一种对极端主义的摆脱的路途，回到了正常方式，并且由正常走向了伟大。大家明白了没有？它首先是极端的修行方式，然后走出来了。走出来以后再走到正常，然后由正常慢慢地走向伟大。",
         "Later, Shakyamuni descended the mountain, partook of food by the Nairanjana River, bathed, and walked toward the Bodhi tree. Having walked that same path myself, I understood that this was a journey of shaking off extremism—returning to an ordinary, human mode of being, and advancing from that normalcy toward true greatness. Do you see? He began with extreme asceticism, but broke free from it, stepped back into the realm of normalcy, and through that normalcy advanced toward enduring greatness.",
         (454.0, 490.0, False)),
        # 15: P13
        ("但是在释迦牟尼之后，佛教的传播上也出现了繁琐辩论的极端化倾向，大量智慧的头脑增加了佛教的学究性、门派性，结果只能渐渐衰落了。佛教到后来，那实在是在学究的程度上，在门派的深延上，让常人是难于想象了。当常人难以想象的时候，它的生命力也不够健全了。大家注意，一种学问如果到达了普通人无法靠近的程度，只有极少数的人才去钻研的程度，而专业的人也不可能再去撼动那个巨大结构的时候，这门学问大体上已经走向了衰亡。",
         "Yet after Shakyamuni, Buddhism's dissemination again experienced extremist tendencies toward convoluted, scholastic debate. Influxes of brilliant minds increased Buddhism's scholasticism and sectarian rivalry, ultimately leading to its gradual decline. In its later stages, the scholastic pedantry and deep sectarian divides became unimaginable to ordinary folk. And when a doctrine becomes incomprehensible to the general public, its vitality withers. Take note: when a discipline reaches a point where ordinary people cannot approach it, where only a tiny elite studies it, and even specialists can no longer reshape its unwieldy superstructure, that discipline has largely embarked on its demise.",
         (490.0, 544.0, False)),
        # 16: H3
        ("中国文化的弹性",
         "The Elasticity of Chinese Culture",
         (546.0, 546.0, True)),
        # 17: P14
        ("但是佛教一到中国就不一样了，我们想一想，敦煌的色彩和舞蹈，再想一想我们所有的名山大川里边的那些寺庙，它居然融入了名山大川，融入了艺术，融入了舞蹈，融入了雕塑，融入了壁画。这样的话呢，中国让佛教在欢天喜地当中，走入了千家万户。",
         "But once Buddhism arrived in China, everything transformed. Consider the vibrant colors and celestial dances of Dunhuang; think of the temples nestled seamlessly into sacred mountains and grand rivers. Buddhism integrated into nature, into art, dance, sculpture, and fresco painting. In this joyful, celebratory spirit, China allowed Buddhism to walk naturally into countless everyday households.",
         (546.0, 577.0, False)),
        # 18: P15
        ("像我祖母，她是一句佛经也读不懂的妇女，却成了虔诚的佛教徒。在宗教极端主义的原教旨主义者看起来，中国这样就太不认真了，你看连个不识字的老太太，都成了虔诚的佛教徒，那佛经的地位在哪里呢？我对这个曾经也产生过疑惑。",
         "Take my grandmother: she was an illiterate woman who could not read a single line of scripture, yet she became a devout Buddhist. In the eyes of dogmatic fundamentalists, China's approach seemed far too casual: look, even an illiterate old lady is embraced as a devout Buddhist; where then is the sanctity of the scriptures? I too once harbored doubts about this.",
         (577.0, 605.0, False)),
        # 19: P16
        ("但是当我到了耶路撒冷，到了中东很多地方时，看到两方面都时时讲究认真，每时每刻都准备开枪，每时每刻都准备打斗到底的这种情景，而且打斗了几千年都没法松懈的这种情景，我终于明白：中国不需要那种“认真”，我们的这种宽容，我们的这种弹性，我们的这种松软，是中国文化的优势。",
         "But when I traveled to Jerusalem and across many regions of the Middle East, witnessing both sides constantly obsessing over rigid orthodoxy, primed to fire at a moment's notice, locked in an unyielding fight to the finish that has raged for millennia without a moment of respite—I finally understood. China does not need that kind of \"dogmatic seriousness.\" Our tolerance, our elasticity, and our gentle pliability are the supreme strengths of Chinese culture.",
         (605.0, 654.0, False)),
        # 20: P17
        ("好，这次讲到这，我们下次再讲。",
         "That is all for this lecture; we will continue next time.",
         (654.0, 657.0, False))
    ]
}

# Lesson 04-02
data_04_02 = {
    "folder": "lessons/04-02_正戏和过场戏：中国文化到底极不极端",
    "track_id": "120713800",
    "title_zh": "正戏和过场戏：中国文化到底极不极端",
    "title_en": "The Main Play and the Interlude: Is Chinese Culture Extreme or Not?",
    "blocks": [
        # 1: P1
        ("大家好，我是余秋雨，我们继续讲课。上次我讲到中国文化长寿原因的第七项，就是防范极端。我已经讲到了原教旨主义，它有点看不上中国文化那种松软的不认真的状态。那么我们倒过来，我们从中国文化的角度看一看，极端主义的原教旨主义他们是怎么思考问题的。",
         "Hello everyone, I am Yu Qiuyu; let us continue our lectures. In the previous lesson, I discussed the seventh reason behind the longevity of Chinese culture—guarding against extremes. I mentioned how religious fundamentalism tends to look down upon Chinese culture's pliable, seemingly casual approach. Now, let us turn the tables and examine from the perspective of Chinese culture how extremist fundamentalists actually think.",
         (31.0, 64.0, False)),
        # 2: H1
        ("佛魔一尺间",
         "One Foot Between Buddha and Demon",
         (66.0, 66.0, True)),
        # 3: P2
        ("这种极端思维模式，猛一看，确实非常纯净，一尘不染。他们有个主张，如果用佛教的说法叫做“离佛一尺即是魔”，离开佛只要有一尺的距离，你就是魔鬼了。这句话里边包含着三层意思：第一，这个世界上要么是佛，要么是魔，不存在中间状态。第二，佛的要求很高，因此地盘很小，一尺之外就是禁区。第三，既然稍稍离开就是魔，那么就必须用极端的方法来消灭。这三点，就是极端主义的思维方式。大家听懂了没有？极端主义的思维方式就是，第一，这个世界要么是佛，要么是魔，不存在中间状态；第二，佛的要求很高，因此地盘很小很小，一尺之外都是禁区；第三，既然出了禁区那就是魔，就要用极端方法来消灭你。这就是极端主义的思维。",
         "At first glance, this extremist mode of thinking appears extraordinarily pure and immaculate. They hold a tenet that, to use a Buddhist phrasing, says: \"One foot away from the Buddha is the demon\"—stray merely one foot from the Buddha, and you are branded a devil. This adage encapsulates three underlying premises: First, the world is strictly binary: either Buddha or demon, with zero intermediate ground. Second, the standards of the Buddha are so exacting that his territory is exceedingly narrow; anything beyond one foot is a forbidden zone. Third, since straying even slightly makes one a demon, one must be obliterated through extreme methods. These three points constitute the core logic of extremism. Do you see? Either Buddha or demon, no middle state; the sacred realm is minuscule while forbidden zones are vast; and once outside, you are an enemy who must be eliminated by force.",
         (66.0, 140.0, False)),
        # 4: P3
        ("中国式的寻常情理正好相反，它反过来提出一个口号，叫做“离魔一尺即是佛”。也就是说，任何人只要敢于离开邪恶一步，就立即成了光明世界的一员。佛的门槛不高，佛的天地很大，人人都可以进入。这种思维不在乎极端意义上的佛和魔，只取中道，而且由中道来协调整个世界。这种中国式的思维显得宽厚仁慈，甚至于对魔也产生了一种感召，让他们能够跨出一步，改恶从善，就是所谓的“回头是岸，立地成佛”。",
         "Chinese everyday common sense is precisely the opposite: it puts forth the inverted maxim, \"One foot away from the demon is the Buddha.\" That is to say, as long as anyone dares to take a single step away from evil, they instantly become a welcomed member of the luminous realm. The threshold of the Buddha is low, and the Buddha's domain is boundless; anyone can enter. This mindset disregards rigid absolutist definitions of Buddha and demon, holding fast to the Middle Way and harmonizing the whole world through it. Such Chinese wisdom radiates magnanimity and benevolence, inspiring even wrongdoers to take that single step toward redemption—exemplified in the beloved proverbs, \"Turn your head and there is the shore,\" and \"Lay down the butcher's knife and become a Buddha on the spot.\"",
         (140.0, 195.0, False)),
        # 5: P4
        ("相反，极端主义的思维对于真正的佛，也产生了顶到鼻子底下的威胁，逼得佛也不能离雷池半步。相比之下，模糊、宽容的哲学有可能团结和拯救最大多数的人，因此十分慈善。相反，那种极端主义虽然很纯净，却因为大量树敌，而变得最不道德。这个话我们现在想想，世界就是这样。一方面，因为模糊和宽容，它能够团结和拯救最大多数的人，结果它就变得慈善了。相反那些过度的纯净和极端，处处树敌，变成了不道德。",
         "Conversely, extremist dogmatism poses a suffocating threat even to the true Buddha, forcing the divine itself not to step an inch out of line. By comparison, a philosophy of nuance, flexibility, and tolerance possesses the capacity to unite and redeem the greatest majority of people, making it profoundly compassionate. In contrast, while extremism boasts of its immaculate purity, by endlessly manufacturing enemies it becomes deeply immoral. Reflect on our contemporary world: flexibility and broad tolerance unite humanity and foster genuine benevolence; while excessive purism and extremism breed antagonism everywhere, degenerating into cruelty.",
         (196.0, 253.0, False)),
        # 6: P5
        ("现在世界上有一些极端主义的年轻人，甚至包括一些妇女，总是无怨无悔地浑身绑着炸弹，作为自杀袭击的工具。这不仅对大量无辜的民众是不道德的，对于这些人本身也是不道德的，因为你也是生命啊。是什么力量使他们成了人类的敌人呢？是极端主义。极端主义的诱惑实在不能小看了，包括我们的年轻人。我在考察人类古文明的那本日记《千年一叹》当中，留下了一些照片，那是一些我和阿拉伯的小孩、以色列的小孩一起拍的照片，我在照片下面写着：难道这些孩子几年以后注定就要匍匐于战场？这真是我一路上最大的不忍，因为我看到比他们年纪稍稍大一点的年轻人，已经要拿着枪上街吃饭了。是的，他们的目光确实非常单纯，因此他们最容易接受极端主义。相比之下，中国的孩子可能要复杂一点，或者说油滑一点，不能心甘情愿地去做自杀炸弹。那么我要说，宁肯如此。",
         "Today in various parts of the world, young extremists—even including women—strap bombs to their bodies without hesitation to act as instruments of suicide attacks. This is profoundly immoral not only toward innocent civilians, but also toward these individuals themselves, for they too are living human beings. What power turns them into enemies of humanity? It is extremism. The seductive pull of extremism must never be underestimated, especially for the young. In my travelogue A Sigh of a Thousand Years, documenting my expedition across ancient civilizations, I published photos taken with Arab and Israeli children. Below them, I wrote: Are these innocent children destined to crawl across battlefields just a few years from now? This was the deepest heartache of my entire journey, seeing youth only slightly older already carrying rifles through the streets to eat lunch. Their eyes were so remarkably pure, and thus they fell prey to extremism with tragic ease. By contrast, Chinese youth may be a bit more worldly or pragmatic, unwilling to throw away their lives as suicide bombers. To that, I say: far better this way.",
         (256.0, 350.0, False)),
        # 7: H2
        ("正戏与过场戏",
         "The Main Play and the Interlude",
         (354.0, 354.0, True)),
        # 8: P6
        ("我前面说到，中国文化的优势之一是不极端，我又说到从近代史上有很多极端主义的例子。我们也经常看到有的学者讲这样一句话，叫做“中国人最大的毛病就是喜欢走极端”。那么我们怎么来解释这个现象呢？我还是告诉大家，喜欢走极端，这是部分人在部分阶段的表象性的存在。如果要用中国人或者中国文化这个大概念，那是不走极端的。为什么中国人有一段时间给人家得出的一个印象，是最喜欢走极端的呢？有这么几个理由：",
         "I stated earlier that one of Chinese culture's defining strengths is its non-extremism, yet I also noted many historical episodes of extremism in modern times. We often hear certain scholars assert that \"the greatest defect of Chinese people is a propensity to go to extremes.\" How do we account for this phenomenon? I must clarify: going to extremes is merely a superficial manifestation exhibited by a segment of people during specific transitional phases. Viewed as an overarching civilizational entity, Chinese culture does not go to extremes. Why then did Chinese people at times project an impression of extremism? There are several key reasons:",
         (354.0, 404.0, False)),
        # 9: P7
        ("第一个理由，从晚清开始，尤其是甲午战争之后，国破家亡，内强侵略，朝廷腐败，哀鸿遍野。这样的事实使大批救国图存的志士仁人，走上了激进主义的道路。这我们都知道，从太平天国、义和团到后来一批批革命派都是这样，甚至于我们到孙中山先生的故居参观的时候，还能发现有制造暗杀炸弹的房间。孙先生看上去那么温和，在他的故居的房间里边，还有制造暗杀炸弹的遗迹。但是这一切在漫长的中国历史上，即使一百年也只是一小段，而且在这一百年当中，对每件事情做的最终化解的，都不是极端主义。即使最近一次的极端主义“文革”，也是以极端主义的失败告终的，这就是中国文化。",
         "The first reason: beginning in the late Qing Dynasty—especially after the First Sino-Japanese War of 1894–1895—the nation faced subjugation, foreign aggression, imperial corruption, and widespread despair. These agonizing realities drove generations of patriots seeking national salvation down the path of radicalism. From the Taiping Rebellion and the Boxer Movement to waves of revolutionary insurgents, radical tactics arose. When visiting Dr. Sun Yat-sen's former residence, one can even find a room where assassination bombs were assembled. Dr. Sun appeared so gentle and cultured, yet his residence preserves remnants of bomb-making. However, in the vast span of Chinese history, even an entire century is but a brief interlude. And throughout that century, the ultimate resolution to every national crisis was never achieved by extremism. Even in our most recent encounter with radicalism, the \"Cultural Revolution,\" the episode concluded with the decisive failure of extremism. That is Chinese culture.",
         (404.0, 478.0, False)),
        # 10: P8
        ("第二个理由，中国近百年来的极端主义总是以不同的形态交替出现的，每一轮存活的时间也不过一二十年，而且他们常常是以否定上一次极端主义的方式出现的。请大家注意了，其他国家的极端主义一弄就弄了几百年、上千年，中国老百姓虽然也曾经面对过极端主义，但是老百姓能够接受极端主义的时间段落是相当得不长。所谓相当的不长，就是一二十年了不得了。中国这片土地虽然滋生了极端主义，却最容易产生对它的厌倦，除非它一次次改头换面。由一次新的极端主义来否定上次极端主义的时候，我们看到的是不好，但是它里边也隐伏着好，也就是说原来的极端主义已经被人民厌倦了，所以它只能改头换面了。这就是第二个原因，极端主义能够被大家容忍的时间很短。",
         "The second reason: over the past century in China, extreme movements continually appeared in alternating forms, with each cycle lasting no more than ten to twenty years, and each frequently emerging by repudiating the previous radicalism. Notice the contrast: in other civilizations, religious or ideological extremism has persisted for centuries or millennia. While Chinese society was tested by extremist waves, the public's tolerance for them was exceedingly short-lived—barely ten or twenty years at most. Though this soil occasionally gave rise to extremism, it swiftly engendered popular weariness and revulsion, forcing extremists to continually rebrand themselves. While replacing one radicalism with another is unfortunate, it also conceals an underlying truth: the populace had already grown sick of the old extremism. Thus, the second reason is that public forbearance for extremism is remarkably brief.",
         (480.0, 566.0, False)),
        # 11: P9
        ("第三个理由，极端主义在世界上、在历史转型当中，总是出现在一些边缘人的身上。极端主义者多数是边缘人，这一点是世界各国相通的。中国文化为什么和极端主义缘分不深呢？那些边缘人在反抗中国不极端的主流的时候，他们往往显得格外激烈，因为对象完全不能接受极端主义，所以他们从边缘上来反对的时候要格外激烈，这种“格外激烈”当然使他们失败得很快，这种“格外激烈”也从反面反衬了我们的主流本性的强大。",
         "The third reason: throughout world history and social transitions, extremism predominantly emerges among marginal figures—a universal phenomenon across all nations. Why then did Chinese culture never develop deep affinities with extremism? When those on the social fringe rebelled against China's temperate, non-extreme cultural mainstream, they were forced to adopt exceptionally radical rhetoric because the mainstream instinctively resisted extremist dogmas. This very desperation doomed them to swift collapse, while paradoxically underscoring the enduring resilience of China's moderate cultural core.",
         (568.0, 614.0, False)),
        # 12: P10
        ("因此，我们总结了这三点：第一，甲午战争以后，当时国破家亡，这没办法，有一点激进；第二，中国有了激进的极端主义以后，它的老百姓能够接受的时间很短，所以变化的频率很高，哪怕是新的极端主义代替老的极端主义，也证明它是在变化；第三，这些在中国接受极端主义的边缘人，由于主流文化不极端，所以他们反抗起来的态度很激烈，由于激烈就给大家看到了。由于这几个原因，中国文化给大家造成的印象，就是中国文化最大的毛病是喜欢走极端，其实不是这样的。",
         "In summary, we have these three points: First, after the Sino-Japanese War, faced with existential crisis, an era of radicalism was unavoidable. Second, whenever radicalism surfaced, public endurance was brief and rapid shifts occurred; even when one extreme supplanted another, it demonstrated that the culture could not sustain dogmatic rigidity. Third, marginal figures pushed extreme rhetoric precisely because the non-extreme mainstream resisted them, and their noisy agitation attracted disproportionate attention. These combined factors created the superficial impression that Chinese culture's greatest flaw is an inclination toward extremes—when in truth, it is quite the opposite.",
         (615.0, 663.0, False)),
        # 13: P11
        ("我曾经有过一个比喻，如果把中国文化说成一台戏的话，极端主义最多是过场锣鼓，正剧是不极端。可惜我们有的学者离舞台太远了，耳朵又不太好，听来听去都是过场锣鼓，所以把它连缀成了全部的中国历史，这一点就可惜了。有的人，就像我们这一代，可能是在过场锣鼓当中幕间入场的，所以一开始对过场锣鼓印象很深，但是幸好我们坐下来了，仔细一看，正戏和过场戏的区别非常清楚。",
         "I once drew an analogy: if Chinese culture were an elaborate theatrical play, extremism would be nothing more than the clamorous percussion between scenes, whereas the grand main play itself is fundamentally temperate. Alas, certain scholars sit too far from the stage and suffer from poor hearing; all they register is the noisy interludes, mistakenly stringing them together as the entirety of Chinese history. Others, like our generation, happened to enter the theater during the noisy intermission and were intensely struck by the gongs and drums. But fortunately, we sat down and watched patiently. Looking closely, the distinction between the main drama and the fleeting interlude is unmistakable.",
         (663.0, 714.0, False)),
        # 14: P12
        ("好，今天我们讲到这。",
         "Alright, that concludes our lecture for today.",
         (714.0, 716.0, False))
    ]
}

# Lesson 04-03
data_04_03 = {
    "folder": "lessons/04-03_至德：从方法论变成道德论的中庸之道",
    "track_id": "120931445",
    "title_zh": "至德：从方法论变成道德论的中庸之道",
    "title_en": "The Supreme Virtue: Transforming the Doctrine of the Mean from Methodology to Morality",
    "blocks": [
        # 1: P1
        ("大家好，我是余秋雨。我们还在讲中华文化的耐力的第七点，就是中国从本性上反对极端主义，这个问题我还需要讲。历史上陷入极端主义的年轻人很多，但总有一些成年人慢慢地把他劝导过来了，今天我就充当这样的成年人，因为你们的生命处于激动状态的时候，往往会被极端主义招手。所以我呢，要从一个过来人的角度，来进一步说说极端主义的危害。",
         "Hello everyone, I am Yu Qiuyu. We are still discussing the seventh pillar of Chinese cultural endurance—that Chinese civilization instinctively opposes extremism. This is a topic I must elaborate further. Throughout history, many youths have fallen into extremism, yet mature adults have always stepped in to counsel them patiently. Today, I shall assume that elder's role, because when your youth is surging with emotion, extremism often beckons. Therefore, speaking as one who has lived through it, I want to shed further light on the perils of extremism.",
         (30.0, 72.0, False)),
        # 2: H1
        ("逻辑困境",
         "Logical Dilemma",
         (73.0, 73.0, True)),
        # 3: P2
        ("我因为经历过“文革”，“文革”造反派里边，远远看去，他们也有温和派，也有极端派。那么在他们两派互相争夺的时候，有的时候还发生武斗。在极端主义所产生的民粹浪潮当中，谁能够成为群体的引导呢？就是那些最极端的人，也就是说嗓子响、调子高、口号激烈的那些人，我们千万得警惕。在极端主义风行的时候，正常人的脑子有一半以上处于一种半封闭半睡眠的状态，他是随大流看周围的人的态度，所以极端主义最容易得宠。",
         "Having personally lived through the \"Cultural Revolution,\" I observed the rebel factions closely. From afar, they seemed divided into moderates and extremists, locked in factional rivalry that occasionally erupted into violent armed clashes. In populist waves fueled by extremism, who ends up leading the mob? Always the most radical voices—those with the loudest shouts, highest pitches, and most belligerent slogans. We must remain on high alert against this. When extremism runs rampant, the critical intellect of ordinary people is largely half-closed and slumbering; people drift with the tide and echo the crowd, which is precisely why extremism easily wins favor.",
         (73.0, 146.0, False)),
        # 4: P3
        ("我曾经仔细地研究过，就是他们极端思维到底是怎么样的呢，这一点我非常希望太多比较激烈的网友们能够参考，就是当时我看到过那些年轻的造反派，他们经过层层推理，成了造反派领袖以后，他们得出这样的结论，就是每一个年长的老师都可能是反动的。为什么呢？他们的逻辑是义正词严，他们什么逻辑呢？大家听一听你们现在也有没有这样的逻辑，他们的逻辑是这样的：你在沦陷时期，有没有见过街上巡逻的日本兵？为什么不去杀它们？因此你是汉奸。你在国民党统治时期为什么不去延安，只留在上海？因此你是走狗。你在民不聊生的时候，为什么还每个月去领薪水，而没有把这些薪水捐给劳苦大众？因此你是吸血鬼。按照他们的逻辑，每一个没有成为烈士的人，都只能是坏人，或者是叛徒，因此他们提出了一个口号很响亮，叫“老朽滚蛋”。因为你们没有杀日本人，因为你们留在上海没有去延安，因为你们还每个月领薪水，所以你们必须滚蛋，叫老朽滚蛋。老朽的年龄多少呢？他们提出是40岁。请注意，这样一来呢，他们一下子就陷入了逻辑困境了，因为他们的父母也属于必须滚蛋之列。",
         "I once studied their radical reasoning in depth, and I truly hope spirited internet commenters today take heed. Back then, young rebel leaders engaged in layered deductive reasoning, eventually concluding that every senior teacher had to be reactionary. What was their logic? It sounded utterly righteous and infallible: Did you see patrolling Japanese soldiers during the occupation? Why didn't you assassinate them? Therefore, you are a traitor. Why didn't you march to Yan'an during Nationalist rule, staying in Shanghai instead? Therefore, you are a lackey. When the common people were destitute, why did you collect your monthly salary instead of donating it all to the suffering masses? Therefore, you are a parasite. By their logic, anyone who did not become a martyr was branded an enemy or traitor. Thus, they raised a thunderous slogan: \"Out with the Old Fogies!\" Because you didn't kill Japanese troops, didn't flee to Yan'an, and received salaries, you had to be ousted. And what age defined an \"old fogy\"? They decreed it was forty. But notice: instantly they trapped themselves in an impossible dilemma, because their own parents fell into the category of people who had to be purged!",
         (147.0, 245.0, False)),
        # 5: H2
        ("撞到南墙",
         "Hitting a Brick Wall",
         (246.0, 246.0, True)),
        # 6: P4
        ("如果是这样，他们自己的生命就失去了起点性的尊严，因为他们的父母是要滚蛋的人。而且大家知道吗？文革当中那些造反派，其实没有国家给他们钱的，他们的衣食来源都是父母亲，因此你们在造反，你们也失去了生活费用的供给者。由此可见，一些听起来非常痛快、非常极端的那些人，在逻辑上是很难延伸的，一延伸就马上进入了荒诞。大家发现没有就是在这个关口上，中国文化的优势就悄悄地呈现了。当造反派在否定历史、否定老人、否定父母的时候，中国人正常的伦理价值就强大地堵在了眼前。造反派自己也觉得已经撞到了南墙，声音力气小了下来，这也就显示了中国文化的根基——亲情伦理，对于极端主义者强大的控制力。",
         "If so, their own existence lost its foundational dignity, for their own parents were condemned. Moreover, during the Cultural Revolution, the state provided no stipends to rebel youths; their livelihood and clothing came entirely from their parents. In rebelling against them, they cut off their own sustenance. This proves that seemingly thrilling, radical positions cannot withstand logical extension—take them one step further and they dissolve into absurdity. Have you noticed how at this very juncture, the quiet strength of Chinese culture surfaced? When rebels negated history, elders, and parents, China's foundational ethical norms stood immovably before them. The rebels felt they had slammed into a brick wall; their voices weakened and their momentum faltered. This manifested the profound restraining power of Chinese culture's root—familial ethics—over fanatical extremism.",
         (246.0, 378.0, False)),
        # 7: P5
        ("他们闹腾过一阵以后呢，我们这些年轻人全部都下乡去劳动了。劳动的时候，我对于过去我非常厌恶的那些造反派领袖，有了拿着锄头并肩锄地的经验，所以时间一长和他们也就聊起来了。聊的过程当中，他们就觉得要否定历史，就要否定老人，要否定老人，就要否定父母，要否定父母，就要否定自己生命的起点，否定自己尊严的来源，否定自己衣食的来源，就完全不行了，这一切他们当时不知道，但是我知道他们实际上在中国文化上撞到了南墙。这里只是举了个例子，任何极端主义在中国文化上都会撞到南墙。",
         "After that period of upheaval, all of us youth were sent down to the countryside for labor. While tilling the fields shoulder to shoulder with the very rebel leaders I had once detested, time allowed us to converse. In those talks, they realized that negating history meant negating elders; negating elders meant repudiating parents; and repudiating parents stripped away their own origin, dignity, and sustenance. It was completely untenable. They were oblivious to it at the time, but I knew they had collided head-on with the bedrock of Chinese culture. This was but one example: any extremism will inevitably hit a brick wall when confronting Chinese civilization.",
         (378.0, 446.0, False)),
        # 8: P6
        ("按照中庸的原则，不管对象多么的过分，我们总要保持不偏不倚的正中。大家知道吗？有一个思维叫做矫枉必须过正，这很容易代表一种极端主义来替代另一种极端主义的原则。过正其实是左右摇摆的开始，怎么也正不了。矫枉必须过正，要过就正不了了。中国文化只相信天地才有秤砣，世间才有定力，不能靠“过”才能把事情拧过来。所以按照中国的中庸原则，它应该在任何情况下保持正中，尽量避免使用像“彻底”、“全部”、“毫不”、“绝对”这种极端性的词汇。因为用力过猛，秤砣一摆，天地就摇晃了，对错是非也就可能产生动荡。因此中华文化一般不会把一时一地的目标口号放在前面，而是把中庸之道看成是最高目标，和人伦大道联系起来。",
         "According to the principle of the Mean, no matter how egregious the provocation, we must maintain an impartial, centered equilibrium. Have you heard the saying \"to right a wrong, one must overcorrect\"? That mindset easily becomes an excuse to substitute one extremism for another. \"Overcorrection\" is merely the start of violent oscillation, preventing true balance from ever being achieved. If you overcorrect, you cannot be upright. Chinese culture trusts that Heaven and Earth hold the balance weight, and the human world possesses innate stability; you cannot rely on excess to set things straight. Hence, Confucian moderation insists on remaining centered under all circumstances, scrupulously avoiding absolutist words like \"thoroughly,\" \"entirely,\" \"uncompromisingly,\" and \"absolutely.\" Excessive force upsets the cosmic balance, destabilizing right and wrong. Chinese culture refrains from prioritizing fleeting slogans, holding up the Mean tied to familial ethics as the ultimate compass.",
         (446.0, 544.0, False)),
        # 9: P7
        ("那么在这个过程当中，我也必须从中国文化的角度来批评美国的单边主义。记得前几年有一位在哈佛大学退休的华裔老教授，约我在波士顿附近的一座森林别墅里边聊天，问我对美国的评价。我说我能花很长时间讲出美国的几百条优点，但是近年来实行的单边主义，却让中国文化对它看低一眼。单边主义其实也是另一种极端主义，一切极端主义的特征它都具备，只不过呈现出一种居高临下的审判的态度，好像正义就在他们这一边。美国的单边主义来自于对人类文化多样性的轻视，并试图以自己的价值体系来重组世界。但是这样做下去，一定会让它失望，而且也会让世界对它深深失望。美国这样做，除了它对自身力量的自信之外，还因为太年轻。它没有感受过几百年、几千年的创伤，因此无法体会时间留下来的最高智慧。如果要说强大的话，无论是古代的埃及王朝、巴比伦王朝，还是波斯帝国、罗马帝国，都曾经纵横一时、雄霸一时，当它们企图把自己的价值观强加给远方的时候，麻烦就产生了。强大的帝国不管是输还是赢，都会给人类文明增添血泪和仇恨，而且这种血泪和仇恨都是种子，任何时候都可能开花结果。更严重的是，美国的单边主义一定会引发更多极端主义。单边主义点了火，却根本无法熄火，这是这几年人人都能看到的事实。其实，这个结果中国古人早就看到了，这些年所发生的一切，我们都可以从中国古代哲学家的书本当中，找到劝诫的话语。",
         "In this context, I must also critique American unilateralism from the perspective of Chinese cultural wisdom. A few years ago, a retired Chinese-American Harvard professor invited me to chat at a forest villa near Boston, asking my assessment of the United States. I replied that I could spend hours listing hundreds of American virtues, yet its recent unilateralism has caused Chinese culture to look down upon it. Unilateralism is simply another guise of extremism, bearing every hallmark of the extremist mindset, masquerading under a condescending posture of moral superiority as though righteousness belonged solely to them. American unilateralism stems from contempt for cultural diversity, attempting to restructure the world in its own ideological image. Persisting in this will inevitably breed disillusionment for both America and the world. Beyond sheer self-confidence, America acts this way because it is simply too young. Having never endured millennia of civilizational trauma, it cannot comprehend the supreme wisdom distillated across time. If strength is the measure, ancient Egypt, Babylon, Persia, and Rome all once dominated the world. Whenever they attempted to impose their values on distant realms, catastrophe ensued. Win or lose, imperial hubris sows seeds of tears and hatred that can sprout at any moment. Worse still, unilateralism inevitably sparks counter-extremism: it ignites a fire it can never extinguish. Ancient Chinese thinkers foresaw this millenia ago; today's realities can be found foretold throughout their writings.",
         (544.0, 706.0, False)),
        # 10: H3
        ("最高道德",
         "The Supreme Virtue",
         (708.0, 708.0, True)),
        # 11: P8
        ("我这儿不能不讲一个中国和那些强权的国家对比的例子。大家知道吗？公元七世纪的时候，世界上最强大的应该是中国唐朝；第二号力量是谁呢？是刚刚兴起的阿拉伯帝国；第三号就是波斯帝国，也就是现在的伊朗。但是没想到那个能征善战的阿拉伯帝国打了波斯，波斯就派了信使来向唐朝求救，说我们是老邻居，我们是好朋友，你来帮帮我们，他们打来了。那么，中国的唐朝根据中庸之道怎么回答呢？这真是唐朝的皇帝，也是我们每一个中国人的想法：他们打你，但他们打你的理由我不太清楚，他们现在还没打我。如果我一下卷入，就变成三方的争斗了，那样就没完没了了。所以唐朝就回了一封信，信的意思当然是这样了：我们是好邻居，我们是好伙伴！你们受到了侵略，我们深表同情，但是山高路远、天寒地冻，让我们翻过喜马拉雅山脉的峡道口，派几十万军队来救你们，这几乎不可能，路太远了。所以，我们想了一个折中的方案（因为当时打仗主要就是打王室，其他地方都是沙漠了），你们的王室能不能搬到我们的唐朝来？离你们原来波斯帝国不远的地方，在边境地区设立一个“波斯都护府”，你们的政治我们完全不干涉，你们的世袭、你们的政治更替，我们完全不来干涉。但是，如果你们的经济上发生困难，我们可以帮助。这就是唐朝的气派。",
         "Here I must cite a historical contrast between China and imperial superpowers. In the seventh century AD, Tang Dynasty China was the world's foremost power; second was the burgeoning Arab Empire (the Caliphate); and third was the Persian Empire (Sasanian Persia). When the battle-hardened Arab armies struck Persia, Persia dispatched an emissary to the Tang court pleading for military intervention, citing longstanding friendship. How did Tang China respond according to the Doctrine of the Mean? This reflects the mindset of both the Tang Emperor and Chinese wisdom: They are attacking you, but their underlying grievances are unclear to us, and they have not attacked us. If we plunge in, it becomes a tripartite war without end. So the Tang court replied: We are dear neighbors and friends, and we sympathize deeply with your plight. Yet the journey is fraught with towering mountains and freezing passes; marching hundreds of thousands of troops across the Pamirs and Himalayas to rescue you is near impossible. Thus, we propose a middle ground: could your royal family relocate to Tang territory? Near your former borders, we will establish the Persian Protectorate (Bosi Duhufu). We will never meddle in your dynastic succession or governance; should you face financial hardship, we will assist. That was the grand magnanimity of the Tang Empire.",
         (708.0, 845.0, False)),
        # 12: P9
        ("结果，我们的历史上确实有波斯都护府，波斯迁过来了。迁过来以后，造成什么结果呢？第一，波斯文明被保住了。我曾经讲过，长安街上很多波斯服装的样式，很多文明的方式，都在唐朝成为一个享受的目标了。我们唐朝诗人当中，有的还是波斯商人的后代，他写的唐诗非常优秀，这是第一点。第二，打他们的阿拉伯人，原来预计唐朝说不定会出手，但是唐朝没出手，结果三方面的关系就改善了。我们在中国的版图上，看到了波斯人和阿拉伯人他们友好相处的情景。第三，我前面讲到了，当时世界上最有力量的三个集团，一个是唐朝，一个是阿拉伯帝国，一个是波斯帝国。他们三个当时如果不分青红皂白的打在一起，结果就是古代的世界大战。人类文明还有没有还不知道。只要我们中国有权力的人当中，不管是皇帝和大臣，他们血气方刚地要为老朋友出气，血气方刚地要来解决阿拉伯的事情，他们就可能会出兵，而我们出兵一定是古代的世界大战，世界大战被我们避免了。",
         "In historical fact, the Persian Protectorate was indeed established, and the Persian court relocated. What were the outcomes? First, Persian civilization was preserved. The styles of Persian attire and customs became celebrated pleasures along Chang'an's avenues. Among Tang poets were descendants of Persian merchants who composed exquisite verse. Second, the invading Arabs, having anticipated potential Tang intervention, found China restrained; consequently, trilateral tensions eased. On Chinese soil, Persians and Arabs lived harmoniously side by side. Third, consider the three greatest powers of that age: Tang China, the Arab Empire, and the Persian Empire. Had they recklessly collided in full-scale war, the catastrophe would have amounted to an ancient world war, possibly obliterating civilization itself. Had Chinese rulers acted impulsively to avenge a friend or crush the Arab advance, they would have dispatched troops. Tang moderation averted an ancient world war.",
         (846.0, 945.0, False)),
        # 13: P10
        ("所以在这个意义上，中庸之道正像孔子所说的“至德”，什么叫至德呢？就是最高道德。你看，它从方法论变成了一个终点性的道德论了。中庸之道是个至德，它能够让战争结束，能够把几方面团结起来，让文明能够往前发展，这是多好的事情。现在有的时候，我们看到一些年轻人的想法都是比较激烈的、极端的，表面上是鲜明痛快的做法，但是只要对中国文化和中国历史有所了解的人，就会告诉你最正确的方式，好像不能选择那种方案。不能选极端的、痛快的、热烈的方案。谢谢大家。",
         "In this sense, the Doctrine of the Mean is precisely what Confucius celebrated as \"Zhide\"—supreme virtue: \"How transcendent is the virtue of the Mean!\" It transcends mere methodology to become the consummate teleological morality. The Mean is a supreme virtue because it can end wars, reconcile bitter rivals, and safeguard the forward march of human civilization. Today, when we see passionate youths gravitating toward radical, extreme slogans because they appear decisive and exhilarating, anyone with a deep understanding of Chinese history and culture will remind them: that is not the right path. Do not choose impulsive, extreme, bellicose solutions. Thank you, everyone.",
         (946.0, 1006.0, False))
    ]
}

# Lesson 04-04
data_04_04 = {
    "folder": "lessons/04-04_极端之美：平庸结构的精彩补充",
    "track_id": "121844261",
    "title_zh": "极端之美：平庸结构的精彩补充",
    "title_en": "The Beauty of Extremes: A Splendid Complement to the Ordinary Structure",
    "blocks": [
        # 1: P1
        ("大家好，我是余秋雨，我们继续讲课。上一次，我专门用中庸之道来反对极端主义，以说明中国文化的一个本性。这里边呢，我一定要塞一点我的私货了。我是研究艺术的，我不能不指出，在社会和历史进程当中，反对极端的中庸之道，功劳巨大。但是恰恰在一个地方，那个极端主义，效果很好，中庸之道效果不太好，那就是在艺术当中。",
         "Hello everyone, I am Yu Qiuyu; let us continue our lectures. In our previous sessions, I focused on using the Doctrine of the Mean to counter extremism, elucidating an essential trait of Chinese culture. Here, however, I must introduce a personal reflection of my own. As a scholar of the arts, I cannot help but point out that while the Doctrine of the Mean has rendered monumental contributions in social and historical progress by repudiating extremes, there is precisely one realm where extremism flourishes while the Mean falters—and that realm is art.",
         (30.0, 75.0, False)),
        # 2: H1
        ("艺术的极端之美",
         "The Extreme Beauty of Art",
         (75.0, 75.0, True)),
        # 3: P2
        ("我们在中国古代的戏剧讲究悲欢离合的中庸结构，这是有最大的愤怒和悲哀的事情，最后，没想到他的爸爸还活着，没想到远离的受难的年轻人考上了状元，没想到、没想到、没想到……最后总是以“合”作为结束。如果对照希腊悲剧，和在生命的悬崖上那些极端性的呼号相比，我在艺术上会把我审美的选择更多的倾向于希腊。因为我们用一种平庸的结构来面对艺术的时候，就感到没有那么痛快了。这里边有个非常有趣的一个互补结构，就是中国呢，由于在生活当中处处都是追求和谐，追求平衡的中庸之道，所以艺术也受到它的传染。其实人类精神的健全，应该有一种异态补充，什么叫异态补充？就是我们生活当中不极端，但艺术上，可以用一种比较极端的方式表现出一种罕见之美，来让大家的心神提振起来。",
         "In ancient Chinese drama, storytelling adheres to a harmonious structure of joys, sorrows, partings, and reunions. Even amid the fiercest wrath and tragedy, dramatic twists soften the blow: unexpectedly, the father is still alive; unexpectedly, the suffering youth passes the imperial exam as top scholar; twist upon twist, everything ultimately resolves in a harmonious reunion. Contrast this with Greek tragedy—with those desperate cries shouted from the precipice of existence—and aesthetically I lean toward Greece. When we approach art through a conventional, comforting structure, it lacks that cathartic intensity. Herein lies a fascinating compensatory dynamic: because daily life in China constantly sought harmony and balance through the Mean, art too caught the infection. Yet for the human spirit to remain robust, there must be \"heteromorphic compensation\"—meaning that while life remains temperate, art can employ extreme expressions of rare beauty to invigorate and elevate our souls.",
         (75.0, 160.0, False)),
        # 4: P3
        ("我专门有过一本书，叫《中国极端美学》。我讲到中国在很多美学领域里边，只要碰到极端的、边界的地方，往往会显出巨大的美。屈原的流浪，李白的那种狂放，和曹雪芹在《红楼梦》里边对人类边际的极端性的探索，都是让人感觉到是常态所不具备的一种罕见之美。而这个罕见之美对我们日常生活是一个非常好的补充，所以我用中国的极端美学或者极品美学来论述中国美学的一个特点，这个我是需要来补充一下的。",
         "I wrote a book entitled Chinese Aesthetics of Extremes. I noted that across many artistic domains in China, whenever creators approached boundaries and extremes, immense beauty revealed itself. Qu Yuan's wandering exile, Li Bai's untamed wildness, and Cao Xueqin's probing of humanity's existential fringes in Dream of the Red Chamber all evoke a rare aesthetic unachievable in the mundane. This rare beauty serves as a magnificent antidote and complement to our daily routines. Thus, I invoked China's \"extreme aesthetics\" or \"consummate aesthetics\" to illuminate this unique dimension of our cultural heritage.",
         (160.0, 230.0, False)),
        # 5: H2
        ("并不完美的中庸之道",
         "The Imperfect Doctrine of the Mean",
         (232.0, 232.0, True)),
        # 6: P4
        ("当然中庸的话题有的时候也会遇到生活当中的一些困惑，譬如那次我在哈佛大学演讲中国文化精神的时候，有一位中国留学生当场就站起来问，说中庸之道确实有很多优点，但是会不会阻碍创新和突破呢？会不会由此降低了文明的高度呢？我说这是一个很好的问题。中庸之道并不完美，我并不认为中庸之道全部都到达了最佳境界，不是。我在讲艺术的时候，需要极端来补充的时候，我其实讲到了生命的完整的需要。但是在一个非常重要的需要接受决断性、强烈性的选择的时候，中庸之道有的时候会让我们左右徘徊，会让我们错失时机，会让我们接受无聊，这是中庸之道的一个毛病，中庸之道也有它非常不好的地方。中庸之道又容易让一些你好、我好、大家好的庸人哲学来替代，那就更不好来对抗创新和突破了。",
         "Naturally, the Doctrine of the Mean encounters practical dilemmas in everyday life. When I lectured on the spirit of Chinese culture at Harvard University, a Chinese student stood up and asked: While the Mean boasts many virtues, does it hinder innovation and breakthroughs? Does it diminish the peaks of civilizational achievement? I replied that this was a perceptive question. The Doctrine of the Mean is not flawless; I do not claim it achieves perfection in every regard. When I argue that art requires extremes, I am advocating for the holistic completeness of human existence. At critical junctures demanding bold, decisive action, the Mean can cause hesitation, missed opportunities, and resignation to mediocrity. These are its genuine flaws. Furthermore, it easily degrades into a complacent \"everyone's fine\" conformism, which stifles creative innovation.",
         (232.0, 316.0, False)),
        # 7: P5
        ("所以，我们一定要在面对中庸之道的时候明白，中庸之道给了我们长寿，中庸之道，也给了我们部分的平庸。我们既要固守中庸之道，但也不能反对登高。我反复的讲，中庸之道，严格讲起来，不应该反对登高，但是它会要求你，在登高的时候也尽量走在中间，把脚踏稳，不要追求在影视图像上的能见度。在边沿上做好多英雄的姿态，这是中庸之道所不喜欢的。但是，中庸之道也希望能够有一些更精彩的东西来补充自己的平庸结构。当代世界呢，由于极端主义越来越激烈，西方我前面讲到了，为了对付那种中东的极端主义，它也采取了另外一种极端主义，也就是单边主义。那么结果呢，极端对极端无休无止。在这种情况下面，我不能不说中庸之道的当代价值无与伦比。讲出它的缺点和局限性，但在当代世界上它非常重要，希望我们每一个中国年轻人都能够固守。",
         "Therefore, we must maintain clarity: the Doctrine of the Mean granted us longevity, but it also imposed a measure of mediocrity. We must hold fast to the Mean without opposing the ascent to great heights. As I repeatedly emphasize, strictly speaking, the Mean does not oppose climbing high; rather, it demands that while ascending, you walk steadily down the center, firmly grounding your steps rather than striking theatrical poses on the precipice for dramatic visibility. The Mean disapproves of reckless grandstanding on the edge, yet it yearns for splendid brilliance to enrich its own mundane structure. In today's world, where extremism intensifies and Western unilateralism counters Middle Eastern radicalism in endless friction, the contemporary value of the Mean is peerless. Despite its shortcomings, it remains vital in our modern era, and I hope every young Chinese person will cherish and preserve it.",
         (316.0, 400.0, False)),
        # 8: H3
        ("科举制度",
         "The Imperial Examination System",
         (401.0, 401.0, True)),
        # 9: P6
        ("好，现在我要讲中华文化长寿的最后一个原因，也就是第八个原因，第八因叫做实行科举。这指的是什么呢？我前面讲的七个因素啊，都是分开的，它有没有可能集中在一个完整的行动上，让它变成一个行为、变成一个民族行为呢？这个非常重要，就是一二三四五六七都能很好的被体现出来，如果有了这个行为，我们的长寿、我们的耐力就获得了实践。如果没有这样的行为，我们的种种优点很容易变成一种标牌。标牌和实践是有距离的，没想到中国终于找到了这个实践项目，这个实践项目就是科举制度。",
         "Now, I shall introduce the final reason behind the longevity of Chinese culture—the eighth cause: the implementation of the Imperial Examination System (Keju). What does this mean? The seven factors I discussed previously operated independently; could they possibly converge into a single, cohesive national practice? This is paramount: if one to seven can be embodied in a shared collective institution, our longevity and cultural stamina gain tangible practice. Without such an institution, our virtues remain mere theoretical banners, divorced from real life. Miraculously, China discovered precisely this practical institution: the Imperial Examination System.",
         (401.0, 465.0, False)),
        # 10: P7
        ("我不知道大家对科举制度有什么印象，因为它时间太长，有一千三百年，卷入的人太多，几乎是全国所有的书生，绝大多数吧，就是太多太多了。所以，很难用一句话、两句话来概括它的优点和缺点。我不知道大家的印象如何，但是我必须要告诉大家，一千三百年让它变成了一条长长的缆绳，中国文化的其他优势，都被这条缆绳拉动了。拉动以后，这个缆绳就变成了中华文化长寿的一个生命的索道。我曾经写过一篇很长的文章，叫《十万进士》，当年连载了，只能是连载了，因为我写得太长了，它可以变成一本书了。如果要了解科举制度的话，大家可以看看我的《十万进士》这本书。我记得好像四川电视台曾经在科技之都的一个现场，是阆中吧，我在那讲了半天科举制度。我今天主要想告诉大家，科举制度这是谁想出来的点子，这是一个非常了不起的点子，它是一个宏大的文化生命的工程，发挥得如此齐备，又如此神奇。",
         "I do not know what impression you hold of the Imperial Examination System, spanning an incredible 1,300 years and engaging vast legions of scholars across the realm. It is nearly impossible to encapsulate its merits and defects in a sentence or two. Yet I must share with you: over 1,300 years, it became a massive cable that hauled forward all other cultural advantages of China. Pulled by this cable, it transformed into the vital lifeline of Chinese cultural longevity. I once penned an extensive essay entitled A Hundred Thousand Jinshi, serialized in journals and later published as a book. If you wish to understand the examination system, you can explore that book. I recall speaking at length on the examination system in Langzhong, Sichuan. What I wish to emphasize today is that whoever conceived this system devised an extraordinary innovation—a monumental engineering feat of cultural life, operating with comprehensive ingenuity and miraculous effect.",
         (465.0, 588.0, False)),
        # 11: P8
        ("大家一定以为科举制度是为了考譬如举人、进士、状元，是靠文化程度，是靠他的天才，所以在我们想象当中，状元文化程度非常高，状元的考卷一定是千古名文，以为都是这样的。我们也许为有一些非常有名的文学家，没有考到很高的科举名次感到遗憾。我们也会为好多状元，为什么在文化史上地位不高感到困惑。其实这一点上呢，我们有一个错位，这个错位是这样的：科举制度并不是要选拔最优秀的文学家和诗人，不是。科举制度是为了选拔文官，就是选拔那么大的国家的管理者。那么大国家的管理者需要有中央管理，但是地方那么大，就需要有浩浩荡荡的一批管理者。人从哪里来呢？就用科举的方法来寻找、来收集、来选择、来填补，而且这个工程整体上来说是成功了。我们下次再讲。",
         "People often imagine that the imperial examinations—producing Juren, Jinshi, and Zhuangyuan (top scholars)—were designed to test literary genius, imagining that top scholars' essays were immortal masterpieces. We often lament when renowned literary masters failed to attain high examination ranks, and wonder why many top scholars faded from literary history. In truth, there is a fundamental misconception here: the Imperial Examination System was never meant to select peerless poets or literati. Its purpose was to select civil bureaucrats—administrators for a colossal empire. Governing such a vast realm required both central authority and an expansive cohort of local officials. Where were these stewards to be found? Through the examination system they were recruited, vetted, selected, and appointed. On the whole, this grand project was an immense success. We shall continue next time.",
         (588.0, 683.0, False))
    ]
}

def process_lesson(lesson_info):
    folder = lesson_info["folder"]
    track_id = lesson_info["track_id"]
    title_zh = lesson_info["title_zh"]
    title_en = lesson_info["title_en"]
    blocks = lesson_info["blocks"]

    aligned = []
    timed = []
    zh_texts = []
    en_texts = []

    for idx, (zh, en, (start, end, is_heading)) in enumerate(blocks):
        zh_texts.append(zh)
        en_texts.append(en)

        aligned_item = {
            "id": idx + 1,
            "isHeading": is_heading,
            "start": start,
            "end": end,
            "zh": zh,
            "en": en
        }
        aligned.append(aligned_item)

        if is_heading:
            timed_item = {
                "id": idx + 1,
                "isHeading": True,
                "start": start,
                "end": end,
                "zh": zh,
                "en": en,
                "zhSentences": [{"text": zh, "start": start, "end": end}],
                "enSentences": [{"text": en, "start": start, "end": end}]
            }
        else:
            zh_sents = split_zh(zh)
            en_sents = split_en(en)
            duration = max(end - start, 0.5)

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
                "zh": zh,
                "en": en,
                "zhSentences": zh_timed,
                "enSentences": en_timed
            }
        timed.append(timed_item)

    # Save aligned_paragraphs.json
    with open(os.path.join(folder, "aligned_paragraphs.json"), "w", encoding="utf-8") as f:
        json.dump(aligned, f, ensure_ascii=False, indent=2)

    # Save timed_transcript.json
    with open(os.path.join(folder, "timed_transcript.json"), "w", encoding="utf-8") as f:
        json.dump(timed, f, ensure_ascii=False, indent=2)

    # Write transcript.md
    zh_md = f"""# {title_zh}

- **课程专辑**: 《余秋雨·中国文化必修课》
- **喜马拉雅 Track ID**: {track_id}
- **音频在线地址**: `https://www.ximalaya.com/sound/{track_id}`

---

""" + "\n\n".join(zh_texts) + "\n"

    with open(os.path.join(folder, "transcript.md"), "w", encoding="utf-8") as f:
        f.write(zh_md)

    # Write english_transcript.md
    en_md = f"""# {title_en}

- **Course Album**: 《余秋雨·中国文化必修课》
- **Ximalaya Track ID**: {track_id}
- **Audio Online URL**: `https://www.ximalaya.com/sound/{track_id}`

---

""" + "\n\n".join(en_texts) + "\n"

    with open(os.path.join(folder, "english_transcript.md"), "w", encoding="utf-8") as f:
        f.write(en_md)

    # transcript_zh.txt & transcript_en.txt
    with open(os.path.join(folder, "transcript_zh.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(zh_texts) + "\n")

    with open(os.path.join(folder, "transcript_en.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(en_texts) + "\n")

    print(f"Generated {len(timed)} blocks for {folder}")

for l_info in [data_04_01, data_04_02, data_04_03, data_04_04]:
    process_lesson(l_info)
