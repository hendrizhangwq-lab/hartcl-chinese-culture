# -*- coding: utf-8 -*-
import json
import os
import re

# We will read build_deep_summaries.py, add "04-01", "04-02", "04-03", "04-04" to LESSON_SUMMARIES,
# and add the insertion logic into main().

new_summaries_code = '''
    "04-01": {
        "gistZh": "中庸之道绝非平路漫步，而是险峻悬崖上的“平衡木”智慧；中国文化历经沧桑得以长寿的关键优势，在于通过博学、审问、深思、明辨、笃行五大步骤避开了宗教极端主义的排他性陷阱，以松软、宽容与弹性将外来信仰化解为融入万家烟火的人间温情。",
        "gistEn": "The Doctrine of the Mean is no stroll along a level path, but a perilous high-wire act of balancing atop precarious terrain; the decisive historical triumph of Chinese cultural longevity lies in navigating away from religious extremism through the five Confucian steps (Boxue, Shenwen, Shensi, Mingbian, Duxing), softening dogma through pliable, magnanimous tolerance that assimilates foreign faiths into everyday human warmth.",
        "highlights": [
            {
                "zh": "中庸五步法（博学、审问、深思、明辨、笃行）：中庸绝非信手拈来，必须通过广泛学习、不耻下问、缜密思考、清晰辨析与躬行自省，才能在千万种方案中测定黄金平衡点。",
                "en": "Five Steps of the Mean: Moderation is never simplistic; broad study, thorough inquiry, deep reflection, sharp discernment, and earnest practice are vital to determining the golden mean amid countless options."
            },
            {
                "zh": "平衡木的比喻：极端主义极具诱惑且貌似英雄，中庸却像在险峻绝壁上走平衡木，唯有个人保持稳定，才能撬动整个社会的良性平衡。",
                "en": "The Balance Beam Metaphor: Extremism tempts with dramatic heroism, but the Mean walks a narrow balance beam over cliffs; maintaining personal equilibrium stabilizes society as a whole."
            },
            {
                "zh": "宗教极端主义的四大成因：精神封闭体的自足自享、设定“异教徒”概念挑起殊死对立、信众盲目让渡独立思考权给领袖、以及极端主义异化为宗教本身。",
                "en": "Four Roots of Religious Extremism: Closed spiritual ecosystems, branding rivals as infidels, congregations surrendering critical faculties to leaders, and extremism replacing genuine spiritual faith."
            },
            {
                "zh": "佛入中华的棱角磨损：释迦牟尼晚年走出苦行洞窟、回归常态，而佛教进入中国后更与山川艺术（敦煌壁画、雕塑名刹）融为一体，化作平民祖母亦能虔诚沐浴的宽容福泽。",
                "en": "Softening Dogma in China: Shakyamuni moved past ascetic mortification toward normalcy; upon reaching China, Buddhism fused with landscape, art, and Dunhuang frescoes, warmly accessible to everyday grandmothers."
            },
            {
                "zh": "弹性的文明优势：对比耶路撒冷与中东数千年剑拔弩张的“教条式认真”，中国文化所保有的松软、弹性与宽和，才是文明避祸延绵的最高智慧。",
                "en": "Civilizational Elasticity: Contrasted with millennia of rigid, militant dogmatism in the Middle East, Chinese culture's pliable, tolerant elasticity represents the ultimate survival genius of civilization."
            }
        ],
        "vocabulary": [
            {
                "word": "中庸之道",
                "pinyin": "zhōng yōng zhī dào",
                "en": "The Doctrine of the Mean",
                "explanationZh": "儒家核心哲学，指不偏不倚、恰到好处的中间值与寻常延续态。余秋雨先生强调，它是中国文化应对纷繁世局与防范极端的核心思维选择。",
                "explanationEn": "Core Confucian philosophy advocating the precise, golden midpoint and enduring normality; a paramount civilizational mindset guarding against destructive extremes."
            },
            {
                "word": "博学审问",
                "pinyin": "bó xué shěn wèn",
                "en": "Extensive Learning and Inquiring Without Shame",
                "explanationZh": "《中庸》五步前两步。博学即广博吸纳天下知识，审问即不耻下问、反复探求根由，是破除偏执与成见的前提。",
                "explanationEn": "The first two stages in The Doctrine of the Mean: acquiring broad knowledge and inquiring deeply without false pride, dispelling dogmatic prejudice."
            },
            {
                "word": "明辨笃行",
                "pinyin": "míng biàn dǔ xíng",
                "en": "Clear Discernment and Earnest Practice",
                "explanationZh": "《中庸》后两步。明辨指清晰判明是非与界限，笃行指脚踏实地认真践行并在行动中不断自省纠偏。",
                "explanationEn": "The culminating phases in The Doctrine of the Mean: discerning truth from fallacy with clarity, and earnestly implementing principles with continuous self-correction."
            },
            {
                "word": "平衡木",
                "pinyin": "píng héng mù",
                "en": "Balance Beam (Metaphor for Dynamic Equilibrium)",
                "explanationZh": "比喻中庸之道绝非平坦大路，而是在极其险峻与易失衡的现实悬崖上稳步前行的高难度动态平衡。",
                "explanationEn": "A vivid metaphor demonstrating that moderation is not a facile stroll, but maintaining dynamic, courageous equilibrium across perilous precipices."
            },
            {
                "word": "宗教极端主义",
                "pinyin": "zōng jiào jí duān zhǔ yì",
                "en": "Religious Extremism",
                "explanationZh": "将宗教教义绝对化、排他化甚至暴力化的极端思潮，常因自我封闭、树立异教徒敌人而给人类带来深重浩劫。",
                "explanationEn": "The absolutist, exclusionary perversion of religious tenets that dehumanizes others, instigating endless warfare and civilizational catastrophe."
            },
            {
                "word": "精神封闭体",
                "pinyin": "jīng shén fēng bì tǐ",
                "en": "Self-Enclosed Spiritual Entity",
                "explanationZh": "形容极端宗教或思想体系拒绝外界交流与自我纠偏，形成自给自足、孤芳自赏却极易走向偏狭的密闭系统。",
                "explanationEn": "An inward-looking ideological or religious bubble cut off from external reality, prone to fanaticism and mutual self-delusion."
            },
            {
                "word": "异教徒",
                "pinyin": "yì jiào tú",
                "en": "Heretic / Infidel",
                "explanationZh": "某些排他性宗教用以界定信仰之外人群的严苛标签，常常将非我族类的差异激化为必须肉体消灭的魔鬼对立。",
                "explanationEn": "A rigid dogmatic label weaponized by exclusionary creeds to dehumanize outsiders into absolute enemies or demonic foes."
            },
            {
                "word": "恶性竞争",
                "pinyin": "è xìng jìng zhēng",
                "en": "Vicious Rivalry / Destructive Conflict",
                "explanationZh": "指彼此失去妥协空间、陷入战壕与战火互不相让的殊死争夺，使民众长年生活于苦难深渊。",
                "explanationEn": "Zero-sum, escalatory conflict devoid of mutual compromise that locks nations into endless destruction and societal trauma."
            },
            {
                "word": "骨瘦如柴",
                "pinyin": "gǔ shòu rú chái",
                "en": "Emaciated / Reduced to Skin and Bones",
                "explanationZh": "成语。形容释迦牟尼早年苦行时日食一粒米、肋骨尽显的极端自戕状态，余秋雨先生指出大宗教必须走出此种极端气象。",
                "explanationEn": "Idiom describing severe emaciation; used to illustrate Shakyamuni's early ascetic mortification before discovering the luminous Middle Way."
            },
            {
                "word": "学究性",
                "pinyin": "xué jiū xìng",
                "en": "Pedantry / Scholastic Convolutions",
                "explanationZh": "指教义流于空洞繁琐的经院名相辩论，脱离民间人间烟火，最终导致学问生命力丧失的衰竭倾向。",
                "explanationEn": "Excessive scholastic pedantry and hair-splitting dogma detached from human life, precipitating intellectual decay and irrelevance."
            },
            {
                "word": "欢天喜地",
                "pinyin": "huān tiān xǐ dì",
                "en": "Exuberant Joy / Festive Celebration",
                "explanationZh": "成语。形容佛教融入中华文化后，化为敦煌彩绘、山水胜境、节日香火等温暖亲和、万民同乐的日常文化形态。",
                "explanationEn": "Idiom meaning jubilant joy; describes Buddhism's transformation in China into celebratory temple fairs, vibrant art, and accessible spiritual warmth."
            },
            {
                "word": "弹性哲学",
                "pinyin": "tán xìng zhé xué",
                "en": "Philosophy of Elasticity and Pliability",
                "explanationZh": "中国文化以柔克刚、松软宽厚、兼收并蓄的精神底盘，赋予文明经受历史风浪冲击而不致折断的终极免疫力。",
                "explanationEn": "The supple, magnanimous, and resilient core of Chinese civilization, absorbing ideological shocks without fracturing."
            }
        ]
    },

    "04-02": {
        "gistZh": "极端原教旨主义以“离佛一尺即是魔”划分非黑即白的逼仄禁区，而中国文化则以“离魔一尺即是佛”展现包容救赎的博大中道；近代中国偶尔出现的激进狂澜只是漫长文明史舞台上的“过场锣鼓”，温厚、不极端的常态才是维系千年的“正戏”脊梁。",
        "gistEn": "Extremist fundamentalism creates an unforgiving binary of 'one foot from the Buddha is the demon', walling off human life in suffocating taboos; Chinese wisdom counters with 'one foot from the demon is the Buddha', radiating redemptive grace. The radical surges of modern China are merely noisy percussion interludes on history's vast stage—the enduring, temperate mainstream is the true grand drama.",
        "highlights": [
            {
                "zh": "“离佛一尺”与“离魔一尺”：极端主义设定门槛极高的严苛禁区并视稍偏即魔；中国情理则放低门槛，“回头是岸，立地成佛”，以模糊宽和团结绝大多数。",
                "en": "One Foot From Demon/Buddha: Extremism restricts sanctity to a narrow sliver; Chinese wisdom expands grace: a single step away from vice instantly welcomes anyone into the light."
            },
            {
                "zh": "极端纯净的不道德：极端思想表面一尘不染，却因盲目树敌、视异见为魔鬼，甚至将狂热青少年绑上自杀炸弹而成为对生命的终极背叛。",
                "en": "Immorality of Fanatical Purity: Superficially immaculate, extremism manufactures endless enemies and weaponizes naive youths as suicide bombers—the ultimate betrayal of human life."
            },
            {
                "zh": "近代激进思潮的甲午根源：近代中国之所以一度显露激烈情绪，源自甲午战后国破家亡的剧痛反弹，大批救亡志士走上激进乃至暗杀之路，但此绝非中国文化之常态。",
                "en": "Post-1895 Trauma as Radical Root: Extreme outbursts in modern China stemmed from the existential trauma after the Sino-Japanese War; though radical paths arose, they never reflected cultural normalcy."
            },
            {
                "zh": "极端在华的短命与改头换面：西方极端宗教往往延绵数百年，而中国民众对极端主义的耐受期极短（仅一二十年），倒逼其迅速破产或改换包装。",
                "en": "Brevity of Extremism in China: While Western radicalisms endured for centuries, Chinese public tolerance was fleeting (10–20 years), swiftly producing revulsion and forcing extremists to collapse."
            },
            {
                "zh": "正戏与过场戏的比喻：若将五千年文明视作恢弘大戏，极端主义充其量是幕间尖锐嘈杂的“过场锣鼓”，非极端、重平衡的和平理性才是绵延不绝的“正剧”。
                "en": "Main Play vs. Interlude: Chinese history is a grand drama where radicalism was merely the deafening intermission percussion; the true continuous play has always been moderation."
            }
        ],
        "vocabulary": [
            {
                "word": "离佛一尺即是魔",
                "pinyin": "lí fó yī chǐ jí shì mó",
                "en": "One Foot from the Buddha is the Demon",
                "explanationZh": "极端主义与原教旨主义的严酷信条：容不下任何微小偏差或中间状态，稍有出入即被判为十恶不赦的魔鬼并施以毁灭。",
                "explanationEn": "Extremist fundamentalist dogma: denying middle ground, branding any fractional variance from strict orthodoxy as demonic heresy."
            },
            {
                "word": "离魔一尺即是佛",
                "pinyin": "lí mó yī chǐ jí shì fó",
                "en": "One Foot from the Demon is the Buddha",
                "explanationZh": "中国文化温厚宽和的民间情理：只要勇于脱离恶念迈出一小步，便立即被视为重归光明的同道，门槛极低而天地极宽。",
                "explanationEn": "Chinese compassionate common sense: turning a single step away from wrongdoing immediately grants entry into moral redemption."
            },
            {
                "word": "回头是岸",
                "pinyin": "huí tóu shì àn",
                "en": "Turn Your Head and There is the Shore",
                "explanationZh": "佛教成语，指犯下过失或身陷迷途之人，只要幡然悔悟、回心向善，救赎之岸便在咫尺之间。",
                "explanationEn": "Buddhist proverb: repentance is never too late; simply turning back from delusion brings moral salvation within reach."
            },
            {
                "word": "立地成佛",
                "pinyin": "lì dì chéng fó",
                "en": "Become a Buddha on the Spot",
                "explanationZh": "源自“放下屠刀，立地成佛”。形容中国文化给改恶从善者以最大宽容与最快接纳，不设不可逾越的清规门槛。",
                "explanationEn": "From 'lay down the cleaver and become a Buddha'; underscores Chinese culture's swift, unconditional welcome to reformed souls."
            },
            {
                "word": "逼雷池半步",
                "pinyin": "bī léi chí bàn bù",
                "en": "Forcing Beyond the Strict Boundary",
                "explanationZh": "典出“不敢越雷池一步”。指极端教条对真理与至善也构成窒息般的逼迫，令正常人与崇高者动辄得咎、寸步难行。",
                "explanationEn": "Alludes to crossing forbidden borders; conveys how fanatic purism paralyzes and suffocates genuine virtue with impossible strictures."
            },
            {
                "word": "千年一叹",
                "pinyin": "qiān nián yī tàn",
                "en": "A Sigh of a Thousand Years",
                "explanationZh": "余秋雨先生亲历考察人类各大古文明遗址的纪行著作，书中深沉记录了目睹中东等地孩童深陷仇恨与极端战火时的痛惜之情。",
                "explanationEn": "Yu Qiuyu's celebrated travelogue across ancient civilizations, capturing poignant grief over seeing children ensnared in generational hatred."
            },
            {
                "word": "哀鸿遍野",
                "pinyin": "āi hóng biàn yě",
                "en": "A Land of Wailing Sufferers / Devastated Realm",
                "explanationZh": "成语。比喻甲午战后近代中国惨遭外侮、生灵涂炭的悲惨情景，成为逼使志士仁人铤而走险激进化抗争的悲情土壤。",
                "explanationEn": "Idiom depicting widespread misery; paints modern China's national humiliation that drove desperate patriots down radical revolutionary paths."
            },
            {
                "word": "改头换面",
                "pinyin": "gǎi tóu huàn miàn",
                "en": "Change External Appearance / Rebranding",
                "explanationZh": "成语。比喻极端思潮在遭到中国大众本能厌弃之后，无法长期维系，只能不断变换名目口号以图卷土重来。",
                "explanationEn": "Idiom meaning changing external masks; reveals how radical dogmas in China, swiftly rejected by the public, must repeatedly rebrand themselves."
            },
            {
                "word": "边缘人",
                "pinyin": "biān yuán rén",
                "en": "Marginal Figures / Fringe Outliers",
                "explanationZh": "社会学概念，指游离于社会主流文化与常态秩序之外的群体。历史上的极端主义往往最先在边缘人身上爆发并表现得格外激烈。",
                "explanationEn": "Sociological term for individuals on the margins of mainstream society, where extremist ferocity typically ignites and screams loudest."
            },
            {
                "word": "反衬",
                "pinyin": "fǎn chèn",
                "en": "To Foil / Accentuate by Contrast",
                "explanationZh": "从反面映衬。边缘激进派在对抗不极端的中国主流文化时因屡遭冷遇而愈加狂躁，恰恰反衬出主流中庸本性的深厚定力。",
                "explanationEn": "Highlighting through contrast: the frantic noise of fringe radicals paradoxically demonstrates the unshakeable bedrock of the moderate mainstream."
            },
            {
                "word": "过场锣鼓",
                "pinyin": "guò chǎng luó gǔ",
                "en": "Percussion Interlude Between Scenes",
                "explanationZh": "戏剧术语。比喻中国历史上偶见的极端主义浪潮，不过是大戏剧幕间转折时短暂喧嚣的背景锣鼓，绝非戏剧的核心。",
                "explanationEn": "Theatrical metaphor: transient extremist convulsions in China were merely noisy intermissions, never the essence of civilization."
            },
            {
                "word": "正剧",
                "pinyin": "zhèng jù",
                "en": "The Grand Main Play",
                "explanationZh": "与过场戏相对，指中国五千年文明绵延不断、崇尚和平包容、注重百姓安居乐业的主体精神叙事。",
                "explanationEn": "The substantive, heroic main drama of history—representing China's enduring cultural mainstream of moderation, tolerance, and human flourishing."
            }
        ]
    },

    "04-03": {
        "gistZh": "极端的扣帽子推理必将陷入毁灭生命尊严与生活基石的荒诞困境，中国以血缘亲情与人伦底线筑起终极防波堤；中庸之道不仅是一种避免“矫枉过正”的方法论，更是孔子赞颂的“至德”——如盛唐设波斯都护府化解文明死斗一般，化干戈为玉帛，化方法为最高道德。",
        "gistEn": "Deductive radical extremism inevitably degenerates into absurd dilemmas that subvert human dignity and the foundations of livelihood, halted only by China's immovable bedrock of familial and filial ethics. The Doctrine of the Mean is far more than a corrective against over-correction; it is Confucius's revered 'Zhide' (Supreme Virtue)—exemplified by Tang China establishing the Persian Protectorate to avert an ancient world war, elevating tactical balance into the consummate moral triumph of civilization.",
        "highlights": [
            {
                "zh": "文革荒诞逻辑与“老朽滚蛋”困境：造反派层层推导将所有经历过民国的长辈归为敌对，提出40岁滚蛋口号，却瞬间颠覆了自我生命源起与父母衣食供给，自掘绝境。",
                "en": "The 'Old Fogies' Dilemma: Radical deduction labeled all elders as enemies, shouting for those over 40 to be ousted—only to instantly subvert the rebels' own existence and parental livelihood."
            },
            {
                "zh": "撞到文化南墙：亲情伦理是中国文化的坚实地基，任何激进民粹在撞上家庭伦理这一终极禁制时，喧嚣狂暴皆被迫哑火消退。",
                "en": "Colliding With Cultural Bedrock: Familial ethics forms the bedrock of Chinese civilization; radical populism ground to a halt the moment it collided with ancestral filial reverence."
            },
            {
                "zh": "反对“矫枉必须过正”：矫枉过正实为左右摇摆之始，用力过猛将倾覆天地定力；中国中庸坚信天地之秤砣在于坚守中道。",
                "en": "Rejecting 'Overcorrection': Righting wrongs through excess merely sparks violent oscillations; Chinese culture trusts that cosmic stability resides in steadfast moderation."
            },
            {
                "zh": "批评美国单边主义：年轻强权凭借力量自信傲视多元文化，以自身尺度重组世界，实乃高傲的单边极端主义，只会点燃无法扑灭的复仇之火。",
                "en": "Critique of Unilateralism: Reckless global restructuring rooted in young imperial hubris is simply another face of extremism, igniting fires it lacks the wisdom to quench."
            },
            {
                "zh": "唐朝化解世界大战的盛世气派：公元七世纪面对波斯求援，唐朝不盲目卷入与阿拉伯的正面血战，而是创设“波斯都护府”庇护文明火种，展现以中庸化解世界浩劫的“至德”。
                "en": "Tang's Supreme Virtue (Zhide): When 7th-century Persia pleaded for aid against Arab conquest, Tang created the Persian Protectorate rather than launching world war, elevating moderation to supreme virtue."
            }
        ],
        "vocabulary": [
            {
                "word": "逻辑困境",
                "pinyin": "luó jí kùn jìng",
                "en": "Logical Dilemma / Absurd Dead End",
                "explanationZh": "指极端言论在层层推理后陷入自相矛盾的荒谬绝境（如造反派口号最终否定了生养自己的父母与自我尊严）。",
                "explanationEn": "A self-negating intellectual cul-de-sac created when fanatical deductions logically implode (e.g., rebels calling to oust their own parents)."
            },
            {
                "word": "民粹浪潮",
                "pinyin": "mín cuì làng cháo",
                "en": "Populist Frenzy / Mob Sentiment",
                "explanationZh": "以煽动群体盲从和激烈口号为特征的非理性社会狂澜，往往导致理性失序与极端分子篡夺话语权。",
                "explanationEn": "A wave of emotional, mob-driven populism where demagogues shout down nuanced reason with belligerent slogans."
            },
            {
                "word": "义正词严",
                "pinyin": "yì zhèng cí yán",
                "en": "Righteous in Tone / Speciously Severe",
                "explanationZh": "成语。本指道理正当而言辞严正；余秋雨先生在此指极端派常披着道德绝对正确的伪善外衣进行残酷政治迫害。",
                "explanationEn": "Idiom for righteous speech; here characterizing the moralistic posturing weaponized by radicals to persecute ordinary lives."
            },
            {
                "word": "撞到南墙",
                "pinyin": "zhuàng dào nán qiáng",
                "en": "Hitting a Brick Wall / Reality Check",
                "explanationZh": "熟语。比喻狂热的极端主义在践踏传统伦理底线时，遭到千百年亲情伦理的坚决抵抗而不得不败退收敛。",
                "explanationEn": "Metaphor for meeting an immovable obstacle; describes how political fanaticism shattered against the unyielding wall of familial ethics."
            },
            {
                "word": "亲情伦理",
                "pinyin": "qīn qíng lún lǐ",
                "en": "Familial and Filial Ethics",
                "explanationZh": "中华文明以血缘孝敬与长幼相扶为核心的道德根基，是抵御一切虚妄政治狂热与道德暴力的最终防波堤。",
                "explanationEn": "The sacred bond of filial affection and kinship that serves as the ultimate moral circuit breaker against political hysteria."
            },
            {
                "word": "矫枉必须过正",
                "pinyin": "jiǎo wǎng bì xū guò zhèng",
                "en": "To Right a Wrong One Must Overcorrect",
                "explanationZh": "一种为极端行为辩护的激进思维。余秋雨先生尖锐指出，“过正”正是剧烈左右摇摆与灾难的开端，万不可取。",
                "explanationEn": "Radical dogma excusing excess; Yu Qiuyu refutes this, proving that overcorrection initiates endless violent oscillations."
            },
            {
                "word": "天地秤砣",
                "pinyin": "tiān dì chèng tuó",
                "en": "Balance Weight of Heaven and Earth",
                "explanationZh": "生动的哲学比喻，指世间公道与历史规律自有其客观的定力平衡，绝非人力凭借极端狂躁所能随意左右。",
                "explanationEn": "Metaphor indicating the innate moral equilibrium and cosmic weight of history that cannot be bent by transient human fanaticism."
            },
            {
                "word": "单边主义",
                "pinyin": "dān biān zhǔ yì",
                "en": "Unilateralism",
                "explanationZh": "强权国家无视国际规则与文明多样性，企图以自身意志强加全球的傲慢做法，本质上是另一种极端主义。",
                "explanationEn": "Imperial hubris disregarding international consensus and cultural diversity, imposing its will as a form of hegemonic extremism."
            },
            {
                "word": "能征善战",
                "pinyin": "néng zhēng shàn zhàn",
                "en": "Battle-Hardened and Formidable",
                "explanationZh": "成语。形容军队作战勇猛善战；指7世纪如日中天、势不可挡横扫西亚建立浩瀚帝国的阿拉伯铁骑。",
                "explanationEn": "Idiom describing formidable military prowess; references the 7th-century Arab armies sweeping across West Asia."
            },
            {
                "word": "波斯都护府",
                "pinyin": "bō sī dū hù fǔ",
                "en": "Persian Protectorate of the Tang Empire",
                "explanationZh": "唐高宗时期于中国西疆为流亡的波斯萨珊王室设立的行政建制，体现了盛唐不妄起战端却施以文明庇护的中庸气魄。",
                "explanationEn": "The administrative protectorate created by Tang China for the exiled Persian royal court, sheltering Persian civilization without waging world war."
            },
            {
                "word": "血气方刚",
                "pinyin": "xuè qì fāng gāng",
                "en": "Rash Impetuosity / Hot-Blooded Passion",
                "explanationZh": "成语。指青年人精力旺盛但易冲动用事；大国决策若仅凭一时义愤出兵，势必引燃毁坏文明的世界浩劫。",
                "explanationEn": "Idiom meaning youthful impetuosity; statesmanship must resist hot-headed impulses to avoid disastrous international conflagrations."
            },
            {
                "word": "至德",
                "pinyin": "zhì dé",
                "en": "Supreme Virtue / Transcendent Morality",
                "explanationZh": "语出孔子《论语》“中庸之为德也，其至矣乎”。指中庸之道从处事方法论升华为终结战争、庇护苍生、维系文明的最高道德境界。",
                "explanationEn": "Confucius's appraisal: 'How transcendent is the virtue of the Mean!' Elevating moderation from a tactical technique to the highest ethical summit of civilization."
            }
        ]
    },

    "04-04": {
        "gistZh": "社会运行固赖中庸保全长寿，而艺术创造却亟需突破常轨的“异态补充”；中庸之道虽赋予中华民族超强耐力，却也潜藏着滑向庸俗平庸的宿命局限，唯有以李白屈原式的极品之美提振心神，并依托科举制度这一“文化索道”贯通上下，方能成就生生不息的文明奇迹。",
        "gistEn": "While civilizational stability relies on the Mean to ensure survival, artistic genius demands 'heteromorphic compensation' born of extreme passion; the Mean endowed Chinese culture with unmatched longevity yet bore the risk of conformist mediocrity. Only by infusing everyday balance with rare, consummate beauty (like Li Bai's ecstasy and Qu Yuan's tragic exiles), and operationalizing societal mobility through the Imperial Examination System (Keju) as a cultural lifeline, could civilization scale unprecedented summits.",
        "highlights": [
            {
                "zh": "戏剧的中庸“大团圆”与希腊悲剧：中国传统戏剧长于悲欢离合终归于“合”，而希腊悲剧在生命绝壁上的呼号更能带来审美的极致震撼。",
                "en": "Dramatic Reconciliation vs. Greek Tragedy: Chinese drama softened grief into harmonious reunions, whereas Greek tragic cries from existential cliffs achieve raw aesthetic catharsis."
            },
            {
                "zh": "艺术上的“异态补充”：日常生活中严防极端以求和谐，精神世界中则需要李白之狂放、屈原之远徙、曹雪芹之探索等极端罕见之美来提振民族心神。",
                "en": "Heteromorphic Compensation in Art: Ordinary life abhors extremes, but the soul requires the sublime wildness of Li Bai, Qu Yuan, and Cao Xueqin to elevate human consciousness."
            },
            {
                "zh": "中庸之道的局限与平庸危险：中庸并非完美无缺，面对决断与突破时容易徘徊错失良机，甚至退化为“你好我好大家好”的庸人哲学；文明守中却绝不可反对登高。",
                "en": "Limits & Mediocrity of the Mean: Moderation can induce hesitation, miss breakthroughs, and degrade into philistine conformism; the Mean must never forbid scaling summits."
            },
            {
                "zh": "科举制度——文化的生命索道：前七项长寿原因皆为分散元素，而一千三百年的科举制度有如一条巨型缆绳，将整个民族的知识分子聚合为文官治理力量，完成文化的终极实践。",
                "en": "Imperial Examination as Cultural Cableway: 1,300 years of Keju united individual virtues into a collective national institution, pulling all cultural strengths into practice."
            },
            {
                "zh": "选拔文官而非选拔文学家：澄清对状元诗文的千古误读，科举核心不是遴选顶尖文豪，而是为庞大帝国系统性选拔德才兼备的治理阶层，成为世界文明史上的宏伟工程。",
                "en": "Bureaucratic Stewards, Not Literary Idols: Clarifying a historic misconception—the imperial exams were built to recruit skilled civil administrators for a continent-sized nation, not prize poets."
            }
        ],
        "vocabulary": [
            {
                "word": "悲欢离合",
                "pinyin": "bēi huān lí hé",
                "en": "Joys, Sorrows, Partings, and Reunions",
                "explanationZh": "成语。指人世间喜怒哀乐的普遍遭遇；中国古典戏曲讲求悲欢离合终归于“大团圆”的中庸审美结构。",
                "explanationEn": "Idiom encapsulating the vicissitudes of human life; reflects traditional Chinese drama's affinity for ultimate harmonious reconciliation."
            },
            {
                "word": "异态补充",
                "pinyin": "yì tài bǔ chōng",
                "en": "Heteromorphic Compensation / Aesthetic Counterbalance",
                "explanationZh": "美学概念。生活层面崇尚中庸和谐，而在艺术与精神层面则必须借助极端的审美张力来打破平庸、提振心神。",
                "explanationEn": "Aesthetic concept: while practical life adheres to peaceful moderation, the soul requires intense, unconventional beauty to transcend mediocrity."
            },
            {
                "word": "中国极端美学",
                "pinyin": "zhōng guó jí duān měi xué",
                "en": "Chinese Aesthetics of Extremes",
                "explanationZh": "余秋雨先生的美学专著，深入论述屈原流放、李白狂放、曹雪芹红楼梦等在生命极限边际绽放的罕见极品之美。",
                "explanationEn": "Yu Qiuyu's treatise exploring how Chinese masterpieces (Qu Yuan, Li Bai, Dream of the Red Chamber) touched existential edges to birth sublime beauty."
            },
            {
                "word": "罕见之美",
                "pinyin": "hǎn jiàn zhī měi",
                "en": "Rare and Sublime Beauty",
                "explanationZh": "突破平庸日常、在精神边际与决绝处迸发出的极高艺术境界，是滋养民族心灵不可或缺的精神养分。",
                "explanationEn": "Transfinitary beauty born at emotional extremes, offering invaluable spiritual nourishment to complement mundane life."
            },
            {
                "word": "庸人哲学",
                "pinyin": "yōng rén zhé xué",
                "en": "Philistine Conformism / Mediocre Complacency",
                "explanationZh": "对中庸之道的低俗化误读，表现为抹杀原则、不求进取、“你好我好大家好”的滑头做派，是创新的最大阻碍。",
                "explanationEn": "A vulgar corruption of the Mean: unprincipled complacency, passive conflict avoidance, and resistance to bold breakthrough."
            },
            {
                "word": "固守中庸",
                "pinyin": "gù shǒu zhōng yōng",
                "en": "Steadfastly Upholding the Mean",
                "explanationZh": "在纷繁动荡的现代世界，坚定保持内心理性平衡，不受极端思潮蛊惑，脚踏实地走稳人生道路。",
                "explanationEn": "Firmly anchoring oneself in moderation and rational balance amid polarized modern extremes."
            },
            {
                "word": "登高",
                "pinyin": "dēng gāo",
                "en": "Ascending Heights / Scaling Great Summits",
                "explanationZh": "象征向卓越境界攀登。中庸之道并不排斥登高探索，但要求步步走在中间、脚踏实地，而非在悬崖边弄险作秀。",
                "explanationEn": "Metaphor for pursuing civilizational and personal summits: walking steadily in the center rather than theatrical grandstanding on precipices."
            },
            {
                "word": "科举制度",
                "pinyin": "kē jǔ zhì dù",
                "en": "The Imperial Examination System",
                "explanationZh": "中国古代通过分科考试选拔官员的开创性制度，打破贵族门阀垄断，延续一千三百年，是中华文化长寿的第八大关键因素。",
                "explanationEn": "China's meritocratic civil service examination spanning 1,300 years, dismantling aristocratic monopoly and anchoring cultural longevity."
            },
            {
                "word": "生命索道",
                "pinyin": "shēng mìng suǒ dào",
                "en": "Lifeline Cableway of Cultural Vitality",
                "explanationZh": "余秋雨先生提出的宏大隐喻：科举如同一条贯穿千年的巨大生命索道，将散落的文化优势拉动聚合为庞大的民族实践行动。",
                "explanationEn": "Yu Qiuyu's vivid metaphor: the examination system acted as an immense cable hauling all other cultural advantages into dynamic living practice."
            },
            {
                "word": "十万进士",
                "pinyin": "shí wàn jìn shì",
                "en": "A Hundred Thousand Jinshi",
                "explanationZh": "余秋雨先生关于科举制度的长篇文化散文与专著，深刻剖析了科举对中国社会结构、士人命运与政治文明的深远塑造。",
                "explanationEn": "Yu Qiuyu's seminal book analyzing the Keju system, detailing how it shaped Chinese social mobility, bureaucracy, and intellectual destiny."
            },
            {
                "word": "浩浩荡荡",
                "pinyin": "hào hào dàng dàng",
                "en": "Vast and Mighty / Resolute Legions",
                "explanationZh": "成语。形容广阔宏大、势不可挡；在此指科举制度为幅员辽阔的中华大一统帝国源源不断培育出浩瀚的文官治理队伍。",
                "explanationEn": "Idiom describing an expansive, majestic army; conveys the vast cohort of educated civil servants generated to govern the colossal realm."
            },
            {
                "word": "文官管理",
                "pinyin": "wén guān guǎn lǐ",
                "en": "Civil Bureaucratic Governance",
                "explanationZh": "科举制度的核心本质：非选拔文豪骚客，而是为天下选拔兼具伦理道德与行政素养的文职行政官，支撑起千年的国家秩序。",
                "explanationEn": "The core functional goal of the imperial exams: selecting competent ethical bureaucrats rather than poetic prodigies to administer a continent-sized nation."
            }
        ]
    },
'''

with open("build_deep_summaries.py", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Insert into LESSON_SUMMARIES dictionary right after "03-02": { ... },
target_after_03_02 = '        ]\n    },\n\n    4: {'
replacement_with_new = '        ]\n    },\n' + new_summaries_code + '\n    4: {'

if target_after_03_02 in content:
    content = content.replace(target_after_03_02, replacement_with_new, 1)
    print("Successfully inserted 04-01 through 04-04 summaries into LESSON_SUMMARIES!")
else:
    print("Warning: target_after_03_02 not found! Checking alternative...")
    idx = content.find('    4: {')
    if idx != -1:
        content = content[:idx] + new_summaries_code + '\n' + content[idx:]
        print("Inserted before 4: {")

# 2. Add insertion logic for 04-01, 04-02, 04-03, 04-04 into main()
sub_episodes_main_code = '''
    # Ensure 04-01, 04-02, 04-03, 04-04 exist and are properly inserted after 04
    episodes_04 = [
        ("04-01", "中国文化的优势：避开宗教极端主义", 120514075, "lessons/04-01_中国文化的优势：避开宗教极端主义", "quote_card.jpg", 664.97),
        ("04-02", "正戏和过场戏：中国文化到底极不极端", 120713800, "lessons/04-02_正戏和过场戏：中国文化到底极不极端", "quote_card.jpg", 724.40),
        ("04-03", "至德：从方法论变成道德论的中庸之道", 120931445, "lessons/04-03_至德：从方法论变成道德论的中庸之道", "quote_card.jpg", 1013.89),
        ("04-04", "极端之美：平庸结构的精彩补充", 121844261, "lessons/04-04_极端之美：平庸结构的精彩补充", "quote_card.jpg", 742.74)
    ]

    last_index = "04"
    for idx_str, title_str, track_id_val, folder_path_val, card_name, dur_val in episodes_04:
        zh_f = os.path.join(base_dir, folder_path_val, "transcript.md")
        en_f = os.path.join(base_dir, folder_path_val, "english_transcript.md")
        zh_txt_val = open(zh_f, encoding='utf-8').read() if os.path.exists(zh_f) else ""
        en_txt_val = open(en_f, encoding='utf-8').read() if os.path.exists(en_f) else ""
        
        existing_ep = next((l for l in lessons if str(l.get('index')) == idx_str), None)
        if existing_ep:
            existing_ep['folderName'] = folder_path_val
            existing_ep['audioPath'] = f"./{folder_path_val}/audio.m4a"
            existing_ep['quoteCardPath'] = f"./{folder_path_val}/{card_name}"
            existing_ep['transcriptZh'] = zh_txt_val
            existing_ep['transcriptEn'] = en_txt_val
            existing_ep['duration'] = dur_val
            existing_ep['title'] = title_str
            existing_ep['trackId'] = track_id_val
        else:
            new_ep = {
                "index": idx_str,
                "title": title_str,
                "trackId": track_id_val,
                "folderName": folder_path_val,
                "audioPath": f"./{folder_path_val}/audio.m4a",
                "quoteCardPath": f"./{folder_path_val}/{card_name}",
                "transcriptZh": zh_txt_val,
                "transcriptEn": en_txt_val,
                "duration": dur_val
            }
            # Find position after last_index
            pos = -1
            for i, l in enumerate(lessons):
                if str(l.get('index')) in [last_index, str(int(last_index) if last_index.isdigit() else last_index)]:
                    pos = i + 1
                    break
            if pos != -1:
                lessons.insert(pos, new_ep)
            else:
                lessons.append(new_ep)
            print(f"Inserted lesson {idx_str} into lessons list")
        last_index = idx_str
'''

# Find where 03-02 ends in main()
target_main_hook = '        print("Inserted lesson 03-02 into lessons list")'
if target_main_hook in content:
    content = content.replace(target_main_hook, target_main_hook + '\n' + sub_episodes_main_code, 1)
    print("Successfully added 04 sub-episodes insertion logic to main()!")
else:
    print("Warning: target_main_hook not found in main()!")

with open("build_deep_summaries.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Saved updated build_deep_summaries.py successfully.")
