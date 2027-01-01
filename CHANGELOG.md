# CHANGELOG

## 1.7.0 · 2027-01-01
- 萃取 oh-story（https://github.com/zenstory-ai/oh-story，commit `8db1929088b7aa46714470a4cf460ae01bd433c4`，MIT 许可证）。本包方法外委 long-story-craft，可借鉴的长篇方法已改写进 LSC `references/oh-story-craft-supplement.md`（LSC v1.9.0），本包只新增 `references/oh-story-pointers.md`：按专家列出何时读 LSC 补充页的哪几节，以及「先问作者」事项写进交接单等待决问题等调度用法。
- `SKILL.md` 参考文件索引加入口，版本升至 1.7.0。`README.md` 加一行说明。
- 未改脚本、AI 档位、平台矩阵与专家卡；不代发、不洗稿的边界不变。

## 1.6.1 · 2026-12-30
- 据番茄作家课堂（https://fanqienovel.com/writer/zone/tutorial）五个栏目 314 篇公开文章及课堂内链的平台公告，新增 `references/fanqie-writer-academy.md`：平台策划加查（短故事形态、选题、书名简介标签、多书名）、黄金三章、签约与推荐验证期排期、低质与 AI 合规加查。
- `references/platform-matrix.md` 新增第七节「番茄作家课堂补充」，只补充番茄口径，不改前六节参数和 AI 档位。
- `references/expert-market.md` 末尾加指针。`SKILL.md` 文件表加入口，版本升至 1.6.1。

## 1.6.0 · 2026-12-20
- 升级 `scripts/handoff_verify.py`：`--chapter` 联动待审章节 50 分去 AI 味评分卡与声线保真对比（`--voice-ref`），未过红线记 P1；新增 `--require-deai-report` 核对交接单是否附改前体检；新增结论 `REVIEW`（退出码 3）；对齐 LSC 版本改为 v1.8.0；既有 P0/P1 判定与退出码保持兼容。
- `references/handoff-and-adversarial-review.md` 新增第三节：主笔自检先体检后改写、交接单记录体检结果、对抗审稿 50 分红线闸门。
- 更新 `SKILL.md` 至 v1.6.0。

## 1.5.0 · 2026-12-20
- 新增 `scripts/handoff_verify.py`：纯 Python 3 标准库交接契约与联合门禁校验脚本，自动核验交接单必填项、拦截「隔离/阻塞却标通过」的状态漂移，并可选联动扫描待审章节 P0 级 AI 痕迹与格式残留，实现默认拒稿（`APPROVE / REJECT`）。
- 新增 `references/handoff-and-adversarial-review.md`：固化交接防漂移契约、对抗式审稿门槛（0 P0 + 0 P1 放行）与 `long-story-craft` v1.7.0 对齐说明。
- 更新 `SKILL.md` 至 v1.5.0。

## 1.4.6 · 2026-12-12

随 long-story-craft 1.6.6 补强去 AI 味，只加指针：expert-editor.md（ED）加 ai_tone_locate.py 与 anti-ai-tone-playbook.md 指针；expert-writer.md（WR）工具行加 ai_tone_locate.py 与逐章去 AI 味指针。立场不变：只为好读，不为躲检测；AI 声明照实勾选。

## 1.4.5 · 2026-12-12

据七猫作家论坛专栏「拒稿到签约：过稿经验分享」（26 篇，2026-12-12 读完；只有 1 篇出自七猫编辑，其余是作者自述）补充七猫社区口径。全部按「社区说法」处理，数字不采用，不改任何已有平台参数和 AI 档位。

- references/platform-matrix.md 新增第六节「七猫作者社区口径」和来源 [QC]：拒稿语集中点、日更与存稿的社区做法、AI 说法（与第三节 A 档口径不一致，只加风险提示、不改档位）、不采用项。
- expert-compliance.md 第 4 条、SKILL.md 的 AI 档位一句：提醒含 AI 辅助的稿子投七猫前先向责编问清。
- expert-market.md、expert-editor.md、pack-pointers.md：加指向 LSC references/qimao-notes.md 的指针。
- 注：LSC 同步升到 1.6.5，七猫开篇加查与拒稿语对照写在 LSC 里，本包不复制。

## 1.4.3
- 自费出版风险项；配角体检指针；review-sheet 残留杂质扩写；作者偏好卡读档指针。T1 已按确认升硬闸：交接单或流水线标「隔离」后禁止开写下一章，解除前下游不得动手。

## 1.4.0 · 2026-12-05

据 2026-12-05 优化清单第一节（六包对照建议写入的方法）写入专家卡和交接／审核模板。拟写语句以 11、14、15、16、17 号提案为准。只学方法，不搬语料、提示词、模板或原文。12-04 资料包 B 组与本轮拍板项未动。去 AI 腔是为了好读，不是为了躲检测。未改 platform-matrix.md 的数字，未改任何脚本。没有来源的说法标「未核实」或「社区说法」。

- 平台策划（N15–N23）：篇幅闸门（不设未核实总字数门槛）、主消费点单线、书名避开空壳与标题党、题材只写生命周期、立项卡「目标读者」补阅读场景（不附在书名简介上）、平台对比用定性问句、对标写清失败阶段、复合题材声明主辅、拒稿后规格复核。规格复核与审校叙事侧对照并列，不另起流程。
- 大纲节奏（14 第 1–8 条）：故事推进引擎与卖点引擎分开，并写清接下来 10–20 章靠什么往下跑（社区说法）；章纲前因果五环与六格并用；章纲只写读者能感知的承诺；章末必填下一章第一拍；分卷三向核对；终点清晰度分两档；未兑现强钩不设硬顶；开篇抓手和卖点分步。不含第 9 条。
- 正文主笔（15 的 16–20）：对白先定要办成哪一件并写最小计划；转场可用五感反差、物件串联、跟着行动换场；章末三避；换视角须有物理契机且为信息差。资料包增补与 pack-pointers 同步入口。描写不另凑条。
- 设定档案、交接单与流水线（T2、T3、T5、T6、T7 读档三项、T8、T9）：前提变更后分清仍有效事实与已作废计划；转场锚点档案记表（时间、空间、在场、知情，与审校同一口径）；审查通过不等于已改稿，改正文另派且等修订计划确认；交接完成状态可标「隔离／卡住」；读档包必写断在哪、未还的债、已作废计划；中断后续写（含盐言创作记录或读档包）写清这三项。
- 审校与审核单（E1–E8）：扫描命中不是劣稿证据，假阳性单标；去腔按功能和效果，不按禁词计数；三种动作（诊断／最小改／重写）与三层（架构 → 推进 → 字句），只为好读；客观矛盾与口味分开；检查主线占镜与无关文字；节末只检查是否停在解释、总结或力散之后；转场缺锚由审校标出；拒稿后叙事侧对照与规格复核并列。

未写入：本轮 4 项拍板（文学短篇结构选项、章后隔离升硬闸、账本脚本布局参数、作者偏好卡），以及 12-04 资料包 B 组。未按检测率或模型指纹改规则，未复制外部代码或语料。

## 1.3.0 · 2026-12-04

据 2026-12-04 资料包第二轮挖掘后各专家的技能改动提案（11–18 号），落地不需老朱拍板的条目。只抽可复用的写法、清单和流程，用自己的话改写；不收录资料包原文；社区口径写「社区说法」，数字条目标「社区说法」或「未核实」；收益、全勤、签约数字一律不采用。去 AI 腔是为了好读，不是为了躲检测。需老朱定的提案、脚本改动本版均未写入。

- expert-market.md：方法论加第 0 条选题适配三问；质量门槛加书名、简介、开篇首屏联审。expert-publish.md：章名补查（通用写法，非平台规则）；方法论补断更公告与存稿、评论与读者反馈（老朱本人处理，团队不代回）。
- expert-world.md、expert-character.md、expert-writer.md、expert-continuity.md 与 pack-pointers.md 指向 LSC 1.5.0 新增小节（古风历史、金手指、配角定位、取名自检、打斗、serial-continuity.md）。
- expert-compliance.md：方法论加第 5 条资料入库三档判定、第 6 条平台依据只用矩阵来源编号；禁止项补「规避敏感词与平台审核」。assets/review-sheet.md 合规栏加七项编号、平台依据两行。
- pipeline.md 加「断更 / 复更处理」「烂尾补救 / 完本收尾」两种编排；assets/publish-pack.md 加「申签材料（编辑看）」。

## 1.2.1 · 2026-12-04

据 🔍 审校去腔对审校与去 AI 腔改动的逐条核对（0 条 P0/P1，4 条 P2，8 条 P3）修订。去 AI 腔是为了好读，不是为了躲检测。

- expert-editor.md、pack-pointers.md 补指向 LSC description-usage.md 与 step-methods §8；写明 C 档对反注水征象只指出。review-sheet.md 写明严重度用高/中/低，盐言项目用 P0–P3，两套不换算。

## 1.2.0 · 2026-12-04

据老朱提供的知乎小说素材包（2026-12-04 筛选）为专家卡增加指针。不复制 long-story-craft 的词表或资料包原文。

- 新增 references/pack-pointers.md：按 9 位专家指向 LSC 的 outline / chapter / genre / description / consistency 增补，以及盐言拆书与投稿门。
- 更新 SKILL.md（1.2.0，参考索引）、expert-outline.md、expert-writer.md、expert-continuity.md、expert-editor.md、expert-market.md、expert-world.md、assets/review-sheet.md（可引用反注水征象）。
- 平台数字仍只认 platform-matrix.md；资料包分成/全勤不并入。「失踪人口」「回收率」仍只作术语说明。去 AI 腔是为了好读，不是为了躲检测。
- 未改动：9 位专家四字名与分工、A/B/C 档、不代发不洗稿、发布由老朱本人操作、描述触发词。本工作副本不含公开 README（若仓库另有 README，请保持不删）。


## 1.1.0 · 2026-12-02

- 新增 references/term-index.md：按 9 位专家指路到 long-story-craft（LSC）的 references/glossary/ 词表，只列词名与纪律，不复制定义；词库来源编号 S##/KB 不当平台来源，平台数字只认 platform-matrix.md，社区口径写「社区说法」，「失踪人口」「回收率」仅作术语说明（未核实）。
- 五道门自检接入：references/expert-editor.md 与 assets/review-sheet.md 引用 LSC assets/self-check-gates.md（老朱提供的《小说自检清单》），名称同罗盘五维（第一眼 / 同路人 / 下一章 / 一口气 / 长记忆），过/不过二值，【找人测】交真人；审核单新增「五道门」表。
- expert-outline.md、expert-writer.md、expert-continuity.md、expert-market.md、expert-publish.md 各加一条术语指针；platform-matrix.md 顶部加说明：词库平台词条未并入，带数字的标未核实。
- 统一缩写：全包旧缩写改为 LSC（long-story-craft），SKILL.md 首次出现处给出定义与路径。
- SKILL.md：加 metadata.version，参考文件索引加 term-index.md，「去 AI 腔是为了好读，不是为了躲检测」统一措辞（原为「骗过检测」）。
- 基线版本：升级前没有版本号，按 1.0.0 计，本次记为 1.1.0（假设，请确认）。
- 未改动：9 位专家名称与分工、A/B/C 档、不代发不洗稿、发布由老朱本人操作、description 触发词。

### 1.1.1 · 2026-12-02（后续小改）

- references/term-index.md、references/platform-matrix.md 的说明改准：词库带数字的平台词条，平台分册已用官方来源核实的写成「平台S##（页面日期）」，其余仍「未核实」；不并入 platform-matrix 的规则表。
- README.md 第 5 行旧名「审校去AI腔」已改为「审校去腔」。