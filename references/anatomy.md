> 本文件是 `style/01_ANATOMY.md` 的随 skill 副本，路径指向已改写为项目内相对位置。

# 01 · 文风解剖：十二件装置

> 数据来源：`data/corpus/`（954 篇，537 万词，1960–1979）。
> 频次口径为「每 10 万词」，由 `scripts/count_markers.py` 生成，逐项明细见 reports/marker_counts.md（项目内 `../reports/marker_counts.md`）。
> 所有例句保留原文，标注 `doc_id`，可回溯 PDF；OCR 明显错字以 `[ ]` 校正。

---

## 0. 先破除三个误会

在拆解之前，必须先说清"波士顿婆罗门余韵"**不是**什么，否则学出来是赝品。

**误会一：它是一种华丽的长句文风。**
不是。语料句均长 **23.5 词**，中位数 **21 词**。这个长度和 2015–24 年的论文（24.9 词）几乎一样。真正的差别是**长短交错**：句长变异系数 0.61（现代 0.46，AI 0.23）。他们的长句不靠形容词堆叠，而靠**从句的层级**：条件、让步、原因一层层垫在主句之前，最后才落下判断。

**误会二：它靠"多用 we"显得有人味。**
不是，而且恰好相反。1960 年代论文的 `we` 密度（**0.72 次/千词**）**低于**现代论文（5.78）与 AI（5.28）。那个时代的分工是：**操作句用被动（26.4 次/千词，是 AI 的 3.4 倍），判断句才用 we**。距离感来自情绪克制，不是人称频率。详见 [02_EVIDENCE.md](02_EVIDENCE.md)。

**误会三：它古色古香，满是 whilst、thou、拉丁文。**
不是。`whilst` 是英式用法，语料里几乎不见；拉丁语以 `in vitro / in vivo / de novo` 这类**技术必需**为主。真正带古意的是**连接词与副词**（hitherto, thereby, invariably, appreciable），它们的功能不是装饰，是让因果关系在句内完成。

---

## 1. 三条底层原则

十二件装置都是这三条的派生物。学不会原则，装置就会变成 cosplay。

| 原则 | 内容 | 反面 |
| --- | --- | --- |
| **克制（restraint）** | 不宣誓重要性，不预告贡献，不用形容词抬高结论。重要性由读者判断。 | "This is a crucial finding that sheds light on..." |
| **归属（attribution）** | 知识属于具体的人：谁的菌株、谁的方法、谁的批评。不属于"the literature"。 | "Previous studies have shown that..." |
| **礼貌（courtesy）** | 假设读者同行、聪明、有时间。对自己的无知坦白，对别人的贡献记名。 | "It is important to note that..."（假设读者不聪明） |

---

## 2. 十二件装置

### ⑴ 从问题开场，不从"重要性"开场

**做法**：第一段承认前人已知，第二段指出未知，然后才是"本研究做了什么"。开场句不出现 crucial / important / significant / novel。

> "The experiments to be described were designed to approach the following type of question: Will the differentiated state of a tissue cell survive multiple divisions *in vitro*?"
> — `pnas-1960-PMC223078`（Holtzer 等，软骨细胞去分化）

> "It is recognized that microorganisms of the psittacosis group are contained within a rigid envelope (Hamre, Rake, and Rake, 1947), which is highly resistant to enzymes..."
> — `asm-1960-PMC278902`（Jenkin，细胞壁制备）

**时代逻辑**：作者假定读者已经知道这件事重要，否则不会翻开这本刊。宣誓重要性等于侮辱读者的判断力。

**AI 对照**：`In recent years, X has emerged as a crucial area of research, attracting considerable attention...` —— 语料中 "in recent years" 仅 1.25 次/10 万词，且多出现在综述的**第二页**，不在开篇。

**处方**：首句写"已知"，次句写"但是"，第三句写"所以我们做了"。全段禁用程度副词。

---

### ⑵ 周期性长句：判断落在句末

**做法**：把条件、让步、时间、原因从句前置，主句最后落。中文读者会觉得"绕"，但英语里这是**把结论留到最后一刻**的修辞——它让读者跟着推理走，而不是先接受结论再补理由。

> "Although this antibiotic strongly inhibits protein synthesis, it has little or no effect on protein degradation in nongrowing *E. coli* (74); the amino acids which are released from protein accumulate, since their reincorporation into protein is inhibited."
> — `asm-1961-PMC441072`

**数据**：句长中位数 18 词、p90 36 词；**4.7% 的句子含分号**。更关键的区分在**节奏的不均匀**：句长变异系数 1960–79 为 **0.61**，现代论文 0.46，AI 样本只有 **0.23**——AI 的句子高度同质。三组句均长几乎相同（23.5 / 24.9 / 23.9），所以"老论文句子长"是错觉：它只是**偶尔很长**。

**AI 对照**：AI 腔调的典型节奏是"主句先行 + 解释后置"，且句子长度高度均匀（18–24 词震荡），缺乏周期性。

**处方**：每段至少一句"从句前置、主句收尾"。写完检查：把主句提到句首是否更有力？如果更有力，说明你写的是 AI 腔。

---

### ⑶ 分号是思想的分节符

**做法**：两个对等判断放进一次呼吸，用分号分开。分号两侧必须是**并列关系**，不是主从关系；写成分号就意味着"这两件事同等重要，且互相解释"。

> "In the micrographs of the third case, the fibrillar material did not show the periodicity of the earlier cases; however, it was observed to have a density similar to that of the Z-line, but no other structural relationship to the Z-line was shown."
> — `pnas-1965-PMC219911`

**数据**：**5.3% 的句子含分号**（13,360 / 284,454 句）。三组对照：1960–79 **3.52 次/千词**、2015–24 2.47、AI 样本 **0.00**。AI 写不出分号——它连一个都没有。

**AI 对照**：AI 文本几乎不用分号，改用破折号（—）或拆成两句短句。语料里长破折号只有 **2 次 / 537 万词**（0.0004‰），而 AI 样本每千词 5.1 个。破折号是当代排版习惯，不是那个时代的。

**处方**：每 3–5 句用一次分号。分号两侧各是一个完整判断，长度大致对称。

---

### ⑷ "我们"只用来承担判断，不用来叙述操作

**做法**：观察与操作一律用被动（"the enzyme was purified"、"lactate was estimated"），**只有下判断时才出现 "we"**（"we believe", "we interpret", "we are unable"）。谁下的结论，谁署名；谁做的操作，不需要署名。

> "The electron density map in this region of the molecule is well defined, and we believe that our current interpretation is unlikely to be in error."
> — `jbc-1974-s0021-9258-19-42067-x`

> "In view of the ease with which protein-polysaccharide components are solubilized from isolated cell walls on treatment with dilute alkali, one is led to consider the possibility that ester bonds between glucan and the protein of GMP may have been cleaved."
> — `asm-1963-PMC441190`

**数据（这一条最容易被误学，务必看清）**：`we` / 千词 = 1960–79 **0.72**、2015–24 **5.78**、AI **5.28**。**老论文用 "we" 比现代论文少得多**；与之相对，被动式 26.4 / 22.1 / 7.8——老论文的被动密度是 AI 的 3.4 倍。

所以规则不是"多写 we"，而是**分工**：操作给被动，判断给 we。现代论文与 AI 的问题是 `we` 泛滥（"we performed", "we observed", "we then analyzed"），把 `we` 变成了流水账的主语。

**AI 对照**：`This study demonstrates...` / `These findings suggest...` / `It can be concluded that...` —— 用抽象名词做主语，把责任推给"研究"这个不存在的实体；或者相反，用 `we` 做全程流水账主语，两个极端都是逃避。

**处方**：一段之内，**被动句占多数**；`we` 每 1000 词出现 0.5–1.5 次，且每次都跟着判断动词（believe / interpret / cannot / have been unable / are inclined）。**不要用"本研究"承担任何论断。**

---

### ⑸ 曲言（litotes）：把情绪压到句子底下

**做法**：该说"完全不知道"时说"我们尚未能确定"；该说"这很可疑"时说"这不能排除"。这不是怯懦，是教养——**确信才敢低调，虚弱才会夸张**。

> "In the meantime, it would be unwise to draw general conclusions from the reports of habitual abortion due to *L. monocytogenes*."
> — `asm-1966-PMC440999`

> "As yet, we do not know why the streptococcal L-form fails to synthesize a cell wall."
> — `asm-1965-PMC441282`

> "We consider them to be representatives of a single species, but we have been unable to identify it with certainty with any of the numerous nomenspecies of *Gloeocapsa* described by Geitler (28)."
> — `asm-1971-PMC378380`（Stanier 等，蓝细菌综述）

**数据**：10.6 次/10 万词，**32.6% 的论文出现过**。

**AI 对照**：`Further research is needed to fully elucidate the underlying mechanisms.` —— 用"需要更多研究"敷衍，而不是说出"我们不知道哪一步"。

**处方**：承认无知要给**颗粒度**——不知道"为什么 L 型不能合成细胞壁"，而不是"机制尚不清楚"。

---

### ⑹ 把知识归于人

**做法**：引用不是"文献表明"，而是"某人指出/某人告知/按某人的方法"。给头衔，给具体贡献。

> "As Professor Hatch will report, only those particles in the size range below 5 μ can penetrate readily to the alveoli."
> — `asm-1961-PMC441089`（同一场会议的另一篇报告，现场感）

> "The Hfr P3 ... arose spontaneously from 58-161 (W6) in the hands of Jacob and Wollman (49, 51, 52; 54, p. 162)."
> — `asm-1972-PMC408331`（Bachmann，*E. coli* K-12 谱系综述）

> "...we purified the virus-associated nuclease by chromatography on DEAE-cellulose and phosphocellulose ... essentially following the procedure of Kacian et al. (13)"
> — `pnas-1972-PMC389771`

**数据**：25.2 次/10 万词，33.5% 的论文出现过。（"personal communication"、"unpublished data" 的大量使用也是同一装置：把口头知识正式记账。）

**AI 对照**：`Previous studies (Smith et al., 2019; Jones et al., 2021) have demonstrated...` —— 用括号埋人，且从不给头衔、不给态度。

**处方**：一段里至少出现一次**具名的人**（Dr./Professor/某人的实验室），并说明此人做了什么。

---

### ⑺ 致谢的礼仪

**做法**：致谢是文风浓度最高的地方。三件事必须做：**称名、称具体贡献、用谦辞**。称呼用 Miss/Mrs./Dr./Professor（那个时代仍区分）。

> "Acknowledgment—The authors are grateful to Miss Theresa Fiorino for her technical assistance in this investigation."
> — `jbc-1962-s0021-9258-18-50113-7`

> "The authors wish to acknowledge the technical assistance of Joy W. [姓氏]..."
> — `asm-1971-PMC416311`

> "We wish to thank Marjorie Shoemaker, Amy Satran, and Neal Satran for their technical aid in these investigations, and the nurses and technical staff of the Strong Memorial Hospital Clinical Research Center for their valuable help."
> — `jci-1978-PMC371838`

> "The authors are indebted to the following for furnishing many of the strains used in these studies: ..."
> — `asm-1967-PMC276916`

**数据**：6.2 次/10 万词，29.7% 的论文出现（致谢分节可自动识别的占 27.5%，其余因版式未切出）。

**一个必须纠正的刻板印象**：`It is a pleasure to acknowledge` 在 954 篇里只出现 **9 次（9 篇）**。真正的"工作马"是另外三句：

| 句式 | 次数 / 覆盖篇数 |
| --- | ---: |
| `this investigation was supported by …`（资助致谢） | 497 / 495 |
| `we wish to thank …` | 100 / — |
| `We are indebted to …` | 53 / — |
| `It is a pleasure to acknowledge …` | **9 / 9** |

所以"pleasure"公式是**低频文学化变体**，能写出惊艳效果，但**不能当默认开头**——满篇 pleasure 反而不像那个年代。

**Ai 对照**：`We thank the anonymous reviewers for their valuable comments.` —— 无人名、无具体贡献、无温度。

**处方**：致谢里必须出现**至少一个具体人名 + 一件具体的事**（赠菌株、教技术、读草稿、提供抗体）。开头用 `It is a pleasure to acknowledge` / `We are indebted to` / `The authors wish to thank`。

---

### ⑻ 古雅连接词：让因果在句内闭合

**做法**：`hitherto`（迄今）、`thereby`（由此）、`whereby`（凭此）、`insofar as`（就……而言）、`notwithstanding`、`invariably`、`appreciable`、`markedly`。它们的功能是**在一个句子里完成因果闭合**，省掉一个从句。

> "Such decreases are often, but not invariably, observed in control groups."
> — `pnas-1979-PMC411931`

> "...thereby indicating that a thermal lesion(s) in the cells has taken place (157)."
> — `asm-1975-PMC413900`

> "This bactericidal action was markedly reduced when the growth rate was lowered..."
> — `asm-1961-PMC441072`

**数据**：26.0 次/10 万词，**54.8% 的论文出现过**（覆盖面最广的装置之一）。

**但请注意**：这一族**不是**区分 1960 年代与现代论文的判据——独立测量显示现代论文的`hitherto/whereby/inter alia` 类词密度（0.28/千词）反而高于本语料（0.13），而 AI 的"古语"几乎全来自一个词 `thereby`。所以它是**风格装置**，不是**年代指纹**；不要靠堆古词冒充老论文。详见 [02_EVIDENCE.md](02_EVIDENCE.md) §2④。

**AI 对照**：`This leads to an increased risk, which in turn results in...` —— 用 "which in turn" 链式堆叠，每步都多一个从句。

**处方**：每 1000 词 1–3 个，集中在讨论节。**不要堆砌**——一个句子里出现两个以上古雅词，就是模仿秀。

---

### ⑼ 拉丁语：圈内暗号，不是装饰

**做法**：`in vitro / in vivo / de novo / in situ` 是技术必需，正常用。**修辞性拉丁**（`prima facie`、`a fortiori`、`inter alia`、`mutatis mutandis`）极少，用一次就够，且必须真的省字。

> "The base compositional data therefore provide *prima facie* evidence that the existing classification of unicellular blue-green algae on the basis of structural characters has very poor taxonomic resolving power."
> — `asm-1971-PMC378380`

> "...and they interpreted this observation as evidence of a release or activation of a previously synthesized protein, rather than of synthesis *de novo*."
> — `asm-1961-PMC441072`

**数据**：拉丁语族 65.8 次/10 万词、51.0% 的论文出现，但其中 **in vitro / in vivo 占绝大多数**。

**必须纠正的第二个刻板印象**：格言式拉丁语在 537 万词里**基本为零**——`mutatis mutandis`、`a fortiori`、`ipso facto`、`pari passu` 各 **0 次**，`inter alia`、`in toto` 各 1 次。中文写作圈常把"拉丁格言"当成"博雅文风"的标志，**那个年代的美国生物学论文并不这么写**。

**处方**：`in vitro / in vivo / de novo / in situ` 正常用；格言式拉丁语**默认不用**，除非真的省字且读者是同行。

---

### ⑽ 具体的物：反空洞的最强手段

**做法**：厂商、型号、地点、批号、数量、单位、温度、时长。**每一句抽象判断后面，至少有一个可核对的数**。

> "Chromatographically purified *E. coli* alkaline phosphatase and snake (*Crotalus adamanteus*) venom phosphodiesterase were purchased from Sigma Chemical Co. and further purified by DEAE-cellulose and Dowex-50 chromatography, respectively."
> — `pnas-1970-PMC283437`

> "...plasma glucose was determined in duplicate with a Beckman automated glucose analyzer (Beckman Instruments, Inc., Fullerton, Calif.)."
> — `jci-1978-PMC371838`

**数据**：110.4 次/10 万词，**87.6% 的论文出现**——覆盖面最广的装置。

**AI 对照**：`Cells were cultured under standard conditions and analyzed using appropriate methods.` —— 无一处可核对。

**处方**：方法与结果段里，**每个名词短语都应能回答"哪一个/多少/什么型号"**。厂商名后加括号注地点，是那个时代的排版惯例，也很有效。

---

### ⑾ 认识论分层：观察、推断、猜测，各用各的动词

**做法**：三个层级用三套固定动词，绝不混用：

| 层级 | 动词 | 例句 |
| --- | --- | --- |
| 观察 | `was observed`, `is found`, `the data show` | "The enzyme activity is not found in an extract of T4-infected cells" |
| 推断 | `indicate`, `suggest`, `we interpret this to mean` | "These results indicate that the CS is required... and suggest that the conditioning does not take the form of..."（`pnas-1979-PMC411931`） |
| 猜测 | `it is tempting to speculate`, `it seems reasonable to infer` | "It seems reasonable to infer that the antibiotic does not inhibit the coding steps but does prevent the polymerization steps..."（`asm-1961-PMC441072`） |

**但请注意，这里有两条要分开看**（独立测量，见 reports/contrast_baseline.md（项目内 `../reports/contrast_baseline.md`））：

- **试探性副词**（probably / apparently / presumably / seemingly / it seems / appears to）：1960–79 语料 **8.1/千词**，现代 5.5，AI **2.5**——**这是强年代判据**，AI 几乎不用这种"留半口气"的副词。
- **显式推断公式**（`these results suggest` / `the data indicate`）：现代论文反而更密（0.132/千词 vs 本语料 0）。老论文的推断嵌在长句里，不贴标签。这一条**不是**年代判据，已排除在检查器评分之外。

结论：要学的不是"贴推断标签"，而是**用副词把话留半句**。

**AI 对照**：AI 用**统一 hedge** 代替分层：`may potentially play a role in modulating...` —— 一句话里三层模糊，读者无法判断作者到底知道多少。

**处方**：一段之内，三种动词**各司其职**。宁可说"我们不知道"，也不要用模糊动词遮掩。

---

### ⑿ 不总结的结尾

**做法**：讨论以**未解决的问题**收束，不用"综上，本研究具有重要意义"。收尾句常常是承认局限、提出下一个问题、或感谢某个批评者。

> "As yet, we do not know why the streptococcal L-form fails to synthesize a cell wall."
> — `asm-1965-PMC441282`（作为讨论结尾）

**AI 对照**：`In conclusion, this study provides valuable insights into X and lays a foundation for future research.` —— 语料中 `in conclusion` 仅 0.76 次/10 万词（42 次），且多出现在综述末尾，不在研究论文里。

**处方**：结尾三选一：① 说出一个仍未解决的问题；② 承认一个具体局限（样本、方法、假设）；③ 把问题交给下一个人（"whether ... remains to be determined"）。**禁用"综上/总体而言/本研究为……奠定基础"。**

---

## 3. 这些装置为什么在 1980 年代后消失

不是审美退化，是**制度变了**：

1. **篇幅经济学**：期刊页数成本上升，IMRaD 结构被强制压缩，从句被拆成短句。
2. **统计写作规范**：CONSORT（1996）之后，"报告什么、怎么报告"被标准化，叙述性让位于清单性。
3. **英语国际化**：作者多数母语非英语，期刊推行简明英语（plain English），古雅连接词成为理解障碍。
4. **影响因子文化**（1975 起）：摘要与引言要"卖点"，催生了 importance 话术。
5. **文字处理与投稿模板**：结构化成默认，破折号与列表替代了分号与长句。

**结论**：AI 的"腔调"不是凭空来的——它继承的正是 1980 年代之后形成的**当代学术语域**（contemporary academic register）。所以要"去 AI 味"，本质是**把语域往前拨 40 年**，而不是简单地"写得更像人"。

---

## 4. 谁该学哪几件

| 写作场景 | 主力装置 | 备注 |
| --- | --- | --- |
| 引言 | ⑴ ⑵ ⑹ | 从已知到未知，不宣誓重要性 |
| 方法 | ⑽ ⑵ | 具体到厂商与型号，句式用周期性 |
| 结果 | ⑵ ⑶ ⑾ | 观察与推断分开，分号连判断 |
| 讨论 | ⑸ ⑻ ⑼ ⑿ | 曲言、古雅连接、拉丁暗号、不总结 |
| 致谢 | ⑺ | 称名、称具体贡献 |
| 综述/展望 | ⑸ ⑹ ⑼ | **语料中 *Bacteriological Reviews* 的 155 篇综述是文风浓度最高的子集**（占语料 16.2%），写综述时优先学它们 |

> 注意：语料中 ASM 的综述（*Bacteriol Rev* / *Microbiol Rev*）占 16.2%，且文体比研究论文更接近"散文"。写研究论文时，**不要把综述的散文化句式**直接搬到方法节。

---

## 5. 延伸

- 想查"那个年代到底怎么说某句话"：analyses/inventory/INVENTORY.md（项目内 `../analyses/inventory/INVENTORY.md`）（9 类套语、25,000 条短语，每条带频次与 `doc_id` 原句）。
- 想把上面十二条变成可执行规则：[03_GUIDE.md](03_GUIDE.md)。
- 想看这些数字怎么来的、和现代/AI 差多少：[02_EVIDENCE.md](02_EVIDENCE.md)。
- 想直接喂给智能体：[05_PROMPTS.md](05_PROMPTS.md)。
