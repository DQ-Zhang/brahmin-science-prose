> 本文件是 `style/04_REWRITE.md` 的随 skill 副本。

# 04 · 改写示范：从 AI 腔到 1965 年

> 两段完整样本（同一主题、不同内容）先看**机器判定**，再看**逐句改法**。
> 样本文件：tests/sample_ai.txt（项目内 `../tests/sample_ai.txt`） / tests/sample_periodic.txt（项目内 `../tests/sample_periodic.txt`）

---

## 1. 机器判定

```powershell
python tools\style_check.py tests\sample_ai.txt
python tools\style_check.py tests\sample_periodic.txt
```

| 样本 | 时代腔 | AI 味 | 判定 |
| --- | ---: | ---: | --- |
| `sample_ai.txt`（典型 AI 腔，157 词） | **5.0** | **100.0** | 明显 AI 腔 |
| `sample_periodic.txt`（1965 年腔，约 300 词） | **80.0** | **0.0** | 语料上四分位 |

AI 样本被判满分的六个来源（检查器输出）：

1. `In recent years` / `a growing body of` / `sheds light on` / `pave the way` / `plays a pivotal role`
2. `delve` / `leverage` / `crucial` / `pivotal` / `robust` / `multifaceted` / `intricate` / `landscape`
3. `In this study, we` 作判断主语
4. `Taken together` + `Overall` 式收尾
5. 破折号 5.1 次/千词
6. `It is important to note that ... may potentially`

---

## 2. 三对逐句改写

### 第 1 对：开篇

**AI 腔**
> In recent years, the intricate interplay between cellular metabolism and immune regulation has emerged as a crucial area of research.

**问题**：①"in recent years"是时代错位的开篇；②"intricate interplay"是无指称的名词堆；③"crucial"是自我加冕。

**1965 年腔**
> That the respiratory rate of lymphocytes rises when they are stimulated has been known since the work of Hedeskov (1968).

**改法**：把"某领域很重要"换成"某事实自某年起已知"。一句话完成三件事：给出公认事实、具名前人、把时态落到过去。

---

### 第 2 对：方法

**AI 腔**
> Cells were cultured under standard conditions and analyzed using appropriate assays. Importantly, we leveraged a comprehensive multi-omics approach.

**问题**：①"standard conditions"与"appropriate assays"是不可核对物——读者无法复制；②`leverage`、`comprehensive` 是 AI 词；③`Importantly` 是段落开关。

**1965 年腔**
> Suspensions of node cells (2 × 10^7 per ml) were prepared in Krebs-Ringer phosphate containing 5 per cent homologous serum and were stirred at 37 C. Lactate was estimated on perchloric acid filtrates by the method of Barker and Summerson; lactate dehydrogenase was assayed in extracts prepared by the procedure of Kornberg.

**改法**：每个名词短语都能回答"哪一个/多少"。厂商、方法来源、浓度、温度、时长齐全；分号把两个对等操作并进一句；`we` 完全消失（操作不需要主语）。

---

### 第 3 对：结尾

**AI 腔**
> Taken together, our results shed light on the multifaceted role of LDHA and pave the way for novel therapeutic strategies. Overall, this study provides valuable insights into the metabolic control of immunity.

**问题**：①"Taken together / Overall"是总结式收尾；②"shed light on / pave the way"是空承诺；③"valuable insights"是自评。

**1965 年腔**
> These results do not exclude an effect of the lectin on the entry of glucose, and our estimate of intracellular pyruvate is indirect. Whether the same relation holds in the intact node we have not been able to decide; the amounts of material required are beyond the capacity of our present methods.

**改法**：把"贡献"换成"局限"；把"展望"换成"做不到的具体原因"；`we have not been able to decide` 是那个时代标准的认输句式。

---

## 3. 十条"AI 味"的定位与替换

| 症状 | 机器怎么看 | 怎么改 |
| --- | --- | --- |
| 开篇宣誓重要性 | `in recent years` / `crucial` 命中 | 改为"自 X 年起已知……" |
| 抽象主语 | `ai_subjects` 命中 | 改被动，或改为 `we believe` |
| 三段式（总—分—总） | 段数结构无法自动判 | 改为"已知—未知—本研究" |
| 连接词通胀 | 句首连接词 >1/千词 | 删掉段首的 Furthermore/Moreover，让逻辑自己走 |
| 破折号 | `--` 命中，5/千词 | 全部删除：改分号或拆句 |
| 无物证 | 具体物证 0/千词 | 每段补一个厂商/型号/数/人名 |
| 模糊叠加 | `may potentially` 命中 | 只留一个 hedge，并把猜测写具体 |
| 总结式收尾 | `taken together` / `overall` | 改成局限或未解决问题 |
| 列表化 | `bullets` > 0 | 改成分号串联的散文 |
| 句子等长 | CV < 0.45 | 每段造一个 >30 词的长句（让步+条件+主句） |

---

## 4. 一个反直觉的提醒

改完之后**不要**把所有句子都拉长。语料的句长中位数只有 21 词——**一半的句子比现代论文还短**。真正的"复古感"来自**长短交错**（CV 0.55–0.70），不是来自长度本身。检查器里 `cv_sent_len` 的权重（2.5）高于句长中位数（0.5），原因就在这里。
