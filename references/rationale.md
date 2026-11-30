> 本文件是 `style/06_RATIONALE.md` 的随 skill 副本：规则的依据与试错记录，供人读。

# 06 · 依据与试错记录

> 这份文档记录"规则为什么是这些规则"：做过的实验、测出的数字、被推翻的假设、撤回的结论。
> **写作用的规则在 SKILL.md（项目内 `../../skill/SKILL.md`）（实际安装位置见 `~/.dsh/skills/brahmin-science-prose`）；本文件只供人读，供日后修订时不再重蹈覆辙。**

---

## 0. 文风契约（评分者原话，2026-11-26）

> 在叙事结构方面，符合人一般认知事物的顺序，由表及里，由浅入深，从前到后，从早到晚，以小见大，从特殊到普遍，层层递进，往往显得像好奇心驱动。在用词方面，偶尔见使用得当且使用准确的拉丁化词汇（当有多个近义词可以替换时，结合语境选择了最恰当的那个），偶见复杂或拉丁化连词、介词、副词（notwithstanding, hitherto, wherein, inasmuch as, peradventure, vis-à-vis 等），但是避免现代读者不能容忍的罕见词汇、过时的带偏见的表达、或者过于卖弄的高级词汇。在句式方面，长短句骈散结合，读起来有韵律，使用从句时，即使复杂，也符合信息传输的合理顺序，不搞过于复杂且影响理解的嵌套、倒装，能够活用当代英语已经不常用的 semicolon（;）。显得谦虚、克制，不轻易使用表示极端的词汇，多称个人观察或观点以示不轻易外推，得出结论时谨慎且示推测。要娓娓道来，似乎是跟读者坐下来讲故事，分享渊博的学识（erudition），要有真挚的情感，要让读者见字就能静下心来，带着 effortless patrician authority，同时尊重读者，假定读者和自己一样博学且有修养，不把读者当傻子，也不是试图用斩钉截铁的确论压倒读者，也不要用快节奏高密度的信息淹没读者。常以个人视角开头，例如意外的发现或一处细微的观察，因小见大徐徐展开。

**关键术语的英译（SKILL.md 用英文写，这里是唯一的中英对照真源）**

| 中文原话 | 英文操作化说法 |
| --- | --- |
| 由表及里 / 由浅入深 / 从前到后 / 从早到晚 | surface → depth; earlier → later |
| 以小见大 / 从特殊到普遍 | from the particular to the general |
| 好奇心驱动 | curiosity-driven; ordered as the work happened |
| 得当且准确的拉丁化词汇 | apt Latinate diction — use it where a plainer word loses a distinction |
| 长短句骈散结合 | long and short sentences interleaved |
| 活用分号 | semicolons in 4.5–7% of sentences |
| 谦虚、克制、不轻易外推 | modesty and restraint; `in our hands`, `to our knowledge` |
| 示推测 | conjectural conclusions; `it would appear`, `probably` |
| 娓娓道来 | unhurried spoken narration |
| 分享学识（erudition） | shared erudition, alluded to rather than displayed |
| effortless patrician authority | (kept in English; the register to aim at) |
| 尊重读者、不淹没 | respect the reader's learning; never flood with density |
| 意外的发现或细微的观察起笔 | open on an anomaly or a small observation |

---

## 1. 一条线索

```
语料（954 篇研究论文）
  → 量化文风特征 → 检查器
  → 人读到"还是有 AI 味"
  → 段落尺度实测：真实段落与 AI 段落同分，仿作分数更高（Goodhart）
  → 改用"内容指标"（可核对断言 / 装饰尾巴 / 总结收尾）
  → 人工盲测：v1 表层改词 4.00、v2 事实先行 3.25（v2 输了）
  → 评分者给真实 1965 论文 3 分、真实 1979 论文 1 分：目标不是"语料平均"，是"散文层"
  → 综述层（+60% 拉丁化用词）与随笔层（I 5.23/千词、叙事 0.74）
  → v3 叙事·拉丁化 4.00（三题全 ≥4）
  → 评分者写出文风契约（§0c）→ v4 观察起笔（待评）
```

---

## 2. 段落尺度的失败（为什么不能"刷文风分"）

40 个真实段落 / 20 个 AI 段落 / 3 篇严格照规则写的仿作：

| | 旧文风分 | 套语/千词 | 可核对断言/100词 | 装饰尾巴/100词 | 总结收尾 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 真实 1960s | **5.0** | 中位 **0**（p95 10.4） | **1.35** | 0.00 | 2.6% |
| AI | 5.0 | 0 | **0.00** | **1.09** | **35%** |
| 照规则写的仿作 | **29.8** | **25.2** | 0.71 | 0 | 0% |

结论：文档级"文风分"降到段落尺度就失效；把套语当指标会被优化成赝品。**门禁只判"有没有干活的料"。**

---

## 3. 人工评分（两轮盲测，n=11）

| 材料 | 真值 | 第 1 轮 | 第 2 轮 |
| --- | --- | ---: | ---: |
| PNAS 1965 研究论文段落 | 真实 | 3 | 3 |
| PNAS 1979 研究论文段落 | 真实 | 1 | — |
| AI 合成段落 | AI | 1 | — |
| Bacteriol Rev 1963 综述段落 | 真实 | — | **4** |

工序得分：

| 工序 | 第 1 轮 | 第 2 轮 |
| --- | ---: | ---: |
| v1 表层改词 | 4.00 | 3.33 |
| v2 事实先行 | 3.25 | 3.67 |
| **v3 叙事·拉丁化** | — | **4.00（三题全 ≥4）** |
| v4 观察起笔 | — | 待评 |

**v2 输的两题**：一题加了统计 caveat（"36 例检测不出两倍差异"），一题加了机智断言（"一天内就逃逸"）——都被读成现代腔。这是"变聪明反而掉分"的直接证据。

### 撤回

曾报"分号与评分 rho=+0.73、被动 +0.65"。重算后符号翻转：那几个点由 3 个锚点主导，**n=9–11 不能做特征相关**。该结论已撤回，未进入任何规则。

---

## 4. 三层语料登记对照（中位）

| 指标 | 研究论文（798） | 综述（155） | 随笔·诺奖演讲（21） |
| --- | ---: | ---: | ---: |
| 含分号句占比 | 0.051 | 0.053 | 0.06 |
| 被动 / 千词 | 27.4 | 23.8 | **15.8** |
| 拉丁化连接词 / 千词 | 1.16 | **1.87** | 1.53 |
| 散文性标记 / 千词 | 0.34 | 0.82 | 0.77 |
| 叙事标记 / 千词 | 0.00 | 0.30 | **0.74** |
| `I` / 千词 | 1.78 | 0.78 | **5.23** |
| `we` / 千词 | 0.80 | 0.42 | **4.23** |
| 句均长 | 23.3 | 23.9 | 20.7 |
| 句长 CV | 0.61 | 0.58 | **0.72** |

**反直觉**：随笔的拉丁化程度**低于**综述。所以"拉丁化"不是随笔自带的，是评分者额外要的一层——两件事必须分开下药。

语料来源：
- 主层：PNAS / JBC / JCI / ASM，1960–1979，954 篇（`data/corpus`）。
- 综述层：Bacteriol Rev / Microbiol Rev，155 篇（同主层）。
- 随笔层：诺贝尔生理学或医学演讲 1945–1978，21 篇 / 139k 词（`data/essays`，nobelprize.org，仅本地分析）。

---

## 5. 反例：一段满足旧规则、却没有内容的赝品

> These observations are of interest in connection with the proposal that the two forms differ in their stability. The values obtained here do not support so simple an interpretation; the difference is perhaps better attributed to the conditions of the assay than to a difference in the substance itself. It would be unwise to draw general conclusions from a single set of measurements […] On the other hand, the agreement between the two methods is encouraging […] Presumably the same considerations apply to the related systems described in the earlier literature. Whether this is so we have not been able to decide.

它满足 v1 的全部规则（曲言、分号、presumably、we have not been able），却**没有任何可核对的东西**。机器判"套语 28/千词 > 10"，正确判为仿作。**人读到的是腔调，不是研究。**

---

## 6. 决策日志

| 日期 | 决策 | 依据 |
| --- | --- | --- |
| 2026-11-26 | 目标不是语料平均层，转"综述/随笔层" | 评分：真实 1965 研究论文 3 分、真实 1979 研究论文 1 分、1963 综述 4 分 |
| 2026-11-26 | v2"事实先行"降级，并入 v3 | 盲测：v1 4.00 / v2 3.25；v2 输在"统计 caveat"与"机智断言" |
| 2026-11-26 | 撤回"分号与评分 rho=+0.73" | n=9–11，由锚点主导，重算符号翻转 |
| 2026-11-27 | 随笔层只用于开篇与结尾（≤2 处） | 评分者："主要还是写研究论文" |
| 2026-11-27 | **"观察起笔"按位置与比例使用**：论文开篇必用，段落层面约 30%（25–40%） | 评分者直接裁定："不必任何时候都应用" |
| 2026-11-27 | 观察起笔的目标（25–40%）**高于**语料实况（中位 12%，n=8 篇，范围 0–50%） | 实测：严格判据下真实论文很少这样起笔；目标是评分者要的语域，不是语料描述 |
| 2026-11-29 | 加三条肌理（连续流 / 移步换景 / 合卷而心未静），并写成写作动作 | 评分者提炼；语料只提供样本，不作为标准 |
| 2026-11-29 | **判定权从统计脚本移交给 LLM 通读**；脚本降级为 triage | 评分者指出：词频/句长是半世纪前的文体计量学，只能作粗参考；真正判定靠长文本理解与推理 |
| 2026-11-29 | 删掉"体检卡 ≥6/8、门禁 PASS"这类验收条件 | 那是把可被优化的代理指标写成目标（Goodhart）；退出条件改为审稿人 accept + 作者冷读 |
| 2026-11-30 | 加"AI 指纹黑名单"（词/搭配/句式/结构四层），并做 `--ai` 字面清单 | 词表随模型换代漂移，句式套路不漂移；实测硬句式率：语料中位 0.12/千词，AI 样本 7.58/千词 |
| 2026-11-30 | tier-1 "零次"改成实测计数，`tricolon` 只展示不计分 | 复核发现 testament 1、myriad 3、realm 10、invaluable 29 次；tricolon 在 1960 年代方法节里是正常句法，计分会把语料中位 AI 分推到 81.75 |
| 2026-11-27 | 第三轮盲测取消 | 评分者已给出直接判断，A/B 无增量信息 |

---

## 7. 待办

1. v4（观察起笔）盲测结果 —— 决定"起笔"是否关键变量。
2. 若 v4 不明显胜出，转向**句法节奏**（长短交错的落点，CV 只是粗粒度代理）。
3. 样本量到 20 题 × 2–3 变体后，才允许把评分回归到特征（现在不行）。
4. 若评分者仍给不到 5 分：语料层不够，考虑个人科学随笔集（Medawar / Lewis Thomas / Eiseley），需另行解决版权与获取。
