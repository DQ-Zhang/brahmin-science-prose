> 本文件是 `style/03_GUIDE.md` 的随 skill 副本，规则与检查器口径一致。

# 03 · 写作手册（可直接执行）

> 前两份是"是什么"，这一份是"怎么写"。
> 用法：起草前读 §1–§4；改稿时按 §5 的七步走；交稿前过 §7 的二十条自查。
> 所有频次口径：1960–1979 语料（954 篇 / 537 万词），见 reports/marker_counts.md（项目内 `../reports/marker_counts.md`）。

---

## 0. 一句话原则

**把语域往前拨四十年：少宣誓、多归属；少形容、多数目；少总结、多承认。**

---

## 1. 词法层

### 1.1 必须区分：哪些"AI 词"其实是时代正当的

这是最容易搞错的地方。很多人以为"Furthermore / Moreover / Not only"是 AI 腔，于是刻意避开——**错了**。这些词在 1960 年代语料里密度很高：

| 说法 | 1960–70 语料频次（/10 万词） | 判断 |
| --- | ---: | --- |
| furthermore | **15.9** | 时代正当，可正常使用 |
| moreover | **10.7** | 时代正当 |
| not only … but also | **8.6** | 时代正当 |
| in recent years | 1.25 | 低频，且不出现在开篇 |
| crucial | 1.25 | 低频，谨慎 |
| comprehensive | 1.00 | 低频，谨慎 |
| in conclusion | 0.76 | 低频，仅综述末尾 |
| it is important to note | 0.47 | 低频，**建议不用** |

> **位置规则（比词表更重要）**：这些词**在句内**使用是时代正当的；但**段首转场**在那个年代主要用 `However` / `Thus`（句首 1.0/千词），而 AI 用 `Furthermore` / `Moreover`（句首 15.3/千词）、`However` 出现在句首的比例是 **0**。所以：**段首优先 However / Thus / Hence**，Furthermore / Moreover 留给句内。

真正属于当代 AI 指纹的是另一批词——它们在语料里**几乎为零**：

| 禁用词/搭配 | 语料频次 | 替代 |
| --- | ---: | --- |
| delve into | 0 | examine, take up, consider |
| leverage | 0 | use, take advantage of |
| nuanced | 0 | qualified, qualified by |
| multifaceted | 0 | (删掉，改写具体) |
| holistic | 0 | (删掉，改写具体) |
| seamless | 0 | (删掉) |
| testament to | 0 | evidence of |
| cornerstone | 0 | basis, foundation（低频用） |
| myriad | 0 | many |
| realm / landscape | 0 | field, area |
| sheds light on | 0 | indicates, shows why |
| paves the way | 0 | makes possible |
| a growing body of | 0.02 | several studies |
| plays a pivotal role | 0.13 | is required for / acts at |
| robust | 0.02 | reproducible, stable（按实义用） |
| paradigm | 0.08 | model, framework |
| underscore | 0.09 | show, emphasize（少用） |

**规则**：单个形容词/动词很少构成 AI 味；**AI 味来自搭配和频率**。`furthermore` 一个段首出现一次是学问，每段都出现就是机器。

### 1.2 该用的词（按功能）

| 功能 | 词/短语 | 例 |
| --- | --- | --- |
| 因果闭合 | thereby, hence, accordingly, insofar as | "…, thereby indicating that a thermal lesion had taken place." |
| 时间对照 | hitherto, heretofore, at present, as yet, to date | "As yet, we do not know why…" |
| 程度克制 | appreciable, marked, slight, modest, considerable | "an appreciable dilution" |
| 频率限定 | invariably, usually, in most instances, in no case | "often, but not invariably, observed" |
| 让步 | notwithstanding, albeit, though, whereas | "Notwithstanding these reservations, …" |
| 谨慎推断 | presumably, seemingly, ostensibly, on this view | "Presumably the same holds for…" |
| 归属 | in the hands of, following the method of, as pointed out by | "in the hands of Jacob and Wollman" |
| 谦辞 | indebted, grateful, venture, be inclined to, at a loss | "we are inclined to think" |

### 1.3 称谓与礼貌

- 人称头衔照旧：`Dr.`、`Professor`、`Mr.`、`Miss`、`Mrs.`（那个年代女性技术员常称 Miss）。
- 提人必带机构或身份："Professor Hatch of the Harvard School of Public Health"。
- 对同行用 `we`，对读者不用说 `you`。

### 1.4 具体性的写法

- 厂商 + 型号 + 地点：`a Beckman model E ultracentrifuge (Beckman Instruments, Inc., Palo Alto, Calif.)`
- 数量 + 单位 + 条件：`0.1 ml of a 1 per cent suspension, incubated at 37 C for 30 min`
- 试剂来源：`obtained from Worthington Biochemical Corp.` / `purchased from Sigma Chemical Co.`
- 年代惯用 `per cent` 而非 `%`（正文中）；表格里可用 `%`。

---

## 2. 句法层

### 2.1 目标指标

| 指标 | 目标 | 语料实测（1960–79 中位） |
| --- | --- | --- |
| 句均长 | 22–25 词 | 23.5 |
| 句长中位数 | 19–23 词 | 21 |
| **句长变异系数（CV）** | **0.55–0.70** | 0.61 |
| >30 词的句子占比 | 20–30% | 23.5% |
| 含分号的句子占比 | **4.5–7%** | 5.3% |
| 分号 / 千词 | 3–5 | 3.52 |
| 长破折号（—） | **0** | 0（537 万词里只有 2 次） |
| **被动式 / 千词** | **24–30** | 26.4 |
| **we / 千词** | **0.5–1.5**（只用于判断句） | 0.72 |
| 句首连接词 / 千词 | ≤0.5 | 0.03 |

> 注意：句均长与今天的论文几乎相同（现代 24.9），**"写得长"不是特征**。真正的特征是 CV 高（长短交错）与被动密度高。

### 2.2 六种句型配方

**配方 A：让步前置**
> `Although X, Y.` / `While X in most respects, Y in one.`
> "Although this antibiotic strongly inhibits protein synthesis, it has little or no effect on protein degradation in nongrowing *E. coli*."

**配方 B：条件前置**
> `If X, then Y.` / `Provided that X, Y follows.`
> "If the enzyme acts only at the surface, then removal of the surface layer should abolish the response."

**配方 C：因果内嵌（用一个词收掉一个从句）**
> `…, thereby + V-ing …` / `…, hence the …`
> "…, thereby indicating that a thermal lesion(s) in the cells has taken place."

**配方 D：判断并列（分号）**
> `X; however, Y.` / `X; the same is not true of Y.`
> "In the micrographs of the third case, the fibrillar material did not show the periodicity of the earlier cases; however, it was observed to have a density similar to that of the Z-line."

**配方 E：判断后置的外置结构（每篇用 0–2 次）**
> `It seems to us that Y.` / `It is X that Y.`
> "It seems reasonable to infer that the antibiotic does not inhibit the coding steps but does prevent the polymerization steps."

**配方 F：文献/方法前置**
> `Since the work of X, …` / `Following the method of X, we …`
> "Following the method of Kacian et al. (13), we purified the nuclease by chromatography on DEAE-cellulose."

### 2.3 标点纪律

- **分号**：每 3–5 句用一次；两侧必须是对等判断。这是整套文风最容易被识别的标记。
- **破折号（—）**：禁用。语料 537 万词里只有 2 次。想用破折号的地方，改用分号、括号或重写。
- **冒号**：用于引出列举或定义，频率应低于分号。
- **括号**：只放三类内容——厂商地点、缩写首次定义、交叉引用。
- **感叹号**：禁用。**问号**：允许，每篇不超过 1 个，且必须是真问题。

---

## 3. 段落层

### 3.1 段落规格
- 4–8 句，120–220 词。
- **禁止**项目符号、编号列表、加粗、小标题嵌套（那个年代的正文没有这些）。
- 段首不写"结论预告句"（`This section argues that…`），直接进入事实。

### 3.2 三种推进方式（轮换使用）
1. **从已知到未知**：公认事实 → 例外 → 本研究。
2. **对比推进**：X 的做法 → Y 的做法 → 分歧所在。
3. **因果链**：A 导致 B → B 的后果 → 由此可检验的预测。

### 3.3 每段必须有一个"可核对物"
一个数字、一个人名、一个仪器型号、一个年份、一个菌株号——**至少一个**。这是抵抗 AI 空洞最有效的手段，语料中 87.7% 的论文有具体物证。

### 3.4 禁止的段落形态
- 总—分—总（AI 最爱的三段式）。
- 每段结尾用一句话总结本段（"Thus, X is important."）。
- 三段排比（"First… Second… Finally…"）。
- 段落之间用 `Furthermore / Moreover / Additionally` 机械衔接。

---

## 4. 分节写法

### 4.1 引言（4 步，约 300–450 词）
1. 公认事实（引 1–2 篇，具名）。
2. 例外或矛盾（"Two observations are not easily reconciled with this view."）。
3. 未知的具体位置（不是"机制不清"，而是"不知道这一步发生在膜内还是膜外"）。
4. 本研究做了什么（一句话，用过去时，不预告结论）。

### 4.2 方法
- 时态：过去时 + 被动为主（"was determined", "were harvested"）。
- 每句都要能回答"哪一个/多少/什么型号"。
- 顺序按操作时间，不按重要性。
- 不要写"standard protocols"、"appropriate methods" 这种空话。

### 4.3 结果
- **观察用被动**（"was observed", "is found"），**推断用 indicate/suggest**。
- 图表引导句要具体："Fig. 3 shows that the rate falls sharply between pH 6.0 and 6.5."（不是 "Fig. 3 shows the effect of pH."）
- 不在结果节讨论意义。

### 4.4 讨论
- 开头：重申**发现**（不是重要性）。
- 中段：与前人比较，具名（"in contrast to the findings of X"）。
- 曲言：局限用陈述句说出（"Our estimate assumes that…; if it does not hold, the value is too high by perhaps a factor of two."）。
- 结尾：未解决问题，**不总结**。

### 4.5 摘要
那个年代的摘要短、密、无背景铺垫：一句目的、两三句结果（带数）、一句结论。**不写"具有重要意义"**。

### 4.6 致谢（模板）

```
We wish to thank [Miss/Mr.] [Name] for [his/her] capable technical assistance.
We are indebted to Dr. [Name] of [Institution] for [his/her] generous gift of
[strain/antiserum], and to Professor [Name] for [his/her] criticism of the manuscript.
This investigation was supported by [grant number] from the [agency].
```

要点：**称名 + 称具体贡献 + 谦辞**。三个真实频率（954 篇语料）：`this investigation was supported by` **497 次/495 篇**，`we wish to thank` 100 次，`We are indebted to` 53 次；而 `It is a pleasure to acknowledge` 只有 **9 次**——它是文学化变体，**不要当默认开头**。禁用 "We thank the anonymous reviewers for their valuable comments."

---

## 5. 改稿七步

1. **删形容词**：把 crucial / pivotal / robust / comprehensive / novel / significant 全标黄，逐个问"删掉后意思变了吗"，多半没有。
2. **改主语**：把所有 `This study / These findings / It can be concluded` 改成 `we` 或具体对象。
3. **补物证**：每段找出一个可核对的数/名/型号，找不到就说明这段是空的。
4. **拆三段式**：把"总—分—总"改成"已知—未知—本研究"。
5. **加分号**：检查分号占比是否到 4.5–7%；不足就把两组对等判断合并。
6. **换结尾**：删掉"综上"，改成一个未解决的问题或一条具体局限。
7. **查破折号**：全文搜索 `—`，应为 0。

---

## 6. 三个"赝品"警告

模仿失败的三种典型：

**赝品一：古语堆砌。**
一句话里塞三个 hitherto/thereby/notwithstanding。语料里这些词是**每千词 1–3 个**，且分布稀疏。判断标准：读出声来是否像在演戏。

**赝品二：长句滥用。**
以为"复古"就是长句。语料中位数 18 词——一半的句子比今天的论文还短。真正的特征不是长度，是**主句后置**。

**赝品三：拉丁文炫技。**
`mutatis mutandis` 用在不需要它的地方。语料中修辞性拉丁语每篇 0–1 次；技术性（in vitro 等）才常见。

---

## 7. 交稿前二十条自查

| # | 检查项 | 通过标准 |
| ---: | --- | --- |
| 1 | 开篇首句是否在宣誓重要性 | 否 |
| 2 | 全文是否有 delve/leverage/nuanced/holistic/seamless/testament/myriad | 0 次 |
| 3 | `sheds light on` / `paves the way` / `plays a pivotal role` | 0 次 |
| 4 | `It is important to note that` | 0 次 |
| 5 | 破折号 `—` | 0 次 |
| 6 | 含分号的句子占比 | 4.5–7% |
| 7 | >30 词的句子占比 | 20–30% |
| 8 | 句长中位数 | 19–23 词；CV ≥0.5 |
| 8b | 被动式 / 千词 | 24–30 |
| 8c | we / 千词 | 0.5–1.5，且只跟判断动词 |
| 9 | 是否有 `This study demonstrates` 类主语 | 0 次 |
| 10 | 每段是否有一个可核对物（数/名/型号/年份） | 每段 ≥1 |
| 11 | 是否出现具体人名 + 头衔 | 全文 ≥1 |
| 12 | 引用是否"归于人"（具名，而非"文献表明"） | 是 |
| 13 | 是否有项目符号/编号列表 | 0 处 |
| 14 | 是否有 `In conclusion / Overall / Taken together` 式结尾 | 0 处 |
| 15 | 结尾是否说出未解决问题或具体局限 | 是 |
| 16 | 致谢是否称名并称具体贡献 | 是 |
| 17 | 是否出现 `standard conditions` / `appropriate methods` 类空话 | 0 处（方法节） |
| 18 | 古雅连接词密度 | 每千词 1–3 个 |
| 19 | 修辞性拉丁语 | 每篇 ≤1 个 |
| 20 | 通读一遍：像不像在向同行汇报，而不是在向评审推销 | 像前者 |

---

## 8. 与智能体配合的方式

- **起草**：把 §1.1 禁用表、§2.2 六个配方、§4 分节规则放进 system prompt；用"写一段 1965 年 PNAS 风格的引言"作指令。
- **改写**：先让模型输出常规版本，再用 §5 七步逐条改；改完必过 §7 自查。
- **审校**：跑 `python tools/style_check.py <文件>`，用它给出的分数与标记定位问题，再人工判读（工具只能提示，不能替代判断）。
