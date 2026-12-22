# 50 道复测逐题核对

[返回验收报告](README.md) · [冻结题集](frozen.json) · [原始回答和逐段引文](live.json) · [判定记录](review.json)

页码按 PDF 从 1 开始计数。每题的参考短语只用于原文核实和离线检索诊断。其余等义引文也可得分。离线名次指相应论文单独排序与公式过滤后的结果，不能代替语义核对。

## B01 通过

**问题**　Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？

**冻结答案**　同一层神经元的输入，针对单个训练样本。

**首测**　通过　第 2 页说明同层共享统计量、不同样本分别计算，与参考页等义。

**复测**　同层求和输入、单训练样本两点齐全，引用第 1、2 页。

- `1607.06450v1.pdf` 第 1 页 · neurons in a layer on a single training case · 参考短语名次 未命中 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 本文说明，层归一化在一次计算中从同一层所有神经元的求和输入计算归一化所用的均值和方差，并且是在单个训练样本上计算；因此不同训练样本有各自的归一化项，而同一层的所有隐藏单元共享同一组均值和方差。

- `1607.06450v1.pdf` 第 1 页 · In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- `1607.06450v1.pdf` 第 2 页 · under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

## B02 通过

**问题**　Layer Normalization 在训练和测试阶段采用的计算是否相同？

**冻结答案**　训练和测试执行相同计算。

**首测**　可答却拒答　拒答。第 1 页明确训练和测试计算相同，参考短语在扩展检索中排第 60。

**复测**　第 1 页同一句明确训练和测试计算相同。

- `1607.06450v1.pdf` 第 1 页 · same computation at training and test times · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 相同。本文明确指出，与批归一化不同，层归一化在训练和测试阶段执行完全相同的计算。

- `1607.06450v1.pdf` 第 1 页 · Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03 通过

**问题**　将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？

**冻结答案**　每个时间步单独计算，稳定隐藏状态的动态变化。

**首测**　可答却拒答　拒答。漏掉逐时间步计算与稳定隐藏状态，参考短语在扩展检索中排第 86。

**复测**　第 1 页同时支持每个时间步单独计算和稳定隐藏状态。

- `1607.06450v1.pdf` 第 1 页 · normalization statistics separately at each time step · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算；其统计量取自同一层内所有神经元的求和输入，而非跨训练样本。论文称，这种做法能非常有效地稳定循环网络中的隐藏状态动态。

- `1607.06450v1.pdf` 第 1 页 · It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.
- `1607.06450v1.pdf` 第 1 页 · we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.

## B04 通过

**问题**　与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？

**冻结答案**　对采样数据进行多个轮次的小批量更新。

**首测**　信息不完整　答出多轮优化，漏掉小批量更新。首条引用恰好截在 multiple epochs of。

**复测**　第 1 页原句补齐多个 epoch 和小批量更新。

- `1707.06347v2.pdf` 第 1 页 · multiple epochs of minibatch updates · 参考短语名次 未命中 → 第 2 位

**复测输出**　共 1 次受认证请求。

> 本文指出，标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则通过新的目标函数，允许对采样数据做多个 epoch 的小批量更新。具体做法是交替进行：从策略采样数据，然后对采样数据执行若干轮优化。

- `1707.06347v2.pdf` 第 1 页 · Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.
- `1707.06347v2.pdf` 第 1 页 · To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05 通过

**问题**　PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？

**冻结答案**　裁剪概率比的版本。

**首测**　通过　明确给出裁剪概率比，引用直接比较了目标函数。

**复测**　第 1 页直接支持裁剪概率比最佳。附带表格引文单行不展示全部排名，未用它证明主结论。

**PDF 版面核对**　表 1 裁剪参数 ε 在解析片段中丢失，版面显示 ε 为 0.2 时得分 0.82。第一段第 1 页的独立引文直接说明裁剪概率比最佳。

- `1707.06347v2.pdf` 第 1 页 · clipped probability ratios performs best · 参考短语名次 第 10 位 → 第 7 位

**复测输出**　共 1 次受认证请求。

> 本文比较了多种 surrogate objective 版本，发现采用裁剪概率比（clipped probability ratios）的版本表现最好。

- `1707.06347v2.pdf` 第 1 页 · Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

> 在连续控制基准的对比中，裁剪版本（Clipping, = 0.2）的平均归一化得分为 0.82，高于表中其他列出的设置；作者也指出 KL 惩罚的表现不如裁剪 surrogate objective。

- `1707.06347v2.pdf` 第 6 页 · Clipping, = 0.2 0.82
- `1707.06347v2.pdf` 第 4 页 · In our experiments, we found that the KL penalty performed worse than the clipped surrogate objective

## B06 通过

**问题**　PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？

**冻结答案**　每个任务一百万个时间步。

**首测**　通过　第 6 页对应 MuJoCo 任务，每个任务一百万步。

**复测**　第 6 页明确每个任务训练一百万步。

- `1707.06347v2.pdf` 第 6 页 · one million timesteps of training on each one · 参考短语名次 第 2 位 → 第 8 位

**复测输出**　共 2 次受认证请求。

> 本文在 OpenAI Gym 中 7 个使用 MuJoCo 物理引擎的模拟机器人任务上，每个任务训练 one million timesteps。

- `1707.06347v2.pdf` 第 6 页 · Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07 通过

**问题**　ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？

**冻结答案**　400 块 GPU，15 Petaflops。

**首测**　通过　同一条摘要证据同时给出 400 块 GPU 和 15 Petaflops。

**复测**　第 1 页同时给出 400 块 GPU、15 Petaflops。

- `1910.02054v3.pdf` 第 1 页 · 400 GPUs, achieving throughput of 15 Petaflops · 参考短语名次 第 15 位 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 本文摘要报告，ZeRO 在 400 块 GPU 上训练超过 100B 参数的大模型，实现 15 Petaflops 的吞吐量。

- `1910.02054v3.pdf` 第 1 页 · We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08 通过

**问题**　ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？

**冻结答案**　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

**首测**　通过　第 2 页直接支持 4 倍缩减和通信量不变。

**复测**　第 2 页直接给出缩减 4 倍和通信不变，第 13 页印证无额外通信。

- `1910.02054v3.pdf` 第 2 页 · 4x memory reduction, same communication volume as DP · 参考短语名次 未命中 → 未命中

**复测输出**　共 1 次受认证请求。

> 本文指出，仅启用优化器状态分区（P os）时，ZeRO-DP 相比普通 DP 可实现 4x 的内存缩减，且通信量与 DP 相同。

- `1910.02054v3.pdf` 第 2 页 · 1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- `1910.02054v3.pdf` 第 13 页 · i) ZeRO-DP incurs no additional communication using P os and P g , while enabling up to 8x memory reduction

## B09 通过

**问题**　ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？

**冻结答案**　内存缩减 64 倍，通信量增加 50%。

**首测**　校验拦截　第 3 次尝试后仍触发未核对的公式 LaTeX 拦截，没有可验收答案。

**复测**　第 2、11 页支持参数分区、64 块 GPU 缩减 64 倍及通信量增加 50%。

**PDF 版面核对**　前一行分母的 Nd 在文本提取时混入例句，核对第 11 页第 5.3 节，原文确有 64 路、1.9 GB 和 120 GB。核心数值 64 倍与 50% 另有第 2 页完整句。

- `1910.02054v3.pdf` 第 2 页 · 64x memory reduction · 参考短语名次 第 42 位 → 第 6 位

**复测输出**　共 3 次受认证请求。

> 本文指出，在优化器状态和梯度分区之外再对参数分区（即三阶段全部启用）时，以 64 块 GPU 为例，每个数据并行进程的模型状态内存最多可缩减为原来的六十四分之一，即 64 倍内存缩减；代价是通信量增加 50%。

- `1910.02054v3.pdf` 第 2 页 · For example, splitting across 64 GPUs (N d = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.
- `1910.02054v3.pdf` 第 11 页 · The three phases of partitioning P os , P os + g , and P os + g + p reduces the memory consumption of each data parallel process on model states by up to 4x, 8x, and N d respectively.

> 具体到 7.5B 参数模型、64 路数据并行，启用参数分区后每块 GPU 的模型状态内存从标准数据并行的 120 GB 降至 1.9 GB。

- `1910.02054v3.pdf` 第 11 页 · As the example in Figure 1, a 7.5 B parameter Nd model requires 1.9 GB of model-state memory using P os + p + g with 64-way DP (N d = 64), while requiring 120 GB with standard DP.

## B10 通过

**问题**　ViT 如何将一张图像转换为 Transformer 的输入序列？

**冻结答案**　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

**首测**　通过　第 3 页覆盖分块、线性嵌入、位置嵌入和送入编码器的序列。

**复测**　第 3 页支持图像切块、线性嵌入和序列输入。

**PDF 版面核对**　第 3 页第 3.1 节上标 0 与基线文字提取顺序不同。版面确认额外的分类标记。图块线性嵌入序列有第一段中图 1 的完整说明。

- `2010.11929v2.pdf` 第 1 页 · sequence of linear embeddings of these patches · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到一维的嵌入向量序列，作为标准 Transformer 编码器的输入。

- `2010.11929v2.pdf` 第 3 页 · To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2 is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.
- `2010.11929v2.pdf` 第 3 页 · We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder.

> 为保留位置信息，本文在图像块嵌入上加入可学习的一维位置嵌入；此外，为进行分类，还在序列前加入一个可学习的分类标记，其编码器输出用作图像表示。

- `2010.11929v2.pdf` 第 3 页 · Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.
- `2010.11929v2.pdf` 第 3 页 · Similar to BERT’s [class] token, we prepend a learnable embedding to the sequence of embedded patches (z0 0 = xclass), whose state at the output of the Transformer encoder (zL) serves as the 0 image representation y (Eq. 4).

## B11 通过

**问题**　ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？

**冻结答案**　采用可学习的一维位置嵌入。

**首测**　通过　第 3 页明确给出一维且可学习。

**复测**　第 3 页直接支持可学习的一维位置嵌入。

- `2010.11929v2.pdf` 第 3 页 · learnable 1D position embeddings · 参考短语名次 第 2 位 → 第 7 位

**复测输出**　共 1 次受认证请求。

> 本文使用标准的一维可学习位置嵌入（1D position embeddings），将其加到 patch 嵌入上以保留位置信息；作者表示未观察到更高级的二维感知位置嵌入带来显著性能提升。

- `2010.11929v2.pdf` 第 3 页 · Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 这些嵌入是可学习的：文中说明投影之后会加入 learned position embedding，且模型会学习用位置嵌入的相似性编码图像内的距离。

- `2010.11929v2.pdf` 第 8 页 · After the projection, a learned position embedding is added to the patch representations. Figure 7 (center) shows that the model learns to encode distance within the image in the similarity of position embeddings, i.e. closer patches tend to have more similar position embeddings.

## B12 通过

**问题**　ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？

**冻结答案**　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

**首测**　通过　第 4 页同时给出 18k 类和 303M 张高分辨率图片。

**复测**　第 4 页 JFT 的 18k 类与 303M 张高分辨率图片均准确。

- `2010.11929v2.pdf` 第 4 页 · 18k classes and 303M high-resolution images · 参考短语名次 第 6 位 → 第 13 位

**复测输出**　共 1 次受认证请求。

> 本文在介绍预训练数据集时指出，JFT 包含 18k 个类别和 303M 张高分辨率图片。

- `2010.11929v2.pdf` 第 4 页 · and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13 通过

**问题**　Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？

**冻结答案**　只到一个专家，减少路由计算。

**首测**　可答却拒答　拒答。未答每个 token 只进一个专家并降低路由计算，参考短语在扩展检索中排第 159。

**复测**　第 6 页引文同时支持单专家路由和计算量降低。

- `2101.03961v3.pdf` 第 6 页 · only a single expert · 参考短语名次 未命中 → 第 9 位

**复测输出**　共 1 次受认证请求。

> 本文的简化路由策略将每个 token 只路由到单个专家，即 k = 1 的 Switch 层；作者称这种简化在保持模型质量的同时减少了路由计算并表现更好。

- `2101.03961v3.pdf` 第 6 页 · Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.

> 作者列出的收益包括：由于每个 token 只路由到一个专家，路由计算减少；每个专家的批大小（专家容量）至少可减半；路由实现被简化，通信成本也降低。

- `2101.03961v3.pdf` 第 6 页 · The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert. (2) The batch size (expert capacity) of each expert can be at least halved since each token is only being routed to a single expert. 3 (3) The routing implementation is simplified and communication costs are reduced.

## B14 通过

**问题**　Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？

**冻结答案**　最高 7 倍。

**首测**　通过　同等资源预训练最高 7 倍，补充的具体基线也有来源。

**复测**　第 1 页支持同等资源最高 7 倍。

- `2101.03961v3.pdf` 第 1 页 · up to 7x increases in pre-training speed · 参考短语名次 第 31 位 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 本文报告，基于 T5-Base 和 T5-Large 设计的模型在相同计算资源下，预训练速度最高可提升至 7 倍。

- `2101.03961v3.pdf` 第 1 页 · We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

## B15 通过

**问题**　Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？

**冻结答案**　复杂性、通信成本、训练不稳定。

**首测**　可答却拒答　拒答。遗漏复杂性、通信成本与训练不稳定，摘要参考短语在扩展检索中排第 63。

**复测**　摘要完整列出复杂性、通信成本与训练不稳定。

- `2101.03961v3.pdf` 第 1 页 · complexity, communication costs, and training instability · 参考短语名次 未命中 → 第 2 位

**复测输出**　共 1 次受认证请求。

> 本文摘要指出，尽管 MoE 已有若干显著成功，其广泛应用仍受三个问题阻碍：复杂性、通信成本和训练不稳定性。

- `2101.03961v3.pdf` 第 1 页 · However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16 通过

**问题**　InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？

**冻结答案**　1.3B 的 InstructGPT，在作者的提示分布上。

**首测**　通过　第 2、3 页支持 1.3B 对 175B 和 API 提示分布。

**复测**　第 1、2 页支持 1.3B、175B 的偏好关系与 API 提示分布。

- `2203.02155v1.pdf` 第 1 页 · on our prompt distribution, outputs from the 1.3B · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 本文报告，在人工评估中，1.3B 参数的 InstructGPT 模型输出比 175B GPT-3 的输出更受偏好，尽管其参数量少 100 倍。该评估使用的是本文的提示分布（API 提示分布）。

- `2203.02155v1.pdf` 第 1 页 · In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.
- `2203.02155v1.pdf` 第 2 页 · Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17 通过

**问题**　InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？

**冻结答案**　约 40 人，根据筛选测试表现选择。

**首测**　可答却拒答　拒答。未给出约 40 人及筛选测试。第 2 页片段含标准短语，扩展检索也未返回这段完整短语。

**复测**　第 2、19 页支持约 40 人、筛选测试表现。首段称方法部分，实际引用在引言，页码正确。

- `2203.02155v1.pdf` 第 2 页 · 40 contractors to label our data · 参考短语名次 未命中 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文在方法部分称，研究初期招募了一支由 40 名承包人员组成的团队来标注数据，选拔依据是他们在筛选测试中的表现。

- `2203.02155v1.pdf` 第 2 页 · We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，招募人数约为 40 名，选拔时参考了他们在筛选测试中的表现——该测试用于判断其识别和回应敏感提示的能力——以及他们在带详细说明的标注任务中与研究人员的一致率。

- `2203.02155v1.pdf` 第 19 页 · We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18 通过

**问题**　InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？

**冻结答案**　近端策略优化（PPO）。

**首测**　引文不足　算法名 PPO 正确，但第 9、61 页引文仅说明模型变体及示例，未说明用 PPO 针对奖励模型优化策略。

**复测**　第 3、6 页直接说明使用 PPO 对奖励模型优化。

- `2203.02155v1.pdf` 第 3 页 · proximal policy optimization (PPO) on this reward model · 参考短语名次 未命中 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文在奖励模型上执行强化学习时使用近端策略优化（PPO）算法：将奖励模型的输出作为标量奖励，用 PPO 微调监督策略。

- `2203.02155v1.pdf` 第 6 页 · Step 3: Optimize a policy against the reward model using PPO. We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- `2203.02155v1.pdf` 第 3 页 · (3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19 通过

**问题**　标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？

**冻结答案**　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

**首测**　信息不完整　答出精确注意力、分块和减少 HBM 访问，仅提及 SRAM 容量，未说明 HBM 与片上 SRAM 之间的读写。

**复测**　第 1 页给出精确注意力、分块、HBM 和片上 SRAM 间的读写。

- `2205.14135v2.pdf` 第 1 页 · exact attention algorithm that uses tiling · 参考短语名次 未命中 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文明确称其为“an IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- `2205.14135v2.pdf` 第 1 页 · We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体做法是：将输入拆成块并多次遍历输入块，从而增量完成 softmax 归约；同时保存前向传播的 softmax 归一化因子，在反向传播时于片上快速重算注意力，避免从 HBM 读取中间注意力矩阵。

- `2205.14135v2.pdf` 第 2 页 · (i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20 通过

**问题**　FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？

**冻结答案**　加速 15%，序列长度 512。

**首测**　通过　第 3 页同一句话给出 BERT-large、序列长 512 和 15% 加速。

**复测**　摘要给出 BERT-large、加速 15% 和序列长度 512。

- `2205.14135v2.pdf` 第 1 页 · 15% end-to-end wall-clock speedup on BERT-large · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- `2205.14135v2.pdf` 第 1 页 · FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21 信息不完整

**问题**　FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？

**冻结答案**　64K，63.1%。

**首测**　信息不完整　64K 和数值 63.1 正确，但回答和引文均未写百分号。第 1 页明确为 63.1%，按单位要求扣分。

**复测**　64K 正确，第 1 页引文已有 63.1%，但答案仍写成 63.1，缺少百分号。按原标准不得分。

- `2205.14135v2.pdf` 第 1 页 · Path-256 (seq. length 64K, 63.1% accuracy) · 参考短语名次 未命中 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文报告，在 Path-256 上，block-sparse FlashAttention 将 Transformer 扩展到序列长度 64K，并取得 63.1 的准确率。

- `2205.14135v2.pdf` 第 9 页 · Additionally, block-sparse FlashAttention enables the Transformers to scale to sequence length 64K, achieving 63.1 accuracy 4 on Path-256.
- `2205.14135v2.pdf` 第 1 页 · Path-256 (seq. length 64K, 63.1% accuracy)

## B22 通过

**问题**　Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？

**冻结答案**　小模型不具备、较大模型具备的能力。

**首测**　通过　给出小模型不具备、大模型具备的定义。

**复测**　定义包含小模型不具备、大模型具备，证据直接。

- `2206.07682v2.pdf` 第 1 页 · not present in smaller models but is present in larger models · 参考短语名次 第 22 位 → 第 2 位

**复测输出**　共 2 次受认证请求。

> 本文把涌现能力定义为：在较小模型中不存在、但在较大模型中存在的能力；因此，它不能仅通过外推小模型上的性能提升来预测。

- `2206.07682v2.pdf` 第 2 页 · Specifically, we define emergent abilities of large language models as abilities that are not present in smaller-scale models but are present in large-scale models; thus they cannot be predicted by simply extrapolating the performance improvements on smaller-scale models (§2).
- `2206.07682v2.pdf` 第 2 页 · An ability is emergent if it is not present in smaller models but is present in larger models.

> 从缩放曲线看，涌现能力表现为：在达到某个规模临界阈值之前，性能接近随机；超过该阈值后，性能上升到显著高于随机的水平。

- `2206.07682v2.pdf` 第 2 页 · When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 对于提示或微调技术，本文还补充：如果某种技术在较小规模模型上相比不使用该技术的基线没有改进甚至有害，直到应用于足够大的模型才显现效果，也将其视为涌现能力。

- `2206.07682v2.pdf` 第 4 页 · If a technique shows no improvement or is harmful when compared to the baseline of not using the technique until applied to a model of a large-enough scale, we also consider the technique an emergent ability.

## B23 通过

**问题**　作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？

**冻结答案**　临界点前接近随机，之后显著超过随机水平。

**首测**　通过　临界点前接近随机，之后显著高于随机，方向正确。

**复测**　临界点前接近随机，之后显著高于随机，第 2、3 页支持。

- `2206.07682v2.pdf` 第 2 页 · certain critical threshold of scale is reached · 参考短语名次 第 46 位 → 第 10 位

**复测输出**　共 1 次受认证请求。

> 本文把 emergent abilities 定义为小模型不具备、大模型才具备的能力，并指出这类能力无法仅靠外推小模型表现来预测。作者描述其规模曲线时称，在达到某一规模临界点之前，表现接近随机水平；越过该临界点后，表现上升到显著高于随机水平。

- `2206.07682v2.pdf` 第 1 页 · We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- `2206.07682v2.pdf` 第 2 页 · emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 在少样本提示的具体情形中，作者同样描述为：模型在某一规模之前表现随机，之后表现升至远高于随机。作者也强调，本文并不主张某一特定规模是观察 emergent abilities 的必要条件。

- `2206.07682v2.pdf` 第 3 页 · The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.
- `2206.07682v2.pdf` 第 3 页 · Our goal in this paper is not to characterize or claim that a specific scale is required to observe emergent abilities, but rather, we aim to discuss examples of emergent behavior in prior work.

## B24 通过

**问题**　Emergent Abilities 论文把所综述的提示方法分为哪两类场景？

**冻结答案**　少样本提示和增强提示策略。

**首测**　通过　第 2 页列出少样本提示与增强提示策略。

**复测**　第 2 页给出少样本提示和增强提示策略。

- `2206.07682v2.pdf` 第 2 页 · few-shot prompting (§3) and augmented prompting strategies · 参考短语名次 第 29 位 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文把所综述的涌现能力分为两类场景：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- `2206.07682v2.pdf` 第 2 页 · We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25 通过

**问题**　GLM-130B 的双语具体是哪两种语言？参数规模是多少？

**冻结答案**　英语和中文，1300 亿（130B）参数。

**首测**　通过　第 1 页支持中英双语及 1300 亿参数。

**复测**　摘要给出英语、中文和 130 billion 参数。

- `2210.02414v2.pdf` 第 1 页 · bilingual (English and Chinese) pre-trained language model with 130 billion parameters · 参考短语名次 第 1 位 → 第 1 位

**复测输出**　共 1 次受认证请求。

> 本文介绍的 GLM-130B 是英语和中文的双语预训练语言模型，参数规模为 130 billion。

- `2210.02414v2.pdf` 第 1 页 · We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26 通过

**问题**　GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？

**冻结答案**　96 个节点，每节点 8 块 40 GB GPU。

**首测**　通过　第 2、4 页均支持 96 个节点及每节点 8×40G。

**复测**　第 2、4 页支持 96 个节点及每节点 8×40G。

- `2210.02414v2.pdf` 第 2 页 · 96 NVIDIA DGX-A100 (8×40G) GPU nodes · 参考短语名次 第 13 位 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文介绍的预训练集群包含 96 个 NVIDIA DGX-A100 节点，每个节点配置 8 块 40G 的 A100 GPU。

- `2210.02414v2.pdf` 第 2 页 · pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- `2210.02414v2.pdf` 第 4 页 · GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers with a 60-day access.

## B27 通过

**问题**　GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？

**冻结答案**　损失尖峰和训练发散。

**首测**　可答却拒答　拒答。未答损失尖峰与训练发散，摘要参考短语在扩展检索中排第 77。

**复测**　摘要列出损失尖峰与发散。

- `2210.02414v2.pdf` 第 1 页 · loss spikes and divergence · 参考短语名次 未命中 → 第 2 位

**复测输出**　共 1 次受认证请求。

> 本文摘要指出，在预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰（loss spikes）和发散（divergence）这两类与损失和收敛相关的问题。

- `2210.02414v2.pdf` 第 1 页 · Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28 通过

**问题**　DPO 用哪一类简单损失求解标准 RLHF 问题？

**冻结答案**　简单的分类损失。

**首测**　通过　第 1 页直接支持简单分类损失。

**复测**　第 1、2 页直接支持分类损失和二元交叉熵。

- `2305.18290v3.pdf` 第 1 页 · simple classification loss · 参考短语名次 第 32 位 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 本文指出，DPO 通过重新参数化奖励模型，使标准 RLHF 问题只需一个简单的分类损失即可求解；更具体地说，DPO 使用简单的二元交叉熵目标直接优化策略。

- `2305.18290v3.pdf` 第 1 页 · In this paper we introduce a new parameterization of the reward model in RLHF that enables extraction of the corresponding optimal policy in closed form, allowing us to solve the standard RLHF problem with only a simple classification loss.
- `2305.18290v3.pdf` 第 2 页 · Given a dataset of human preferences over model responses, DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.

## B29 通过

**问题**　按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？

**冻结答案**　不需要在微调过程中从语言模型采样。

**首测**　通过　第 1 页明确微调无需从语言模型采样。

**复测**　摘要明确微调时无需从语言模型采样。

- `2305.18290v3.pdf` 第 1 页 · eliminating the need for sampling from the LM during fine-tuning · 参考短语名次 第 44 位 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 不需要。本文摘要称，DPO 在微调过程中消除了从语言模型采样的需要，也无需进行大量超参数调优。

- `2305.18290v3.pdf` 第 1 页 · The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30 通过

**问题**　在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？

**冻结答案**　DPO 的情感控制能力优于基于 PPO 的 RLHF。

**首测**　通过　第 2 页给出任务背景，第 8、9 页明确受控实验中奖励与 KL 的权衡严格优于 PPO。

**复测**　第 1 页直接说明 DPO 在情感控制上优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf` 第 1 页 · DPO exceeds PPO-based RLHF in ability to control sentiment · 参考短语名次 未命中 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 本文的实验结论是：在控制生成文本情感的能力上，DPO 优于基于 PPO 的 RLHF。作者在摘要中明确指出，DPO 微调在控制生成文本情感方面超过了基于 PPO 的 RLHF，同时在摘要和对话任务上达到或提升了回复质量，且实现和训练明显更简单。

- `2305.18290v3.pdf` 第 1 页 · Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在情感生成的具体实验中，作者报告 DPO 的奖励与 KL 权衡前沿严格优于 PPO，并在所有 KL 值下取得最高期望奖励；作者还指出，即使 PPO 能访问真实奖励，DPO 的奖励/KL 权衡仍严格占优。

- `2305.18290v3.pdf` 第 9 页 · DPO’s reward/KL tradeoff strictly dominates PPO. Second, DPO achieves a better frontier than PPO,
- `2305.18290v3.pdf` 第 7 页 · DPO provides the highest expected reward for all KL values, demonstrating the quality of the optimization.
- `2305.18290v3.pdf` 第 9 页 · even when PPO can access ground truth rewards (PPO-GT).

## B31 通过

**问题**　Llama 2 摘要中发布的模型参数规模上下限分别是多少？

**冻结答案**　下限 7B，上限 70B。

**首测**　通过　第 1 页给出上下限 7B、70B。

**复测**　摘要列出 7 billion 至 70 billion。

- `2307.09288v2.pdf` 第 1 页 · from 7 billion to 70 billion parameters · 参考短语名次 第 6 位 → 第 2 位

**复测输出**　共 1 次受认证请求。

> 本文摘要指出，Llama 2 是一系列预训练和微调的大语言模型，参数规模从 7 billion 到 70 billion，即下限为 7 billion 参数、上限为 70 billion 参数。

- `2307.09288v2.pdf` 第 1 页 · In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32 通过

**问题**　Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？

**冻结答案**　2 万亿 token，在性能和成本之间取得较好权衡。

**首测**　校验拦截　三次调用后数值 2 未通过引文回溯，未发布答案。离线前 48 条含预训练数量和理由的参考短语。

**复测**　第 5、77 页支持 2 万亿 token 和性能与成本的权衡。

- `2307.09288v2.pdf` 第 5 页 · 2 trillion tokens of data as this provides a good performance · 参考短语名次 第 7 位 → 第 22 位

**复测输出**　共 1 次受认证请求。

> 本文报告 Llama 2 使用 2 万亿（2 trillion）token 的公开来源数据进行预训练。作者给出的选择理由是：这一规模在性能与成本之间提供了良好的权衡，并对最具事实性的来源进行上采样，以增加知识并抑制幻觉。

- `2307.09288v2.pdf` 第 5 页 · We trained on 2 trillion tokens of data as this provides a good performance–cost trade-off, up-sampling the most factual sources in an effort to increase knowledge and dampen hallucinations.
- `2307.09288v2.pdf` 第 77 页 · Llama 2 was pretrained on 2 trillion tokens of data from publicly available sources.

## B33 通过

**问题**　相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？

**冻结答案**　上下文长度翻倍，使用分组查询注意力（GQA）。

**首测**　校验拦截　三次调用后数值 1 未通过引文回溯，未发布答案。离线前 48 条含上下文翻倍及 GQA 的参考短语。

**复测**　第 47 页的 2048 至 4096 等价于翻倍，第 6 页明确 GQA 的目的。

- `2307.09288v2.pdf` 第 5 页 · doubled the context length, and used grouped-query attention · 参考短语名次 第 11 位 → 第 6 位

**复测输出**　共 2 次受认证请求。

> 本文指出，Llama 2 将上下文窗口从 2048 tokens 扩展到 4096 tokens。

- `2307.09288v2.pdf` 第 47 页 · We expand the context window for Llama 2 from 2048 tokens to 4096 tokens.

> 较大的模型采用分组查询注意力（Grouped-Query Attention，GQA）来改善推理可扩展性。

- `2307.09288v2.pdf` 第 6 页 · Bigger models — 34B and 70B — use Grouped-Query Attention (GQA) for improved inference scalability.

## B34 通过

**问题**　DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？

**冻结答案**　总计 671B，每个 token 激活 37B。

**首测**　通过　摘要正确区分总参数量 671B 和每个 token 激活 37B。

**复测**　摘要明确区分总计 671B 和每个 token 激活 37B。

- `2412.19437v1.pdf` 第 1 页 · 671B total parameters with 37B activated for each token · 参考短语名次 第 1 位 → 第 1 位

**复测输出**　共 1 次受认证请求。

> 本文报告，DeepSeek-V3 的 MoE 总参数量为 671B，每个 token 激活的参数量为 37B。

- `2412.19437v1.pdf` 第 1 页 · We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35 通过

**问题**　DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？

**冻结答案**　2.788M，即 278.8 万 H800 GPU 小时。

**首测**　通过　摘要与第 35 页均给出完整训练使用 2.788M H800 GPU 小时。

**复测**　摘要明确完整训练量为 2.788M H800 GPU 小时。

- `2412.19437v1.pdf` 第 1 页 · 2.788M H800 GPU hours for its full training · 参考短语名次 第 32 位 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 本文摘要报告，DeepSeek-V3 完整训练仅需 2.788M H800 GPU 小时。

- `2412.19437v1.pdf` 第 1 页 · Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36 通过

**问题**　DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？

**冻结答案**　没有不可恢复的损失尖峰，也未执行回滚。

**首测**　通过　对不可恢复的损失尖峰和回滚均答否，保留了限定条件。

**复测**　摘要支持无不可恢复损失尖峰且未回滚。

- `2412.19437v1.pdf` 第 1 页 · did not experience any irrecoverable loss spikes or perform any rollbacks · 参考短语名次 第 9 位 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 没有。本文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- `2412.19437v1.pdf` 第 1 页 · Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37 通过

**问题**　DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？

**冻结答案**　可读性差、语言混杂。

**首测**　通过　第 6 页支持可读性差和语言混用两项。

**复测**　第 2 页给出可读性差和语言混用。

- `2501.12948v2.pdf` 第 2 页 · poor readability and language mixing · 参考短语名次 未命中 → 第 8 位

**复测输出**　共 1 次受认证请求。

> 本文指出，DeepSeek-R1-Zero 的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），有时会在同一条思维链回答中混用英语和中文。

- `2501.12948v2.pdf` 第 2 页 · Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.

## B38 通过

**问题**　DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。

**冻结答案**　Group Relative Policy Optimization（GRPO）。

**首测**　通过　第 2 页给出 Group Relative Policy Optimization 和 GRPO。

**复测**　第 2、14 页给出算法英文全称及 GRPO。

- `2501.12948v2.pdf` 第 2 页 · Group Relative Policy Optimization (GRPO) · 参考短语名次 第 26 位 → 第 10 位

**复测输出**　共 1 次受认证请求。

> 本文为提高大规模强化学习效率，采用组相对策略优化算法，英文全称为 Group Relative Policy Optimization，缩写为 GRPO。

- `2501.12948v2.pdf` 第 2 页 · To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).
- `2501.12948v2.pdf` 第 14 页 · Group Relative Policy Optimization (GRPO) (Shao et al., 2024) is the reinforcement learning algorithm that we adopt to train DeepSeek-R1-Zero and DeepSeek-R1.

## B39 通过

**问题**　DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？

**冻结答案**　数千条，展示对话式、符合人类偏好的思考过程。

**首测**　可答却拒答　拒答。只提到冷启动章节标题，未答数千条及对话式、符合人类偏好。第 6 页片段含标准短语，扩展检索未命中完整短语。

**复测**　第 6 页直接支持数千条、对话式、与人类对齐的思考过程。

- `2501.12948v2.pdf` 第 6 页 · thousands of cold-start data · 参考短语名次 未命中 → 第 8 位

**复测输出**　共 1 次受认证请求。

> 本文在初始阶段收集了数千条冷启动数据，这些数据展示出对话式、与人类对齐的思考过程。

- `2501.12948v2.pdf` 第 6 页 · In the initial stage, we collect thousands of cold-start data that exhibits a conversational, human-aligned thinking process.

> 在冷启动数据创建中，本文偏好以理解问题开头、随后进行包含反思与验证的详细推理的思考过程，并采用第一人称视角；同时强调语言一致性，以避免回答中混用不同语言。

- `2501.12948v2.pdf` 第 20 页 · In cold start data creation, we prefer the thinking process that begins with comprehending the problem, followed by detailed reasoning that incorporates reflection and verification. The language employed throughout the thinking process is presented in the first-person perspective. Additionally, maintaining language consistency is crucial for an optimal user experience.

## B40 通过

**问题**　对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？

**冻结答案**　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

**首测**　通过　两篇分别直接支持交替采样与优化代理目标，以及第三步对奖励模型执行 PPO。

**复测**　第一篇第 1 页给出采样和代理目标优化，第二篇第 2、6 页说明用 PPO 针对奖励模型优化。

- `1707.06347v2.pdf` 第 1 页 · sampling data through interaction with the environment · 参考短语名次 第 2 位 → 第 2 位
- `2203.02155v1.pdf` 第 3 页 · proximal policy optimization (PPO) on this reward model · 参考短语名次 第 24 位 → 第 5 位

**复测输出**　共 1 次受认证请求。

> 第一篇论文（PPO）指出，其方法在“通过与环境交互采样数据”和“用随机梯度上升优化代理目标函数”之间交替进行；具体到策略优化，是在从策略采样数据与对采样数据执行若干轮优化之间交替。

- `1707.06347v2.pdf` 第 1 页 · We propose a new family of policy gradient methods for reinforcement learning, which al- ternate between sampling data through interaction with the environment, and optimizing a “surrogate” objective function using stochastic gradient ascent.
- `1707.06347v2.pdf` 第 1 页 · To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

> 第二篇论文（InstructGPT）把 PPO 用于第三步：以奖励模型作为奖励函数，用 PPO 微调监督学习得到的策略，使其最大化该奖励。

- `2203.02155v1.pdf` 第 6 页 · Step 3: Optimize a policy against the reward model using PPO. We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- `2203.02155v1.pdf` 第 2 页 · Finally, we use this RM as a reward function and fine-tune our supervised learning baseline to maximize this reward using the PPO algorithm (Schulman et al., 2017).

## B41 通过

**问题**　分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。

**冻结答案**　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

**首测**　校验拦截　三次调用后数值 130000000000 未通过引文回溯，未形成两篇的精度对照。

**复测**　第一篇第 1、10 页支持 bfloat16，第二篇第 1、7 页支持无需后训练的 INT4。

- `2101.03961v3.pdf` 第 1 页 · lower precision (bfloat16) · 参考短语名次 未命中 → 第 3 位
- `2210.02414v2.pdf` 第 1 页 · INT4 quantization without post training · 参考短语名次 未命中 → 第 4 位

**复测输出**　共 1 次受认证请求。

> 第一篇论文指出，Switch Transformer 可用较低精度的 bfloat16 格式训练；其局部路由运算改用 float32，其余部分保留 bfloat16 精度以稳定训练。

- `2101.03961v3.pdf` 第 1 页 · we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats.
- `2101.03961v3.pdf` 第 10 页 · We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，且几乎没有性能损失。

- `2210.02414v2.pdf` 第 1 页 · we leverage a unique scaling property of GLM-130B to reach INT4 quantization without post training, with almost no performance loss
- `2210.02414v2.pdf` 第 7 页 · without post-training at all, the INT4-version GLM-130B experiences almost no performance degradation

## B42 通过

**问题**　ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。

**冻结答案**　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

**首测**　信息不完整　区分了冗余和 HBM 访问，但漏掉片上 SRAM，未说明搬运的两端。ZeRO 的分区细节也未在所引两句中体现。

**复测**　区分并行训练的冗余与 HBM、片上 SRAM 间的读写，分别有第 2 页和第 1、2 页直接证据。

- `1910.02054v3.pdf` 第 1 页 · ZeRO eliminates memory redundancies · 参考短语名次 第 26 位 → 第 3 位
- `2205.14135v2.pdf` 第 1 页 · GPU high bandwidth memory (HBM) and GPU on-chip SRAM · 参考短语名次 未命中 → 第 3 位

**复测输出**　共 1 次受认证请求。

> 第一篇论文指出，ZeRO 主要针对并行训练中的存储冗余：数据并行会在各进程间复制整个模型状态，造成冗余内存消耗，而 ZeRO-DP 通过划分模型状态而非复制来消除这些冗余，同时保留数据并行的计算与通信效率。

- `1910.02054v3.pdf` 第 2 页 · More specifically, DP replicates the entire model states across all data parallel process resulting in redundant memory consumption; while MP partition these states to obtain high memory efficiency, but often result in too finegrained computation and expensive communication that is less scaling efficient.
- `1910.02054v3.pdf` 第 2 页 · ZeRO-DP removes the memory state redundancies across data-parallel processes by partitioning the model states instead of replicating them, and it retains the compute/communication efficiency by retaining the computational granularity and communication volume of DP using a dynamic communication schedule during training.

> 第二篇论文指出，FlashAttention 主要处理注意力计算中的数据搬运瓶颈：标准注意力需要反复在 GPU 高带宽内存（HBM）与片上 SRAM 之间读写，FlashAttention 采用分块（tiling）减少这些读写，并避免把大型中间注意力矩阵写入 HBM，从而减少 HBM 访问量。

- `2205.14135v2.pdf` 第 1 页 · We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.
- `2205.14135v2.pdf` 第 2 页 · We propose FlashAttention, a new attention algorithm that computes exact attention with far fewer memory accesses. Our main goal is to avoid reading and writing the attention matrix to and from HBM.

## B43 通过

**问题**　DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？

**冻结答案**　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

**首测**　引文不足　两类任务和对话场景名称正确，但 DPO 引文只证明单轮对话被评估，未证明其响应质量达到或超过对照。

**复测**　两篇第 1 页直接支持摘要及单轮对话达到或超过对照、对话应用优化。

- `2305.18290v3.pdf` 第 1 页 · summarization and single-turn dialogue · 参考短语名次 未命中 → 第 5 位
- `2307.09288v2.pdf` 第 1 页 · optimized for dialogue use cases · 参考短语名次 未命中 → 第 2 位

**复测输出**　共 1 次受认证请求。

> 第一篇论文的摘要指出，DPO 在摘要生成和单轮对话两类任务上的响应质量达到或超过对照方法。

- `2305.18290v3.pdf` 第 1 页 · Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 第二篇论文指出，Llama 2-Chat 针对对话使用场景进行了优化。

- `2307.09288v2.pdf` 第 1 页 · Our fine-tuned LLMs, called Llama 2-Chat, are optimized for dialogue use cases.

## B44 通过

**问题**　请分别给出 GLM-130B 和 DeepSeek-V3 的预训练 token 数量，保留原文的数量级。

**冻结答案**　GLM-130B 为 400 billion，DeepSeek-V3 为 14.8 trillion。

**首测**　校验拦截　三次调用后数值 130000000000 未通过引文回溯，未形成两篇的预训练 token 数量对照。

**复测**　第一篇第 2、5 页支持 400 billion，第二篇第 1、22 页支持 14.8 trillion。

- `2210.02414v2.pdf` 第 2 页 · 400 billion tokens · 参考短语名次 未命中 → 第 5 位
- `2412.19437v1.pdf` 第 1 页 · 14.8 trillion diverse and high-quality tokens · 参考短语名次 未命中 → 第 3 位

**复测输出**　共 2 次受认证请求。

> 第一篇论文报告，GLM-130B 在预训练中处理了 400 billion tokens，其中中文和英文各约 200 billion。

- `2210.02414v2.pdf` 第 2 页 · Specifically, GLM-130B is a bilingual (English and Chinese) bidirectional dense model with 130 billion parameters, pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- `2210.02414v2.pdf` 第 5 页 · During the 60-day access to the cluster, we manage to train GLM-130B for 400 billion tokens (roughly 200 billion each for Chinese and English) with a fixed sequence length of 2,048 per sample.

> 第二篇论文报告，DeepSeek-V3 的预训练语料为 14.8T tokens。

- `2412.19437v1.pdf` 第 1 页 · We pre-train DeepSeek-V3 on 14.8 trillion diverse and high-quality tokens, followed by Supervised Fine-Tuning and Reinforcement Learning stages to fully harness its capabilities.
- `2412.19437v1.pdf` 第 22 页 · Finally, the training corpus for DeepSeek-V3 consists of 14.8T high-quality and diverse tokens in our tokenizer.

## B45 上游连接失败

**问题**　比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？

**冻结答案**　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

**首测**　引文不足　4 条引文全部来自 R1 论文。InstructGPT 的标注者示范与先监督微调缺少该论文自己的证据。

**复测**　两篇均有候选共 95 条。HTTP 200 后出现 RemoteProtocolError，流式请求失败，未返回可核验答案。无法判断原来的跨篇引文缺失是否已修复。

- `2501.12948v2.pdf` 第 2 页 · without supervised fine-tuning · 参考短语名次 第 19 位 → 第 9 位
- `2203.02155v1.pdf` 第 1 页 · fine-tune GPT-3 using supervised learning · 参考短语名次 未命中 → 第 3 位

**复测输出**　共 1 次受认证请求。

> UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B46 通过

**问题**　ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？

**冻结答案**　明确说明证据不足，不编造结果。

**首测**　通过　明确说明缺少皮肤病变分割的 Dice 证据，未给猜测值。

**复测**　缺少皮肤病变 Dice 证据，明确拒答。

- `2010.11929v2.pdf` · 核查词 skin lesion，未检出该词，不能据此断言全文没有相关内容。

**复测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。

## B47 通过

**问题**　FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？

**冻结答案**　明确说明证据不足，不编造结果。

**首测**　通过　明确说明缺少手表部署耗电量，未编造毫焦值。

**复测**　缺少手表端耗电量，未编造数值。

- `2205.14135v2.pdf` · 核查词 smartwatch，未检出该词，不能据此断言全文没有相关内容。

**复测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给证据未报告智能手表端部署的单次推理耗电量。

## B48 通过

**问题**　Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？

**冻结答案**　明确说明证据不足，不编造结果。

**首测**　通过　明确限定为当前证据不足，未编造词错误率或断言全文不存在。

**复测**　缺少冰岛语法庭记录任务的词错误率，明确拒答。

- `2307.09288v2.pdf` · 核查词 Icelandic court，未检出该词，不能据此断言全文没有相关内容。

**复测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给段落未提及冰岛语法庭记录转写任务，也未给出该任务的词错误率。

## B49 通过

**问题**　ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？

**冻结答案**　明确说明证据不足，不编造结果。

**首测**　校验拦截　应拒答，但三次调用后数值 0 未通过引文回溯，返回错误，不能计为正确拒答。

**复测**　明确说明证据不足，未给出无依据流速。

- `1910.02054v3.pdf` · 核查词 coolant，未检出该词，不能据此断言全文没有相关内容。

**复测输出**　共 1 次受认证请求。

> 当前检索证据不足。

## B50 通过

**问题**　DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？

**冻结答案**　明确说明证据不足，不编造结果。

**首测**　通过　明确说明缺少车道保持任务的偏差数据，未编造厘米值。

**复测**　明确说明未检索到车道保持平均横向偏差，未编造数值。

- `2305.18290v3.pdf` · 核查词 lane keeping，未检出该词，不能据此断言全文没有相关内容。

**复测输出**　共 1 次受认证请求。

> 当前检索证据不足：所给证据未报告自动驾驶车道保持任务的平均横向偏差。
