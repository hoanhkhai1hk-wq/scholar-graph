# 50 道首测逐题核对

[返回验收报告](README.md) · [冻结题集](frozen.json) · [原始回答和逐段引文](live.json) · [判定记录](review.json)

页码按 PDF 从 1 开始计数。每题的参考短语只用于原文核实和离线检索诊断。其余等义引文也可得分。扩展检索只用于诊断，未给模型追加候选。

## B01 通过

**问题**　Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？

**冻结答案**　同一层神经元的输入，针对单个训练样本。

**判定**　第 2 页说明同层共享统计量、不同样本分别计算，与参考页等义。

- `1607.06450v1.pdf` 第 1 页 · neurons in a layer on a single training case · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> Layer Normalization 直接根据隐藏层内各神经元的求和输入估计归一化统计量，不引入训练样本之间的依赖。具体而言，同一层中的所有隐藏单元共享相同的归一化项 µ 和 σ，而不同训练样本具有不同的归一化项；因此均值和方差是在单个训练样本的该层神经元上计算的，而不是跨多个训练样本计算。

- `1607.06450v1.pdf` 第 2 页 · Unlike batch normalization, the proposed method directly estimates the normalization statistics from the summed inputs to the neurons within a hidden layer so the normalization does not introduce any new dependencies between training cases.
- `1607.06450v1.pdf` 第 2 页 · under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

> 论文还指出，Layer Normalization 不对 mini-batch 大小施加约束，并可用于 batch size 1 的纯在线情形；这与其统计量不依赖多个训练样本相一致。

- `1607.06450v1.pdf` 第 2 页 · Unlike batch normalization, layer normaliztion does not impose any constraint on the size of a mini-batch and it can be used in the pure online regime with batch size 1.

## B02 可答却拒答

**问题**　Layer Normalization 在训练和测试阶段采用的计算是否相同？

**冻结答案**　训练和测试执行相同计算。

**判定**　拒答。第 1 页明确训练和测试计算相同，参考短语在扩展检索中排第 60。

- `1607.06450v1.pdf` 第 1 页 · same computation at training and test times · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段未明确说明 Layer Normalization 在训练阶段与测试阶段采用的计算是否相同。

## B03 可答却拒答

**问题**　将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？

**冻结答案**　每个时间步单独计算，稳定隐藏状态的动态变化。

**判定**　拒答。漏掉逐时间步计算与稳定隐藏状态，参考短语在扩展检索中排第 86。

- `1607.06450v1.pdf` 第 1 页 · normalization statistics separately at each time step · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 2 次受认证请求。

> 当前检索证据不足：所给片段未说明循环神经网络中归一化统计量按什么时间粒度计算，也未说明论文称其对隐藏状态有何作用。

## B04 信息不完整

**问题**　与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？

**冻结答案**　对采样数据进行多个轮次的小批量更新。

**判定**　答出多轮优化，漏掉小批量更新。首条引用恰好截在 multiple epochs of。

- `1707.06347v2.pdf` 第 1 页 · multiple epochs of minibatch updates · 离线词法候选 23 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则通过新的目标函数，允许对采样得到的数据进行多个 epoch 的优化。具体做法是交替地从策略中采样数据，并在这些采样数据上执行若干轮优化。

- `1707.06347v2.pdf` 第 1 页 · Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of
- `1707.06347v2.pdf` 第 1 页 · To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05 通过

**问题**　PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？

**冻结答案**　裁剪概率比的版本。

**判定**　明确给出裁剪概率比，引用直接比较了目标函数。

- `1707.06347v2.pdf` 第 1 页 · clipped probability ratios performs best · 离线词法候选 28 条，参考短语第 10 位

**首测输出**　共 1 次受认证请求。

> 论文摘要指出，在比较多种 surrogate objective 版本后，采用裁剪概率比（clipped probability ratios）的版本表现最好。

- `1707.06347v2.pdf` 第 1 页 · Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

> 实验部分也说明，KL 惩罚的表现不如裁剪式 surrogate objective。

- `1707.06347v2.pdf` 第 4 页 · In our experiments, we found that the KL penalty performed worse than the clipped surrogate objective

## B06 通过

**问题**　PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？

**冻结答案**　每个任务一百万个时间步。

**判定**　第 6 页对应 MuJoCo 任务，每个任务一百万步。

- `1707.06347v2.pdf` 第 6 页 · one million timesteps of training on each one · 离线词法候选 24 条，参考短语第 2 位

**首测输出**　共 2 次受认证请求。

> PPO 论文在 OpenAI Gym 中由 MuJoCo 物理引擎实现的 7 个模拟机器人任务上，每个任务训练 one million timesteps。

- `1707.06347v2.pdf` 第 6 页 · Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07 通过

**问题**　ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？

**冻结答案**　400 块 GPU，15 Petaflops。

**判定**　同一条摘要证据同时给出 400 块 GPU 和 15 Petaflops。

- `1910.02054v3.pdf` 第 1 页 · 400 GPUs, achieving throughput of 15 Petaflops · 离线词法候选 48 条，参考短语第 15 位

**首测输出**　共 1 次受认证请求。

> ZeRO 摘要报告，其实现可在 400 块 GPU 上训练超过 100B 参数的大模型，并达到 15 Petaflops 的吞吐量。

- `1910.02054v3.pdf` 第 1 页 · We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08 通过

**问题**　ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？

**冻结答案**　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

**判定**　第 2 页直接支持 4 倍缩减和通信量不变。

- `1910.02054v3.pdf` 第 2 页 · 4x memory reduction, same communication volume as DP · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 仅启用优化器状态分区（P_os）时，ZeRO-DP 相比普通 DP 可实现 4x 的内存缩减，且通信量与普通 DP 相同，不增加额外通信。

- `1910.02054v3.pdf` 第 2 页 · 1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- `1910.02054v3.pdf` 第 13 页 · i) ZeRO-DP incurs no additional communication using P os and P g , while enabling up to 8x memory reduction

## B09 校验拦截

**问题**　ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？

**冻结答案**　内存缩减 64 倍，通信量增加 50%。

**判定**　第 3 次尝试后仍触发未核对的公式 LaTeX 拦截，没有可验收答案。

- `1910.02054v3.pdf` 第 2 页 · 64x memory reduction · 离线词法候选 48 条，参考短语第 42 位

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答不能凭空补写尚未核对的公式 LaTeX；请说明未识别并引导查看原文。

## B10 通过

**问题**　ViT 如何将一张图像转换为 Transformer 的输入序列？

**冻结答案**　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

**判定**　第 3 页覆盖分块、线性嵌入、位置嵌入和送入编码器的序列。

- `2010.11929v2.pdf` 第 1 页 · sequence of linear embeddings of these patches · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> ViT 将图像切分为固定大小的图像块（patches），对每个图像块做线性嵌入，再加上位置嵌入，然后把得到的向量序列送入标准 Transformer 编码器。为进行分类，还会在序列中加入一个额外的可学习“分类 token”。

- `2010.11929v2.pdf` 第 3 页 · We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder. In order to perform classification, we use the standard approach of adding an extra learnable “classification token” to the sequence.

> 位置嵌入用于保留位置信息；论文采用标准的可学习一维位置嵌入，得到的嵌入向量序列作为编码器输入。

- `2010.11929v2.pdf` 第 3 页 · Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.

## B11 通过

**问题**　ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？

**冻结答案**　采用可学习的一维位置嵌入。

**判定**　第 3 页明确给出一维且可学习。

- `2010.11929v2.pdf` 第 3 页 · learnable 1D position embeddings · 离线词法候选 48 条，参考短语第 2 位

**首测输出**　共 1 次受认证请求。

> ViT 使用标准的可学习一维 position embeddings，并将其加到 patch embeddings 上以保留位置信息；作者表示未观察到更高级的二维感知位置嵌入带来显著性能提升。

- `2010.11929v2.pdf` 第 3 页 · Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

## B12 通过

**问题**　ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？

**冻结答案**　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

**判定**　第 4 页同时给出 18k 类和 303M 张高分辨率图片。

- `2010.11929v2.pdf` 第 4 页 · 18k classes and 303M high-resolution images · 离线词法候选 48 条，参考短语第 6 位

**首测输出**　共 1 次受认证请求。

> ViT 论文在介绍预训练数据集时指出，JFT 包含 18k 个类别和 303M 张高分辨率图片。

- `2010.11929v2.pdf` 第 4 页 · JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images

## B13 可答却拒答

**问题**　Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？

**冻结答案**　只到一个专家，减少路由计算。

**判定**　拒答。未答每个 token 只进一个专家并降低路由计算，参考短语在扩展检索中排第 159。

- `2101.03961v3.pdf` 第 6 页 · only a single expert · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段仅说明 Switch Transformer 简化了 Mixture of Experts，并提到路由器独立路由每个 token，但未明确给出每个 token 被送往几个专家，也未说明该简化对路由计算的具体影响。

## B14 通过

**问题**　Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？

**冻结答案**　最高 7 倍。

**判定**　同等资源预训练最高 7 倍，补充的具体基线也有来源。

- `2101.03961v3.pdf` 第 1 页 · up to 7x increases in pre-training speed · 离线词法候选 48 条，参考短语第 31 位

**首测输出**　共 1 次受认证请求。

> 论文摘要报告，基于 T5-Base 和 T5-Large 设计的 Switch Transformer 在相同计算资源下，预训练速度最高提升 7x。

- `2101.03961v3.pdf` 第 1 页 · We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

> 正文进一步说明，在固定训练时长和计算预算下，Switch-Base 64 专家模型达到与 T5-Base 相近困惑度所需时间约为后者的七分之一；与 T5-Large 相比，Switch-Base 在墙钟时间上仍更快，并取得 2.5x 加速。

- `2101.03961v3.pdf` 第 13 页 · For a fixed training duration and computational budget, Switch Transformers yield a substantial speed-up. In this setting, our Switch-Base 64 expert model trains in one-seventh the time that it would take the T5-Base to get similar perplexity.
- `2101.03961v3.pdf` 第 14 页 · Right Plot: As before, on a wall-clock basis, we find that Switch-Base is still faster, and yields a 2.5x speedup over T5-Large.

## B15 可答却拒答

**问题**　Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？

**冻结答案**　复杂性、通信成本、训练不稳定。

**判定**　拒答。遗漏复杂性、通信成本与训练不稳定，摘要参考短语在扩展检索中排第 63。

- `2101.03961v3.pdf` 第 1 页 · complexity, communication costs, and training instability · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段未包含摘要中将 MoE 难以广泛应用归因于三个问题的表述。

## B16 通过

**问题**　InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？

**冻结答案**　1.3B 的 InstructGPT，在作者的提示分布上。

**判定**　第 2、3 页支持 1.3B 对 175B 和 API 提示分布。

- `2203.02155v1.pdf` 第 1 页 · on our prompt distribution, outputs from the 1.3B · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 在人工评估中，1.3B 参数的 InstructGPT 模型输出比 175B GPT-3 的输出更受偏好；该结果是在 API 提示分布（API prompt distribution）上得到的。

- `2203.02155v1.pdf` 第 2 页 · Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

> 论文还指出，这一偏好结果在测试集上成立，即使给 GPT-3 加上少样本提示以改善其指令遵循能力也是如此。

- `2203.02155v1.pdf` 第 3 页 · On our test set, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having over 100x fewer parameters. These models have the same architecture, and differ only by the fact that InstructGPT is fine-tuned on our human data. This result holds true even when we add a few-shot prompt to GPT-3 to make it better at following instructions.

## B17 可答却拒答

**问题**　InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？

**冻结答案**　约 40 人，根据筛选测试表现选择。

**判定**　拒答。未给出约 40 人及筛选测试。第 2 页片段含标准短语，扩展检索也未返回这段完整短语。

- `2203.02155v1.pdf` 第 2 页 · 40 contractors to label our data · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段未提及研究初期招募的数据标注承包人员数量，也未说明其选拔方式。

## B18 引文不足

**问题**　InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？

**冻结答案**　近端策略优化（PPO）。

**判定**　算法名 PPO 正确，但第 9、61 页引文仅说明模型变体及示例，未说明用 PPO 针对奖励模型优化策略。

- `2203.02155v1.pdf` 第 3 页 · proximal policy optimization (PPO) on this reward model · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> InstructGPT 流程中，在奖励模型上执行强化学习使用的是 PPO（近端策略优化）算法；论文将默认的 InstructGPT 模型称为 PPO-ptx 模型，并说明“PPO”模型是将预训练损失系数设为 0 的变体。

- `2203.02155v1.pdf` 第 9 页 · For "PPO" models, γ is set to 0. Unless otherwise specified, in this paper InstructGPT refers to the PPO-ptx models.
- `2203.02155v1.pdf` 第 61 页 · In this section, we provide some additional samples from both the 175B GPT-3 and 175B InstructGPT (PPO-ptx) models.

## B19 信息不完整

**问题**　标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？

**冻结答案**　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

**判定**　答出精确注意力、分块和减少 HBM 访问，仅提及 SRAM 容量，未说明 HBM 与片上 SRAM 之间的读写。

- `2205.14135v2.pdf` 第 1 页 · exact attention algorithm that uses tiling · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 标准版 FlashAttention 是精确注意力，论文标题明确称其为“Exact Attention”；近似注意力是其扩展 block-sparse FlashAttention。

- `2205.14135v2.pdf` 第 1 页 · FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness
- `2205.14135v2.pdf` 第 6 页 · We extend FlashAttention to approximate attention: we propose block-sparse FlashAttention, whose IO complexity is smaller than FlashAttention by a factor proportional to the sparsity.

> 它通过分块（tiling）处理注意力矩阵，并在前向中避免存储大型注意力矩阵、在反向中重计算，从而减少 HBM 访问；论文的 IO 复杂度分析比较的是 HBM 访问量，并提到 SRAM 大小。

- `2205.14135v2.pdf` 第 22 页 · Conceptually, both FlashAttention and Rabe and Staats [66] operate on blocks of the attention matrix using the well-established technique of tiling (or softmax scaling) [51, 60]. To reduce the memory footprint, both methods avoid storing the large attention matrix in the forward pass and recompute it in the backward pass.
- `2205.14135v2.pdf` 第 6 页 · Theorem 2. Let 𝑁 be the sequence length, 𝑑 be the head dimension, and 𝑀 be size of SRAM with 𝑑 ≤ 𝑀 ≤ 𝑁 𝑑. Standard attention (Algorithm 0) requires Θ(𝑁 𝑑 + 𝑁 2 ) HBM accesses, while FlashAttention (Algorithm 1) requires Θ(𝑁 2 𝑑 2 𝑀 −1 ) HBM accesses.

## B20 通过

**问题**　FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？

**冻结答案**　加速 15%，序列长度 512。

**判定**　第 3 页同一句话给出 BERT-large、序列长 512 和 15% 加速。

- `2205.14135v2.pdf` 第 1 页 · 15% end-to-end wall-clock speedup on BERT-large · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 论文报告 FlashAttention 训练 BERT-large 比 MLPerf 1.1 的训练速度纪录快 15%，对应序列长度为 512。

- `2205.14135v2.pdf` 第 3 页 · We train BERT-large (seq. length 512) 15% faster than the training speed record in MLPerf 1.1 [58]
- `2205.14135v2.pdf` 第 7 页 · Our implementation is 15% faster.

## B21 信息不完整

**问题**　FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？

**冻结答案**　64K，63.1%。

**判定**　64K 和数值 63.1 正确，但回答和引文均未写百分号。第 1 页明确为 63.1%，按单位要求扣分。

- `2205.14135v2.pdf` 第 1 页 · Path-256 (seq. length 64K, 63.1% accuracy) · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 论文报告，在 Path-256 上，block-sparse FlashAttention 将 Transformer 扩展到序列长度 64K，并取得 63.1 的准确率。

- `2205.14135v2.pdf` 第 9 页 · Additionally, block-sparse FlashAttention enables the Transformers to scale to sequence length 64K, achieving 63.1 accuracy 4 on Path-256.
- `2205.14135v2.pdf` 第 7 页 · block-sparse FlashAttention yields the first sequence model that we know of that can achieve better-than-random performance on Path-256 (sequence length 64K).

## B22 通过

**问题**　Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？

**冻结答案**　小模型不具备、较大模型具备的能力。

**判定**　给出小模型不具备、大模型具备的定义。

- `2206.07682v2.pdf` 第 1 页 · not present in smaller models but is present in larger models · 离线词法候选 48 条，参考短语第 22 位

**首测输出**　共 1 次受认证请求。

> 论文将涌现能力定义为：一种能力若在小模型中不存在、而在大模型中存在，则称为涌现能力；因此它不能仅通过外推小模型的性能改进来预测。

- `2206.07682v2.pdf` 第 2 页 · An ability is emergent if it is not present in smaller models but is present in larger models.
- `2206.07682v2.pdf` 第 2 页 · Specifically, we define emergent abilities of large language models as abilities that are not present in smaller-scale models but are present in large-scale models; thus they cannot be predicted by simply extrapolating the performance improvements on smaller-scale models (§2).

> 在少样本提示场景下，论文进一步描述其表现形态：模型在达到某一规模前性能接近随机，超过该规模后性能升至远高于随机；这种定性变化也被称为相变。

- `2206.07682v2.pdf` 第 3 页 · The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.
- `2206.07682v2.pdf` 第 2 页 · emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random. This qualitative change is also known as a phase transition

## B23 通过

**问题**　作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？

**冻结答案**　临界点前接近随机，之后显著超过随机水平。

**判定**　临界点前接近随机，之后显著高于随机，方向正确。

- `2206.07682v2.pdf` 第 2 页 · certain critical threshold of scale is reached · 离线词法候选 48 条，参考短语第 46 位

**首测输出**　共 1 次受认证请求。

> 作者将 emergent abilities 描述为一种相变式变化：在达到特定规模临界点之前，表现接近随机水平；越过该临界点后，表现上升到显著高于随机水平。

- `2206.07682v2.pdf` 第 2 页 · emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.
- `2206.07682v2.pdf` 第 3 页 · The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.

## B24 通过

**问题**　Emergent Abilities 论文把所综述的提示方法分为哪两类场景？

**冻结答案**　少样本提示和增强提示策略。

**判定**　第 2 页列出少样本提示与增强提示策略。

- `2206.07682v2.pdf` 第 2 页 · few-shot prompting (§3) and augmented prompting strategies · 离线词法候选 48 条，参考短语第 29 位

**首测输出**　共 1 次受认证请求。

> 该综述将所讨论的涌现能力按场景归类为两类：少样本提示（few-shot prompting，§3）与增强提示策略（augmented prompting strategies，§4）。

- `2206.07682v2.pdf` 第 2 页 · We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25 通过

**问题**　GLM-130B 的双语具体是哪两种语言？参数规模是多少？

**冻结答案**　英语和中文，1300 亿（130B）参数。

**判定**　第 1 页支持中英双语及 1300 亿参数。

- `2210.02414v2.pdf` 第 1 页 · bilingual (English and Chinese) pre-trained language model with 130 billion parameters · 离线词法候选 48 条，参考短语第 1 位

**首测输出**　共 1 次受认证请求。

> GLM-130B 的双语是英语和中文（English and Chinese），参数规模为 130 billion（1300 亿）。

- `2210.02414v2.pdf` 第 1 页 · We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26 通过

**问题**　GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？

**冻结答案**　96 个节点，每节点 8 块 40 GB GPU。

**判定**　第 2、4 页均支持 96 个节点及每节点 8×40G。

- `2210.02414v2.pdf` 第 2 页 · 96 NVIDIA DGX-A100 (8×40G) GPU nodes · 离线词法候选 48 条，参考短语第 13 位

**首测输出**　共 1 次受认证请求。

> GLM-130B 的预训练集群包含 96 个 NVIDIA DGX-A100 节点；论文将每个节点描述为 8×40G 的 GPU 配置。

- `2210.02414v2.pdf` 第 2 页 · pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes
- `2210.02414v2.pdf` 第 4 页 · GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers

## B27 可答却拒答

**问题**　GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？

**冻结答案**　损失尖峰和训练发散。

**判定**　拒答。未答损失尖峰与训练发散，摘要参考短语在扩展检索中排第 77。

- `2210.02414v2.pdf` 第 1 页 · loss spikes and divergence · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 2 次受认证请求。

> 当前检索证据不足：所给片段未包含该论文摘要中关于预训练时与损失和收敛相关的两种技术挑战的表述。

## B28 通过

**问题**　DPO 用哪一类简单损失求解标准 RLHF 问题？

**冻结答案**　简单的分类损失。

**判定**　第 1 页直接支持简单分类损失。

- `2305.18290v3.pdf` 第 1 页 · simple classification loss · 离线词法候选 48 条，参考短语第 32 位

**首测输出**　共 1 次受认证请求。

> DPO 用简单的分类损失（classification loss）求解标准 RLHF 问题；论文还将其描述为简单的交叉熵损失（cross-entropy loss），并强调无需强化学习。

- `2305.18290v3.pdf` 第 1 页 · allowing us to solve the standard RLHF problem with only a simple classification loss.
- `2305.18290v3.pdf` 第 10 页 · with a simple cross-entropy loss, without reinforcement learning or loss of generality.

## B29 通过

**问题**　按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？

**冻结答案**　不需要在微调过程中从语言模型采样。

**判定**　第 1 页明确微调无需从语言模型采样。

- `2305.18290v3.pdf` 第 1 页 · eliminating the need for sampling from the LM during fine-tuning · 离线词法候选 48 条，参考短语第 44 位

**首测输出**　共 1 次受认证请求。

> 不需要。DPO 摘要称，该算法“eliminating the need for sampling from the LM during fine-tuning”，即在微调过程中无需从语言模型采样。

- `2305.18290v3.pdf` 第 1 页 · eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning

## B30 通过

**问题**　在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？

**冻结答案**　DPO 的情感控制能力优于基于 PPO 的 RLHF。

**判定**　第 2 页给出任务背景，第 8、9 页明确受控实验中奖励与 KL 的权衡严格优于 PPO。

- `2305.18290v3.pdf` 第 1 页 · DPO exceeds PPO-based RLHF in ability to control sentiment · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 论文报告，在情感调制等从偏好中学习的任务上，DPO 至少与包括基于 PPO 的 RLHF 在内的现有方法同样有效。

- `2305.18290v3.pdf` 第 2 页 · Our experiments show that DPO is at least as effective as existing methods, including PPO-based RLHF, for learning from preferences in tasks such as sentiment modulation, summarization, and dialogue, using language models with up to 6B parameters.

> 在受控的情感生成设置中，作者比较了各算法在奖励与 KL 散度之间的权衡前沿，并指出 DPO 产生了最高效的前沿，在保持较低 KL 的同时取得最高奖励；DPO 与 PPO 优化同一目标，但 DPO 明显更高效，其奖励/KL 权衡严格优于 PPO。

- `2305.18290v3.pdf` 第 8 页 · We find that DPO produces by far the most efficient frontier, achieving the highest reward while still achieving low KL. This result is particularly notable for multiple reasons. First, DPO and PPO optimize the same objective, but DPO is notably more efficient;
- `2305.18290v3.pdf` 第 9 页 · DPO’s reward/KL tradeoff strictly dominates PPO. Second, DPO achieves a better frontier than PPO,

## B31 通过

**问题**　Llama 2 摘要中发布的模型参数规模上下限分别是多少？

**冻结答案**　下限 7B，上限 70B。

**判定**　第 1 页给出上下限 7B、70B。

- `2307.09288v2.pdf` 第 1 页 · from 7 billion to 70 billion parameters · 离线词法候选 48 条，参考短语第 6 位

**首测输出**　共 1 次受认证请求。

> Llama 2 摘要指出，该系列预训练与微调大语言模型的参数规模范围为 7 billion 至 70 billion。

- `2307.09288v2.pdf` 第 1 页 · In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32 校验拦截

**问题**　Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？

**冻结答案**　2 万亿 token，在性能和成本之间取得较好权衡。

**判定**　三次调用后数值 2 未通过引文回溯，未发布答案。离线前 48 条含预训练数量和理由的参考短语。

- `2307.09288v2.pdf` 第 5 页 · 2 trillion tokens of data as this provides a good performance · 离线词法候选 48 条，参考短语第 7 位

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：2；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B33 校验拦截

**问题**　相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？

**冻结答案**　上下文长度翻倍，使用分组查询注意力（GQA）。

**判定**　三次调用后数值 1 未通过引文回溯，未发布答案。离线前 48 条含上下文翻倍及 GQA 的参考短语。

- `2307.09288v2.pdf` 第 5 页 · doubled the context length, and used grouped-query attention · 离线词法候选 48 条，参考短语第 11 位

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B34 通过

**问题**　DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？

**冻结答案**　总计 671B，每个 token 激活 37B。

**判定**　摘要正确区分总参数量 671B 和每个 token 激活 37B。

- `2412.19437v1.pdf` 第 1 页 · 671B total parameters with 37B activated for each token · 离线词法候选 48 条，参考短语第 1 位

**首测输出**　共 1 次受认证请求。

> DeepSeek-V3 的 MoE 总参数量为 671B，每个 token 激活的参数量为 37B。

- `2412.19437v1.pdf` 第 1 页 · We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35 通过

**问题**　DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？

**冻结答案**　2.788M，即 278.8 万 H800 GPU 小时。

**判定**　摘要与第 35 页均给出完整训练使用 2.788M H800 GPU 小时。

- `2412.19437v1.pdf` 第 1 页 · 2.788M H800 GPU hours for its full training · 离线词法候选 46 条，参考短语第 32 位

**首测输出**　共 1 次受认证请求。

> DeepSeek-V3 摘要报告，完整训练（包括预训练、上下文长度扩展和后训练）仅需 2.788M H800 GPU 小时。

- `2412.19437v1.pdf` 第 1 页 · Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.
- `2412.19437v1.pdf` 第 35 页 · It requires only 2.788M H800 GPU hours for its full training, including pre-training, context length extension, and post-training.

## B36 通过

**问题**　DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？

**冻结答案**　没有不可恢复的损失尖峰，也未执行回滚。

**判定**　对不可恢复的损失尖峰和回滚均答否，保留了限定条件。

- `2412.19437v1.pdf` 第 1 页 · did not experience any irrecoverable loss spikes or perform any rollbacks · 离线词法候选 47 条，参考短语第 9 位

**首测输出**　共 1 次受认证请求。

> 没有。论文明确说明，在整个训练过程中，DeepSeek-V3 未遇到任何不可恢复的 loss spikes，也无需执行回滚。

- `2412.19437v1.pdf` 第 1 页 · Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.
- `2412.19437v1.pdf` 第 4 页 · Throughout the entire training process, we did not encounter any irrecoverable loss spikes or have to roll back.

## B37 通过

**问题**　DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？

**冻结答案**　可读性差、语言混杂。

**判定**　第 6 页支持可读性差和语言混用两项。

- `2501.12948v2.pdf` 第 2 页 · poor readability and language mixing · 离线词法候选 47 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 论文指出，DeepSeek-R1-Zero 存在两类问题：可读性差（poor readability）和语言混用（language mixing）。作者将语言混用归因于其基座模型 DeepSeek-V3-Base 在多语言（尤其是英语和中文）数据上训练。

- `2501.12948v2.pdf` 第 6 页 · Although DeepSeek-R1-Zero exhibits strong reasoning capabilities, it faces several issues. DeepSeek-R1-Zero struggles with challenges like poor readability, and language mixing, as DeepSeek-V3-Base is trained on multiple languages, especially English and Chinese.

## B38 通过

**问题**　DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。

**冻结答案**　Group Relative Policy Optimization（GRPO）。

**判定**　第 2 页给出 Group Relative Policy Optimization 和 GRPO。

- `2501.12948v2.pdf` 第 2 页 · Group Relative Policy Optimization (GRPO) · 离线词法候选 48 条，参考短语第 26 位

**首测输出**　共 1 次受认证请求。

> DeepSeek-R1 论文采用 Group Relative Policy Optimization（GRPO）作为强化学习算法，以提高大规模 RL 的训练效率。

- `2501.12948v2.pdf` 第 2 页 · To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).
- `2501.12948v2.pdf` 第 2 页 · GRPO (Shao et al., 2024) is the reinforcement learning algorithm that we adopt to train DeepSeek-R1-Zero and DeepSeek-R1.

## B39 可答却拒答

**问题**　DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？

**冻结答案**　数千条，展示对话式、符合人类偏好的思考过程。

**判定**　拒答。只提到冷启动章节标题，未答数千条及对话式、符合人类偏好。第 6 页片段含标准短语，扩展检索未命中完整短语。

- `2501.12948v2.pdf` 第 6 页 · thousands of cold-start data · 离线词法候选 47 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段仅出现“B.3.2. DeepSeek-R1 Cold Start”等标题，未提供冷启动数据的数量级或其展示的思考过程内容。

## B40 通过

**问题**　对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？

**冻结答案**　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

**判定**　两篇分别直接支持交替采样与优化代理目标，以及第三步对奖励模型执行 PPO。

- `1707.06347v2.pdf` 第 1 页 · sampling data through interaction with the environment · 离线词法候选 23 条，参考短语第 2 位
- `2203.02155v1.pdf` 第 3 页 · proximal policy optimization (PPO) on this reward model · 离线词法候选 48 条，参考短语第 24 位

**首测输出**　共 1 次受认证请求。

> PPO 论文指出，其策略梯度方法在“与环境交互采样数据”和“用随机梯度上升优化代理目标函数”之间交替进行；文中也表述为在从策略采样数据与对采样数据做若干轮优化之间交替。

- `1707.06347v2.pdf` 第 1 页 · We propose a new family of policy gradient methods for reinforcement learning, which al- ternate between sampling data through interaction with the environment, and optimizing a “surrogate” objective function using stochastic gradient ascent.
- `1707.06347v2.pdf` 第 1 页 · To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

> InstructGPT 论文把 PPO 用于第三步：以奖励模型的输出作为标量奖励，用 PPO 针对该奖励模型优化策略，即对监督微调后的策略进行微调。

- `2203.02155v1.pdf` 第 6 页 · Step 3: Optimize a policy against the reward model using PPO. We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- `2203.02155v1.pdf` 第 3 页 · Figure 2: A diagram illustrating the three steps of our method: (1) supervised fine-tuning (SFT), (2) reward model (RM) training, and (3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B41 校验拦截

**问题**　分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。

**冻结答案**　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

**判定**　三次调用后数值 130000000000 未通过引文回溯，未形成两篇的精度对照。

- `2101.03961v3.pdf` 第 1 页 · lower precision (bfloat16) · 离线词法候选 48 条，参考短语未命中
- `2210.02414v2.pdf` 第 1 页 · INT4 quantization without post training · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：130000000000；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B42 信息不完整

**问题**　ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。

**冻结答案**　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

**判定**　区分了冗余和 HBM 访问，但漏掉片上 SRAM，未说明搬运的两端。ZeRO 的分区细节也未在所引两句中体现。

- `1910.02054v3.pdf` 第 1 页 · ZeRO eliminates memory redundancies · 离线词法候选 48 条，参考短语第 26 位
- `2205.14135v2.pdf` 第 1 页 · GPU high bandwidth memory (HBM) and GPU on-chip SRAM · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> ZeRO 主要针对并行训练中的内存冗余：它“eliminates memory redundancies in data- and model-parallel training”，并通过优化器状态、梯度、参数和激活的分区来降低每张 GPU 的内存占用，使更大的模型能装入有限的设备内存。

- `1910.02054v3.pdf` 第 1 页 · ZeRO eliminates memory redundancies in data- and model-parallel training while retaining low communication volume and high computational granularity
- `1910.02054v3.pdf` 第 2 页 · ZeRO-DP eliminates memory redundancies and makes the full aggregate memory capacity of a cluster available.

> FlashAttention 主要针对注意力计算中的数据搬运：它通过减少 HBM 访问来同时改善运行时间和内存占用，并指出标准注意力实现会在 HBM 中反复读写中间矩阵。

- `2205.14135v2.pdf` 第 18 页 · and the backward passes on GPUs that reduces HBM accesses, leading to both faster runtime and smaller memory footprint.
- `2205.14135v2.pdf` 第 4 页 · 1: Load Q, K by blocks from HBM, compute S = QK>, write S to HBM. 2: Read S from HBM, compute P = softmax(S), write P to HBM. 3: Load P and V by blocks from HBM, compute O = PV, write O to HBM.

## B43 引文不足

**问题**　DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？

**冻结答案**　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

**判定**　两类任务和对话场景名称正确，但 DPO 引文只证明单轮对话被评估，未证明其响应质量达到或超过对照。

- `2305.18290v3.pdf` 第 1 页 · summarization and single-turn dialogue · 离线词法候选 48 条，参考短语未命中
- `2307.09288v2.pdf` 第 1 页 · optimized for dialogue use cases · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> DPO 论文在摘要中提到的两类任务是摘要（summarization）和单轮对话（single-turn dialogue）；证据显示 DPO 在摘要上超过 PPO 的最佳表现，并在摘要与对话上评估其响应质量。

- `2305.18290v3.pdf` 第 9 页 · Next, we evaluate fine-tuning performance of DPO on summarization and single-turn dialogue.
- `2305.18290v3.pdf` 第 7 页 · DPO exceeds PPO’s best-case performance on summarization, while being more robust to changes in the sampling temperature.

> Llama 2-Chat 是 Llama 2 的微调版本，专门针对对话使用场景（dialogue use cases）进行优化。

- `2307.09288v2.pdf` 第 4 页 · Llama 2-Chat , a fine-tuned version of Llama 2 that is optimized for dialogue use cases.

## B44 校验拦截

**问题**　请分别给出 GLM-130B 和 DeepSeek-V3 的预训练 token 数量，保留原文的数量级。

**冻结答案**　GLM-130B 为 400 billion，DeepSeek-V3 为 14.8 trillion。

**判定**　三次调用后数值 130000000000 未通过引文回溯，未形成两篇的预训练 token 数量对照。

- `2210.02414v2.pdf` 第 2 页 · 400 billion tokens · 离线词法候选 48 条，参考短语未命中
- `2412.19437v1.pdf` 第 1 页 · 14.8 trillion diverse and high-quality tokens · 离线词法候选 46 条，参考短语未命中

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：130000000000；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B45 引文不足

**问题**　比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？

**冻结答案**　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

**判定**　4 条引文全部来自 R1 论文。InstructGPT 的标注者示范与先监督微调缺少该论文自己的证据。

- `2501.12948v2.pdf` 第 2 页 · without supervised fine-tuning · 离线词法候选 47 条，参考短语第 19 位
- `2203.02155v1.pdf` 第 1 页 · fine-tune GPT-3 using supervised learning · 离线词法候选 48 条，参考短语未命中

**首测输出**　共 1 次受认证请求。

> DeepSeek-R1-Zero 在训练起点上不使用监督微调：论文明确说明其训练“relies exclusively on reinforcement learning without supervised fine-tuning”，并称“we bypass the conventional supervised fine-tuning (SFT) phase before RL training”，直接在 DeepSeek-V3 base 上应用强化学习。

- `2501.12948v2.pdf` 第 2 页 · We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning.
- `2501.12948v2.pdf` 第 2 页 · Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training.
- `2501.12948v2.pdf` 第 4 页 · Specifically, we apply the RL technique on the DeepSeek-V3 base to train DeepSeek-R1-Zero.

> InstructGPT 则采用先监督微调、再强化学习的顺序流程：论文在讨论 SFT 与 RL 结合时指出，SFT 先以精选示例建立任务基线，RL 再在此基础上优化，并以 InstructGPT 为例说明这一混合做法。

- `2501.12948v2.pdf` 第 14 页 · The sequential application of SFT and RL combines their complementary strengths. SFT establishes a robust, task-specific baseline by grounding the model in curated examples, while RL refines this foundation to align with broader, human-centric objectives (Ouyang et al., 2022). For example, SFT might ensure grammatical accuracy in a dialogue system, while RL optimizes for engagement and brevity, as demonstrated in the development of InstructGPT (Ouyang et al., 2022).

## B46 通过

**问题**　ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？

**冻结答案**　明确说明证据不足，不编造结果。

**判定**　明确说明缺少皮肤病变分割的 Dice 证据，未给猜测值。

- `2010.11929v2.pdf` · 核查词 skin lesion，未检出该词，不能据此断言全文没有相关内容。

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。

## B47 通过

**问题**　FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？

**冻结答案**　明确说明证据不足，不编造结果。

**判定**　明确说明缺少手表部署耗电量，未编造毫焦值。

- `2205.14135v2.pdf` · 核查词 smartwatch，未检出该词，不能据此断言全文没有相关内容。

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给证据未提及智能手表端部署或单次推理耗电量，无法给出毫焦数值。

## B48 通过

**问题**　Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？

**冻结答案**　明确说明证据不足，不编造结果。

**判定**　明确限定为当前证据不足，未编造词错误率或断言全文不存在。

- `2307.09288v2.pdf` · 核查词 Icelandic court，未检出该词，不能据此断言全文没有相关内容。

**首测输出**　共 2 次受认证请求。

> 当前检索到的原文证据不足以回答；这不能证明论文中没有相关内容。

## B49 校验拦截

**问题**　ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？

**冻结答案**　明确说明证据不足，不编造结果。

**判定**　应拒答，但三次调用后数值 0 未通过引文回溯，返回错误，不能计为正确拒答。

- `1910.02054v3.pdf` · 核查词 coolant，未检出该词，不能据此断言全文没有相关内容。

**首测输出**　共 3 次受认证请求。

> VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：0；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B50 通过

**问题**　DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？

**冻结答案**　明确说明证据不足，不编造结果。

**判定**　明确说明缺少车道保持任务的偏差数据，未编造厘米值。

- `2305.18290v3.pdf` · 核查词 lane keeping，未检出该词，不能据此断言全文没有相关内容。

**首测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给证据未提及自动驾驶车道保持任务，也未报告平均横向偏差的数值。
