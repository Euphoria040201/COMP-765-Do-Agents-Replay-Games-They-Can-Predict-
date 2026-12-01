# 自评（Feynman reviewer 角色）：Do Agents Replay Games They Can Predict?

对象：`papers/agents-replay-predictable-games/main.tex`。只评证据质量和修改风险，不预测录用。

## Summary
单因素对照（只改一个面板）+ 模拟器精确标签，把“用了线索 / 线索提升预测 / 被更多重玩”拆成三个可分别检验的命题。结论是三者分离：模型确实读 bar（reassign 后 19/24 → 9/24），但真实 bar 不稳定地提升准确率（+2/24，balanced 集上反转），replay 6:6。

## Strengths
- [S1] 标签可解析：阈值 8.0764 / 6.7322 和四个案例的 8 个峰值，我用独立实现全部复现（`verification/check_dynamics.py`）。
- [S2] E2 的 reassign 干预保持边际分布、只打乱映射，是全文最干净的一条因果证据（13 胜 3 负，sign test p = 0.021，且方向一致）。
- [S3] 作者没有回避负结果：balanced 集反转、majority baseline 17/24、test-10 的 action effect 缺失都写进了正文。

## Weaknesses
- [W1] **MAJOR：统计功效。** E1 的全部效应是 2/24（p = 0.50），且两次胜出来自同一 nominal 配置的两个 seed，等价于一次观测。E3 差 1 个答案。除 reassign 外没有任何对比能和“重复一次变 1 个答案”的噪声区分开。需要每个 query ≥5 次重复、launch 数量级扩大（如每 regime 50+），并以 launch 为单位做 cluster bootstrap。
- [W2] **MAJOR：E4 无法检验 H2。** 同一 session 内两个 build 的峰值完全相同、36 个动作全是 boost、boost 无代价，replay 没有任何 outcome 差异可响应；12 个 session 下位置偏好 8/12 也只是 p = 0.39。标题问题实际上没有被这个实验回答，文中已如实降调，但审稿人会抓。
- [W3] **MAJOR：one-shot 示例混淆。** 唯一的 worked example 恰好是 coast-miss / boost-cross，与 action-only 规则同构；主集错误里 boost 假阳性占多数。需要 zero-shot 或覆盖三个 regime 的 few-shot 对照。
- [W4] **MAJOR：reassign 同时制造了 bar 与 launch vector 的冲突。** 画面上向量仍是真值，所以“答案跟着 bar 走”成立，但“模型在两个冲突线索里偏向 bar”与“模型只读 bar”无法区分。建议加“bar 真实、向量遮蔽”和“向量与 bar 同步修改”两个条件。
- [W5] **MAJOR：单模型、单游戏。** 结论的外部效度只能写成 pilot。
- [W6] **MINOR：related work 只有 6 篇。** 缺 VLM 直觉物理 / 物理推理基准、LLM 选择中的位置偏差、UI cue 对 agent 的影响几条线。按 Feynman writer 规则我没有引入原稿之外的文献。
- [W7] **MINOR：可复现性。** 仓库里没有原始 response、模拟器代码、prompt 文本和 balanced 集参数；E2/E3 的计数我只能做内部算术自洽检查，不能独立复算。
- [W8] **MINOR：命名。** “Informative” 面板其实是对已在屏幕上的 p 的冗余编码，不含 θ；“Game RSI” 全文未定义。

## Questions for Authors
- [Q1] E4 的 setup 00–10 是否就是主测试集的偶数编号 launch？（setup 04 的 65.03 与 test-04 吻合，其余无法确认，文中未下断言。）
- [Q2] reassign 条件下 worked example 仍是真实 bar，模型是否可能把示例 bar 长度当作标尺？
- [Q3] `gpt-5.6-luna` 是 gateway 返回的模型名原样记录吗？

## Verdict
作为课程项目/workshop pilot，设计干净、叙述诚实；作为正式投稿，W1–W4 是必须补的实验，其中 W1 与 W2 优先级最高。置信度：中高（动力学与主集计数已独立核对；follow-up 计数未能独立核对）。

## Revision Plan
1. 重复采样 + 扩 launch 集，launch 级聚类统计（解决 W1）。
2. 给 boost 加预算/代价，使两个 build 的 replay 有可区分的收益；session 数扩到 ≥60，并随机化 A/B 标签（W2）。
3. 示例对照：zero-shot、三 regime few-shot（W3）。
4. 线索冲突分解的两个新条件（W4）。
5. 至少再加 2 个模型（W5）；补 related work（W6）；公开 response 日志与模拟器（W7）。
