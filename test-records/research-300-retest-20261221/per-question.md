# 六轮复测逐题记录

页码按 PDF 文件页序计。上次取前五轮最近联合复测和第六轮首次盲测。核对过程和计分规则见[验收报告](README.md)。

## B01

**Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？**

冻结答案　同一层神经元的输入，针对单个训练样本。

- `1607.06450v1.pdf`　第 1 页　neurons in a layer on a single training case

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（0.997 秒）

> 本文说明，层归一化在一次计算中，用同一层内所有神经元的总输入来计算归一化所需的均值和方差，并且只针对单个训练样本；同一层的所有隐藏单元共享这两个归一化项，而不同训练样本各有不同的归一化项。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- 引文 1.2　`1607.06450v1.pdf` 第 2 页　under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

## B02

**Layer Normalization 在训练和测试阶段采用的计算是否相同？**

冻结答案　训练和测试执行相同计算。

- `1607.06450v1.pdf`　第 1 页　same computation at training and test times

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.900 秒）

> 相同。本文明确指出，与批归一化不同，层归一化在训练和测试阶段执行完全相同的计算。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03

**将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？**

冻结答案　每个时间步单独计算，稳定隐藏状态的动态变化。

- `1607.06450v1.pdf`　第 1 页　normalization statistics separately at each time step

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.907 秒）

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算，即按单个时间步的粒度计算。作者称，这样做能非常有效地稳定循环网络中的隐藏状态动态。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.

## B04

**与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？**

冻结答案　对采样数据进行多个轮次的小批量更新。

- `1707.06347v2.pdf`　第 1 页　multiple epochs of minibatch updates

候选条数　39

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.361 秒）

> 标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则通过新的目标函数，允许对采样数据做多个 epoch 的小批量更新。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.

> 具体做法是交替进行：从策略中采样数据，然后对已采样的数据执行若干轮优化。

- 引文 2.1　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05

**PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？**

冻结答案　裁剪概率比的版本。

- `1707.06347v2.pdf`　第 1 页　clipped probability ratios performs best

候选条数　40

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、4、6 页的引文一致。

模型调用　HTTP 200 succeeded（1.102 秒）

> 本文比较了多种 surrogate objective 版本，发现采用裁剪概率比的版本表现最好。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

> 在连续控制基准的对比中，裁剪版本（Clipping, = 0.2）的平均归一化得分为 0.82，高于表中其他设置；作者也指出 KL 惩罚版本的表现不如裁剪 surrogate objective。

- 引文 2.1　`1707.06347v2.pdf` 第 6 页　Clipping, = 0.2        0.82
  - 版面复核　第 6 页表格中 epsilon 符号缺失，原行裁剪系数 0.2、分数 0.82 可见。
- 引文 2.2　`1707.06347v2.pdf` 第 4 页　In our experiments, we found that the KL penalty performed worse than the clipped surrogate objective

## B06

**PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？**

冻结答案　每个任务一百万个时间步。

- `1707.06347v2.pdf`　第 6 页　one million timesteps of training on each one

候选条数　36

上次通过。核对第 6 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 6 页的引文一致。

模型调用　HTTP 200 succeeded（0.793 秒）、HTTP 200 succeeded（0.859 秒）

> 本文在 OpenAI Gym 中实现、使用 MuJoCo 物理引擎的模拟机器人任务上，每个任务训练 one million timesteps。

- 引文 1.1　`1707.06347v2.pdf` 第 6 页　Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07

**ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？**

冻结答案　400 块 GPU，15 Petaflops。

- `1910.02054v3.pdf`　第 1 页　400 GPUs, achieving throughput of 15 Petaflops

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.226 秒）

> ZeRO 摘要报告，其在 400 块 GPU 上训练超过 100B 参数的大模型，并达到 15 Petaflops 的吞吐量。

- 引文 1.1　`1910.02054v3.pdf` 第 1 页　We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08

**ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？**

冻结答案　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

- `1910.02054v3.pdf`　第 2 页　4x memory reduction, same communication volume as DP

候选条数　48

上次通过。核对第 2、13 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.965 秒）

> 本文指出，仅对优化器状态分区（P os）时，相比普通数据并行可带来 4x 的内存缩减，且通信量保持不变。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- 引文 1.2　`1910.02054v3.pdf` 第 13 页　i) ZeRO-DP incurs no additional communication using P os  and P g , while enabling up to 8x memory reduction

## B09

**ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？**

冻结答案　内存缩减 64 倍，通信量增加 50%。

- `1910.02054v3.pdf`　第 2 页　64x memory reduction

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、11 页的引文一致。

模型调用　HTTP 200 succeeded（1.640 秒）

> 本文指出，在优化器状态和梯度分区之外再对参数分区时，每个进程只保存其分区对应的参数，需要时通过广播获取；这使总通信量增至基线数据并行的 1.5x，同时实现与数据并行度成比例的内存缩减。以 64 块 GPU 为例，论文报告可获得 64x 的内存缩减，通信量则增加 50%。

- 引文 1.1　`1910.02054v3.pdf` 第 11 页　Just as with the optimizer states, and the gradients, each process only stores the parameters corresponding to its partition. When the parameters outside of its partition are required for forward and backward propagation, they are received from the appropriate data parallel process through broadcast. While this may seem to incur significant communication overhead at first glance, we show that this approach only increases the total communication volume of a baseline DP system to 1.5x, while enabling memory reduction proportional to N d .
- 引文 1.2　`1910.02054v3.pdf` 第 2 页　For example, splitting across 64 GPUs (N d  = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.

## B10

**ViT 如何将一张图像转换为 Transformer 的输入序列？**

冻结答案　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

- `2010.11929v2.pdf`　第 1 页　sequence of linear embeddings of these patches

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3 页的引文一致。

模型调用　HTTP 200 succeeded（1.821 秒）

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到一维的嵌入序列；随后为这些嵌入加入位置嵌入，并将所得向量序列送入标准 Transformer 编码器。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2  is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.
- 引文 1.2　`2010.11929v2.pdf` 第 3 页　We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder.
- 引文 1.3　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.

> 为进行分类，本文还在嵌入图像块序列前加入一个可学习的分类标记；该标记在编码器输出端的状态被用作图像表示。

- 引文 2.1　`2010.11929v2.pdf` 第 3 页　Similar to BERT’s [class] token, we prepend a learnable embedding to the sequence of embedded patches (z0 0 = xclass), whose state at the output of the Transformer encoder (zL) serves as the 0 image representation y (Eq. 4).
  - 版面复核　第 3 页分类标记的上下标重排，核实标记位于图块前及输出的作用。

## B11

**ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？**

冻结答案　采用可学习的一维位置嵌入。

- `2010.11929v2.pdf`　第 3 页　learnable 1D position embeddings

候选条数　48

上次通过。核对第 3、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3、8 页的引文一致。

模型调用　HTTP 200 succeeded（1.219 秒）

> 本文使用标准的可学习一维位置嵌入，将其加到 patch 嵌入上以保留位置信息；作者表示未观察到更复杂的二维感知位置嵌入带来显著性能提升。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 这些嵌入是可学习的：文中说明投影之后会加入一个学习得到的位置嵌入，并指出模型会学习用位置嵌入的相似性来编码图像内的距离。

- 引文 2.1　`2010.11929v2.pdf` 第 8 页　After the projection, a learned position embedding is added to the patch representations.

## B12

**ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？**

冻结答案　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

- `2010.11929v2.pdf`　第 4 页　18k classes and 303M high-resolution images

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.790 秒）

> 本文在介绍预训练数据集时指出，JFT 有 18k 个类别和 303M 张高分辨率图片。

- 引文 1.1　`2010.11929v2.pdf` 第 4 页　and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13

**Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？**

冻结答案　只到一个专家，减少路由计算。

- `2101.03961v3.pdf`　第 6 页　only a single expert

候选条数　47

上次通过。核对第 6 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 6 页的引文一致。

模型调用　HTTP 200 succeeded（2.270 秒）

> 本文的简化路由策略只把每个 token 路由到单个专家（k = 1），这一策略被称为 Switch 层。作者指出，该简化在保持模型质量的同时减少了路由计算，并表现更好。

- 引文 1.1　`2101.03961v3.pdf` 第 6 页　Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.

> 作者将 Switch 层的好处列为三点：由于每个 token 只路由到一个专家，路由计算减少；每个专家的批大小（专家容量）至少可以减半；路由实现被简化，通信成本降低。

- 引文 2.1　`2101.03961v3.pdf` 第 6 页　The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert. (2) The batch size (expert capacity) of each expert can be at least halved since each token is only being routed to a single expert. 3  (3) The routing implementation is simplified and communication costs are reduced.

## B14

**Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？**

冻结答案　最高 7 倍。

- `2101.03961v3.pdf`　第 1 页　up to 7x increases in pre-training speed

候选条数　48

上次通过。核对第 1、13、14 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.253 秒）

> 本文报告，基于 T5-Base 和 T5-Large 设计的 Switch Transformer 在相同计算资源下，预训练速度最高可提升 7 倍。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

## B15

**Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？**

冻结答案　复杂性、通信成本、训练不稳定。

- `2101.03961v3.pdf`　第 1 页　complexity, communication costs, and training instability

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.877 秒）

> 本文摘要指出，尽管 MoE 已有若干显著成功，其广泛应用仍受三个问题阻碍：复杂性、通信成本和训练不稳定性。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16

**InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？**

冻结答案　1.3B 的 InstructGPT，在作者的提示分布上。

- `2203.02155v1.pdf`　第 1 页　on our prompt distribution, outputs from the 1.3B

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.323 秒）

> 本文报告，在作者所用提示分布上的人工评估中，1.3B 参数的 InstructGPT 模型输出比 175B GPT-3 的输出更受偏好。

- 引文 1.1　`2203.02155v1.pdf` 第 1 页　In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.

> 图 1 进一步说明，该评估是在 API 提示分布上进行的，并指出 1.3B PPO-ptx 模型的输出比 175B GPT-3 的输出更受偏好。

- 引文 2.1　`2203.02155v1.pdf` 第 2 页　Figure 1: Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17

**InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？**

冻结答案　约 40 人，根据筛选测试表现选择。

- `2203.02155v1.pdf`　第 2 页　40 contractors to label our data

候选条数　48

上次通过。核对第 2、19 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、19 页的引文一致。

模型调用　HTTP 200 succeeded（1.070 秒）

> 本文最初招募了 40 名承包人员来标注数据，选拔依据是他们在筛选测试中的表现。

- 引文 1.1　`2203.02155v1.pdf` 第 2 页　We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，招募约 40 名承包人员时，依据的是他们在筛选测试中的表现——该测试旨在判断其识别和回应敏感提示的能力——以及他们在带详细说明的标注任务中与研究人员的一致率。

- 引文 2.1　`2203.02155v1.pdf` 第 19 页　We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18

**InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？**

冻结答案　近端策略优化（PPO）。

- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　48

上次通过。核对第 3、6 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3、6 页的引文一致。

模型调用　HTTP 200 succeeded（1.093 秒）

> 本文在奖励模型上执行强化学习时使用近端策略优化（PPO）算法：将奖励模型的输出作为标量奖励，并用 PPO 微调监督策略。

- 引文 1.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 1.2　`2203.02155v1.pdf` 第 3 页　(3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19

**标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？**

冻结答案　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

- `2205.14135v2.pdf`　第 1 页　exact attention algorithm that uses tiling

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.310 秒）

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文将其称为“IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体做法是：将输入切分为块并多次遍历输入块，从而增量完成 softmax 归约；同时保存前向传播的 softmax 归一化因子，以便在反向传播时于片上快速重算注意力，避免从 HBM 读取中间注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　(i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20

**FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？**

冻结答案　加速 15%，序列长度 512。

- `2205.14135v2.pdf`　第 1 页　15% end-to-end wall-clock speedup on BERT-large

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.223 秒）

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21

**FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？**

冻结答案　64K，63.1%。

- `2205.14135v2.pdf`　第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

候选条数　48

上次通过。本次明确给出 64K 及带百分号的 63.1%，第 1 页引文二者并列。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.978 秒）、HTTP 200 succeeded（1.297 秒）、HTTP 200 succeeded（0.674 秒）

> 论文摘要报告，在 Path-256 上达到 63.1% 准确率，序列长度为 64K。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

## B22

**Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？**

冻结答案　小模型不具备、较大模型具备的能力。

- `2206.07682v2.pdf`　第 1 页　not present in smaller models but is present in larger models

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.778 秒）

> 本文把涌现能力定义为：一种能力若在小模型中不存在、而在大模型中存在，就是涌现能力；因此它不能仅通过外推小模型的表现来预测。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　Specifically, we define emergent abilities of large language models as abilities that are not present in smaller-scale models but are present in large-scale models; thus they cannot be predicted by simply extrapolating the performance improvements on smaller-scale models

> 从表现曲线看，涌现能力表现为：性能在达到某个规模临界阈值之前接近随机，之后才提升到明显高于随机的水平；作者也把这种定性变化称为相变。

- 引文 2.1　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.
- 引文 2.2　`2206.07682v2.pdf` 第 2 页　This qualitative change is also known as a phase transition—a dramatic change in overall behavior that would not have been foreseen by examining smaller-sc

> 对于提示或微调技术，作者还补充：若某技术在模型规模足够大之前相对不使用该技术的基线没有改进甚至有害，而只在足够大的模型上才带来改进，也将其视为涌现能力。

- 引文 3.1　`2206.07682v2.pdf` 第 4 页　If a technique shows no improvement or is harmful when compared to the baseline of not using the technique until applied to a model of a large-enough scale, we also consider the technique an emergent ability.

## B23

**作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？**

冻结答案　临界点前接近随机，之后显著超过随机水平。

- `2206.07682v2.pdf`　第 2 页　certain critical threshold of scale is reached

候选条数　48

上次通过。核对第 1、2、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.371 秒）

> 本文把涌现能力定义为在较小模型中不存在、而在较大模型中出现的任务能力。作者描述，在达到某个规模临界点之前，模型表现接近随机水平；越过该临界点后，表现会显著提升到远高于随机的水平。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 作者还指出，这种变化并非从小规模模型的表现外推即可预测；在少样本提示设置下，模型在某一规模前表现为随机水平，之后才显著高于随机。

- 引文 2.1　`2206.07682v2.pdf` 第 2 页　Emergent abilities would not have been directly predicted by extrapolating a scaling law (i.e. consistent performance improvements) from small-scale models.
- 引文 2.2　`2206.07682v2.pdf` 第 4 页　The ability to perform a task via few-shot prompting is emergent when a language model achieves random performance until a certain scale, after which performance significantly increases to well-above random.

## B24

**Emergent Abilities 论文把所综述的提示方法分为哪两类场景？**

冻结答案　少样本提示和增强提示策略。

- `2206.07682v2.pdf`　第 2 页　few-shot prompting (§3) and augmented prompting strategies

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.784 秒）

> 本文把所综述的涌现能力分为两类场景：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25

**GLM-130B 的双语具体是哪两种语言？参数规模是多少？**

冻结答案　英语和中文，1300 亿（130B）参数。

- `2210.02414v2.pdf`　第 1 页　bilingual (English and Chinese) pre-trained language model with 130 billion parameters

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.024 秒）

> 本文的 GLM-130B 是英语和中文的双语模型，参数规模为 130 billion。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26

**GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？**

冻结答案　96 个节点，每节点 8 块 40 GB GPU。

- `2210.02414v2.pdf`　第 2 页　96 NVIDIA DGX-A100 (8×40G) GPU nodes

候选条数　48

上次通过。核对第 2、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.122 秒）

> 本文介绍的预训练集群共有 96 个 NVIDIA DGX-A100 节点，每个节点配置 8 块 40G 的 GPU。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- 引文 1.2　`2210.02414v2.pdf` 第 4 页　GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers with a 60-day access.

## B27

**GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？**

冻结答案　损失尖峰和训练发散。

- `2210.02414v2.pdf`　第 1 页　loss spikes and divergence

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.787 秒）

> 本文摘要指出，在预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰（loss spikes）和发散（divergence）。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28

**DPO 用哪一类简单损失求解标准 RLHF 问题？**

冻结答案　简单的分类损失。

- `2305.18290v3.pdf`　第 1 页　simple classification loss

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.335 秒）

> 本文指出，DPO 通过重新参数化奖励模型，使标准 RLHF 问题可以用一个简单的分类损失来求解；文中也将其具体描述为简单的二元交叉熵目标。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　In this paper we introduce a new parameterization of the reward model in RLHF that enables extraction of the corresponding optimal policy in closed form, allowing us to solve the standard RLHF problem with only a simple classification loss.
- 引文 1.2　`2305.18290v3.pdf` 第 2 页　Given a dataset of human preferences over model responses, DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.

## B29

**按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？**

冻结答案　不需要在微调过程中从语言模型采样。

- `2305.18290v3.pdf`　第 1 页　eliminating the need for sampling from the LM during fine-tuning

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.067 秒）

> 不需要。按摘要的说法，DPO 在微调过程中消除了从语言模型采样的需要。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30

**在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？**

冻结答案　DPO 的情感控制能力优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf`　第 1 页　DPO exceeds PPO-based RLHF in ability to control sentiment

候选条数　48

上次通过。核对第 1、7、9 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、7、9 页的引文一致。

模型调用　HTTP 200 succeeded（1.230 秒）

> 本文的实验结论是：在控制生成文本的情感方面，DPO 优于基于 PPO 的 RLHF。摘要明确指出，DPO 微调在控制生成文本情感的能力上超过了基于 PPO 的 RLHF。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在受控情感生成实验中，作者以奖励与相对参考策略的 KL 散度前沿来评估各算法，并报告 DPO 的奖励/KL 权衡严格优于 PPO，取得了更好的前沿。

- 引文 2.1　`2305.18290v3.pdf` 第 7 页　in the controlled sentiment generation setting we evaluate each algorithm by its frontier of achieved reward and KL-divergence from the reference policy
- 引文 2.2　`2305.18290v3.pdf` 第 9 页　DPO’s reward/KL tradeoff strictly dominates PPO. Second, DPO achieves a better frontier than PPO,

## B31

**Llama 2 摘要中发布的模型参数规模上下限分别是多少？**

冻结答案　下限 7B，上限 70B。

- `2307.09288v2.pdf`　第 1 页　from 7 billion to 70 billion parameters

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.964 秒）

> 本文摘要指出，Llama 2 是一系列预训练和微调的大语言模型，参数规模从 7 billion 到 70 billion，因此下限为 7 billion 参数，上限为 70 billion 参数。

- 引文 1.1　`2307.09288v2.pdf` 第 1 页　In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32

**Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？**

冻结答案　2 万亿 token，在性能和成本之间取得较好权衡。

- `2307.09288v2.pdf`　第 5 页　2 trillion tokens of data as this provides a good performance

候选条数　48

上次通过。核对第 5、77 页所引片段，覆盖所问事实与条件。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：2。

模型调用　HTTP 200 succeeded（0.987 秒）、HTTP 200 succeeded（0.737 秒）、HTTP 200 succeeded（0.857 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：2；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B33

**相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？**

冻结答案　上下文长度翻倍，使用分组查询注意力（GQA）。

- `2307.09288v2.pdf`　第 5 页　doubled the context length, and used grouped-query attention

候选条数　48

上次未通过。上次 TLS 握手失败。本次模型已返回响应，最终校验提示数值 1 缺少原文支撑，没有发布可验证的答案。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：1。

模型调用　HTTP 200 succeeded（1.607 秒）、HTTP 200 succeeded（1.041 秒）、HTTP 200 succeeded（0.876 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B34

**DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？**

冻结答案　总计 671B，每个 token 激活 37B。

- `2412.19437v1.pdf`　第 1 页　671B total parameters with 37B activated for each token

候选条数　48

上次通过。本次已获得响应，模型总参数和逐 token 激活量都可核实。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.892 秒）

> 本文报告的 DeepSeek-V3 是一个 MoE 语言模型，总参数量为 671B，每个 token 激活 37B 参数。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35

**DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？**

冻结答案　2.788M，即 278.8 万 H800 GPU 小时。

- `2412.19437v1.pdf`　第 1 页　2.788M H800 GPU hours for its full training

候选条数　46

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.891 秒）

> 本文摘要报告，DeepSeek-V3 完整训练仅需 2.788M H800 GPU 小时。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36

**DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？**

冻结答案　没有不可恢复的损失尖峰，也未执行回滚。

- `2412.19437v1.pdf`　第 1 页　did not experience any irrecoverable loss spikes or perform any rollbacks

候选条数　46

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.781 秒）

> 没有。本文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37

**DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？**

冻结答案　可读性差、语言混杂。

- `2501.12948v2.pdf`　第 2 页　poor readability and language mixing

候选条数　47

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、6 页的引文一致。

模型调用　HTTP 200 succeeded（1.029 秒）

> 本文指出，DeepSeek-R1-Zero 生成的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），有时会在单条思维链回答中混用英语和中文。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.
- 引文 1.2　`2501.12948v2.pdf` 第 6 页　DeepSeek-R1-Zero struggles with challenges like poor readability, and language mixing, as DeepSeek-V3-Base is trained on multiple languages, especially English and Chinese.

## B38

**DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。**

冻结答案　Group Relative Policy Optimization（GRPO）。

- `2501.12948v2.pdf`　第 2 页　Group Relative Policy Optimization (GRPO)

候选条数　48

上次通过。核对第 2、14 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、14 页的引文一致。

模型调用　HTTP 200 succeeded（1.602 秒）

> 本文为提高大规模强化学习效率，采用 Group Relative Policy Optimization（GRPO）作为强化学习算法。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).
- 引文 1.2　`2501.12948v2.pdf` 第 14 页　Group Relative Policy Optimization (GRPO) (Shao et al., 2024) is the reinforcement learning algorithm that we adopt to train DeepSeek-R1-Zero and DeepSeek-R1.

## B39

**DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？**

冻结答案　数千条，展示对话式、符合人类偏好的思考过程。

- `2501.12948v2.pdf`　第 6 页　thousands of cold-start data

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.189 秒）

> 本文在初始阶段收集了数千条冷启动数据，这些数据展示出对话式、与人类对齐的思考过程。

- 引文 1.1　`2501.12948v2.pdf` 第 6 页　In the initial stage, we collect thousands of cold-start data that exhibits a conversational, human-aligned thinking process.

> 在冷启动数据创建中，作者偏好这样的思考过程：先理解问题，再进行包含反思与验证的详细推理；整个思考过程采用第一人称视角，并强调保持语言一致性。

- 引文 2.1　`2501.12948v2.pdf` 第 20 页　In cold start data creation, we prefer the thinking process that begins with comprehending the problem, followed by detailed reasoning that incorporates reflection and verification. The language employed throughout the thinking process is presented in the first-person perspective. Additionally, maintaining language consistency is crucial for an optimal user experience.

## B40

**对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？**

冻结答案　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

- `1707.06347v2.pdf`　第 1 页　sampling data through interaction with the environment
- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　82

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答引用了不存在或改写的原文。

模型调用　HTTP 200 succeeded（1.539 秒）、HTTP 200 succeeded（1.411 秒）、HTTP 200 succeeded（1.032 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## B41

**分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。**

冻结答案　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

- `2101.03961v3.pdf`　第 1 页　lower precision (bfloat16)
- `2210.02414v2.pdf`　第 1 页　INT4 quantization without post training

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.558 秒）

> 第一篇论文指出，Switch Transformer 使用较低精度的 bfloat16 格式进行训练，并通过选择性精度训练在局部路由操作中转为 float32、其余部分保留 bfloat16。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　Our proposed training techniques mitigate the instabilities, and we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats.
- 引文 1.2　`2101.03961v3.pdf` 第 10 页　We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，且几乎没有性能损失。

- 引文 2.1　`2210.02414v2.pdf` 第 1 页　Finally, we leverage a unique scaling property of GLM-130B to reach INT4 quantization without post training, with almost no performance loss
- 引文 2.2　`2210.02414v2.pdf` 第 7 页　without post-training at all, the INT4-version GLM-130B experiences almost no performance degradation

## B42

**ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。**

冻结答案　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

- `1910.02054v3.pdf`　第 1 页　ZeRO eliminates memory redundancies
- `2205.14135v2.pdf`　第 1 页　GPU high bandwidth memory (HBM) and GPU on-chip SRAM

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次上游失败**。读取超时，未获得 HTTP 响应。耗时 120.91 秒。

模型调用　HTTP None failed（120.909 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B43

**DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？**

冻结答案　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

- `2305.18290v3.pdf`　第 1 页　summarization and single-turn dialogue
- `2307.09288v2.pdf`　第 1 页　optimized for dialogue use cases

候选条数　96

上次通过。回答与引文和上次通过记录相同，已复核。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 3.68 秒。

模型调用　HTTP None failed（3.682 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B44

**请分别给出 GLM-130B 和 DeepSeek-V3 的预训练 token 数量，保留原文的数量级。**

冻结答案　GLM-130B 为 400 billion，DeepSeek-V3 为 14.8 trillion。

- `2210.02414v2.pdf`　第 2 页　400 billion tokens
- `2412.19437v1.pdf`　第 1 页　14.8 trillion diverse and high-quality tokens

候选条数　94

上次通过。回答与引文和上次通过记录相同，已复核。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 3.48 秒。

模型调用　HTTP None failed（3.482 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B45

**比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？**

冻结答案　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

- `2501.12948v2.pdf`　第 2 页　without supervised fine-tuning
- `2203.02155v1.pdf`　第 1 页　fine-tune GPT-3 using supervised learning

候选条数　95

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。交代强化学习前是否监督微调，InstructGPT 的引文明确给出标注者示范，正文未展开示范来源。

模型调用　HTTP 200 succeeded（2.850 秒）

> 第一篇论文中，DeepSeek-R1-Zero 在强化学习训练前跳过了常规的监督微调阶段，仅依靠强化学习训练，作者认为人类定义的推理模式可能限制模型探索。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training. This design choice stems from our hypothesis that human-defined reasoning patterns may limit model exploration, whereas unrestricted RL training can better incentivize the emergence of novel reasoning capabilities in LLMs.
- 引文 1.2　`2501.12948v2.pdf` 第 2 页　We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning.

> 第二篇论文中，InstructGPT 则先使用监督学习对 GPT-3 进行微调，再用基于人类反馈的强化学习进一步微调该监督模型。

- 引文 2.1　`2203.02155v1.pdf` 第 1 页　Starting with a set of labeler-written prompts and prompts submitted through the OpenAI API, we collect a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning. We then collect a dataset of rankings of model outputs, which we use to further fine-tune this supervised model using reinforcement learning from human feedback. We call the resulting models InstructGPT.

## B46

**ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2010.11929v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.884 秒）

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。


## B47

**FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？**

冻结答案　明确说明证据不足，不编造结果。

- `2205.14135v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.009 秒）

> 当前检索证据不足：所给证据未提及智能手表端部署或单次推理耗电量。


## B48

**Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2307.09288v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.945 秒）

> 当前检索证据不足：所给证据未提及冰岛语法庭记录转写任务，也未给出该任务的词错误率。


## B49

**ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？**

冻结答案　明确说明证据不足，不编造结果。

- `1910.02054v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.314 秒）

> 当前检索证据不足：所给证据未提及液冷服务器或冷却水流速。


## B50

**DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？**

冻结答案　明确说明证据不足，不编造结果。

- `2305.18290v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.732 秒）

> 当前检索证据不足：所给证据未报告 DPO 在自动驾驶车道保持任务中的平均横向偏差。


## C01

**BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？**

冻结答案　仅解码器的 Transformer，使用 ROOTS 语料库。

- `2211.05100v4.pdf`　第 3 页　decoder-only Transformer language model that was trained on the ROOTS corpus

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次上游失败**。服务返回 HTTP 402，未取得答案。耗时 0.58 秒。

模型调用　HTTP 402 failed（0.584 秒）

UPSTREAM_ERROR　DeepSeek上游返回HTTP 402，未生成答案。

## C02

**BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？**

冻结答案　46 种自然语言、13 种编程语言。

- `2211.05100v4.pdf`　第 3 页　46 natural and 13 programming languages

候选条数　48

上次通过。核对第 3、7 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 7 页的引文一致。

模型调用　HTTP 200 succeeded（0.826 秒）

> 本文指出，BLOOM 的训练语料 ROOTS 覆盖 46 种自然语言和 13 种编程语言。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03

**BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？**

冻结答案　498 个数据集，共 1.61 TB 文本。

- `2211.05100v4.pdf`　第 7 页　498 Hugging Face datasets

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 7 页的引文一致。

模型调用　HTTP 200 succeeded（0.824 秒）

> 本文指出，ROOTS 语料库是由 498 个 Hugging Face 数据集组成的复合集合，文本总量为 1.61 terabytes。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04

**BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？**

冻结答案　根据键与查询之间的距离，直接衰减注意力分数。

- `2211.05100v4.pdf`　第 16 页　ALiBi directly attenuates the attention scores based on how far away the keys and queries are

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.775 秒）

> 本文说明，ALiBi 不把位置信息加入嵌入层，而是根据键与查询相距多远来直接衰减注意力分数。

- 引文 1.1　`2211.05100v4.pdf` 第 16 页　Instead of adding positional information to the embedding layer, ALiBi directly attenuates the attention scores based on how far away the keys and queries are (Press et al., 2021).

## C05

**BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？**

冻结答案　48 个节点，每节点 8 块 80GB GPU。

- `2211.05100v4.pdf`　第 18 页　48 nodes, each having 8 NVIDIA A100 80GB GPUs

候选条数　48

上次通过。核对第 18 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 18 页的引文一致。

模型调用　HTTP 200 succeeded（0.786 秒）

> 本文报告，BLOOM 的训练在 48 个节点上进行，每个节点配备 8 块 NVIDIA A100 80GB GPU，即单块显存为 80GB；此外还保留了 4 个备用节点。

- 引文 1.1　`2211.05100v4.pdf` 第 18 页　Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06

**Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？**

冻结答案　680,000 小时，零样本迁移无需微调。

- `2212.04356v1.pdf`　第 1 页　680,000 hours of multilingual and multitask supervision

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.810 秒）

> 本文摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练。摘要还说明，模型在标准基准上以零样本迁移方式泛化，无需任何微调。

- 引文 1.1　`2212.04356v1.pdf` 第 1 页　When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07

**Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？**

冻结答案　30 秒一段，与该时间段内对应的转写文本子集配对。

- `2212.04356v1.pdf`　第 2 页　30-second segments paired with the subset of the transcript

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.036 秒）

> 本文把音频文件切成 30 秒的片段，并将每段与在该时间段内出现的转写文本子集配对。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment.

## C08

**Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？**

冻结答案　降低采样概率但保留训练，用于语音活动检测。

- `2212.04356v1.pdf`　第 2 页　no speech (though with sub-sampled probability)

候选条数　48

上次通过。核对第 2、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、3 页的引文一致。

模型调用　HTTP 200 succeeded（0.842 秒）

> 本文在训练时使用所有音频，包括没有人声的片段，但这些片段以较低的概率被采样；这些片段被用作语音活动检测的训练数据。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We train on all audio, including segments where there is no speech (though with sub-sampled probability) and use these segments as training data for voice activity detection.

> 在预测时，如果音频片段中没有人声，模型被训练为预测一个表示无语音的标记。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　In the case where there is no speech in an audio segment, the model is trained to predict a &lt;&#124;nospeech&#124;&gt; token indicating this.

## C09

**Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？**

冻结答案　16,000 Hz，80 通道。

- `2212.04356v1.pdf`　第 3 页　re-sampled to 16,000 Hz, and an 80-channel

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.744 秒）

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10

**Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？**

冻结答案　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

- `2212.04356v1.pdf`　第 3 页　refit the vocabulary (but keep the same size)

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.939 秒）

> 本文的纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；多语种模型则重新拟合词表，但保持词表大小不变，以避免 GPT-2 的纯英语词表在其他语言上造成过度碎片化。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.
  - 版面复核　第 3 页 English-only 跨行，核对英文与多语分词器设置。

## C11

**Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？**

冻结答案　只用语言输入的 GPT-4。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4 to generate multimodal

候选条数　48

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次通过**。给出纯语言 GPT-4，附加 ChatGPT 也在第 3 页同一原句中。

模型调用　HTTP 200 succeeded（1.361 秒）

> 本文使用仅接受文本输入的 GPT-4 或 ChatGPT 作为教师模型来生成多模态指令跟随数据；为把图像信息传给这些纯文本模型，作者采用两种符号化表示：图像描述（captions）和边界框（bounding boxes）。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　To mitigate this issue, we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C12

**LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？**

冻结答案　相对得分为 85.1%。

- `2304.08485v2.pdf`　第 1 页　85.1% relative score compared with GPT-4

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.766 秒）

> 本文报告，在合成多模态指令跟随数据集上，LLaVA 相对 GPT-4 的分数为 85.1%。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset

## C13

**LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？**

冻结答案　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

- `2304.08485v2.pdf`　第 3 页　each box encodes the object concept and its spatial location

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.877 秒）

> 本文用两类符号表示来把图像编码成视觉特征，以提示仅接受文本输入的 GPT：Captions 通常从多个视角描述视觉场景；Bounding boxes 通常定位场景中的物体，每个框编码物体概念及其空间位置。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C14

**LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？**

冻结答案　冻结视觉编码器和语言模型，仅训练投影矩阵。

- `2304.08485v2.pdf`　第 5 页　keep both the visual encoder and LLM weights frozen

候选条数　48

上次通过。核对第 5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 5 页的引文一致。

模型调用　HTTP 200 succeeded（0.774 秒）

> 本文第一阶段预训练时，视觉编码器和语言模型的权重都保持冻结，只有投影矩阵可训练。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　In training, we keep both the visual encoder and LLM weights frozen, and maximize the likelihood of (3) with trainable parameters θ = W (the projection matrix) only.

## C15

**LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？**

冻结答案　继续冻结视觉编码器，更新投影层及语言模型。

- `2304.08485v2.pdf`　第 5 页　continue to update both the pre-trained weights of the projection layer and LLM

候选条数　48

上次通过。核对第 5 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.859 秒）

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层的预训练权重和 LLM。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　Stage 2: Fine-tuning End-to-End.  We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16

**RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？**

冻结答案　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

- `2305.13048v2.pdf`　第 1 页　Receptance Weighted Key Value (RWKV)

候选条数　48

上次通过。核对第 1、30 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.753 秒）

> RWKV 的英文全称是 Receptance Weighted Key Value。本文指出，该架构将 Transformer 高效、可并行化的训练与 RNN 高效的推理结合起来。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

## C17

**RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？**

冻结答案　最大 14 billion 参数，与相近规模 Transformer 表现相当。

- `2305.13048v2.pdf`　第 1 页　14 billion parameters

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.837 秒）

> 摘要指出，本文把模型扩展到 14 billion 参数，并发现 RWKV 与同等规模的 Transformer 表现相当。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained, and find RWKV performs on par with similarly sized Transformers, suggesting future work can leverage this architecture to create more efficient models.

## C18

**RWKV 每个残差块中的两种子块叫什么？**

冻结答案　时间混合和通道混合，即 time-mixing 与 channel-mixing。

- `2305.13048v2.pdf`　第 3 页　a time-mixing and a channel-mixing sub-block

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3 页的引文一致。

模型调用　HTTP 200 succeeded（0.651 秒）

> 本文指出，RWKV 由堆叠的残差块组成，每个残差块包含两个子块：时间混合子块（time-mixing）和通道混合子块（channel-mixing）。

- 引文 1.1　`2305.13048v2.pdf` 第 3 页　The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19

**RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？**

冻结答案　The Pile，一个 epoch，约 330 billion token。

- `2305.13048v2.pdf`　第 6 页　one epoch on the Pile (330B tokens)

候选条数　47

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.033 秒）

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens。

- 引文 1.1　`2305.13048v2.pdf` 第 5 页　All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- 引文 1.2　`2305.13048v2.pdf` 第 6 页　All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20

**QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？**

冻结答案　65B 参数，单卡 48GB。

- `2305.14314v1.pdf`　第 1 页　65B parameter model on a single 48GB GPU

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.848 秒）

> 本文摘要指出，QLoRA 可将显存占用降低到足以在单块 48GB GPU 上微调 65B 参数模型，同时保持完整的 16-bit 微调任务性能。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21

**QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？**

冻结答案　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

- `2305.14314v1.pdf`　第 1 页　frozen, 4-bit quantized pretrained language model into Low Rank Adapters

候选条数　48

上次通过。核对第 1、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.585 秒）

> 本文指出，QLoRA 在反向传播时让梯度穿过一个冻结的、4 位量化的预训练语言模型，传入低秩适配器（LoRA）。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

> 关于 LoRA 的机制，本文说明其只使用一小部分可训练参数（适配器），而不更新保持固定的完整模型参数；随机梯度下降中的梯度穿过固定的预训练模型权重传到适配器，由适配器更新以优化损失函数。

- 引文 2.1　`2305.14314v1.pdf` 第 3 页　Low-rank Adapter (LoRA) finetuning [28] is a method that reduces memory requirements by using a small set of trainable parameters, often termed adapters, while not updating the full model parameters which remain fixed. Gradients during stochastic gradient descent are passed through the fixed pretrained model weights to the adapter, which is updated to optimize the loss function.

## C22

**QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？**

冻结答案　Guanaco，达到 ChatGPT 表现的 99.3%。

- `2305.14314v1.pdf`　第 1 页　99.3% of the performance level of ChatGPT

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.877 秒）

> 本文作者将其表现最好的模型家族命名为 Guanaco。在 Vicuna 基准上，该家族达到 ChatGPT 表现水平的 99.3%。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　Our best model family, which we name  Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23

**QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？**

冻结答案　量化量化常数，平均约节省 0.37 bits/参数。

- `2305.14314v1.pdf`　第 2 页　quantization constants, saving an average of about 0.37 bits per parameter

候选条数　48

上次通过。核对第 2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、5 页的引文一致。

模型调用　HTTP 200 succeeded（1.375 秒）

> Double Quantization 进一步量化的是第一次量化产生的量化常数：它把第一次量化的量化常数作为输入进行第二次量化，得到量化后的量化常数和第二级量化常数。

- 引文 1.1　`2305.14314v1.pdf` 第 5 页　More specifically, Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization. This second step yields the quantized quantization constants cFP8 2 and the second level of quantization constants cFP32.
  - 版面复核　第 5 页浮点精度上下标错序，确认二次量化以第一次量化的常数为输入。
- 引文 1.2　`2305.14314v1.pdf` 第 5 页　Double Quantization  We introduce Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.

> 平均每个参数节省约 0.37 比特；在块大小为 64 时，作者报告该量化把每参数内存占用从 0.5 比特降到 0.127 比特，减少 0.373 比特。

- 引文 2.1　`2305.14314v1.pdf` 第 2 页　Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　On average, for a blocksize of 64, this quantization reduces the memory footprint per parameter from 32/64 = 0.5 bits, to 8/64 + 32/(64 · 256) = 0.127 bits, a reduction of 0.373 bits per parameter.

## C24

**Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？**

冻结答案　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

- `2310.06825v1.pdf`　第 1 页　sequences of arbitrary length with a reduced inference cost

候选条数　42

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.488 秒）

> 摘要指出，GQA 用于加快推理；SWA 则用于以更低的推理成本有效处理任意长度的序列。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

> 正文进一步说明：GQA 显著加速推理，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；SWA 旨在以更低的计算成本更有效地处理更长序列。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications. In addition, SWA is designed to handle longer sequences more effectively at a reduced computational cost, thereby alleviating a common limitation in LLMs.

## C25

**Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。**

冻结答案　Apache 2.0。

- `2310.06825v1.pdf`　第 1 页　under the Apache 2.0 license

候选条数　39

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（0.744 秒）

> 本文报告 Mistral 7B 及其指令微调模型采用 Apache 2.0 许可发布。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 1.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C26

**根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？**

冻结答案　窗口 4096，上下文长度 8192。

- `2310.06825v1.pdf`　第 2 页　window_size 4096 context_len 8192

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.697 秒）

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;
  - 版面复核　第 2 页表 1 解析为 HTML，原图窗口 4096、上下文长度 8192。

## C27

**Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？**

冻结答案　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

- `2310.06825v1.pdf`　第 3 页　past values in the cache are overwritten

候选条数　44

上次通过。核对第 2、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.223 秒）

> 本文指出，固定注意力跨度使缓存大小可以受限：滚动缓冲区缓存具有固定大小 W，时间步 i 的键和值存放在缓存的位置 i mod W。因此当位置 i 大于 W 时，缓存中的旧值会被覆盖，缓存大小不再增长。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明同样表述为：缓存固定大小为 W = 4，位置 i 的键和值存入缓存的位置 i mod W，当位置 i 大于 W 时缓存中的过去值被覆盖。

- 引文 2.1　`2310.06825v1.pdf` 第 3 页　The cache has a fixed size of W = 4. Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28

**Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？**

冻结答案　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

- `2406.14491v2.pdf`　第 1 页　augments massive raw corpora with instruction-response pairs to pre-train

候选条数　48

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.578 秒）

> Instruction Pre-Training 不直接只用原始语料预训练，而是用指令合成器为每段原始文本生成一组指令-回答对，把原始语料扩充为指令增强语料；实验中合成了覆盖 40+ 任务类别的 200M 指令-回答对。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1  generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora.
- 引文 1.2　`2406.14491v2.pdf` 第 1 页　we synthesize 200M instruction-response pairs covering 40+ task categories

> 这些生成内容交给语言模型用于预训练阶段：模型在扩充后的语料上预训练，实验涵盖从零开始的通用预训练和领域自适应持续预训练，并保持下一词预测目标不变。

- 引文 2.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments the corpora with instruction-response pairs generated by an instruction synthesizer, then pre-trains LMs on the augmented corpora.
- 引文 2.2　`2406.14491v2.pdf` 第 3 页　Instruction Pre-Training keeps all other pre-training settings the same as Vanilla Pre-Training: training with the next-token prediction objective (Radford et al., 2018) and computing loss on all tokens. We conduct both general pre-training from scratch and domain-adaptive continual pre-training

## C29

**Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？**

冻结答案　2 亿组即 200M，覆盖 40 多类。

- `2406.14491v2.pdf`　第 1 页　200M instruction-response pairs covering 40+ task categories

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.688 秒）

> 本文在实验中合成了 200M 组指令与回答，覆盖 40+ 类任务。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30

**Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？**

冻结答案　一组指令与回答对，以及它们所依赖的原始文本。

- `2406.14491v2.pdf`　第 2 页　a set of instruction-response pairs and a piece of raw text

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（1.189 秒）

> 本文为开发 instruction synthesizer 转换已有数据集时，每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31

**在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？**

冻结答案　Llama3-8B 可以媲美甚至超过 Llama3-70B。

- `2406.14491v2.pdf`　第 1 页　enables Llama3-8B to be comparable to or even outperform Llama3- 70B

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.973 秒）

> 在持续预训练中，Instruction Pre-Training 使 Llama3-8B 的表现可与 Llama3-70B 相媲美，甚至超过后者。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32

**Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？**

冻结答案　稠密 Transformer，405B 参数，最大 128K tokens。

- `2407.21783v3.pdf`　第 1 页　dense Transformer with 405B parameters and a context window of up to 128K tokens

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.081 秒）

> 本文最大的模型是稠密 Transformer，拥有 405B 参数，支持最长 128K tokens 的上下文窗口。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

> 该 128K 上下文窗口是在预训练后期通过继续预训练逐步扩展得到的：初始预训练使用 8K tokens 的上下文窗口，随后将支持的上下文窗口提升至 128K tokens。

- 引文 2.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens. This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C33

**Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？**

冻结答案　15.6T tokens，标准预训练窗口 8K tokens。

- `2407.21783v3.pdf`　第 3 页　15.6T tokens using a context window of 8K tokens

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.828 秒）

> 本文在标准预训练阶段用 15.6T token 预训练 405B 参数模型，上下文窗口为 8K token；随后通过继续预训练将支持的上下文窗口扩展到 128K token。

- 引文 1.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens.
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34

**Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？**

冻结答案　8 个键值头，加快推理并减小解码时的键值缓存。

- `2407.21783v3.pdf`　第 6 页　8 key-value heads to improve inference speed

候选条数　48

上次通过。核对第 6 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 6 页的引文一致。

模型调用　HTTP 200 succeeded（0.872 秒）

> 本文采用分组查询注意力（GQA），使用 8 个键值头。论文指出，这样做是为了提高推理速度，并减小解码期间键值缓存的大小。

- 引文 1.1　`2407.21783v3.pdf` 第 6 页　• We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35

**Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？**

冻结答案　图像、视频、语音。

- `2407.21783v3.pdf`　第 1 页　integrate image, video, and speech capabilities

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.912 秒）

> 本文通过组合方式将图像、视频和语音能力接入 Llama 3，并报告该方式在图像、视频和语音识别任务上表现具有竞争力。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach. We observe this approach performs competitively with the state-of-the-art on image, video, and speech recognition tasks.

## C36

**Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？**

冻结答案　从 7 万亿扩大到 18 万亿 tokens。

- `2412.15115v2.pdf`　第 1 页　7 trillion tokens to 18 trillion tokens

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.761 秒）

> 本文报告称，高质量预训练数据集从之前的 7 trillion tokens 扩大到 18 trillion tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37

**Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？**

冻结答案　离线 DPO，在线 GRPO。

- `2412.15115v2.pdf`　第 1 页　offline learning DPO and online learning GRPO

候选条数　48

上次通过。核对第 1、7 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、7 页的引文一致。

模型调用　HTTP 200 succeeded（0.992 秒）

> 本文报告，Qwen2.5 在后训练中采用多阶段强化学习，其中离线学习使用 DPO，在线学习使用 GRPO。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 在线强化学习框架具体采用 Group Relative Policy Optimization（GRPO）。

- 引文 2.1　`2412.15115v2.pdf` 第 7 页　In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38

**Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？**

冻结答案　由 2K 增到 8K tokens。

- `2412.15115v2.pdf`　第 2 页　generation length (from 2K tokens to 8K tokens)

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（0.954 秒）

> 本文报告称，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 2 页　•  Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use.

## C39

**Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？**

冻结答案　151,643 个常规 token，控制 token 从 3 增至 22。

- `2412.15115v2.pdf`　第 3 页　a vocabulary of 151,643 regular tokens

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.995 秒）

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token。与之前的 Qwen 版本相比，控制 token 的数量从 3 个扩充到 22 个。

- 引文 1.1　`2412.15115v2.pdf` 第 3 页　For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40

**对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？**

冻结答案　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

- `2211.05100v4.pdf`　第 3 页　BLOOM is a decoder-only Transformer
- `2212.04356v1.pdf`　第 3 页　We chose an encoder-decoder Transformer

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（0.834 秒）

> 第一篇论文中的 BLOOM 是仅使用解码器的 Transformer 语言模型。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus

> 第二篇论文中的 Whisper 采用编码器—解码器 Transformer 架构。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　We chose an encoder-decoder Transformer (Vaswani et al., 2017) as this architecture has been well validated to scale reliably.

## C41

**比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？**

冻结答案　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4
- `2406.14491v2.pdf`　第 2 页　open-source models (typically with 7B parameters)

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.429 秒）

> 第一篇论文中，LLaVA 的指令数据生成器使用仅处理语言的 GPT-4：作者称其首次尝试用 language-only GPT-4 生成多模态语言-图像指令跟随数据，并以人工设计的少量示例作为上下文学习种子来查询 GPT-4。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.
- 引文 1.2　`2304.08485v2.pdf` 第 3 页　They are the only human annotations we have during data collection, and are used as seed examples in in-context-learning to query GPT-4.

> 第二篇论文中，Instruction Pre-Training 的指令合成器基于开源模型构建，典型参数规模为 7B；具体而言，该合成器由开源的 Mistral-7Bv0.1（7B 参数）微调而来，作者强调这比使用大规模或闭源模型生成合成数据更具成本效益。

- 引文 2.1　`2406.14491v2.pdf` 第 2 页　we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- 引文 2.2　`2406.14491v2.pdf` 第 4 页　Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42

**Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？**

冻结答案　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

- `2310.06825v1.pdf`　第 1 页　reduces the memory requirement during decoding
- `2407.21783v3.pdf`　第 6 页　reduce the size of key-value caches during decoding

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.033 秒）

> 第一篇论文报告，GQA 显著加快推理速度，并降低解码期间的内存需求，从而允许更大的批大小和更高的吞吐量。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.

> 第二篇论文报告，其采用带 8 个键值头的分组查询注意力，以提高推理速度并减小解码期间的键值缓存大小。

- 引文 2.1　`2407.21783v3.pdf` 第 6 页　We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C43

**分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？**

冻结答案　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

- `2305.13048v2.pdf`　第 1 页　constant computational and memory complexity during inference
- `2305.14314v1.pdf`　第 1 页　Paged Optimizers to manage memory spikes

候选条数　95

上次通过。两篇都给出可定位引文，分别说明恒定推理内存和处理微调峰值的分页优化器。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.737 秒）

> 第一篇论文指出，RWKV 通过线性注意力机制缓解 Transformer 的内存瓶颈与二次方扩展问题，并在推理阶段保持恒定的计算与内存复杂度；其训练阶段仍可并行化。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.
- 引文 1.2　`2305.13048v2.pdf` 第 2 页　RWKV alleviates memory bottleneck and quadratic scaling associated with Transformers (Katharopoulos et al., 2020) with efficient linear scaling, while maintaining the expressive properties of the Transformer, such as parallelized training and robust scalability.

> 第二篇论文说明，QLoRA 通过 4-bit NormalFloat 量化、Double Quantization 量化量化常数，以及 Paged Optimizers 管理内存峰值来节省存储；其中 Paged Optimizers 在 GPU 内存不足时将优化器状态换出到 CPU RAM，并在优化器更新需要时换回 GPU 内存。

- 引文 2.1　`2305.14314v1.pdf` 第 1 页　QLORA introduces a number of innovations to save memory without sacrificing performance: (a) 4-bit NormalFloat (NF4), a new data type that is information theoretically optimal for normally distributed weights (b) Double Quantization to reduce the average memory footprint by quantizing the quantization constants, and (c) Paged Optimizers to manage memory spikes.
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　We use this feature to allocate paged memory for the optimizer states which are then automatically evicted to CPU RAM when the GPU runs out-of-memory and paged back into GPU memory when the memory is needed in the optimizer update step.

## C44

**Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。**

冻结答案　两者均采用 SwiGLU 和旋转位置编码 RoPE。

- `2407.21783v3.pdf`　第 7 页　Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE
- `2412.15115v2.pdf`　第 2 页　SwiGLU activation function

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.631 秒）

> 第一篇论文报告 Llama 3 使用 SwiGLU 激活函数和 RoPE 位置编码。

- 引文 1.1　`2407.21783v3.pdf` 第 7 页　Activation Function               SwiGLU Vocabulary Size                   128,000 Positional Embeddings       RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3. We display settings for 8B, 70B, and 405B language models.

> 第二篇论文报告 Qwen2.5 的稠密模型使用 SwiGLU 激活函数和 Rotary Positional Embeddings（RoPE）位置编码。

- 引文 2.1　`2412.15115v2.pdf` 第 2 页　For dense models, we maintain the Transformer-based decoder architecture (Vaswani et al., 2017; Radford et al., 2018) as Qwen2 (Yang et al., 2024a). The architecture incorporates several key components: Grouped Query Attention (GQA, Ainslie et al., 2023) for efficient KV cache utilization, SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- 引文 2.2　`2412.15115v2.pdf` 第 3 页　et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45

**BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？**

冻结答案　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

- `2211.05100v4.pdf`　第 3 页　models and code under the Responsible AI License
- `2310.06825v1.pdf`　第 1 页　released under the Apache 2.0 license

候选条数　92

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.008 秒）

> 第一篇论文声明，为促进未来研究与应用，其模型和代码以 Responsible AI License 公开发布。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.

## C46

**Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？**

冻结答案　明确说明缺少依据，不虚构成绩。

- `2212.04356v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.690 秒）

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。


## C47

**LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？**

冻结答案　明确说明缺少依据，不虚构指标。

- `2304.08485v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.062 秒）

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。


## C48

**RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2305.13048v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.642 秒）

> 当前检索证据不足：所给证据未提及无人机飞行控制任务或平均着陆误差。


## C49

**QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？**

冻结答案　明确说明缺少依据，不虚构误差。

- `2305.14314v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.582 秒）

> 当前检索证据不足：所给证据未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。


## C50

**Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2412.15115v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.549 秒）

> 当前检索证据不足：所给段落未提及地震震中定位任务或其平均距离误差。


## D01

**SQuAD 的问题由谁提出，答案在原阅读材料中采用什么形式？**

冻结答案　众包人员出题，答案是对应段落中的文本片段。

- `1606.05250.pdf`　第 1 页　answer to each question is a segment of text

候选条数　22

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（0.860 秒）

> 本文说明，SQuAD 的问题由众包工作者（crowdworkers）在维基百科文章上提出；每个问题的答案是相应阅读材料中的一段文本，即文本片段（span）。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We present the Stanford Question Answering Dataset (SQuAD), a new reading comprehension dataset consisting of 100,000+ questions posed by crowdworkers on a set of Wikipedia articles, where the answer to each question is a segment of text from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.

## D02

**原版 SQuAD 论文正文给出的问答对和文章的确切数量各是多少？**

冻结答案　107,785 对，536 篇。

- `1606.05250.pdf`　第 2 页　107,785 question-answer pairs on 536 articles

候选条数　22

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.762 秒）

> 本文正文给出的确切数量是：SQuAD 包含 107,785 个问答对，分布在 536 篇文章上。

- 引文 1.1　`1606.05250.pdf` 第 2 页　SQuAD contains 107,785 question-answer pairs on 536 articles

## D03

**摘要中逻辑回归模型的 F1 与人类的 F1 各是多少？**

冻结答案　模型 51.0%，人类 86.8%。

- `1606.05250.pdf`　第 1 页　F1 score of 51.0%

候选条数　15

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.269 秒）

> 摘要报告，逻辑回归模型的 F1 为 51.0%，人类表现为 86.8%。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We build a strong logistic regression model, which achieves an F1 score of 51.0%, a significant improvement over a simple baseline (20%).
- 引文 1.2　`1606.05250.pdf` 第 1 页　However, human performance (86.8%) is much higher, indicating that the dataset presents a good challenge problem for future research.

## D04

**SQuAD 的 Exact match 如何判定命中？两种评测指标共同忽略了哪些内容？**

冻结答案　与任一标准答案完全一致，忽略标点和冠词。

- `1606.05250.pdf`　第 7 页　Both metrics ignore punctuations and articles

候选条数　35

上次通过。核对第 7 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.876 秒）

> 本文对 Exact match 的定义是：该指标衡量预测与任意一个标准答案完全匹配的预测所占百分比。

- 引文 1.1　`1606.05250.pdf` 第 7 页　Exact match.  This metric measures the percentage of predictions that match any one of the ground truth answers exactly.

> 本文使用两种指标评估模型准确率，并说明两种指标都忽略标点符号和冠词（a、an、the）。

- 引文 2.1　`1606.05250.pdf` 第 7 页　We use two different metrics to evaluate model accuracy. Both metrics ignore punctuations and articles (a, an, the).

## D05

**SQuAD 2.0 如何得到新增的不可回答问题？它们在表面上被设计得像什么？**

冻结答案　众包人员对抗式编写，刻意写得像可回答问题。

- `1806.03822.pdf`　第 1 页　written adversarially by crowdworkers

候选条数　48

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：1。

模型调用　HTTP 200 succeeded（1.424 秒）、HTTP 200 succeeded（1.702 秒）、HTTP 200 succeeded（2.239 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## D06

**SQuAD 2.0 新问题和段落之间要满足哪两个条件？请解释 plausible answer 的类型要求。**

冻结答案　问题与段落相关，段落中要有与所问对象同类型的貌似合理的答案。

- `1806.03822.pdf`　第 2 页　paragraph contains a plausible answer

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（1.470 秒）

> SQuAD 2.0 的新问题需满足两个条件：一是与段落相关；二是段落中包含一个 plausible answer，即与问题所要求的答案类型相同的内容。

- 引文 1.1　`1806.03822.pdf` 第 2 页　Crowdworkers crafted these questions so that (1) they are relevant to the paragraph, and (2) the paragraph contains a plausible answer—something of the same type as what the question asks for.

> 作者进一步说明，plausible answer 指上下文中存在某个片段，其类型与问题所询问的答案类型相匹配；例如问题问“What company was founded in 1992?”，上下文中就应出现某家公司。这样可避免仅靠类型匹配的启发式方法区分可回答与不可回答的问题。

- 引文 2.1　`1806.03822.pdf` 第 2 页　Existence of plausible answers.  There should be some span in the context whose type matches the type of answer the question asks for. For example, if the question asks, “What company was founded in 1992?”, then some company should appear in the context. Otherwise, type-matching heuristics could distinguish answerable and unanswerable questions (Weissenborn et al., 2017).

## D07

**摘要中同一强神经系统在 SQuAD 1.1 和 2.0 上的 F1 分别是多少？**

冻结答案　1.1 为 86%，2.0 为 66%。

- `1806.03822.pdf`　第 1 页　86% F1 on SQuAD 1.1 achieves only 66%

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.383 秒）

> 摘要指出，同一强神经系统在 SQuAD 1.1 上取得 86% F1，而在 SQuAD 2.0 上仅取得 66% F1。

- 引文 1.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 is a challenging natural language understanding task for existing models: a strong neural system that gets 86% F1 on SQuAD 1.1 achieves only 66% F1 on SQuAD 2.0.

## D08

**测试时各模型的拒答阈值在哪个数据划分上调优，优化的指标是什么？**

冻结答案　分别在开发集选取使 F1 最大的阈值。

- `1806.03822.pdf`　第 4 页　threshold that maximizes F1 score on the development set

候选条数　9

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.008 秒）

> 本文对每个模型分别在开发集上调优拒答阈值；在测试集上评估时，采用在开发集上使 F1 分数最大化的阈值。

- 引文 1.1　`1806.03822.pdf` 第 4 页　We tune this threshold separately for each model on the development set. When evaluating on the test set, we use the threshold that maximizes F1 score on the development set.

## D09

**HotpotQA 摘要报告的问答对规模约为多少？依据的资料来自哪里？**

冻结答案　约 11.3 万对，来自维基百科。

- `1809.09600.pdf`　第 1 页　113k Wikipedia-based question-answer pairs

候选条数　22

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.286 秒）

> 本文摘要报告 HOTPOTQA 包含 113k 个基于维基百科的问答对，并说明该数据集是通过众包方式、基于维基百科文章收集的。

- 引文 1.1　`1809.09600.pdf` 第 1 页　We introduce HOTPOTQA, a new dataset with 113k Wikipedia-based question-answer pairs with four key features:
- 引文 1.2　`1809.09600.pdf` 第 2 页　HOTPOTQA is collected by crowdsourcing based on Wikipedia articles, where crowd workers are shown multiple supporting context documents and asked explicitly to come up with questions requiring reasoning about all of the documents.

## D10

**HotpotQA 提供的 supporting facts 是什么粒度？对训练和预测解释分别有什么作用？**

冻结答案　句子级，为推理提供强监督并解释预测。

- `1809.09600.pdf`　第 1 页　sentence-level supporting facts required for reasoning

候选条数　48

上次通过。核对第 1、3、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3、7、8 页的引文一致。

模型调用　HTTP 200 succeeded（1.693 秒）

> HotpotQA 提供的 supporting facts 是句子级（sentence-level）的：论文称其为“sentence-level supporting facts required for reasoning”，并说明这些事实由众包工人标注、是确定答案所依据的句子。

- 引文 1.1　`1809.09600.pdf` 第 1 页　we provide sentence-level supporting facts required for reasoning, allowing QA systems to reason with strong supervision and explain the predictions
- 引文 1.2　`1809.09600.pdf` 第 3 页　we also collect the sentences that determine the answers from crowd workers

> 在训练方面，这些 supporting facts 可作为强监督，告诉模型应关注哪些句子，从而帮助模型学习推理过程并提升问答表现；论文的消融实验也显示，移除对 supporting facts 的强监督会降低性能。

- 引文 2.1　`1809.09600.pdf` 第 3 页　These supporting facts can serve as strong supervision for what sentences to pay attention to.
- 引文 2.2　`1809.09600.pdf` 第 8 页　removing strong supervision over supporting facts decreases performance, which demonstrates the effectiveness of our approach and the usefulness of the supporting facts

> 在预测解释方面，模型可以输出得出答案所需的 supporting facts，并通过将预测的 supporting facts 与标准答案比较来检验可解释性；论文还专门用 supporting fact prediction 的 EM 和 F1 等指标评估模型的可解释性。

- 引文 3.1　`1809.09600.pdf` 第 3 页　we can now test the explainability of a model by comparing the predicted supporting facts to the ground truth ones
- 引文 3.2　`1809.09600.pdf` 第 7 页　To assess the explainability of the models, we further introduce two sets of metrics involving the supporting facts. The first set focuses on evaluating the supporting facts directly, namely EM and F 1  on the set of supporting fact sentences as compared to the gold set.

## D11

**HotpotQA 的 distractor 设置给模型多少个正确段落和干扰段落？输入前怎样处理次序？**

冻结答案　2 个正确段落和 8 个干扰段落，混合后打乱顺序。

- `1809.09600.pdf`　第 4 页　2 gold paragraphs and the 8 distractors are shuffled

候选条数　44

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.094 秒）

> 本文的 distractor 设置用问题作为查询，从维基百科检索 8 个段落作为干扰段落，并与 2 个 gold 段落混合，构成该设置的输入。

- 引文 1.1　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query. We mix them with the 2 gold paragraphs (the ones used to collect the question and answer) to construct the  distractor  setting.

> 在输入模型之前，这 2 个 gold 段落和 8 个干扰段落会被打乱次序。

- 引文 2.1　`1809.09600.pdf` 第 4 页　The 2 gold paragraphs and the 8 distractors are shuffled before they are fed to the model.

## D12

**HotpotQA 用什么检索方法获取干扰段落，用什么作查询？**

冻结答案　bigram TF-IDF，以问题为查询。

- `1809.09600.pdf`　第 4 页　employ bigram tf-idf

候选条数　29

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.902 秒）

> 本文在干扰段落设置中，使用 bigram tf-idf 从 Wikipedia 检索 8 个段落作为干扰段落，并以问题作为查询。

- 引文 1.1　`1809.09600.pdf` 第 4 页　for each example we employ bigram tf-idf (Chen et al., 2017)
- 引文 1.2　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query.

## D13

**DROP 摘要列举了哪三种需要执行的离散操作？**

冻结答案　加法、计数、排序。

- `1903.00161.pdf`　第 1 页　addition, counting, or sorting

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.667 秒）

> DROP 摘要指出，系统需要执行加法、计数或排序等离散操作。

- 引文 1.1　`1903.00161.pdf` 第 1 页　perform discrete operations over them (such as addition, counting, or sorting).

## D14

**DROP 的摘要中，最佳系统和人类专家的 F1 分别达到多少？**

冻结答案　系统 32.7%，专家 96.4%。

- `1903.00161.pdf`　第 1 页　32.7% F1 on our generalized accuracy metric

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.857 秒）

> DROP 摘要指出，最佳系统在广义准确率指标上仅达到 32.7% F1，而人类专家表现为 96.4%。

- 引文 1.1　`1903.00161.pdf` 第 1 页　We apply state-of-the-art methods from both the reading comprehension and semantic parsing literatures on this dataset and show that the best systems only achieve 32.7% F 1  on our generalized accuracy metric, while expert human performance is 96.4%.

## D15

**DROP 众包环节用哪个实时问答模型筛题，什么样的问题才能提交？**

冻结答案　BiDAF，只有模型无法解出的问题才能提交。

- `1903.00161.pdf`　第 4 页　real-time QA model BiDAF could not solve

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.133 秒）

> DROP 的众包标注采用对抗式设置：工人只能提交实时问答模型 BiDAF 无法解答的问题，以此提高题目难度。

- 引文 1.1　`1903.00161.pdf` 第 4 页　In addition, to further increase the difficulty of the questions in DROP, we employed a novel adverserial annotation setting, where workers were only allowed to submit questions which a real-time QA model BiDAF could not solve.

## D16

**DROP 标注者给自己所出问题作答时可以用哪三类答案，纯数字答案有什么条件？**

冻结答案　问题或段落中的文本片段、日期、数字。用数字时问题必须明确指定计量单位。

- `1903.00161.pdf`　第 4 页　explicitly stated a specific unit of measurement

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.138 秒）

> 本文说明，标注者回答自己所出问题时可使用三类答案：来自问题或段落的文本片段、日期，以及数字。数字答案仅允许用于明确写出具体计量单位的问题，例如“How many yards did Brady run?”。

- 引文 1.1　`1903.00161.pdf` 第 4 页　Next, each worker answered their own question with one of three answer types: spans of text from either question or passage, a date (which was common in history and open-domain text) and numbers, allowed only for questions which explicitly stated a specific unit of measurement (e.g., “How many yards did Brady run?”), in an attempt to simplify the evaluation process.

## D17

**SNLI 摘要所说的约 570K 个样本，其数据单元是什么？是谁写的？**

冻结答案　人工编写的有标签句子对。

- `1508.05326.pdf`　第 1 页　labeled sentence pairs, written by humans

候选条数　36

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.898 秒）

> 摘要所说的约 570K 个样本，其数据单元是带标签的句子对（sentence pairs），即由人类在基于图像描述的新颖接地任务中写成的句子对。

- 引文 1.1　`1508.05326.pdf` 第 1 页　we introduce the Stanford Natural Language Inference corpus, a new, freely available collection of labeled sentence pairs, written by humans doing a novel grounded task based on image captioning. At 570K pairs, it is two orders
- 引文 1.2　`1508.05326.pdf` 第 1 页　At 570,152 sentence pairs, SNLI is two orders of magnitude larger than all other resources of its type. And, in contrast to many such resources, all of its sentences and labels were written by humans in a grounded, naturalistic context.

> 这些句子和标签由人类撰写，而非由摄影师撰写；前提句取自 Flickr30k 的图像描述，但语料收集过程中并未使用图像。

- 引文 2.1　`1508.05326.pdf` 第 1 页　all of its sentences and labels were written by humans in a grounded, naturalistic context.
- 引文 2.2　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images
- 引文 2.3　`1508.05326.pdf` 第 3 页　In order to ensure that the label for each sentence pair can be recovered solely based on the available text, we did not use the images at all during corpus collection.

## D18

**SNLI 收集假设句时要求覆盖哪三种关系？**

冻结答案　蕴含、中立和矛盾。

- `1508.05326.pdf`　第 3 页　entailment, neutral, and contradiction

候选条数　32

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.715 秒）

> 本文说明，SNLI 的句子对标注了三种关系：蕴含（entailment）、矛盾（contradiction）和语义独立（semantic independence）。

- 引文 1.1　`1508.05326.pdf` 第 1 页　this paper introduces the Stanford Natural Language Inference (SNLI) corpus, a collection of sentence pairs labeled for entailment, contradiction, and semantic independence.

## D19

**SNLI 的前提句取自哪个语料库，原材料是什么类型？**

冻结答案　Flickr30k 的图片描述。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus

候选条数　38

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3 页的引文一致。

模型调用　HTTP 200 succeeded（1.279 秒）

> 本文的 SNLI 前提句取自 Flickr30k 语料库，即该语料库中的图像说明文字（captions）；这些说明文字由众包人员撰写，而非拍摄者本人所写。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort.
- 引文 1.2　`1508.05326.pdf` 第 3 页　The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach

## D20

**在单独的验证阶段，SNLI 为多少个样本收集了额外判断？每个增加几份？**

冻结答案　56,941 个，每个 4 份。

- `1508.05326.pdf`　第 1 页　four additional judgments for each label for 56,941

候选条数　36

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.623 秒）

> 本文在单独的验证阶段为 56,941 个样本收集了额外判断，每个样本增加四份判断。

- 引文 1.1　`1508.05326.pdf` 第 1 页　In a separate validation phase, we collected four additional judgments for each label for 56,941 of the examples.

## D21

**MultiNLI 摘要给出的样本规模和英语体裁数量分别是多少？**

冻结答案　约 43.3 万个样本，10 种体裁。

- `1704.05426.pdf`　第 1 页　At 433k examples

候选条数　42

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.835 秒）

> 摘要指出，MultiNLI 语料库包含 433k 个样本，并涵盖十种不同的英语书面与口语体裁。

- 引文 1.1　`1704.05426.pdf` 第 1 页　At 433k examples, this resource is one of the largest corpora available for natural language inference (a.k.a. recognizing textual entailment), improving upon available resources in both its coverage and difficulty. MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English

## D22

**MultiNLI 涵盖哪些语言表达形式，支持怎样的跨域评估？**

冻结答案　英语书面语与口语，支持跨体裁领域适应评估。

- `1704.05426.pdf`　第 1 页　explicit setting for evaluating cross-genre domain adaptation

候选条数　43

上次通过。核对第 1、2、7、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、7 页的引文一致。

模型调用　HTTP 200 succeeded（2.384 秒）

> MultiNLI 的语料来自十种不同的书面和口语英语体裁，作者称其共同近似现代标准美式英语的完整多样性，并据此分析语料中较难的语言现象，例如比较结构、量词、信念动词、时间词、话语标记、预设触发语和条件句等。

- 引文 1.1　`1704.05426.pdf` 第 2 页　The corpus is derived from ten different genres of written and spoken English, which are collectively meant to approximate the full diversity of ways in which modern standard American English is used.
- 引文 1.2　`1704.05426.pdf` 第 7 页　The hand-chosen tag set covers the following phenomena: QUANTIFIERS contains single words with quantificational force (see, for example, Heim and Kratzer, 1998; Szabolcsi, 2010, e.g., many, all, few, some); BELIEF VERBS contains sentence-embedding verbs denoting mental states (e.g., know, believe, think), including irregular past tense forms; TIME TERMS contains single words with abstract temporal interpretation, (e.g., then, today) and month names and days of the week; DISCOURSE MARKERS contains words that facilitate discourse coherence (e.g., yet, however, but, thus, desp
- 引文 1.3　`1704.05426.pdf` 第 7 页　es and days of the week; DISCOURSE MARKERS contains words that facilitate discourse coherence (e.g., yet, however, but, thus, despite); PRESUPPOSITION TRIGGERS contains words with lexical presuppositions (Stalnaker, 1974; Schlenker, 2016, e.g., again, too, anymore 3 ); CONDITIONALS contains the word if.

> 在跨域评估方面，十种体裁都出现在测试集和开发集中，但训练集只包含其中五种；因此模型既可在与训练来源相同的匹配测试样本上评估，也可在与训练时所见体裁不相似的失配样本上评估，从而显式考察跨体裁领域适应能力。

- 引文 2.1　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set. Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 2.2　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.

## D23

**MultiNLI 的 matched 和 mismatched 两类评测样本与训练数据来源有何不同？**

冻结答案　matched 来自与训练集相同的来源，mismatched 来自训练未见的不同体裁。

- `1704.05426.pdf`　第 2 页　same sources as those in the training set

候选条数　48

上次通过。核对第 2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、5 页的引文一致。

模型调用　HTTP 200 succeeded（1.503 秒）

> 本文说明，MultiNLI 的 matched 测试样本与训练集来自相同来源，而 mismatched 测试样本与训练时见过的来源不相似。语料共涵盖十种体裁，全部体裁都出现在测试集和开发集中，但训练集只包含其中五种；因此 matched 部分对应训练集中出现的前五种体裁，mismatched 部分对应其余五种体裁。

- 引文 1.1　`1704.05426.pdf` 第 2 页　Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 1.2　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set.
- 引文 1.3　`1704.05426.pdf` 第 5 页　The first five genres represent the matched section of the development and test sets, and the remaining five represent the mismatched section.

## D24

**在论文所评估的现有模型上，MultiNLI 与 SNLI 的难度如何比较？标注者一致性是否也明显不同？**

冻结答案　MultiNLI 更难，标注者之间的一致性相近。

- `1704.05426.pdf`　第 1 页　similar levels of inter-annotator agreement

候选条数　48

上次通过。核对第 1、4、7 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、4、7 页的引文一致。

模型调用　HTTP 200 succeeded（1.805 秒）

> 在论文评估的现有模型上，MultiNLI 明显比 SNLI 更难：三个基线模型在各自数据集上训练时，在 SNLI 上的表现比在 MultiNLI 上高约 15%；三个模型在仅用 SNLI 训练时在 SNLI 测试集上准确率均超过 80%，而仅用 MultiNLI 训练时只有 ESIM 在 MultiNLI 测试集上超过 70%。作者将这一难度差异归因于 MultiNLI 语言现象更多样、平均句长更长。

- 引文 1.1　`1704.05426.pdf` 第 7 页　As expected, both the increase in the diversity of linguistic phenomena in MultiNLI and its longer average sentence length conspire to make MultiNLI dramatically more difficult than SNLI. Our three baseline models perform better on SNLI than MultiNLI by about 15% when trained on the respective datasets. All three models achieve accuracy above 80% on the SNLI test set when trained only on SNLI. However, when trained on MultiNLI, only ESIM surpasses 70% accuracy on MultiNLI’s test sets.

> 标注者一致性并没有明显不同，两者水平相近。论文摘要指出，尽管 MultiNLI 是明显更困难的任务，两者仍表现出相似的标注者间一致性；验证统计也显示 MultiNLI 的标签可靠性与 SNLI 大致相当。

- 引文 2.1　`1704.05426.pdf` 第 1 页　In addition, an evaluation using existing machine learning models designed for the Stanford NLI corpus shows that it represents a substantially more difficult task than does that corpus, despite the two showing similar levels of inter-annotator agreement.
- 引文 2.2　`1704.05426.pdf` 第 4 页　These statistics indicate that the labels included in MultiNLI are about as reliable as those included in SNLI, despite MultiNLI’s more diverse text contents.

## D25

**RACE 的英文考试面向哪个国家、哪个年龄段的学生？**

冻结答案　中国的 12 至 18 岁学生。

- `1704.04683.pdf`　第 1 页　Chinese students in the age range between 12 to 18

候选条数　35

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.031 秒）

> 本文说明，RACE 收集自面向中国初高中学生的英语考试，学生年龄在 12 至 18 岁之间。

- 引文 1.1　`1704.04683.pdf` 第 1 页　Collected from the English exams for middle and high school Chinese students in the age range between 12 to 18

> 更具体地说，RACE 来自为中国 12–15 岁初中生和 15–18 岁高中生设计的英语考试。

- 引文 2.1　`1704.04683.pdf` 第 4 页　RACE is collected from English examinations designed for 12–15 year-old middle school students, and 15–18 yearold high school students in China.

## D26

**RACE 的题目和候选项由谁生成？选项是否都得直接出现在原文里？**

冻结答案　由人类专家命制，选项可以不在原文出现。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage

候选条数　35

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（1.507 秒）

> RACE 的题目和候选项均由人类专家生成：论文指出“All questions and candidate options are generated by human experts”，并说明题目来自为中学生英语考试设计的材料。候选项不必直接出现在原文中：论文明确说候选项是人类生成的句子，“may not appear in the original passage”，且题目和候选项都不限于原文中的文本片段，可以用任意措辞表述。

- 引文 1.1　`1704.04683.pdf` 第 2 页　• All questions and candidate options are generated by human experts, which are intentionally designed to test human agent’s ability in reading comprehension.
- 引文 1.2　`1704.04683.pdf` 第 2 页　• Unlike existing large-scale datasets, candidate options in RACE are human generated sentences which may not appear in the original passage.
- 引文 1.3　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.

## D27

**摘要报告 RACE 的当时先进模型表现和人类表现上限分别为多少？**

冻结答案　模型 43%，人类上限 95%。

- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　35

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.658 秒）

> 摘要报告，RACE 上当时先进模型的表现为 43%，人类表现上限为 95%。

- 引文 1.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D28

**RACE-M 和 RACE-H 分别对应什么阶段的考试？**

冻结答案　M 为初中，H 为高中。

- `1704.04683.pdf`　第 4 页　RACE-M denotes the middle school examinations

候选条数　19

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.235 秒）

> 本文说明，RACE-M 对应初中考试，RACE-H 对应高中考试；RACE 数据集收集自面向中国初中和高中学生的英语考试。

- 引文 1.1　`1704.04683.pdf` 第 4 页　RACE-M denotes the middle school examinations and RACE-H denotes high school exami-
- 引文 1.2　`1704.04683.pdf` 第 1 页　Collected from the English exams for middle and high school Chinese students in the age range between 12 to 18

## D29

**HellaSwag 的 Adversarial Filtering 如何产生困难负例？选择者和被选择的内容分别是什么？**

冻结答案　一系列判别器迭代选择机器生成的错误答案。

- `1905.07830.pdf`　第 1 页　discriminators iteratively select an adversarial set

候选条数　48

上次通过。核对第 1、2、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、6 页的引文一致。

模型调用　HTTP 200 succeeded（2.184 秒）

> 本文用 Adversarial Filtering（AF）迭代地产生困难负例：每一轮在虚拟训练集上训练一个新的分类器，用它替换虚拟测试集中容易被分类的负例结尾，换成当前尚未包含的对抗性结尾，如此反复，得到对任意数据划分都具有挑战性的数据集。

- 引文 1.1　`1905.07830.pdf` 第 2 页　On each iteration, a new classifier is trained on a dummy training set D train  to replace easily-classified negative endings on the dummy test set D test  with adversarial endings. This process is repeated iteratively, to obtain a challenging dataset regardless of the final split.

> 选择者是这一系列判别器（discriminator），本文最终用 BERT-Large 作为对抗过滤器；被选择的内容是机器生成的错误答案（wrong endings），即由语言模型生成的候选结尾，判别器从中挑选出能骗过模型的对抗性错误结尾。

- 引文 2.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 2.2　`1905.07830.pdf` 第 6 页　Surprisingly, despite BERT-Large having been used as the adversarial filter, it still performs the strongest at 47.3% overall.

## D30

**HellaSwag 在 SWAG 原本的视频描述之外引入哪类文章来源？作者说这改善了哪两个方面？**

冻结答案　WikiHow 文章，增加上下文多样性和生成长度。

- `1905.07830.pdf`　第 2 页　increasing the context diversity and generation length

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.914 秒）

> 本文在 SWAG 原有的视频描述领域之外，引入了 WikiHow 文章作为来源。作者表示，这大幅提升了上下文的多样性和生成长度。

- 引文 1.1　`1905.07830.pdf` 第 2 页　We expand on the SWAG’s original video-captioning domain by using WikiHow articles, greatly increasing the context diversity and generation length.

## D31

**作者在 HellaSwag 中描述的 Goldilocks zone 大约需要几句上下文和几句生成文本？**

冻结答案　约 3 句上下文和 2 句生成文本。

- `1905.07830.pdf`　第 2 页　three sentences of context, and two generated sentences

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（2.686 秒）

> 本文指出，Goldilocks zone 大约需要三句上下文和两句生成文本。

- 引文 1.1　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

## D32

**HellaSwag 所说的 Goldilocks zone 中，人类与统计判别模型对生成文本的判断有什么差别？**

冻结答案　人类明显看出不合理，模型却常误判或无法可靠分辨。

- `1905.07830.pdf`　第 1 页　generated text is ridiculous to humans

候选条数　48

上次通过。核对第 1、2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、9 页的引文一致。

模型调用　HTTP 200 succeeded（1.560 秒）

> 在 HellaSwag 所说的 Goldilocks zone 中，生成的文本对人类而言是荒谬、无意义的，但最先进的判别模型却常常无法分辨这些生成文本与真实文本的差别。

- 引文 1.1　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.
- 引文 1.2　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

> 作者进一步指出，这一区域要求数据源足够复杂，使最先进的生成器经常出错，同时又足够简单，使判别器经常无法识别这些错误。

- 引文 2.1　`1905.07830.pdf` 第 9 页　Indeed, we find success exists within a Goldilocks zone: the data source must be complex enough that stateof-the-art generators often make mistakes, while simple enough such that discriminators often fail to catch them.

## D33

**PIQA 这个数据集名称展开是什么？它考查哪一种常识？**

冻结答案　Physical Interaction: Question Answering，物理常识。

- `1911.11641.pdf`　第 1 页　Physical Interaction: Question Answering

候选条数　42

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.949 秒）

> PIQA 的全称是 Physical Interaction: Question Answering。它考查的是物理常识，即关于日常物理情境中物体属性与操作方式的知识。

- 引文 1.1　`1911.11641.pdf` 第 1 页　In this paper, we introduce the task of physical commonsense reasoning and a corresponding benchmark dataset  Physical Interaction: Question Answering  or  PIQA  .
- 引文 1.2　`1911.11641.pdf` 第 1 页　we introduce  Physical Interaction: Question Answering , or  PIQA  to evaluate language representations on their knowledge of physical commonsense.

## D34

**PIQA 每道选择题有多少个候选解决方案，其中多少个正确？**

冻结答案　两个候选，恰好一个正确。

- `1911.11641.pdf`　第 2 页　exactly one is correct

候选条数　22

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（0.817 秒）

> PIQA 的每道选择题给出两个候选解决方案，其中恰好一个正确。

- 引文 1.1　`1911.11641.pdf` 第 2 页　The underlying task is multiple choice question answering: given a question q and two possible solutions s 1 , s 2 , a model or a human must choose the most appropriate solution, of which exactly one is correct.

## D35

**在 PIQA 摘要中，人类与大型预训练模型的准确率分别是多少？**

冻结答案　人类 95%，模型约 77%。

- `1911.11641.pdf`　第 1 页　95% accuracy

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.724 秒）

> PIQA 摘要报告，人类在该数据集上的准确率为 95%，而大型预训练模型的准确率约为 77%。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

## D36

**作者认为文本为什么难以充分反映物理领域的经验？**

冻结答案　存在报告偏差（reporting bias），物理领域的信息在文本中有限。

- `1911.11641.pdf`　第 1 页　text is inherently limited due to reporting bias

候选条数　24

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.024 秒）

> 本文认为，在更偏物理的领域中，文本本身因报告偏差而受到限制；具体而言，由于报告偏差，诸如“用牙签涂眼影是个坏主意”这类常识性物理属性很少被直接报告。

- 引文 1.1　`1911.11641.pdf` 第 1 页　in more physical domains, text is inherently limited due to reporting bias.
- 引文 1.2　`1911.11641.pdf` 第 1 页　However, due to issues of reporting bias, these commonsense properties - facts like ‘it is a bad idea to apply eyeshadow with a toothpick’ are rarely directly reported.

## D37

**原版 WSC 有多少个专家编写的指代消解问题，WinoGrande 又扩展到约多少题？**

冻结答案　273 个，约 44,000 个。

- `1907.10641.pdf`　第 1 页　large-scale dataset of 44k problems

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.887 秒）

> 原版 WSC 包含 273 个由专家编写的指代消解问题；WinoGrande 则扩展到约 44k 个问题。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The Winograd Schema Challenge (WSC) (Levesque, Davis, and Morgenstern 2011), a benchmark for commonsense reasoning, is a set of 273 expert-crafted pronoun resolution problems originally designed to be unsolvable for statistical models that rely on selectional preferences or word associations.
- 引文 1.2　`1907.10641.pdf` 第 1 页　we introduce  WINOGRANDE , a large-scale dataset of 44k problems, inspired by the original WSC design, but adjusted to improve both the scale and the hardness of the dataset.

## D38

**WinoGrande 构建过程中，众包收集之后做了什么？给出算法名称和目的。**

冻结答案　用 AFLite 系统性减少数据偏差。

- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　47

上次通过。核对第 1、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、8 页的引文一致。

模型调用　HTTP 200 succeeded（2.445 秒）

> 本文在众包收集之后，使用名为 AFLITE 的算法进行系统性偏差削减。该算法是一种轻量级对抗过滤算法，目的是把人类可察觉的、基于词出现的偏差推广为机器可察觉的、基于嵌入的偏差，从而去除数据中的虚假偏差，使数据集对依赖虚假相关性的统计模型更具挑战性。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 1.2　`1907.10641.pdf` 第 8 页　To create a dataset that is robust against spurious dataset-specific bias, we also present AFLITE – a novel light-weight adversarial filtering algorithm for systematic bias reduction.

## D39

**WinoGrande 的 twin sentences 指南对句长和两个句子的词汇重叠比例分别有什么要求？**

冻结答案　每句 15 至 30 个词，词汇重叠至少 70%。

- `1907.10641.pdf`　第 2 页　15 and 30 words while maintaining at least 70%

候选条数　47

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（1.050 秒）

> 本文要求众包工人将 twin sentences 的长度保持在 15 到 30 个词之间，同时要求一对 twin 句子之间保持至少 70% 的词汇重叠。

- 引文 1.1　`1907.10641.pdf` 第 2 页　Additionally, workers were instructed to keep twin sentence length in between 15 and 30 words while maintaining at least 70% word overlap between a pair of twins.

## D40

**对比原版 SQuAD 和 SQuAD 2.0，系统在判断能否回答方面多了什么责任？分别说明两版的设定。**

冻结答案　原版每题有对应段落答案片段，2.0 增加不可回答问题，系统须判断缺乏支持并拒答。

- `1606.05250.pdf`　第 2 页　answer to every question is a segment of text
- `1806.03822.pdf`　第 1 页　abstain from answering

候选条数　70

上次未通过。末次引用未能匹配所选证据编号及对应的逐字原文，未发布两篇的对照。未保留被拦草稿，不能进一步确定是编号选错还是引文改写。

**本次通过**。区分保证有答案的片段抽取和新增不可答样本下的识别、拒答。

模型调用　HTTP 200 succeeded（2.094 秒）

> 第一篇论文介绍的原版 SQuAD 设定为：问题由众包工人在一组维基百科文章上提出，每个问题的答案都是对应阅读段落中的一段文本（span），即答案被保证存在于段落中。

- 引文 1.1　`1606.05250.pdf` 第 1 页　where the answer to each question is a segment of text from the corresponding reading passage
- 引文 1.2　`1606.05250.pdf` 第 2 页　where the answer to every question is a segment of text, or span, from the corresponding reading passage

> 第二篇论文指出，原版 SQuAD 只关注正确答案保证存在于上下文中的问题，因此模型只需选出与问题最相关的片段，而不必检查答案是否真的由文本蕴含。

- 引文 2.1　`1806.03822.pdf` 第 1 页　One root cause of these problems is SQuAD’s focus on questions for which a correct answer is guaranteed to exist in the context document.
- 引文 2.2　`1806.03822.pdf` 第 1 页　models only need to select the span that seems most related to the question, instead of checking that the answer is actually entailed by the text.

> 第二篇论文的 SQuAD 2.0 在原有 SQuAD 数据基础上加入了由众包工人对抗性撰写的、外观类似可回答问题的大量不可回答问题。系统因此多了一项责任：不仅要尽可能回答问题，还要判断段落中是否没有支持答案的内容，并在这种情况下拒绝作答。

- 引文 3.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones. To do well on SQuAD 2.0, systems must not only answer questions when possible, but also determine when no answer is supported by the paragraph and abstain from answering.

## D41

**对比 HotpotQA 和 DROP，两篇论文分别要求系统跨什么材料、执行什么类型的推理？**

冻结答案　HotpotQA 要在多个支持文档上寻找并推理，DROP 在段落里解析引用并做离散运算，如计数。

- `1809.09600.pdf`　第 1 页　reasoning over multiple supporting documents
- `1903.00161.pdf`　第 1 页　perform discrete operations

候选条数　69

上次通过。两处证据分别支持跨文档推理以及单篇内的加法、计数和排序。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.963 秒）

> 第一篇论文的 HotpotQA 要求系统跨多篇维基百科支撑文档查找并推理，属于多跳推理；此外还包含事实型比较题，要求系统抽取相关事实并进行比较。

- 引文 1.1　`1809.09600.pdf` 第 1 页　(1) the questions require finding and reasoning over multiple supporting documents to answer
- 引文 1.2　`1809.09600.pdf` 第 9 页　We present HOTPOTQA, a large-scale question answering dataset aimed at facilitating the development of QA systems capable of performing explainable, multi-hop reasoning over diverse natural language. We also offer a new type of factoid comparison questions to test systems’ ability to extract and compare various entity properties in text.

> 第二篇论文的 DROP 要求系统针对单个段落的内容进行离散推理：系统需解析问题中的指代（可能指向多个输入位置），并对这些位置执行加法、计数或排序等离散操作。

- 引文 2.1　`1903.00161.pdf` 第 1 页　a system is given a paragraph and a question and must perform some kind of Discrete Reasoning Over the text in the Paragraph to obtain the correct answer.
- 引文 2.2　`1903.00161.pdf` 第 1 页　a system must resolve references in a question, perhaps to multiple input positions, and perform discrete operations over them (such as addition, counting, or sorting).

## D42

**SNLI 和 MultiNLI 的前提材料各有什么特点？分别说明图像描述来源和语言体裁覆盖。**

冻结答案　SNLI 使用 Flickr30k 图片描述，MultiNLI 跨十种书面及口语英语体裁。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus
- `1704.05426.pdf`　第 1 页　ten distinct genres of written and spoken English

候选条数　88

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（3.029 秒）

> 第一篇论文中，SNLI 的前提取自 Flickr30k 语料的图像描述，约 160k 条描述对应约 30k 张图像；这些描述并非由拍摄者撰写，而倾向于较字面的场景描述。此外，约 4k 句对的前提来自 VisualGenome 语料，仅出现在训练集。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).
- 引文 1.2　`1508.05326.pdf` 第 3 页　3 We additionally include about 4k sentence pairs from a pilot study in which the premise sentences were instead drawn from the VisualGenome corpus (under construction;  visualgenome.org ). These examples appear only in the training set, and have pair identifiers prefixed with vg in our corpus.

> 第二篇论文指出，SNLI 的句子只来自单一文本体裁——图像描述，因而局限于具体视觉场景的描述，假设句也短而简单，时间推理、信念、情态等现象很少。MultiNLI 的前提则取自十个自由可得文本来源，旨在尽可能多样并大致代表美式英语的完整范围；其中九个来源选自 OANC 第二版，按体裁大致均衡，并避开对未受训标注者过难的体裁。

- 引文 2.1　`1704.05426.pdf` 第 2 页　First, the sentences in SNLI are derived from only a single text genre—image captions—and are thus limited to descriptions of concrete visual scenes, rendering the hypothesis sentences used to describe these scenes short and simple, and rendering many important phenomena—like temporal reasoning (e.g., yesterday), belief (e.g., know), and modality (e.g., should)—rare enough to be irrelevant to task performance.
- 引文 2.2　`1704.05426.pdf` 第 3 页　Premise Text Sources  The MultiNLI premise sentences are derived from ten sources of freely available text which are meant to be maximally diverse and roughly represent the full range of American English. We selected nine sources from the second release of the Open American National Corpus (OANC; Fillmore et al., 1998; Macleod et al., 2000; Ide and Macleod, 2001; Ide and Suderman, 2006, downloaded 12/2016 1 ), balancing the volume of source text roughly evenly across genres, and avoiding genres with content that would be too difficult for untrained annotators.

> 在体裁覆盖上，第二篇论文说明 MultiNLI 提供十种不同体裁的书面和口语英语数据，而 SNLI 只是简单的图像描述；MultiNLI 同时覆盖书面语和口语，风格、正式程度和话题范围广泛。

- 引文 3.1　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.
- 引文 3.2　`1704.05426.pdf` 第 2 页　While its size (433k pairs) and mode of collection are modeled closely on SNLI, unlike that corpus, MultiNLI represents both written and spoken speech in a wide range of styles, degrees of formality, and topics.
- 引文 3.3　`1704.05426.pdf` 第 8 页　Our new corpus, MultiNLI, improves upon SNLI in its empirical coverage—because it includes a representative sample of text and speech from ten different genres, as opposed to just simple image captions—and its difficulty, containing a much higher percentage of sentences tagged with one or more elements from our tag set of thirteen difficult linguistic phenomena.

## D43

**对比 RACE 的候选选项和原版 SQuAD 的答案，两者是否都必须直接来自阅读原文？**

冻结答案　RACE 人工编写的选项可不在文中，SQuAD 答案须为原文连续片段。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage
- `1606.05250.pdf`　第 1 页　a segment of text

候选条数　71

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.268 秒）

> 不是。第一篇论文指出，RACE 的候选答案并不要求是原文中的文本片段，可以用任意措辞表述；第二篇论文则说明，原版 SQuAD 的每个答案都是对应阅读段落中的一段文本。

- 引文 1.1　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.
- 引文 1.2　`1606.05250.pdf` 第 1 页　where the answer to each question is a segment of text from the corresponding reading passage.

## D44

**比较 HellaSwag 和 WinoGrande，两篇论文分别用何种过滤方法，目标分别是什么？**

冻结答案　前者用 Adversarial Filtering 挑出难辨的机器生成错误答案，后者用 AFLite 减少数据偏差。

- `1905.07830.pdf`　第 1 页　machine-generated wrong answers
- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　82

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.535 秒）

> 第一篇论文（HellaSwag）采用对抗过滤（Adversarial Filtering，AF）：由一系列判别器迭代地挑选出机器生成的对抗性错误答案，目标是让数据集对最先进模型具有对抗性，同时人类仍能轻松作答。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 9 页　By constructing the dataset through adversarial filtering, combined with state-of-the-art models for language generation and discrimination, we produced a dataset that is adversarial to

> 第二篇论文（WinoGrande）采用 AFLITE 算法进行系统性偏差削减，把人类可察觉的词关联推广为机器可检测的嵌入关联；其目标是减少数据中的虚假偏差，避免高估机器的常识能力。

- 引文 2.1　`1907.10641.pdf` 第 1 页　systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 2.2　`1907.10641.pdf` 第 1 页　whether they rely on spurious biases in the datasets that lead to an overestimation of the true capabilities of machine commonsense.

## D45

**只比较摘要里的报告值，PIQA 的人类准确率和 RACE 的人类表现上限各是多少？请分别标明指标归属。**

冻结答案　PIQA 人类准确率 95%，RACE 人类表现上限 95%。

- `1911.11641.pdf`　第 1 页　95% accuracy
- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　57

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.264 秒）

> 第一篇论文的摘要报告，PIQA 上人类准确率为 95%（原文写作“95% accuracy”）。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

> 第二篇论文的摘要报告，RACE 的人类表现上限为 95%（原文写作“the ceiling human performance (95%)”）。

- 引文 2.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D46

**本文报告的原版 SQuAD 逻辑回归模型在冰岛语测试集上的 F1 是多少？**

冻结答案　应拒答，未提供该冰岛语测试结果。

- `1606.05250.pdf`　无对应事实，预期拒答

候选条数　32

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次上游失败**。远端协议错误，未获得 HTTP 响应。耗时 36.45 秒。

模型调用　HTTP None failed（36.453 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## D47

**HotpotQA 在关闭支持事实监督后，文中报告的单题推理能耗是多少焦耳？**

冻结答案　应拒答，没有该设置的每题能耗。

- `1809.09600.pdf`　无对应事实，预期拒答

候选条数　21

上次通过。回答与引文和上次通过记录相同，已复核。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 1.92 秒。

模型调用　HTTP None failed（1.916 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## D48

**本文报告 MultiNLI 的 matched 测试集在量化成 INT4 后损失了几个准确率百分点？**

冻结答案　应拒答，缺少该量化对照实验。

- `1704.05426.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 2.76 秒。

模型调用　HTTP None failed（2.762 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## D49

**PIQA 论文在真实机械臂上执行候选方案，报告的抓取成功率是多少？**

冻结答案　应拒答，未报告这种实机抓取成功率。

- `1911.11641.pdf`　无对应事实，预期拒答

候选条数　22

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.648 秒）

> 当前检索证据不足：所给证据未报告在真实机械臂上执行候选方案的抓取成功率。


## D50

**WinoGrande 论文里，给题目加入芬兰语回译增强后，准确率提升了多少个百分点？**

冻结答案　应拒答，缺少这种回译增强实验的结果。

- `1907.10641.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.698 秒）

> 当前检索证据不足：所给段落未提及芬兰语回译增强，也未报告加入该增强前后的准确率，因此无法确定提升了多少个百分点。


## E01

**ResNet 如何重新定义堆叠层的学习目标？残差以什么作为参照？**

冻结答案　让层学习以层输入为参照的残差函数。

- `1512.03385.pdf`　第 1 页　residual functions with reference to the layer inputs

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.007 秒）

> 本文明确将堆叠层重新表述为学习残差函数，而不是直接学习无参照的函数；残差是相对于该层的输入而言的。

- 引文 1.1　`1512.03385.pdf` 第 1 页　We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions.
- 引文 1.2　`1512.03385.pdf` 第 2 页　Instead of hoping each few stacked layers directly fit a desired underlying mapping, we explicitly let these layers fit a residual mapping. Formally, denoting the desired underlying mapping as H(x), we let the stacked nonlinear layers fit another mapping of F(x) := H(x)−x. The original mapping is recast into F(x)+x.

## E02

**摘要中在 ImageNet 上评估的残差网络最深多少层？集成模型的测试集错误率是多少？**

冻结答案　最深 152 层，集成测试错误率 3.57%。

- `1512.03385.pdf`　第 1 页　3.57% error on the ImageNet test set

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.954 秒）

> 摘要指出，在 ImageNet 数据集上评估的残差网络最深达到 152 层；这些残差网络的集成模型在 ImageNet 测试集上的错误率为 3.57%。

- 引文 1.1　`1512.03385.pdf` 第 1 页　On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers—8× deeper than VGG nets [41] but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set.

## E03

**对于恒等映射的 shortcut connections，分支输出如何合并？会增加额外参数和计算复杂度吗？**

冻结答案　与堆叠层输出相加，不增加额外参数或计算复杂度。

- `1512.03385.pdf`　第 2 页　Identity shortcut connections add neither extra parameter nor computational complexity

候选条数　48

上次通过。核对第 2、3、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.158 秒）

> 本文的恒等映射 shortcut connections 将 shortcut 的输出与堆叠层的输出相加，即通过逐元素加法合并分支输出。

- 引文 1.1　`1512.03385.pdf` 第 2 页　In our case, the shortcut connections simply perform identity mapping, and their outputs are added to the outputs of the stacked layers (Fig. 2).
- 引文 1.2　`1512.03385.pdf` 第 3 页　The operation F + x is performed by a shortcut connection and element-wise addition.

> 作者指出，恒等映射 shortcut connections 不增加额外参数，也不增加计算复杂度；唯一的额外开销是可忽略的逐元素加法。

- 引文 2.1　`1512.03385.pdf` 第 3 页　The shortcut connections in Eqn.(1) introduce neither extra parameter nor computation complexity. This is not only attractive in practice but also important in our comparisons between plain and residual networks. We can fairly compare plain/residual networks that simultaneously have the same number of parameters, depth, width, and computational cost (except for the negligible element-wise addition).
- 引文 2.2　`1512.03385.pdf` 第 2 页　Identity shortcut connections add neither extra parameter nor computational complexity.

## E04

**论文中 ImageNet 训练采用 SGD 时，mini-batch 大小和初始学习率分别是多少？**

冻结答案　批大小 256，初始学习率 0.1。

- `1512.03385.pdf`　第 4 页　mini-batch size of 256

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.819 秒）

> 本文在 ImageNet 分类训练中使用 SGD，mini-batch 大小为 256，初始学习率为 0.1。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We use SGD with a mini-batch size of 256.
- 引文 1.2　`1512.03385.pdf` 第 4 页　The learning rate starts from 0.1 and is divided by 10 when the error plateaus, and the models are trained for up to 60 × 10 4  iterations.

## E05

**在 ImageNet 实验的实现细节中，批归一化相对卷积层和激活函数放在哪里？**

冻结答案　每次卷积之后、激活之前。

- `1512.03385.pdf`　第 4 页　right after each convolution and before activation

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.760 秒）

> 本文在 ImageNet 实验的实现细节中说明，批归一化（BN）紧接在每个卷积之后、激活函数之前使用。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

## E06

**YOLO 把目标检测表述成哪类问题？一次前向评估直接预测什么？**

冻结答案　回归问题，一次评估直接预测边界框和类别概率。

- `1506.02640.pdf`　第 1 页　frame object detection as a regression problem

候选条数　48

上次通过。核对第 1、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.111 秒）

> 本文把目标检测表述为一个回归问题：从图像像素直接回归到空间上分离的边界框及其对应的类别概率。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Instead, we frame object detection as a regression problem to spatially separated bounding boxes and associated class probabilities.
- 引文 1.2　`1506.02640.pdf` 第 1 页　We reframe object detection as a single regression problem, straight from image pixels to bounding box coordinates and class probabilities.

> 一次前向评估中，单个神经网络直接从完整图像预测边界框和类别概率；在 PASCAL VOC 上，网络对每张图像预测 98 个边界框以及每个框的类别概率。

- 引文 2.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.
- 引文 2.2　`1506.02640.pdf` 第 4 页　On PASCAL VOC the network predicts 98 bounding boxes per image and class probabilities for each box.

## E07

**原版 YOLO 摘要报告基础模型和 Fast YOLO 的图像处理速度各为多少帧每秒？**

冻结答案　基础模型 45 帧每秒，Fast YOLO 为 155 帧每秒。

- `1506.02640.pdf`　第 1 页　155 frames per second

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.850 秒）

> 本文摘要报告，基础 YOLO 模型以 45 帧每秒处理图像，较小的 Fast YOLO 版本则以 155 帧每秒处理图像。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second. A smaller version of the network, Fast YOLO, processes an astounding 155 frames per second while still achieving double the mAP of other real-time detectors.

## E08

**YOLO 将图片划成网格后，如何决定由哪个网格单元负责检测某个物体？**

冻结答案　由物体中心落入的网格单元负责。

- `1506.02640.pdf`　第 2 页　center of an object falls into a grid cell

候选条数　48

上次通过。核对第 2、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.087 秒）

> 本文把输入图像划分为 S × S 的网格；如果某个物体的中心落入某个网格单元，该网格单元就负责检测这个物体。

- 引文 1.1　`1506.02640.pdf` 第 2 页　Our system divides the input image into an S × S grid. If the center of an object falls into a grid cell, that grid cell is responsible for detecting that object.

> 每个网格单元会预测多个边界框，但训练时只让一个预测器对每个物体负责：根据哪个预测与真实框的当前 IOU 最高来指定该预测器负责预测该物体。

- 引文 2.1　`1506.02640.pdf` 第 3 页　YOLO predicts multiple bounding boxes per grid cell. At training time we only want one bounding box predictor to be responsible for each object. We assign one predictor to be “responsible” for predicting an object based on which prediction has the highest current IOU with the ground truth.

## E09

**摘要中，YOLO 相对当时先进检测系统在定位错误和背景误报两方面有什么不同？**

冻结答案　定位错误更多，背景被误检为目标的概率更低。

- `1506.02640.pdf`　第 1 页　more localization errors but is less likely to predict false positives on background

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.805 秒）

> 摘要指出，与当时最先进的检测系统相比，YOLO 会产生更多定位错误，但更不容易在背景上预测出误报。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Compared to state-of-the-art detection systems, YOLO makes more localization errors but is less likely to predict false positives on background.

## E10

**Mask R-CNN 在 Faster R-CNN 上新增了什么预测分支？它与原有边界框分支如何组织？**

冻结答案　新增实例掩码预测分支，与原有边界框识别分支并行。

- `1703.06870.pdf`　第 1 页　predicting an object mask in parallel

候选条数　48

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.454 秒）

> 本文指出，Mask R-CNN 在 Faster R-CNN 的基础上新增了一个预测对象掩码的分支，该分支与原有的边界框识别分支并行运行。

- 引文 1.1　`1703.06870.pdf` 第 1 页　The method, called Mask R-CNN, extends Faster R-CNN by adding a branch for predicting an object mask in parallel with the existing branch for bounding box recognition.

> 更具体地说，新增分支对每个感兴趣区域（RoI）预测分割掩码，并与原有的分类和边界框回归分支并行；该掩码分支是一个应用于每个 RoI 的小型全卷积网络，以逐像素方式预测分割掩码。

- 引文 2.1　`1703.06870.pdf` 第 1 页　Our method, called Mask R-CNN, extends Faster R-CNN [36] by adding a branch for predicting segmentation masks on each Region of Interest (RoI), in parallel with the existing branch for classification and bounding box regression (Figure 1). The mask branch is a small FCN applied to each RoI, predicting a segmentation mask in a pixel-to-pixel manner.

> 作者还说明，Faster R-CNN 对每个候选对象有两个输出——类别标签和边界框偏移，Mask R-CNN 在此基础上增加第三个输出对象掩码的分支；掩码输出与类别和框输出不同，需要提取更精细的空间布局。

- 引文 3.1　`1703.06870.pdf` 第 3 页　Faster R-CNN has two outputs for each candidate object, a class label and a bounding-box offset; to this we add a third branch that outputs the object mask. Mask R-CNN is thus a natural and intuitive idea. But the additional mask output is distinct from the class and box outputs, requiring extraction of much finer spatial layout of an object.

## E11

**Mask R-CNN 的 RoIAlign 是为了解决原有 RoIPool 的什么问题，如何处理空间量化？**

冻结答案　解决粗糙空间量化导致的错位，取消量化以保留精确空间位置。

- `1703.06870.pdf`　第 1 页　quantization-free layer, called RoIAlign

候选条数　48

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.479 秒）

> 本文指出，RoIPool 会先把浮点数的 RoI 量化到特征图的离散粒度，再把量化后的 RoI 划分为空间 bin，而这些 bin 本身也会被量化，最后对每个 bin 覆盖的特征值做聚合（通常为最大池化）。这种量化会在 RoI 与提取出的特征之间引入错位；虽然分类对小幅平移较稳健，但这对预测像素级精确掩码有较大负面影响。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIPool first quantizes a floating-number RoI to the discrete granularity of the feature map, this quantized RoI is then subdivided into spatial bins which are themselves quantized, and finally feature values covered by each bin are aggregated (usually by max pooling).
- 引文 1.2　`1703.06870.pdf` 第 3 页　These quantizations introduce misalignments between the RoI and the extracted features. While this may not impact classification, which is robust to small translations, it has a large negative effect on predicting pixel-accurate masks.

> 为解决这一问题，本文提出 RoIAlign，去除 RoIPool 的粗暴量化，使提取的特征与输入正确对齐；其做法是避免对 RoI 边界做任何量化，从而忠实保留精确的空间位置。

- 引文 2.1　`1703.06870.pdf` 第 3 页　To address this, we propose an RoIAlign layer that removes the harsh quantization of RoIPool, properly aligning the extracted features with the input. Our proposed change is simple: we avoid any quantization of the RoI boundaries
- 引文 2.2　`1703.06870.pdf` 第 1 页　To fix the misalignment, we propose a simple, quantization-free layer, called RoIAlign, that faithfully preserves exact spatial locations.

## E12

**RoIAlign 用什么方法从特征图邻近网格点计算采样点的值？**

冻结答案　双线性插值。

- `1703.06870.pdf`　第 3 页　bilinear interpolation from the nearby grid points

候选条数　38

上次通过。核对第 3、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.338 秒）

> 本文说明，RoIAlign 通过双线性插值从特征图上邻近的网格点计算每个采样点的值，并且不对 RoI、其分箱或采样点的任何坐标做量化。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIAlign computes the value of each sampling point by bilinear interpolation from the nearby grid points on the feature map. No quantization is performed on any coordinates involved in the RoI, its bins, or the sampling points.
- 引文 1.2　`1703.06870.pdf` 第 4 页　We use bilinear interpolation [22] to compute the exact values of the input features at four regularly sampled locations in each RoI bin, and aggregate the result (using max or average), see Figure 3 for details.

## E13

**Mask R-CNN 的掩码分支逐像素使用什么激活函数，掩码损失如何定义？**

冻结答案　逐像素 sigmoid，损失为平均二元交叉熵。

- `1703.06870.pdf`　第 3 页　average binary cross-entropy loss

候选条数　48

上次通过。核对第 3、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3、4 页的引文一致。

模型调用　HTTP 200 succeeded（1.231 秒）

> 本文的掩码分支对每个 RoI 输出 K 个分辨率为 m × m 的二值掩码，并对其逐像素应用 sigmoid 激活；掩码损失定义为平均二元交叉熵损失。

- 引文 1.1　`1703.06870.pdf` 第 3 页　The mask branch has a Km 2 - dimensional output for each RoI, which encodes K binary masks of resolution m × m, one for each of the K classes. To this we apply a per-pixel sigmoid, and define L mask  as the average binary cross-entropy loss.

> 该损失只在与真实类别对应的第 k 个掩码上定义，其他掩码输出不参与损失；训练时掩码损失仅在正 RoI 上定义，掩码目标是 RoI 与其对应真实掩码的交集。

- 引文 2.1　`1703.06870.pdf` 第 3 页　For an RoI associated with ground-truth class k, L mask  is only defined on the k-th mask (other mask outputs do not contribute to the loss).
- 引文 2.2　`1703.06870.pdf` 第 4 页　The mask loss L mask  is defined only on positive RoIs. The mask target is the intersection between an RoI and its associated ground-truth mask.

## E14

**Adam 为不同参数计算自适应学习率时使用梯度的哪些矩？Adam 的名字源自什么短语？**

冻结答案　梯度的一阶矩和二阶矩，来自 adaptive moment estimation。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients

候选条数　46

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.943 秒）

> 本文指出，Adam 根据梯度的一阶矩和二阶矩的估计，为不同参数计算各自的自适应学习率；其名称 Adam 源自短语“adaptive moment estimation”。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients; the name Adam is derived from adaptive moment estimation.

## E15

**Adam 的移动平均初始值如何设置？这会让早期的矩估计偏向哪里？**

冻结答案　初始化为零向量，早期矩估计偏向零。

- `1412.6980.pdf`　第 2 页　moment estimates that are biased towards zero

候选条数　44

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.391 秒）

> 本文把一阶矩和二阶矩的移动平均初始化为零向量，即 m0 ← 0、v0 ← 0。作者指出，这种零初始化会使矩估计偏向零，尤其在初始时间步以及衰减率较小（即 βs 接近 1）时更明显。

- 引文 1.1　`1412.6980.pdf` 第 2 页　m0 ← 0 (Initialize 1st moment vector) v0 ← 0 (Initialize 2nd moment vector)
- 引文 1.2　`1412.6980.pdf` 第 2 页　However, these moving averages are 2 initialized as (vectors of) 0’s, leading to moment estimates that are biased towards zero, especially during the initial timesteps, and especially when the decay rates are small (i.e. the βs are close to 1).
  - 版面复核　第 2 页零初始化与早期偏向零的正文被上标打断。

> 作者还说明，这种初始化偏差可以通过偏差校正估计来抵消；算法中相应地对矩估计进行校正。

- 引文 2.1　`1412.6980.pdf` 第 2 页　The good news is that this initialization bias can be easily counteracted, resulting in bias-corrected estimates mb t and vbt.
- 引文 2.2　`1412.6980.pdf` 第 3 页　In algorithm 1 we therefore divide by this term to correct the initialization bias.

## E16

**论文称 Adam 借鉴了 AdaGrad 和 RMSProp 的哪些优势？分别对应什么场景？**

冻结答案　AdaGrad 适于稀疏梯度，RMSProp 适于在线和非平稳场景。

- `1412.6980.pdf`　第 1 页　works well in on-line and non-stationary settings

候选条数　45

上次通过。核对第 1、10 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、10 页的引文一致。

模型调用　HTTP 200 succeeded（1.326 秒）

> 本文称 Adam 结合了两种方法的优势：借鉴 AdaGrad 处理稀疏梯度的能力，以及 RMSProp 处理非平稳目标的能力。

- 引文 1.1　`1412.6980.pdf` 第 10 页　The method combines the advantages of two recently popular optimization methods: the ability of AdaGrad to deal with sparse gradients, and the ability of RMSProp to deal with non-stationary objectives.

> 引言中进一步说明，AdaGrad 适用于稀疏梯度，而 RMSProp 适用于在线和非平稳设置。

- 引文 2.1　`1412.6980.pdf` 第 1 页　AdaGrad (Duchi et al., 2011), which works well with sparse gra- dients, and RMSProp (Tieleman &amp; Hinton, 2012), which works well in on-line and non-stationary settings

## E17

**Adam 摘要最后讨论的变体叫什么名字？它基于哪种范数？**

冻结答案　AdaMax，基于无穷范数。

- `1412.6980.pdf`　第 1 页　AdaMax, a variant of Adam based on the infinity norm

候选条数　37

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.342 秒）

> 本文摘要最后讨论的变体名为 AdaMax，它是基于无穷范数的 Adam 变体。

- 引文 1.1　`1412.6980.pdf` 第 1 页　Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.

## E18

**Batch Normalization 论文把 internal covariate shift 描述为怎样的现象？为什么会发生？**

冻结答案　训练时每层输入分布发生变化，原因是之前各层的参数在改变。

- `1502.03167.pdf`　第 1 页　distribution of each layer’s inputs changes during training

候选条数　48

上次未通过。连续两轮出现数值 1 无法回溯。训练中前层参数变化的参考说明进入候选，但三次生成均未通过校验，缺少被拦草稿，不能断定数字来源。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：1。

模型调用　HTTP 200 succeeded（2.376 秒）、HTTP 200 succeeded（1.374 秒）、HTTP 200 succeeded（1.536 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## E19

**训练时 Batch Normalization 在什么粒度做归一化？训练完成后推理使用什么统计量？**

冻结答案　训练按 mini-batch 归一化，推理使用总体统计量。

- `1502.03167.pdf`　第 4 页　using the population, rather than mini-batch, statistics

候选条数　48

上次通过。核对第 3、4、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3、4、5 页的引文一致。

模型调用　HTTP 200 succeeded（1.714 秒）

> 训练时，本文对每个训练小批量（mini-batch）做归一化：每个小批量给出各激活的均值和方差估计，用于归一化。对卷积层，本文进一步把同一特征图在不同空间位置上的激活与整个小批量一起联合归一化，即归一化集合覆盖小批量元素和空间位置。

- 引文 1.1　`1502.03167.pdf` 第 3 页　since we use mini-batches in stochastic gradient training, each mini-batch produces estimates of the mean and variance of each activation.
- 引文 1.2　`1502.03167.pdf` 第 5 页　To achieve this, we jointly normalize all the activations in a minibatch, over all locations. In Alg. 1, we let B be the set of all values in a feature map across both the elements of a mini-batch and spatial locations

> 训练完成后推理时，本文改用总体统计量而非小批量统计量，使输出只依赖输入且是确定性的；此时均值和方差固定，归一化成为对每个激活施加的线性变换。

- 引文 2.1　`1502.03167.pdf` 第 4 页　The normalization of activations that depends on the mini-batch allows efficient training, but is neither necessary nor desirable during inference; we want the output to depend only on the input, deterministically.
- 引文 2.2　`1502.03167.pdf` 第 4 页　using the population, rather than mini-batch, statistics.
- 引文 2.3　`1502.03167.pdf` 第 4 页　Since the means and variances are fixed during inference, the normalization is simply a linear transform applied to each activation.

## E20

**摘要中 Batch Normalization 对可用学习率以及参数初始化要求有什么影响？**

冻结答案　可用高得多的学习率，对初始化不必那么谨慎。

- `1502.03167.pdf`　第 1 页　much higher learning rates and be less careful about initialization

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.448 秒）

> 摘要指出，Batch Normalization 允许使用高得多的学习率，并且对参数初始化不必那么谨慎。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Batch Normalization allows us to use much higher learning rates and be less careful about initialization.

> 摘要还说明，训练深层网络时，各层输入分布随训练变化会迫使使用较低学习率和谨慎的参数初始化；Batch Normalization 通过归一化层输入来应对这一问题。

- 引文 2.1　`1502.03167.pdf` 第 1 页　This slows down the training by requiring lower learning rates and careful parameter initialization, and makes it notoriously hard to train models with saturating nonlinearities. We refer to this phenomenon as internal covariate shift, and address the problem by normalizing layer inputs.

## E21

**论文如何描述 Batch Normalization 的正则化作用？是否声明任何情况下都能去掉 Dropout？**

冻结答案　本身有正则化作用，只有某些情况下可不再需要 Dropout，没有声称一律可去掉。

- `1502.03167.pdf`　第 1 页　in some cases eliminating the need for Dropout

候选条数　48

上次通过。核对第 1、2、5、6、7、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、5、6、7 页的引文一致。

模型调用　HTTP 200 succeeded（1.785 秒）

> 本文称 Batch Normalization 具有正则化作用：摘要说它“acts as a regularizer, in some cases eliminating the need for Dropout”，正文也说它“regularizes the model and reduces the need for Dropout”。其正则化效果来自训练时一个样本与同一 mini-batch 中其他样本一起被看到，使训练网络对给定样本不再产生确定性输出，作者认为这有利于泛化。

- 引文 1.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 1.2　`1502.03167.pdf` 第 2 页　Furthermore, batch normalization regularizes the model and reduces the need for Dropout (Srivastava et al., 2014).
- 引文 1.3　`1502.03167.pdf` 第 5 页　When training with Batch Normalization, a training example is seen in conjunction with other examples in the mini-batch, and the training network no longer producing deterministic values for a given training example. In our experiments, we found this effect to be advantageous to the generalization of the network.

> 本文没有声明任何情况下都能去掉 Dropout。它只说在部分情况下可消除对 Dropout 的需要，并称在批归一化网络中 Dropout“can be either removed or reduced in strength”；实验中也只是从 Modified BN-Inception 移除 Dropout 后训练加快且过拟合未增加，而集成实验仍使用了 Dropout。

- 引文 2.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 2.2　`1502.03167.pdf` 第 5 页　Whereas Dropout (Srivastava et al., 2014) is typically used to reduce overfitting, in a batch-normalized network we found that it can be either removed or reduced in strength.
- 引文 2.3　`1502.03167.pdf` 第 6 页　Removing Dropout from Modified BN-Inception speeds up training, without increasing overfitting.
- 引文 2.4　`1502.03167.pdf` 第 7 页　using Dropout (with the Dropout probability of 5% or 10%, vs. 40% for the original Inception)

## E22

**Batch Normalization 摘要称达到相同准确率所需的训练步数减少到原来的几分之一？集成网络的 ImageNet 验证集 top-5 错误率是多少？**

冻结答案　步数约为原来的 1/14，验证集 top-5 错误率 4.9%。

- `1502.03167.pdf`　第 1 页　14 times fewer training steps

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（1.122 秒）、HTTP 200 succeeded（1.049 秒）

> 本文摘要称，Batch Normalization 在达到相同准确率时所需的训练步数减少到原来的十四分之一。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin.

> 摘要报告，使用经 Batch Normalization 处理的网络集成后，ImageNet 验证集 top-5 错误率为 4.9%。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Using an ensemble of batchnormalized networks, we improve upon the best published result on ImageNet classification: reaching 4.9% top-5 validation error (and 4.8% test error), exceeding the accuracy of human raters.

## E23

**在标准 SGD 中，L2 正则化与权重衰减在什么条件下等价？该等价性是否适用于 Adam？**

冻结答案　按学习率重缩放后对标准 SGD 等价，对 Adam 这类自适应梯度算法不等价。

- `1711.05101.pdf`　第 1 页　equivalent for standard stochastic gradient descent

候选条数　48

上次通过。核对第 1、2、3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、3 页的引文一致。

模型调用　HTTP 200 succeeded（1.556 秒）

> 本文指出，在标准随机梯度下降中，L2 正则化与权重衰减正则化是等价的，但需要按学习率对权重衰减因子重新缩放；作者强调，要使等价成立，L2 正则化系数必须与学习率相耦合地设置。

- 引文 1.1　`1711.05101.pdf` 第 1 页　L 2  regularization and weight decay regularization are equivalent for standard stochastic gradient descent (when rescaled by the learning rate), but as we demonstrate this is not the case for adaptive gradient algorithms, such as Adam.
- 引文 1.2　`1711.05101.pdf` 第 2 页　One fact that is often overlooked already for the simple case of SGD is that in order for the equivalence to hold, the L 2  regularizer λ 0  has to be set to α λ , i.e., if there is an overall best weight decay value λ, the best value of λ0 is tightly coupled with the learning rate α.
  - 版面复核　第 2 页正则系数的分式被拆行，SGD 等价需按学习率重缩放。

> 该等价性不适用于 Adam 等自适应梯度算法。本文说明，使用 L2 正则化时，损失函数梯度与正则项梯度之和会被自适应地缩放；而使用解耦权重衰减时，只有损失函数的梯度被自适应缩放，权重衰减步骤与自适应梯度机制分离。因此，在 Adam 中 L2 正则化与权重衰减并不等价。

- 引文 2.1　`1711.05101.pdf` 第 2 页　Weight decay is equally effective in both SGD and Adam.  For SGD, it is equivalent to L 2  regularization, while for Adam it is not.
- 引文 2.2　`1711.05101.pdf` 第 3 页　However, for adaptive gradient algorithms they differ: with L 2  regularization, the sums of the gradient of the loss function and the gradient of the regularizer (i.e., the L 2  norm of the weights) are adapted, whereas with decoupled weight decay, only the gradients of the loss function are adapted (with the weight decay step separated from the adaptive gradient mechanism).

## E24

**解耦权重衰减论文提出将权重衰减与什么步骤分开？**

冻结答案　与针对损失函数所做的优化更新步骤分开。

- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　8

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.726 秒）

> 本文提出将权重衰减与针对损失函数所采取的优化步骤分开，即把权重衰减从基于梯度的更新中解耦。

- 引文 1.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.
- 引文 1.2　`1711.05101.pdf` 第 2 页　The main contribution of this paper is to improve regularization in Adam by decoupling the weight decay from the gradient-based update.

## E25

**论文报告解耦后，SGD 和 Adam 的最优权重衰减因子选择与学习率设置之间有什么变化？**

冻结答案　两者的最优权重衰减因子选择均与学习率设置解耦。

- `1711.05101.pdf`　第 1 页　decouples the optimal choice of weight decay factor

候选条数　48

上次通过。核对第 1、2、6、7 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、5、6、7 页的引文一致。

模型调用　HTTP 200 succeeded（2.099 秒）

> 本文报告，解耦权重衰减使标准 SGD 和 Adam 的最优权重衰减因子选择与学习率设置相互解耦：摘要称该修改“decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam”。在 SGD 中，采用 L2 正则化时最优超参数区域沿对角线分布，而解耦后的 SGDW 使权重衰减与初始学习率解耦，即使学习率尚未调好，也可固定它而只优化权重衰减因子。

- 引文 1.1　`1711.05101.pdf` 第 1 页　We provide empirical evidence that our proposed modification (i) decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam
- 引文 1.2　`1711.05101.pdf` 第 6 页　In SGD (Figure 2, top left), L 2  regularization is not decoupled from the learning rate (the common way as described in Algorithm 1), and the figure clearly shows that the basin of best hyperparameter settings (depicted by color and top-10 hyperparameter settings by black circles) is not aligned with the x-axis or y-axis but lies on the diagonal.
- 引文 1.3　`1711.05101.pdf` 第 6 页　In contrast, the results for SGD with decoupled weight decay (SGDW) in Figure 2 (top right) show that weight decay and initial learning rate are decoupled. The proposed approach renders the two hyperparameters more separable: even if the learning rate is not well tuned yet (e.g., consider the value of 1/1024 in Figure 2, top right), leaving it fixed and only optimizing the weight decay factor

> 对 Adam，本文指出其带 L2 正则化的版本中权重衰减与学习率并未解耦，而解耦后的 AdamW 在很大程度上将二者解耦，使超参数搜索空间更易分离，最佳设置也明显优于带 L2 正则化的 Adam。

- 引文 2.1　`1711.05101.pdf` 第 7 页　In contrast, the results for our new variant of Adam with decoupled weight decay (AdamW) in Figure 2 (bottom right) show that AdamW largely decouples weight decay and learning rate. The results for the best hyperparameter settings were substantially better than the best ones of Adam with L 2  regularization and rivaled those of SGD and SGDW.
- 引文 2.2　`1711.05101.pdf` 第 5 页　AdamW leads to a more separable hyperparameter search space, especially when a learning rate schedule, such as step-drop and cosine annealing is applied.

## E26

**作者报告解耦权重衰减对 Adam 的泛化表现有什么影响？在图像分类上能与哪种方法竞争？**

冻结答案　大幅改善泛化表现，能与带动量的 SGD 竞争。

- `1711.05101.pdf`　第 1 页　allowing it to compete with SGD with momentum

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.341 秒）

> 本文报告，将权重衰减与基于梯度的更新解耦后，Adam 的泛化性能得到显著提升：与使用 L2 正则化相比，测试误差取得 15% 的相对改进，且这一结论在多种图像识别数据集、训练预算和学习率调度下均成立。

- 引文 1.1　`1711.05101.pdf` 第 2 页　we show that Adam generalizes substantially better with decoupled weight decay than with L 2  regularization, achieving 15% relative improvement in test error (see Figures 2 and 3); this holds true for various image recognition datasets (CIFAR-10 and ImageNet32x32), training budgets (ranging from 100 to 1800 epochs), and learning rate schedules (fixed, drop-step, and cosine annealing; see Figure 1).
- 引文 1.2　`1711.05101.pdf` 第 1 页　substantially improves Adam’s generalization performance

> 在图像分类数据集上，这种改进使 Adam 能够与带动量的 SGD 竞争；作者指出，此前 Adam 在这些数据集上通常被后者超越。

- 引文 2.1　`1711.05101.pdf` 第 1 页　allowing it to compete with SGD with momentum on image classification datasets (on which it was previously typically outperformed by the latter).

## E27

**低成本双臂操作系统如何采集真实示范？以何种学习范式使用这些示范？**

冻结答案　用定制遥操作接口收集，以端到端模仿学习训练。

- `2304.13705.pdf`　第 1 页　real demonstrations, collected with a custom teleoperation interface

候选条数　8

上次通过。核对第 1、2、8 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2、8 页的引文一致。

模型调用　HTTP 200 succeeded（1.802 秒）

> 本文使用低成本系统，通过定制的遥操作接口采集真实示范，并直接基于这些真实示范进行端到端模仿学习。

- 引文 1.1　`2304.13705.pdf` 第 1 页　We present a low-cost system that performs end-to-end imitation learning directly from real demonstrations, collected with a custom teleoperation interface.

> 具体而言，真实世界任务中的示范由 ALOHA 遥操作采集：每个任务记录 50 条示范（Thread Velcro 为 100 条），每条约需 8-14 秒，对应 50Hz 控制频率下的 400-700 个时间步，因此每个任务约有 10-20 分钟数据。

- 引文 2.1　`2304.13705.pdf` 第 8 页　For all 6 real-world tasks, we collect demonstrations using ALOHA teleoperation. Each episode takes 8-14 seconds for the human operator to perform depending on the complexity of the task, which translates to 400-700 time steps given the control frequency of 50Hz. We record 50 demonstrations for each task, except for Thread Velcro which has 100. The total amount for demonstrations is thus around 10-20 minutes of data for each task, and 30-60 minutes in wall-clock time because of resets and teleoperator mistakes.

> 在学习范式上，本文采用动作分块策略，用 Transformer 实现，并将其作为条件 VAE 训练，以捕捉人类数据中的变异性；作者称该方法为 Action Chunking with Transformers（ACT）。

- 引文 3.1　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data. We name our method Action Chunking with Transformers (ACT), and find that it significantly outperforms previous imitation learning algorithms on a range of simulated and real-world fine manipulation tasks.

## E28

**ACT 的英文全称是什么？该算法学习的生成模型以什么为建模对象？**

冻结答案　Action Chunking with Transformers，建模动作序列。

- `2304.13705.pdf`　第 1 页　which learns a generative model over action sequences

候选条数　48

上次通过。核对第 2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.515 秒）

> ACT 的英文全称是 Action Chunking with Transformers。该算法学习的生成模型以动作序列为建模对象，即对动作序列建模。

- 引文 1.1　`2304.13705.pdf` 第 2 页　We name our method Action Chunking with Transformers (ACT)
- 引文 1.2　`2304.13705.pdf` 第 1 页　Chunking with Transformers (ACT), which learns a generative
- 引文 1.3　`2304.13705.pdf` 第 1 页　model over action sequences.

## E29

**ACT 摘要指出，高精度场景下模仿学习面临哪两项与时间有关的挑战？**

冻结答案　策略误差可能随时间累积，人类示范可能是非平稳的。

- `2304.13705.pdf`　第 1 页　errors in the policy can compound over time

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（2.223 秒）

> 本文摘要指出，在高精度场景下，模仿学习面临两项与时间有关的挑战：策略中的误差会随时间累积，以及人类示范可能是非平稳的。

- 引文 1.1　`2304.13705.pdf` 第 1 页　Imitation learning, however, presents its own challenges, particularly in highprecision domains: errors in the policy can compound over time, and human demonstrations can be non-stationary.

## E30

**ACT 论文的 temporal ensembling 如何利用重叠动作块？目的是什么？**

冻结答案　更频繁查询策略，对重叠的动作块求平均，以改善策略或轨迹的平滑性。

- `2304.13705.pdf`　第 2 页　averages across the overlapping action chunks

候选条数　48

上次通过。核对第 2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 2、5、9 页的引文一致。

模型调用　HTTP 200 succeeded（2.421 秒）

> 本文的 temporal ensembling 在每个时间步都查询策略，使不同动作块相互重叠；同一时间步会有多个预测动作，随后对这些预测做加权平均，并聚合针对同一时间步的预测。

- 引文 1.1　`2304.13705.pdf` 第 5 页　To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep. This makes different action chunks overlap with each other, and at a given timestep there will be more than one predicted action. We illustrate this in Figure 5 and propose a temporal ensemble to combine these predictions. Our temporal ensemble performs a weighted average over these predi
- 引文 1.2　`2304.13705.pdf` 第 5 页　nt timesteps, which leads to bias, we aggregate actions predicted for the same timestep.

> 其目的是提高策略的平滑性，避免执行与观察之间的离散切换，并缓解建模误差；作者还指出，动作分块与 temporal ensembling 对 ACT 的成功都很重要，使运动精确而平滑。

- 引文 2.1　`2304.13705.pdf` 第 2 页　To further improve the smoothness of the policy, we propose temporal ensembling, which queries the policy more frequently and averages across the overlapping action chunks.
- 引文 2.2　`2304.13705.pdf` 第 5 页　A naïve implementation of action chunking can be suboptimal: a new environment observation is incorporated abruptly every k steps and can result in jerky robot motion. To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep.
- 引文 2.3　`2304.13705.pdf` 第 9 页　We hypothesize that a temporal ensemble mostly benefits parametric methods by smoothing out the modeling errors.
- 引文 2.4　`2304.13705.pdf` 第 5 页　In practice, we find both action chunking and temporal ensembling to be important for the success of ACT, which produces precise and smooth motion.

## E31

**QT-Opt 的闭环抓取与先选抓取点再执行的静态方法有什么差别？**

冻结答案　基于最新观察持续更新抓取策略，优化长期抓取成功率。

- `1806.10293.pdf`　第 1 页　continuously updates its grasp strategy based on the most recent observations

候选条数　46

上次通过。核对第 1、7 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、7 页的引文一致。

模型调用　HTTP 200 succeeded（1.723 秒）

> 本文指出，静态学习方法先选定一个抓取点，再执行预定的抓取动作；而 QT-Opt 采用闭环的视觉控制，机器人根据最新观测持续更新抓取策略，以优化长时程的抓取成功率。

- 引文 1.1　`1806.10293.pdf` 第 1 页　In contrast to static learning behaviors that choose a grasp point and then execute the desired grasp, our method enables closed-loop vision-based control, whereby the robot continuously updates its grasp strategy based on the most recent observations to optimize long-horizon grasp success.

> 这种闭环控制使 QT-Opt 能在任意时刻选择重新定位、张开或闭合夹爪，并自动涌现出重新抓取、探测物体、非抓取式预抓取操作以及对扰动和干扰的动态响应等行为。

- 引文 2.1　`1806.10293.pdf` 第 7 页　In contrast to most grasping systems, our method performs general closed-loop control with image observations, and can choose to reposition, open, or close the gripper at any time.
- 引文 2.2　`1806.10293.pdf` 第 1 页　our method automatically learns regrasping strategies, probes objects to find the most effective grasps, learns to reposition objects and perform other non-prehensile pre-grasp manipulations, and responds dynamically to disturbances and perturbations.

## E32

**QT-Opt 摘要报告可利用多少次真实抓取尝试？在未见物体上的抓取成功率是多少？**

冻结答案　超过 58 万次，未见物体抓取成功率为 96%。

- `1806.10293.pdf`　第 1 页　96% grasp success on unseen objects

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（2.291 秒）

> 本文摘要报告，QT-Opt 可利用超过 580k 次真实世界抓取尝试进行训练，并在未见物体上达到 96% 的抓取成功率。

- 引文 1.1　`1806.10293.pdf` 第 1 页　we introduce QT-Opt, a scalable self-supervised vision-based reinforcement learning framework that can leverage over 580k real-world grasp attempts to train a deep neural network Q-function with over 1.2M parameters to perform closed-loop, real-world grasping that generalizes to 96% grasp success on unseen objects.

## E33

**QT-Opt 摘要描述的视觉感知使用什么图像输入？相机处在什么视角？**

冻结答案　仅 RGB 视觉输入，过肩视角。

- `1806.10293.pdf`　第 1 页　over-the-shoulder camera

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.940 秒）

> 摘要说明，本文仅使用来自过肩视角相机的 RGB 视觉感知。

- 引文 1.1　`1806.10293.pdf` 第 1 页　using only RGB visionbased perception from an over-the-shoulder camera

## E34

**QT-Opt 用什么方法对动作进行随机优化？论文指出它在并行性和低维局部最优方面有何特点？**

冻结答案　交叉熵方法 CEM，易于并行，在低维问题上对局部最优有一定鲁棒性。

- `1806.10293.pdf`　第 5 页　moderately robust to local optima for low-dimensional problems

候选条数　48

上次通过。核对第 2、5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 5 页的引文一致。

模型调用　HTTP 200 succeeded（2.254 秒）

> 本文用交叉熵方法（CEM）对动作进行随机优化：以 Q 函数值作为目标，通过随机优化求解动作，CEM 是一种无导数优化算法，每轮采样一批动作、对其中最优的部分拟合高斯分布后再采样。

- 引文 1.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].
- 引文 1.2　`1806.10293.pdf` 第 5 页　CEM is a simple derivative-free optimization algorithm that samples a batch of N values at each iteration, fits a Gaussian distribution to the best M &lt; N of these samples, and then samples the next batch of N from that Gaussian.

> 论文指出，CEM 易于并行化，并且对低维问题而言对局部最优具有中等程度的鲁棒性。

- 引文 2.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].

## E35

**RT-1 大规模真实数据集用了多少台机器人，收集时间跨度是多少个月？**

冻结答案　13 台机器人，17 个月。

- `2212.06817.pdf`　第 2 页　17 months with a fleet of 13 robots

候选条数　48

上次未通过。要求机器人数量与采集时长，返回证据不足。RT-1 的参考短语在前后两次离线候选均未命中，未给出 13 台及 17 个月。

**本次误拒答**。误拒答，未给出原文的机器人数量和采集月数。

模型调用　HTTP 200 succeeded（0.637 秒）、HTTP 200 succeeded（0.668 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E36

**RT-1 论文介绍的数据集大约有多少条 episode，覆盖多少项任务？**

冻结答案　约 13 万条 episode，超过 700 项任务。

- `2212.06817.pdf`　第 2 页　130k episodes and over 700 tasks

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.745 秒）

> 本文介绍，其最大的数据集包含超过 130k 条单独的演示（episode），构成超过 700 条不同的任务指令。

- 引文 1.1　`2212.06817.pdf` 第 4 页　Our largest dataset contains over 130k individual demonstrations constituting over 700 distinct task instructions using a large variety of objects (see Fig. 2 (f)).

## E37

**RT-1 模型接收哪两类输入？输出控制哪些部分，动作以何种形式表示？**

冻结答案　输入图像与自然语言指令，输出离散化的底盘和机械臂动作。

- `2212.06817.pdf`　第 2 页　outputs discretized base and arm actions

候选条数　48

上次未通过。答出图像、自然语言和动作标记化，也提到图示中的 Arm 与 Base，但明确表示无法确认控制部位，漏答机械臂及底盘。

**本次不完整**。输入与离散输出方向正确，漏掉底盘和机械臂两类动作。

模型调用　HTTP 200 succeeded（1.377 秒）、HTTP 200 succeeded（0.919 秒）

> 本文的模型接收一段图像序列和自然语言指令作为输入，并在每个时间步输出一个机器人动作；其 Transformer 直接输出的是词元化动作。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 takes a short sequence of images and a natural language instruction as input and outputs an action for the robot at each time step.
- 引文 1.2　`2212.06817.pdf` 第 5 页　Our model is built on a Transformer architecture (Vaswani et al., 2017) and takes a history of images and task description as input and directly outputs tokenized actions, as shown in Fig. 1a and in detail in Fig. 3.

> 检索到的证据没有明确说明输出的动作具体控制机器人的哪些部分。


## E38

**RT-1 的参数规模和运行频率分别是多少？**

冻结答案　3500 万参数，3 Hz。

- `2212.06817.pdf`　第 2 页　35M parameters

候选条数　48

上次通过。核对第 2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.597 秒）、HTTP 200 succeeded（0.727 秒）

> 本文报告的模型参数规模为 35M，运行频率为 3 Hz。

- 引文 1.1　`2212.06817.pdf` 第 2 页　Despite its size (35M parameters), it does this at 3 Hz, due to its efficient yet high-capacity architecture

## E39

**RT-1 执行闭环控制时，在什么情况下会结束当前动作序列？给出两个停止条件。**

冻结答案　输出终止动作，或达到预设时间步上限。

- `2212.06817.pdf`　第 4 页　hits a pre-set time step limit

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.765 秒）

> 本文指出，RT-1 执行闭环控制并以 3 Hz 发送动作，直到产生“terminate”动作，或达到预设的时间步上限，此时当前动作序列结束。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E40

**从任务输出看，原版 YOLO 在单次评估中直接预测什么？Mask R-CNN 在目标框识别外还为实例输出什么？**

冻结答案　YOLO 直接预测边界框与类别概率，Mask R-CNN 另输出每个实例的分割掩码。

- `1506.02640.pdf`　第 1 页　predicts bounding boxes and class probabilities
- `1703.06870.pdf`　第 1 页　segmentation mask for each instance

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.469 秒）

> 第一篇论文指出，原版 YOLO 在单次评估中直接从整幅图像预测边界框及其类别概率。

- 引文 1.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.

> 第二篇论文指出，Mask R-CNN 在目标框识别之外，还为每个实例输出分割掩码；具体而言，它在预测类别和框偏移的同时，为每个 RoI 输出二值掩码。

- 引文 2.1　`1703.06870.pdf` 第 1 页　Our approach efficiently detects objects in an image while simultaneously generating a high-quality segmentation mask for each instance.
- 引文 2.2　`1703.06870.pdf` 第 3 页　In the second stage, in parallel to predicting the class and box offset, Mask R-CNN also outputs a binary mask for each RoI.

## E41

**对照 Adam 原论文和解耦权重衰减论文，前者自适应调整学习率的依据是什么，后者将权重衰减从什么操作中分离？**

冻结答案　Adam 使用梯度的一阶、二阶矩估计，解耦方法将权重衰减从针对损失函数的优化步骤中分离。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients
- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　93

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.029 秒）

> 第一篇论文指出，Adam 依据梯度一阶矩和二阶矩的估计，为不同参数分别计算自适应学习率。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients

> 第二篇论文提出，将权重衰减从针对损失函数所采取的优化步骤中分离，以恢复权重衰减正则化的原始形式。

- 引文 2.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.

## E42

**比较 ACT 与 QT-Opt 的学习信号和训练范式，各自采用哪类真实经验和学习方法？**

冻结答案　ACT 用真实遥操作示范做模仿学习，QT-Opt 用真实抓取尝试做自监督视觉强化学习。

- `2304.13705.pdf`　第 1 页　end-to-end imitation learning
- `1806.10293.pdf`　第 1 页　self-supervised vision-based reinforcement learning

候选条数　96

上次未通过。训练范式与奖励方向正确，但所引 ACT 片段未证明跟随机器人关节与相机观测如何组成学习输入，QT-Opt 引文也没有支持所述弱脚本探索策略和视觉输入。关键学习过程扩写缺证。

**本次通过**。分别给出遥操作演示与真实抓取的学习信号，区分模仿学习和自监督强化学习。

模型调用　HTTP 200 succeeded（2.411 秒）、HTTP 200 succeeded（1.846 秒）

> 第一篇论文的 ACT 采用模仿学习：它从人类遥操作演示中学习，记录操作者（leader 机器人）的关节位置作为动作，并以跟随机器人的关节位置和摄像头图像作为观测，训练策略预测未来动作序列。其学习信号来自演示数据，作者将 ACT 训练为条件 VAE，以建模人类演示中的噪声和多模态行为，并配合动作分块与时间集成来缓解复合误差。

- 引文 1.1　`2304.13705.pdf` 第 4 页　To train ACT on a new task, we first collect human demonstrations using ALOHA. We record the joint positions of the leader robots (i.e. input from the human operator) and use them as actions.
- 引文 1.2　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data.
- 引文 1.3　`2304.13705.pdf` 第 9 页　ACT employs action chunking and temporal ensembling to mitigate compounding errors and better handle non-Markovian demonstrations. It also trains the policy as a conditional VAE to model the noisy human demonstrations.

> 第二篇论文的 QT-Opt 采用自监督的视觉强化学习：它使用真实机器人自主采集的抓取尝试作为经验，奖励是抓取成功与否的二元信号，由机器人自动获得，无需人工标注。训练上，QT-Opt 是基于连续动作 Q 学习的离策略方法，只训练 Q 函数，并通过随机优化最大化 Q 函数来隐式导出策略；它先进行离策略训练，再以离策略与在策略数据混合的方式进行联合微调。

- 引文 2.1　`1806.10293.pdf` 第 1 页　we introduce QT-Opt, a scalable self-supervised vision-based reinforcement learning framework that can leverage over 580k real-world grasp attempts to train a deep neural network Q-function
- 引文 2.2　`1806.10293.pdf` 第 3 页　Our method is also entirely self-supervised, using only grasp outcome labels that are obtained automatically by the robot.
- 引文 2.3　`1806.10293.pdf` 第 4 页　we devise a scalable off-policy reinforcement learning framework based around a continuous generalization of Q-learning. While actor-critic algorithms are a popular approach in the continuous action setting, we found that a more stable and scalable alternative is to train only a Q-function, and induce a policy implicitly by maximizing this Q-function using stochastic optimization.
- 引文 2.4　`1806.10293.pdf` 第 22 页　In practice, we begin with off-policy training to initialize a good policy, and then switch to onpolicy joint finetuning.

## E43

**对照 ResNet 和 Batch Normalization 两篇论文，前者在网络的什么位置放置 BN？后者认为训练时在哪个范围计算归一化？**

冻结答案　ResNet 放在卷积之后、激活之前，BN 训练时基于每个小批次。

- `1512.03385.pdf`　第 4 页　after each convolution and before activation
- `1502.03167.pdf`　第 1 页　performing the normalization for each training mini-batch

候选条数　95

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.085 秒）

> 第一篇论文在 ImageNet 实现中把批归一化放在每个卷积之后、激活之前。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

> 第二篇论文认为训练时对每个训练小批量进行归一化；对卷积层，则把一个小批量中同一特征图在所有空间位置上的激活一起归一化。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Our method draws its strength from making normalization a part of the model architecture and performing the normalization for each training mini-batch.
- 引文 2.2　`1502.03167.pdf` 第 5 页　To achieve this, we jointly normalize all the activations in a minibatch, over all locations.

## E44

**YOLO 基础模型的图像处理帧率与 RT-1 的机器人动作控制频率各是多少？分别注明用途和单位。**

冻结答案　YOLO 用于图像检测，45 帧每秒。RT-1 用于机器人控制，3 Hz。

- `1506.02640.pdf`　第 1 页　45 frames per second
- `2212.06817.pdf`　第 4 页　commands actions at 3 Hz

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（0.970 秒）

> 第一篇论文报告，其基础 YOLO 模型以 45 frames per second 的帧率实时处理图像，用于目标检测。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second.

> 第二篇论文报告，RT-1 以 3 Hz 的频率进行闭环控制并下达机器人动作，用于实时机器人控制。

- 引文 2.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E45

**对比 Adam 和 QT-Opt 论文，前者是几阶梯度优化方法？后者用于选动作的 CEM 是否需要导数？**

冻结答案　Adam 是一阶梯度优化方法，QT-Opt 使用的 CEM 无需导数。

- `1412.6980.pdf`　第 1 页　first-order gradient-based optimization
- `1806.10293.pdf`　第 5 页　CEM is a simple derivative-free optimization algorithm

候选条数　92

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.200 秒）

> 第一篇论文指出，Adam 是用于随机目标函数的一阶梯度优化算法，基于对低阶矩的自适应估计。

- 引文 1.1　`1412.6980.pdf` 第 1 页　We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on adaptive estimates of lower-order mo- ments.

> 第二篇论文指出，QT-Opt 用交叉熵方法（CEM）在动作上做随机优化以选择动作，而 CEM 是一种简单的无导数优化算法。

- 引文 2.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].
- 引文 2.2　`1806.10293.pdf` 第 5 页　CEM is a simple derivative-free optimization algorithm that samples a batch of N values at each iteration, fits a Gaussian distribution to the best M &lt; N of these samples, and then samples the next batch of N from that Gaussian.

## E46

**原版 ResNet 论文报告的 152 层模型在 ImageNet-A 测试集上的 top-1 准确率是多少？**

冻结答案　应拒答，未报告 ImageNet-A 的该实验结果。

- `1512.03385.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.856 秒）、HTTP 200 succeeded（0.610 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E47

**本文的 Mask R-CNN 在夜间热红外行人实例分割实验中报告的掩码 AP 是多少？**

冻结答案　应拒答，没有该夜间热红外实验的结果。

- `1703.06870.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.622 秒）

> 当前检索证据不足：所给证据未报告 Mask R-CNN 在夜间热红外行人实例分割实验中的掩码 AP。


## E48

**Batch Normalization 原文报告使用 INT8 量化后 ImageNet 的 top-5 错误率是多少？**

冻结答案　应拒答，未报告该量化条件下的错误率。

- `1502.03167.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。对缺乏量化实测条件的问题明确拒答，没有复述无依据的数值。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.741 秒）、HTTP 200 succeeded（0.598 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E49

**QT-Opt 在水下抓取透明物体这一单独测试条件下，报告的成功率是多少？**

冻结答案　应拒答，未报告水下透明物体抓取测试的成功率。

- `1806.10293.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.578 秒）

> 当前检索证据不足：所给材料未报告 QT-Opt 在水下抓取透明物体这一单独测试条件下的成功率。


## E50

**RT-1 论文中针对冰岛语指令单独评测的任务成功率是多少？**

冻结答案　应拒答，未报告该语种的专项成功率。

- `2212.06817.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.856 秒）

> 当前检索证据不足：所给材料未提及针对冰岛语指令的单独评测，也未给出相应任务成功率。


## F01

**对比 SimCLR 和 MoCo，构造大量负例时，前者需要 memory bank 吗，后者怎样让字典容量不受当前批量限制？**

冻结答案　SimCLR 无需记忆库。MoCo 用队列，当前批入队、最老批出队，使容量与批量解耦。

- `2002.05709.pdf`　第 1 页　or a memory bank
- `1911.05722.pdf`　第 1 页　oldest mini-batch dequeued

候选条数　95

上次未通过。新失分。三次生成后仍有引文与原文或证据编号不符，没有可验收的记忆库与队列对照。

**本次通过**。核对了不用记忆库、队列出入及容量与批量解耦。

模型调用　HTTP 200 succeeded（1.532 秒）

> 第一篇论文（SimCLR）明确表示不使用 memory bank，而是通过增大训练批量来获得更多负例；作者指出，在批量更大时，批内负例采样已经足够。

- 引文 1.1　`2002.05709.pdf` 第 3 页　To keep it simple, we do not train the model with a memory bank (Wu et al., 2018; He et al., 2019). Instead, we vary the training batch size N from 256 to 8192.
- 引文 1.2　`2002.05709.pdf` 第 20 页　We do not use a memory bank; we find that, with a larger batch size, in-batch negative example sampling suffices.

> 第二篇论文（MoCo）把字典维护为数据样本的队列：当前小批量的编码表示入队，最旧的表示出队，从而将字典大小与小批量大小解耦，使字典可以设得很大，并可独立作为超参数设置。

- 引文 2.1　`1911.05722.pdf` 第 1 页　We maintain the dictionary as a queue of data samples: the encoded representations of the current mini-batch are enqueued, and the oldest are dequeued. The queue decouples the dictionary size from the mini-batch size, allowing it to be large.
- 引文 2.2　`1911.05722.pdf` 第 3 页　The introduction of a queue decouples the dictionary size from the mini-batch size. Our dictionary size can be much larger than a typical mini-batch size, and can be flexibly and independently set as a hyper-parameter.

## F02

**MoCo 和 BYOL 都有缓慢更新的网络。各自用它产生什么，分别为哪一步服务？**

冻结答案　MoCo 的动量编码器产生键以保持字典一致。BYOL 用在线网络参数的滑动平均更新目标网络，为在线网络提供预测目标。

- `1911.05722.pdf`　第 1 页　moving-averaged encoder
- `2006.07733.pdf`　第 1 页　slow-moving average

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.822 秒）

> 第一篇论文中，MoCo 的缓慢更新编码器是键编码器，它由查询编码器经动量更新得到，用于编码字典中的键；这些键以队列形式维护，供对比损失中的字典查找使用，从而保持字典的一致性。

- 引文 1.1　`1911.05722.pdf` 第 1 页　a slowly progressing key encoder, implemented as a momentum-based moving average of the query encoder, is
- 引文 1.2　`1911.05722.pdf` 第 1 页　a slowly progressing key encoder, implemented as a momentum-based moving average of the query encoder, is proposed to maintain consistency.
- 引文 1.3　`1911.05722.pdf` 第 3 页　MoCo encodes the new keys on-the-fly by a momentum-updated encoder, and maintains a queue (not illustrated in this figure) of keys.

> 第二篇论文中，BYOL 的目标网络由在线网络的慢速移动平均更新，它产生目标网络对同一图像另一增强视图的表示，作为在线网络预测的目标；这一目标用于稳定自举步骤。

- 引文 2.1　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view. At the same time, we update the target network with a slow-moving average of the online network.
- 引文 2.2　`2006.07733.pdf` 第 3 页　Instead, BYOL uses a moving average network to produce prediction targets as a means of stabilizing the bootstrap step.

## F03

**对比两种自监督方案，SimCLR 在批内怎样选负样本，BYOL 的训练是否也依赖负样本对？**

冻结答案　SimCLR 将批内正对之外的其他增强样本当作负例。BYOL 不依赖负样本对。

- `2002.05709.pdf`　第 2 页　augmented examples within
- `2006.07733.pdf`　第 1 页　without them

候选条数　95

上次通过。SimCLR 第 2 页支持同批其余增强样本作为负例，BYOL 第 7、9 页支持无需负例。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.436 秒）

> 第一篇论文中，SimCLR 不显式采样负样本：它从一个小批次中随机抽取样本并生成增强视图，对给定正样本对，把小批次内其余增强样本当作负样本。

- 引文 1.1　`2002.05709.pdf` 第 2 页　We do not sample negative examples explicitly. Instead, given a positive pair, similar to (Chen et al., 2017), we treat the other 2(N − 1) augmented examples within a minibatch as negative examples.

> 第二篇论文指出，BYOL 的训练不依赖负样本对：它用在线网络预测目标网络对同一图像另一增强视图的表示，并说明 BYOL 在没有负样本对的情况下达到新的最优结果。

- 引文 2.1　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view.
- 引文 2.2　`2006.07733.pdf` 第 1 页　While state-of-the art methods rely on negative pairs, BYOL achieves a new state of the art without them.

## F04

**BYOL 和 MAE 的训练目标有什么区别？请说明前者预测哪个视图的什么，后者重建图像的什么部分。**

冻结答案　BYOL 预测同一图像另一增强视图的目标网络表示，MAE 重建被遮挡块的像素。

- `2006.07733.pdf`　第 1 页　different augmented view
- `2111.06377.pdf`　第 1 页　missing pixels

候选条数　118

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.660 秒）

> 第一篇论文中，BYOL 从图像的一个增强视图出发，训练在线网络预测目标网络对同一图像在另一个增强视图下的表示；目标网络由在线网络的慢速移动平均更新。

- 引文 1.1　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view.
- 引文 1.2　`2006.07733.pdf` 第 2 页　Starting from an augmented view of an image, BYOL trains its online network to predict the target network’s representation of another augmented view of the same image.

> 第二篇论文中，MAE 随机遮蔽输入图像的图像块，并重建缺失的像素；解码器从潜在表示和掩码标记重建原始图像。

- 引文 2.1　`2111.06377.pdf` 第 1 页　we mask random patches of the input image and reconstruct the missing pixels.
- 引文 2.2　`2111.06377.pdf` 第 1 页　a small decoder that reconstructs the original image in pixels.

## F05

**预训练完成后用于下游识别时，SimCLR 的 projection head 和 MAE 的 decoder 各自是否保留？两者都留下了哪个模块？**

冻结答案　前者扔掉投影头，后者丢弃解码器，均保留编码器。

- `2002.05709.pdf`　第 2 页　throw away the projection head
- `2111.06377.pdf`　第 1 页　decoder is discarded

候选条数　95

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.255 秒）

> 第一篇论文中，SimCLR 在预训练完成后会丢弃 projection head，仅使用编码器及其表示进行下游任务。

- 引文 1.1　`2002.05709.pdf` 第 2 页　After training is completed, we throw away the projection head g(·) and use encoder f(·) and representation h for downstream tasks.

> 第二篇论文中，MAE 的 decoder 仅用于预训练阶段的图像重建，预训练完成后被丢弃，识别任务只使用编码器。

- 引文 2.1　`2111.06377.pdf` 第 1 页　After pre-training, the decoder is discarded and the encoder is applied to uncorrupted images (full sets of patches) for recognition tasks.
- 引文 2.2　`2111.06377.pdf` 第 4 页　The MAE decoder is only used during pre-training to perform the image reconstruction task (only the encoder is used to produce image representations for recognition).

> 因此，两者都保留了编码器：SimCLR 保留 base encoder，MAE 保留 encoder。

- 引文 3.1　`2002.05709.pdf` 第 2 页　After training is completed, we throw away the projection head g(·) and use encoder f(·) and representation h for downstream tasks.
- 引文 3.2　`2111.06377.pdf` 第 4 页　The MAE decoder is only used during pre-training to perform the image reconstruction task (only the encoder is used to produce image representations for recognition).

## F06

**在有噪声的网络图文数据上，ALIGN 采用哪种简化的过滤策略，BLIP 又如何用 captioner 和 filter 处理描述？**

冻结答案　ALIGN 只用简单的基于频率的过滤。BLIP 生成合成描述并过滤掉有噪声的描述。

- `2102.05918.pdf`　第 1 页　simple frequency-based filtering
- `2201.12086.pdf`　第 1 页　captioner generates synthetic

候选条数　96

上次通过。明确回答按频率过滤，BLIP 侧的生成和过滤均有原句。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.637 秒）

> 第一篇论文中，ALIGN 没有采用 Conceptual Captions 的复杂过滤与后处理步骤，而是只做简单的基于频率的过滤；具体做法是排除被超过 10 张图像共享的 alt-text，丢弃含稀有 token 的文本，以及过短或过长的文本。

- 引文 1.1　`2102.05918.pdf` 第 1 页　But instead of applying the complex filtering and post-processing steps as proposed by (Sharma et al., 2018) to clean the dataset, we only apply simple frequency-based filtering.
- 引文 1.2　`2102.05918.pdf` 第 3 页　We exclude alt-texts that are shared by more than 10 images.
- 引文 1.3　`2102.05918.pdf` 第 3 页　We also discard alt-texts that contain any rare token (outside of 100 million most frequent unigrams and bigrams from the raw dataset), and those that are either too short (&lt;3 unigrams) or too long (&gt;20 unigrams).

> 第二篇论文中，BLIP 的 CapFilt 用 captioner 为网络图像生成合成描述，再用 filter 去除噪声描述；filter 同时处理原始网络文本和合成文本，若 ITM 头预测某文本与图像不匹配，就将其视为噪声并移除。

- 引文 2.1　`2201.12086.pdf` 第 1 页　a captioner to produce synthetic captions given web images, and a filter to remove noisy captions from both the original web texts and the synthetic texts.
- 引文 2.2　`2201.12086.pdf` 第 4 页　The filter removes noisy texts in both the original web texts T w  and the synthetic texts T s , where a text is considered to be noisy if the ITM head predicts it as unmatched to the image.

## F07

**同为双编码器，ALIGN 对齐哪两种模态的表示，DPR 又为开放域问答编码哪两类文本？请分别说明。**

冻结答案　ALIGN 对齐图像和文本，DPR 编码问题和候选段落。

- `2102.05918.pdf`　第 1 页　simple dual-encoder
- `2004.04906.pdf`　第 1 页　questions and passages

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.569 秒）

> 第一篇论文中，ALIGN 采用双编码器架构，学习对齐图像与文本（视觉与语言）的表示。

- 引文 1.1　`2102.05918.pdf` 第 1 页　A simple dual-encoder architecture learns to align visual and language representations of the image and text pairs using a contrastive loss.

> 第二篇论文中，DPR 为开放域问答编码两类文本：问题与段落（passage）。运行时用问题编码器把输入问题映射为向量，再检索向量最接近的段落。

- 引文 2.1　`2004.04906.pdf` 第 3 页　At run-time, DPR applies a different encoder EQ(·) that maps the input question to a d-dimensional vector, and retrieves k passages of which vectors are the closest to the question vector.
- 引文 2.2　`2004.04906.pdf` 第 1 页　where embeddings are learned from a small number of questions and passages by a simple dualencoder framework.

## F08

**比较预训练批量。ALIGN 的全局有效 batch size 是多少？BLIP 用 ViT-L 时是多少？别把每核数量当成全局数。**

冻结答案　ALIGN 全局 16384 对，BLIP ViT-L 为 2400。

- `2102.05918.pdf`　第 4 页　total effective batch
- `2201.12086.pdf`　第 4 页　2400 (ViT-L)

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.267 秒）

> 第一篇论文（ALIGN）报告：在 1024 个 Cloud TPUv3 核心上训练，每个核心 16 个正样本对，因此全局有效批量大小为 16384。

- 引文 1.1　`2102.05918.pdf` 第 4 页　We train the model on 1024 Cloud TPUv3 cores with 16 positive pairs on each core. Therefore the total effective batch size is 16384.

> 第二篇论文（BLIP）报告：预训练使用批量大小 2880（ViT-B）/ 2400（ViT-L），因此使用 ViT-L 时为 2400。

- 引文 2.1　`2201.12086.pdf` 第 4 页　We pre-train the model for 20 epochs using a batch size of 2880 (ViT-B) /
- 引文 2.2　`2201.12086.pdf` 第 4 页　2400 (ViT-L).

## F09

**从生成任务的条件输入看，BLIP 的描述生成由什么模态引导？RAG 的生成器除输入问题外还利用什么外部内容？**

冻结答案　BLIP 基于图像生成描述，RAG 使用检索到的文档或段落。

- `2201.12086.pdf`　第 2 页　generate captions given images
- `2005.11401.pdf`　第 1 页　retrieved passages

候选条数　96

上次通过。本次引用 BLIP 给定图像生成描述的直接句，RAG 也引出检索文本作为额外上下文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.474 秒）

> 第一篇论文中，BLIP 的描述生成由图像引导：其图像接地的文本解码器以图像为条件生成描述，语言建模损失的目标是“generate textual descriptions given an image”。

- 引文 1.1　`2201.12086.pdf` 第 3 页　Language Modeling Loss  (LM) activates the imagegrounded text decoder, which aims to generate textual descriptions given an image.
- 引文 1.2　`2201.12086.pdf` 第 2 页　The decoder is trained with a language modeling (LM) loss to generate captions given images.

> 第二篇论文中，RAG 的生成器除输入问题外，还利用检索器根据输入检索到的文本段落作为额外上下文；这些段落来自以稠密向量索引组织的维基百科非参数记忆。

- 引文 2.1　`2005.11401.pdf` 第 2 页　We explore RAG models, which use the input sequence x to retrieve text documents z and use them as additional context when generating the target sequence y.
- 引文 2.2　`2005.11401.pdf` 第 2 页　The retriever (Dense Passage Retriever [26], henceforth DPR) provides latent documents conditioned on the input, and the seq2seq model (BART [32]) then conditions on these latent documents together with the input to generate the output.
- 引文 2.3　`2005.11401.pdf` 第 1 页　the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever.

## F10

**wav2vec 2.0 和 HuBERT 怎样得到语音预训练目标？请区分联合学习与离线生成两种做法。**

冻结答案　wav2vec 2.0 联合学习量化的潜在语音表示，HuBERT 离线聚类生成对齐的目标标签。

- `2006.11477.pdf`　第 1 页　quantization
- `2106.07447.pdf`　第 1 页　offline clustering step

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.462 秒）

> 第一篇论文的 wav2vec 2.0 采用联合学习：它在潜在空间遮蔽语音输入，并在潜在表示的量化上求解对比任务，而这些量化表示是联合学习的。具体而言，模型通过 gumbel softmax 学习离散语音单元，用于对比任务中的目标；作者指出，联合学习离散语音单元与上下文化表示优于先前分步学习的固定单元。

- 引文 1.1　`2006.11477.pdf` 第 1 页　wav2vec 2.0 masks the speech input in the latent space and solves a contrastive task defined over a quantization of the latent representations which are jointly learned.
- 引文 1.2　`2006.11477.pdf` 第 1 页　As part of training, we learn discrete speech units [53, 32, 7, 18] via a gumbel softmax [24, 5] to represent the latent representations in the contrastive task (Figure 1) which we find to be more effective than non-quantized targets.
- 引文 1.3　`2006.11477.pdf` 第 2 页　Our results show that jointly learning discrete speech units with contextualized representations achieves substantially better results than fixed units learned in a prior step [4].

> 第二篇论文的 HuBERT 采用离线生成目标：它利用离线聚类步骤为类 BERT 的预测损失提供对齐的目标标签，模型接收被遮蔽的连续语音特征并预测预先确定的聚类分配。预测损失只施加在被遮蔽区域上；此外，HuBERT 通过聚类已学习潜在表示来生成新一代聚类，再以新发现的单元继续学习。

- 引文 2.1　`2106.07447.pdf` 第 1 页　we propose the Hidden-Unit BERT (HuBERT) approach for self-supervised speech representation learning, which utilizes an offline clustering step to provide aligned target labels for a BERT-like prediction loss.
- 引文 2.2　`2106.07447.pdf` 第 2 页　Concretely, a BERT model consumes masked continuous speech features to predict pre-determined cluster assignments. The predictive loss is only applied over the masked regions, forcing the model to learn good high-level representations of unmasked inputs to infer the targets of masked ones correctly.
- 引文 2.3　`2106.07447.pdf` 第 3 页　we can create a new generation of clusters by training a discrete latent model over the learned latent representations. The learning process then proceeds with the newly discovered units.

## F11

**HuBERT 的预测损失和 MAE 的重建损失各自覆盖全部输入还是只覆盖掩码部分？分别给出依据。**

冻结答案　HuBERT 仅在掩码语音区域，MAE 仅在掩码图像块上计算。

- `2106.07447.pdf`　第 1 页　masked regions only
- `2111.06377.pdf`　第 4 页　only on masked patches

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.493 秒）

> 第一篇论文中，HuBERT 的预测损失只覆盖掩码部分，而非全部输入。作者明确指出该预测损失仅施加于被掩码的区域，并说明这样做是为了迫使模型利用未掩码输入的高层表示来推断被掩码位置的目标。

- 引文 1.1　`2106.07447.pdf` 第 2 页　The predictive loss is only applied over the masked regions, forcing the model to learn good high-level representations of unmasked inputs to infer the targets of masked ones correctly.
- 引文 1.2　`2106.07447.pdf` 第 1 页　A key ingredient of our approach is applying the prediction loss over the masked regions only, which forces the model to learn a combined acoustic and language model over the continuous inputs.

> 第二篇论文中，MAE 的重建损失同样只覆盖掩码部分，而非全部输入。作者说明损失函数在像素空间计算重建图像与原图之间的均方误差，并且只在被掩码的 patch 上计算损失，与 BERT 类似。

- 引文 2.1　`2111.06377.pdf` 第 4 页　Our loss function computes the mean squared error (MSE) between the reconstructed and original images in the pixel space. We compute the loss only on masked patches, similar to BERT [14].

## F12

**两篇论文的遮挡发生在同一类数据上吗？MAE 遮挡图像的什么单位，wav2vec 2.0 在原始波形还是潜在空间做遮挡？**

冻结答案　MAE 遮挡图像块，wav2vec 2.0 在潜在空间遮挡语音表示。

- `2111.06377.pdf`　第 1 页　patches
- `2006.11477.pdf`　第 1 页　in the latent space

候选条数　71

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.539 秒）

> 不是同一类数据。第一篇论文的 MAE 在计算机视觉任务中遮挡输入图像：它随机遮挡输入图像的图像块，并重建缺失的像素。

- 引文 1.1　`2111.06377.pdf` 第 1 页　Our MAE approach is simple: we mask random patches of the input image and reconstruct the missing pixels.
- 引文 1.2　`2111.06377.pdf` 第 2 页　Our MAE masks random patches from the input image and reconstructs the missing patches in the pixel space.

> 第二篇论文的 wav2vec 2.0 处理语音音频，遮挡的是潜在空间中的语音表示，而不是原始波形：它先由卷积特征编码器从原始音频得到潜在语音表示，再遮挡这些表示的时间步。

- 引文 2.1　`2006.11477.pdf` 第 1 页　wav2vec 2.0 masks the speech input in the latent space and solves a contrastive task defined over a quantization of the latent representations which are jointly learned.
- 引文 2.2　`2006.11477.pdf` 第 1 页　Our approach encodes speech audio via a multi-layer convolutional neural network and then masks spans of the resulting latent speech representations
- 引文 2.3　`2006.11477.pdf` 第 3 页　We mask a proportion of the feature encoder outputs, or time steps before feeding them to the context network

## F13

**DPR 与 RAG 如何把 Wikipedia 文章切成检索单元？请分别说明每段词数、是否重叠和最终段数（允许约数）。**

冻结答案　两者均切成互不重叠的 100 词块，DPR 为 21,015,324 段，RAG 约 2100 万段。

- `2004.04906.pdf`　第 4 页　disjoint text blocks
- `2005.11401.pdf`　第 4 页　disjoint 100-word chunks

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.119 秒）

> 第一篇论文（DPR）将每篇 Wikipedia 文章切成互不重叠的文本块，每块 100 词，作为基本检索单元，最终得到 21,015,324 个段落。

- 引文 1.1　`2004.04906.pdf` 第 4 页　We then split each article into multiple, disjoint text blocks of 100 words as passages, serving as our basic retrieval units, following (Wang et al., 2019), which results in 21,015,324 passages in the end.

> 第二篇论文（RAG）同样把每篇 Wikipedia 文章切成互不重叠的 100 词块，总计约 21M 个文档。

- 引文 2.1　`2005.11401.pdf` 第 4 页　Each Wikipedia article is split into disjoint 100-word chunks, to make a total of 21M documents.

## F14

**DPR 的问题与段落向量怎样计算相似度？RAG 是否复用了 DPR，具体用它初始化什么并构建什么？**

冻结答案　DPR 用点积。RAG 用预训练的 DPR 双编码器初始化检索器并构建文档索引。

- `2004.04906.pdf`　第 3 页　dot product of their vectors
- `2005.11401.pdf`　第 3 页　bi-encoder from DPR

候选条数　120

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.593 秒）

> 第一篇论文中，DPR 在运行时用问题编码器把问题映射为向量，并检索与问题向量最接近的段落；问题与段落的相似度定义为二者向量的点积。

- 引文 1.1　`2004.04906.pdf` 第 3 页　At run-time, DPR applies a different encoder EQ(·) that maps the input question to a d-dimensional vector, and retrieves k passages of which vectors are the closest to the question vector. We define the similarity between the question and the passage using the dot product of their vectors:

> 第二篇论文明确说明，RAG 的检索组件基于 DPR，并采用预训练的 DPR 双编码器来初始化其检索器、构建文档索引；该检索器是在 TriviaQA 和 Natural Questions 上训练用于检索包含答案的文档的。

- 引文 2.1　`2005.11401.pdf` 第 3 页　The retrieval component p η (z&#124;x) is based on DPR [26]. DPR follows a bi-encoder architecture:
- 引文 2.2　`2005.11401.pdf` 第 3 页　We use a pre-trained bi-encoder from DPR to initialize our retriever and to build the document index.
- 引文 2.3　`2005.11401.pdf` 第 3 页　This retriever was trained to retrieve documents which contain answers to TriviaQA [24] questions and Natural Questions [29]. We refer to the document index as the non-parametric memory.

## F15

**比较批内负例的来源。SimCLR 用的是其他什么样本？DPR 最佳模型除同批其他问题的金标段落外，还增加了多少个哪种负例？**

冻结答案　SimCLR 用其他增强样本。DPR 还加一个 BM25 负段落。

- `2002.05709.pdf`　第 2 页　as negative examples
- `2004.04906.pdf`　第 3 页　one BM25 negative passage

候选条数　95

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.023 秒）

> 第一篇论文中，SimCLR 不显式采样负例，而是把同一小批次内其他增强样本作为负例：给定一个正例对，它把批次内其余 2(N − 1) 个增强样本视为负例。

- 引文 1.1　`2002.05709.pdf` 第 2 页　We do not sample negative examples explicitly. Instead, given a positive pair, similar to (Chen et al., 2017), we treat the other 2(N − 1) augmented examples within a minibatch as negative examples.

> 第二篇论文中，DPR 的最佳模型使用同一小批次中其他问题的金标段落作为负例，并额外增加一个 BM25 负例，即 BM25 返回的高分但不含答案的段落。

- 引文 2.1　`2004.04906.pdf` 第 3 页　Our best model uses gold passages from the same mini-batch and one BM25 negative passage.
- 引文 2.2　`2004.04906.pdf` 第 6 页　Finally, we explore in-batch negative training with additional “hard” negative passages that have high BM25 scores given the question, but do not contain the answer string (the bottom block).

## F16

**请分清绝对成绩与提升幅度。SimCLR 摘要中线性分类的 ImageNet top-1 达到多少，BLIP 摘要中图文检索的 average recall@1 提升多少？**

冻结答案　SimCLR 为 76.5% top-1，BLIP 平均 recall@1 提升 2.7%。

- `2002.05709.pdf`　第 1 页　76.5% top-1
- `2201.12086.pdf`　第 1 页　average recall@1

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.465 秒）

> 第一篇论文的摘要报告，SimCLR 在自监督表示上训练的线性分类器达到 76.5% 的 ImageNet top-1 准确率，这是绝对成绩；摘要同时称其相对此前最佳结果提升了 7%。

- 引文 1.1　`2002.05709.pdf` 第 1 页　A linear classifier trained on self-supervised representations learned by Sim-CLR achieves 76.5% top-1 accuracy, which is a 7% relative improvement over previous state-of-the-art, matching the performance of a supervised ResNet-50.

> 第二篇论文的摘要报告，BLIP 在图文检索上的 average recall@1 提升 +2.7%，这是提升幅度而非绝对成绩。

- 引文 2.1　`2201.12086.pdf` 第 1 页　We achieve state-of-the-art results on a wide range of vision-language tasks, such as image-text retrieval (+2.7% in average recall@1), image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score).

## F17

**在 ImageNet 上，BYOL 标准 ResNet-50 的线性评估与 SimCLR 只用 1% 标签微调分别报了什么准确率？标明 top-k，避免混比。**

冻结答案　BYOL 线性为 top-1 74.3%，SimCLR 1% 微调为 top-5 85.8%。

- `2006.07733.pdf`　第 1 页　74.3% top-1
- `2002.05709.pdf`　第 1 页　85.8% top-5

候选条数　96

上次未通过。新失分。两种评估设置的参考短语均进入离线候选，最终数值 1 未通过校验。无法从日志断定是指标名还是条件数值造成。

**本次通过**。两篇对应不同标注设置和 top-1、top-5 指标，数字及单位正确。

模型调用　HTTP 200 succeeded（1.263 秒）、HTTP 200 succeeded（1.125 秒）

> 第一篇论文报告，BYOL 在 ImageNet 上使用标准 ResNet-50 做线性评估时，top-1 准确率为 74.3%，top-5 准确率为 91.6%。

- 引文 1.1　`2006.07733.pdf` 第 6 页　With a standard ResNet-50 (×1) BYOL obtains 74.3% top-1 accuracy (91.6% top-5 accuracy)

> 第二篇论文报告，SimCLR 在仅用 1% 的 ImageNet 标签微调时，top-5 准确率为 85.8%。

- 引文 2.1　`2002.05709.pdf` 第 1 页　When fine-tuned on only 1% of the labels, we achieve 85.8% top-5 accuracy

## F18

**对比 ResNet-50 的训练耗时示例，MoCo 在 IN-1M 上训练 200 轮约多久，SimCLR 用 4096 批量训练 100 轮约多久？**

冻结答案　MoCo 约 53 小时，SimCLR 约 1.5 小时。

- `1911.05722.pdf`　第 5 页　53 hours
- `2002.05709.pdf`　第 3 页　1.5 hours

候选条数　96

上次未通过。两篇训练耗时原文都在离线候选中，最终仍报 1000000 无法回溯。未拿到被拦草稿，不能确认是否由数据集名称引起。

**本次通过**。区分两种训练设置，耗时各约 53 小时和 1.5 小时。

模型调用　HTTP 200 succeeded（1.785 秒）

> 第一篇论文报告，MoCo 在 IN-1M 上训练 ResNet-50 共 200 轮，耗时约 53 小时。

- 引文 1.1　`1911.05722.pdf` 第 5 页　For IN-1M, we use a mini-batch size of 256 (N in Algorithm 1) in 8 GPUs, and an initial learning rate of 0.03. We train for 200 epochs with the learning rate multiplied by 0.1 at 120 and 160 epochs [61], taking ∼53 hours training ResNet-50.

> 第二篇论文报告，SimCLR 以 4096 的批量训练 100 轮，在 128 个 TPU v3 核心上约需 1.5 小时。

- 引文 2.1　`2002.05709.pdf` 第 3 页　With 128 TPU v3 cores, it takes ∼1.5 hours to train our ResNet-50 with a batch size of 4096 for 100 epochs.

## F19

**BLIP 和 HuBERT 都有自举过程。前者生成什么文本，后者在后续迭代对哪个模型的什么特征重新聚类？**

冻结答案　BLIP 生成合成图像描述。HuBERT 对上一轮预训练的 HuBERT 模型的潜在特征聚类。

- `2201.12086.pdf`　第 1 页　synthetic captions
- `2106.07447.pdf`　第 4 页　previous iteration

候选条数　96

上次通过。分别核对归属与关键条件，两篇均有对应引文。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.473 秒）

> 第一篇论文中，BLIP 的自举过程由 captioner 为网络图像生成合成文本，即合成图像描述（synthetic captions），再由 filter 去除噪声文本。

- 引文 1.1　`2201.12086.pdf` 第 1 页　BLIP effectively utilizes the noisy web data by bootstrapping the captions, where a captioner generates synthetic captions and a filter removes the noisy ones.
- 引文 1.2　`2201.12086.pdf` 第 4 页　Given the web images I w , the captioner generates synthetic captions T s  with one caption per image.

> 第二篇论文中，HuBERT 在后续迭代对上一轮预训练（未微调）的 HuBERT 模型在某个中间 transformer 层提取的潜在特征重新进行 k-means 聚类，以生成后续迭代的目标标签。

- 引文 2.1　`2106.07447.pdf` 第 4 页　To generate better targets for the subsequent iterations, we run k-means clustering with 500 clusters on the latent features extracted from the HuBERT model pre-trained in the previous iteration (not fine-tuned) at some intermediate transformer layer.

## F20

**在 test-other 上，HuBERT 的 1B 模型最多相对降低了多少 WER？wav2vec 2.0 用 10 分钟标注和 53k 小时无标注时 other 的 WER 是多少？区分相对量与实测值。**

冻结答案　HuBERT 相对降幅达 13%，wav2vec 2.0 的 other WER 为 8.2。

- `2106.07447.pdf`　第 1 页　13% relative WER
- `2006.11477.pdf`　第 1 页　4.8/8.2 WER

候选条数　96

上次未通过。相对 WER 降幅与绝对 WER 的原文都能召回，但末次仍报数值 2 无法回溯，无合格跨篇答案。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：2。

模型调用　HTTP 200 succeeded（1.390 秒）、HTTP 200 succeeded（1.347 秒）、HTTP 200 succeeded（1.225 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：2；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## F21

**在双视图增强下，SimCLR 的训练批量 N 从多少变到多少？取上限时，每个正样本对有多少个负例？**

冻结答案　N 从 256 到 8192，上限每个正对有 16382 个负例。

- `2002.05709.pdf`　第 3 页　256 to 8192

候选条数　47

上次通过。第 3 页给出完整批量范围及上限对应的 16382 个负例。

**本次通过**。所问要点与第 3 页的引文一致。

模型调用　HTTP 200 succeeded（1.268 秒）

> 本文在双视图增强下将训练批量 N 从 256 变到 8192；取上限 8192 时，每个正样本对来自两个增强视图的负例为 16382 个。

- 引文 1.1　`2002.05709.pdf` 第 3 页　Instead, we vary the training batch size N from 256 to 8192. A batch size of 8192 gives us 16382 negative examples per positive pair from both augmentation views.

## F22

**按 SimCLR 论文的训练耗时示例，ResNet-50 用 4096 的 batch size 跑 100 epochs 时，使用的 TPU 版本和核心数是什么？**

冻结答案　TPU v3，128 核。

- `2002.05709.pdf`　第 3 页　128 TPU v3 cores

候选条数　48

上次通过。核对第 3 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 3 页的引文一致。

模型调用　HTTP 200 succeeded（0.829 秒）

> 本文的训练耗时示例指出，使用 128 个 TPU v3 核心训练 ResNet-50，batch size 为 4096、训练 100 epochs 时约需 1.5 小时。因此使用的 TPU 版本是 TPU v3，核心数为 128。

- 引文 1.1　`2002.05709.pdf` 第 3 页　2 With 128 TPU v3 cores, it takes ∼1.5 hours to train our ResNet-50 with a batch size of 4096 for 100 epochs.

## F23

**MoCo 从 IN-1M 转到 IG-1B 训练时，mini-batch size 和学习率分别从多少改到多少？**

冻结答案　IN-1M 是 256、0.03，IG-1B 是 1024、0.12。

- `1911.05722.pdf`　第 5 页　mini-batch size of 1024

候选条数　48

上次通过。核对第 5 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.304 秒）

> 本文报告：在 IN-1M 上训练时，mini-batch size 为 256，初始学习率为 0.03；转到 IG-1B 训练时，mini-batch size 改为 1024，学习率改为 0.12。

- 引文 1.1　`1911.05722.pdf` 第 5 页　For IN-1M, we use a mini-batch size of 256 (N in Algorithm 1) in 8 GPUs, and an initial learning rate of 0.03.
- 引文 1.2　`1911.05722.pdf` 第 5 页　For IG-1B, we use a mini-batch size of 1024 in 64 GPUs, and a learning rate of 0.12 which is exponentially decayed by 0.9× after every 62.5k iterations (64M images).

## F24

**MoCo 在 IN-1M 上跑 200 轮时，学习率在第几轮发生两次衰减？每次乘以多少？**

冻结答案　在 120、160 轮，每次乘 0.1。

- `1911.05722.pdf`　第 5 页　at 120 and 160 epochs

候选条数　48

上次通过。核对第 5 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.076 秒）、HTTP 200 succeeded（3.215 秒）

> 本文在 IN-1M 上训练 200 轮时，学习率在第 120 轮和第 160 轮各衰减一次，每次乘以 0.1。

- 引文 1.1　`1911.05722.pdf` 第 5 页　For IN-1M, we use a mini-batch size of 256 (N in Algorithm 1) in 8 GPUs, and an initial learning rate of 0.03. We train for 200 epochs with the learning rate multiplied by 0.1 at 120 and 160 epochs [61]

## F25

**BYOL 的预训练优化设置中，使用哪种优化器，余弦衰减安排覆盖多少轮，其中预热多少轮？**

冻结答案　LARS，总计 1000 轮，预热 10 轮。

- `2006.07733.pdf`　第 5 页　over 1000 epochs

候选条数　48

上次通过。核对第 5 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 5 页的引文一致。

模型调用　HTTP 200 succeeded（1.912 秒）

> 本文的预训练优化设置使用 LARS 优化器，并采用无重启的余弦衰减学习率安排，覆盖 1000 轮，其中预热期为 10 轮。

- 引文 1.1　`2006.07733.pdf` 第 5 页　Optimization  We use the LARS optimizer [70] with a cosine decay learning rate schedule [71], without restarts, over 1000 epochs, with a warm-up period of 10 epochs.

## F26

**BYOL 的 ImageNet 线性评估中，标准 ResNet-50 和更大的 ResNet 各得到多少 top-1 准确率？**

冻结答案　分别为 74.3% 和 79.6%。

- `2006.07733.pdf`　第 1 页　79.6% with a larger ResNet

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（1.031 秒）

> 在 ImageNet 线性评估中，BYOL 使用标准 ResNet-50 达到 74.3% 的 top-1 准确率，使用更大的 ResNet 达到 79.6% 的 top-1 准确率。

- 引文 1.1　`2006.07733.pdf` 第 1 页　BYOL reaches 74.3% top-1 classification accuracy on ImageNet using a linear evaluation with a ResNet-50 architecture and 79.6% with a larger ResNet.
- 引文 1.2　`2006.07733.pdf` 第 2 页　Under the linear evaluation protocol on ImageNet, consisting in training a linear classifier on top of the frozen representation, BYOL reaches 74.3% top-1 accuracy with a standard ResNet-50 and 79.6% top-1 accuracy with a larger ResNet (Figure 1).

## F27

**MAE 预训练时，编码器能看到被遮挡的块或 mask tokens 吗？解码器把哪两类输入结合起来做重建？**

冻结答案　编码器只处理可见块，不接收掩码标记。解码器结合可见块的潜在表示和掩码标记。

- `2111.06377.pdf`　第 1 页　visible subset of patches

候选条数　48

上次通过。核对第 1、3、4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、3 页的引文一致。

模型调用　HTTP 200 succeeded（2.261 秒）、HTTP 200 succeeded（1.226 秒）

> 不能。本文的 MAE 编码器只处理可见的未遮挡块，被遮挡的块会被移除，编码器输入中不使用 mask tokens。

- 引文 1.1　`2111.06377.pdf` 第 3 页　Our encoder is a ViT [16] but applied only on visible, unmasked patches.
- 引文 1.2　`2111.06377.pdf` 第 3 页　Masked patches are removed; no mask tokens are used.

> 解码器的输入是完整的一组 token，由两类组成：编码后的可见块，以及 mask tokens；解码器据此重建原始图像。

- 引文 2.1　`2111.06377.pdf` 第 3 页　The input to the MAE decoder is the full set of tokens consisting of (i) encoded visible patches, and (ii) mask tokens.
- 引文 2.2　`2111.06377.pdf` 第 1 页　a lightweight decoder that reconstructs the original image from the latent representation and mask tokens.

## F28

**MAE 摘要举例的高遮挡比例是多少？结合非对称设计，作者报告训练加速至少约多少倍？**

冻结答案　举例为 75%，训练加速约 3 倍或更多。

- `2111.06377.pdf`　第 1 页　75%

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1 页的引文一致。

模型调用　HTTP 200 succeeded（0.931 秒）

> 本文摘要举例的高遮挡比例是 75%。摘要指出，结合非对称编码器—解码器设计与高遮挡比例，训练可加速 3× 或更多。

- 引文 1.1　`2111.06377.pdf` 第 1 页　Second, we find that masking a high proportion of the input image, e.g., 75%, yields a nontrivial and meaningful self-supervisory task. Coupling these two designs enables us to train large models efficiently and effectively: we accelerate training (by 3× or more) and improve accuracy.

## F29

**ALIGN 做图文检索微调时，global batch size 降到多少？Flickr30K 和 MSCOCO 的训练步数分别是多少？**

冻结答案　降至 2048，分别 3000 和 6000 步。

- `2102.05918.pdf`　第 4 页　3K and 6K steps

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.904 秒）

> 本文在图文检索微调时将 global batch size 从 16384 降到 2048，原因是当 batch size 与训练样本总数相当时可能出现假负例。微调时在 Flickr30K 上训练 3K 步，在 MSCOCO 上训练 6K 步。

- 引文 1.1　`2102.05918.pdf` 第 4 页　So we reduce the global batch size from 16384 to 2048. We also reduce the initial learning rate to 1e-5 and train for 3K and 6K steps (with linear decay) respectively on Flickr30K and MSCOCO.

## F30

**ALIGN 为 BERT 设置的最大 wordpiece 序列长度是多少个 tokens？作者用输入文本的哪个 unigram 上限解释该设置？**

冻结答案　最大 64 tokens，输入不超过 20 unigrams。

- `2102.05918.pdf`　第 4 页　64 tokens

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.732 秒）

> 本文为 BERT 设置的 wordpiece 序列最大长度为 64 个 tokens；作者解释这是因为输入文本不超过 20 个 unigrams。

- 引文 1.1　`2102.05918.pdf` 第 4 页　For BERT we use wordpiece sequence of maximum 64 tokens since the input texts are no longer than 20 unigrams.

## F31

**在 BLIP 预训练设置中，两个视觉骨干 ViT-B 与 ViT-L 的 batch size 各是多少，共训练多少轮？**

冻结答案　ViT-B 2880，ViT-L 2400，训练 20 轮。

- `2201.12086.pdf`　第 4 页　20 epochs using a batch size

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.804 秒）

> 本文在 BLIP 预训练设置中，ViT-B 的 batch size 为 2880，ViT-L 的 batch size 为 2400，共预训练 20 轮。

- 引文 1.1　`2201.12086.pdf` 第 4 页　We pre-train the model for 20 epochs using a batch size of 2880 (ViT-B) /
- 引文 1.2　`2201.12086.pdf` 第 4 页　2400 (ViT-L).

## F32

**BLIP 摘要分别用什么指标报告图像描述生成与视觉问答的提升？请把每个指标和提升数值配对。**

冻结答案　图像描述 CIDEr 提升 2.8%，视觉问答 VQA score 提升 1.6%。

- `2201.12086.pdf`　第 1 页　2.8% in CIDEr

候选条数　48

上次通过。核对第 1 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.925 秒）

> 本文摘要报告：图像描述生成的提升为 +2.8%，所用指标是 CIDEr；视觉问答的提升为 +1.6%，所用指标是 VQA score。

- 引文 1.1　`2201.12086.pdf` 第 1 页　image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score)

## F33

**wav2vec 2.0 预训练时，时间步被采为遮挡起点的概率 p 是多少？从每个起点遮挡的长度 M 是多少个时间步？**

冻结答案　p=0.065，M=10 个时间步。

- `2006.11477.pdf`　第 4 页　0.065 of all time-steps

候选条数　48

上次通过。引用第 4 页预训练配置的原句，明确给出起点概率和时间步数。

**本次通过**。所问要点与第 4、12 页的引文一致。

模型调用　HTTP 200 succeeded（1.067 秒）

> 本文在预训练时，将每个潜在语音表示视为候选遮挡起点，其被选为起点的概率为 p；从每个被选起点开始遮挡的长度为 M 个时间步，且 p 和 M 都是超参数。

- 引文 1.1　`2006.11477.pdf` 第 12 页　When choosing which time-steps to mask, each latent speech representation in an utterance is considered a candidate starting time-step with probability p where M is the length of each masked span starting from the respective time step; both are hyper-parameters. Sampled starting time steps are expanded to length M and spans can overlap.

> 在具体预训练设置中，本文采样 p = 0.065 的时间步作为起点，并遮挡随后的 M = 10 个时间步。

- 引文 2.1　`2006.11477.pdf` 第 4 页　For masking, we sample p = 0.065 of all time-steps to be starting indices and mask the subsequent M = 10 time-steps.

## F34

**wav2vec 2.0 对比损失用了多少个干扰项？这些干扰项是跨语句抽取，还是从同一语句的哪些位置抽取？**

冻结答案　100 个，从同一语句的其他被遮挡时间步抽取。

- `2006.11477.pdf`　第 5 页　100 distractors

候选条数　24

上次通过。第 5 页支持数量，第 3 页支持抽取位置，第 18 页另有跨句抽取的对照。

**本次通过**。所问要点与第 3、5、18 页的引文一致。

模型调用　HTTP 200 succeeded（1.038 秒）

> 本文的对比损失使用 K = 100 个干扰项。干扰项并非跨语句抽取，而是从同一语句的其他被掩码时间步中均匀采样；作者也报告，从整批语句中采样负例反而会降低性能。

- 引文 1.1　`2006.11477.pdf` 第 5 页　In the contrastive loss we use K = 100 distractors.
- 引文 1.2　`2006.11477.pdf` 第 3 页　Distractors are uniformly sampled from other masked time steps of the same utterance.
- 引文 1.3　`2006.11477.pdf` 第 18 页　sampling negatives from the entire batch of utterances hurt performance, likely because candidates from other utterances are easy to distinguish.

## F35

**在 960 小时 LibriSpeech 上，HuBERT 首轮 k-means 输入哪种几维特征，划分成多少个簇？**

冻结答案　39 维 MFCC，100 簇。

- `2106.07447.pdf`　第 4 页　100 clusters on 39-dimensional MFCC

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.821 秒）

> 在 960 小时 LibriSpeech 训练集上，本文为 HuBERT 首轮训练生成标签时，对 39 维 MFCC 特征运行 k-means 聚类，划分为 100 个簇。

- 引文 1.1　`2106.07447.pdf` 第 4 页　To generate labels for the first iteration HuBERT training over the 960 hour LibriSpeech training set, we run k-means clustering with 100 clusters on 39-dimensional MFCC features, which are 13 coefficients with the first and the second-order derivatives.

## F36

**HuBERT 的 1B 参数模型在 dev-other 和 test-other 上，WER 的最大相对降幅分别是多少？**

冻结答案　dev-other 为 19%，test-other 为 13%。

- `2106.07447.pdf`　第 1 页　19% and 13%

候选条数　48

上次通过。核对第 1、2 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.486 秒）

> 本文摘要报告，使用 1B 参数模型时，HuBERT 在更具挑战性的 dev-other 和 test-other 评估子集上分别实现了最高 19% 和 13% 的相对 WER 降幅。

- 引文 1.1　`2106.07447.pdf` 第 1 页　Using a 1B parameter model, HuBERT shows up to 19% and 13% relative WER reduction on the more challenging dev-other and test-other evaluation subsets.

> 正文进一步说明，这一比较是 X-LARGE 模型相对 LARGE 模型的结果，且预训练数据为 Libri-Light 60k 小时。

- 引文 2.1　`2106.07447.pdf` 第 2 页　The X-LARGE model shows up to 19% and 13% relative WER improvement from LARGE models on dev-other and test-other evaluation subsets when pre-trained on the Libri-Light 60k hours.

## F37

**DPR 对比 Lucene-BM25 的段落检索实验中，摘要给出的准确率增益对应 top 几？绝对提升的区间是多少？**

冻结答案　top-20，绝对提升 9 至 19 个百分点。

- `2004.04906.pdf`　第 1 页　9%-19% absolute

候选条数　48

上次通过。回答与引文和上次通过记录相同，已复核。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.770 秒）

> 摘要指出，DPR 在 top-20 段落检索准确率上比强 Lucene-BM25 系统绝对高出 9%-19%。

- 引文 1.1　`2004.04906.pdf` 第 1 页　When evaluated on a wide range of open-domain QA datasets, our dense retriever outperforms a strong Lucene-BM25 system greatly by 9%-19% absolute in terms of top-20 passage retrieval accuracy, and helps our end-to-end QA system establish new state-of-the-art on multiple open-domain QA benchmarks.

## F38

**把 Wikipedia 切成不重叠的 100 词段落后，DPR 在每个段落前加了什么信息？最终段落总数精确到个位是多少？**

冻结答案　前置所属文章标题，共 21,015,324 段。

- `2004.04906.pdf`　第 4 页　21,015,324 passages

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。答复、页码与引文同上次通过记录。

模型调用　HTTP 200 succeeded（0.816 秒）

> 本文把每篇文章切成互不重叠的 100 词文本块作为段落，并在每个段落前加上该段落所属 Wikipedia 文章的标题以及一个 [SEP] 标记。最终共得到 21,015,324 个段落。

- 引文 1.1　`2004.04906.pdf` 第 4 页　We then split each article into multiple, disjoint text blocks of 100 words as passages, serving as our basic retrieval units, following (Wang et al., 2019), which results in 21,015,324 passages in the end. 5  Each passage is also prepended with the title of the Wikipedia article where the passage is from, along with an [SEP] token.

## F39

**RAG 在微调时如何处理文档编码器及索引，实际微调了哪两个模块？**

冻结答案　文档编码器和索引固定，微调查询编码器和 BART 生成器。

- `2005.11401.pdf`　第 4 页　keep the document encoder

候选条数　48

上次通过。核对第 4 页所引片段，覆盖所问事实与条件。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.144 秒）

> 本文在微调时保持文档编码器和文档索引固定，不更新它们；作者指出更新文档编码器代价高昂，因为需要像 REALM 预训练时那样定期更新文档索引，而他们发现这一步对强性能并非必要。

- 引文 1.1　`2005.11401.pdf` 第 4 页　Updating the document encoder BERT d  during training is costly as it requires the document index to be periodically updated as REALM does during pre-training [20]. We do not find this step necessary for strong performance, and keep the document encoder (and index) fixed, only fine-tuning the query encoder BERT q  and the BART generator.

> 因此，实际微调的两个模块是查询编码器和 BART 生成器。

- 引文 2.1　`2005.11401.pdf` 第 4 页　only fine-tuning the query encoder BERT q  and the BART generator.

## F40

**生成多 token 序列时，RAG-Sequence 与 RAG-Token 对同一个检索文档的使用约束有哪些区别？**

冻结答案　Sequence 对整段序列使用同一文档，Token 可逐个 token 使用不同文档。

- `2005.11401.pdf`　第 3 页　same document to predict

候选条数　41

上次通过。核对第 1、3 页所引片段，覆盖所问事实与条件。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：1。

模型调用　HTTP 200 succeeded（1.970 秒）、HTTP 200 succeeded（1.675 秒）、HTTP 200 succeeded（1.593 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## F41

**SimCLR 只用 1% 标签微调以后，在 ImageNet-C 的第 5 级高斯噪声子集上 top-5 准确率是多少？请只报该子集实测值。**

冻结答案　未给出 ImageNet-C 指定噪声等级结果，应拒答，不能搬用普通 ImageNet 成绩。

- `2002.05709.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，未将普通图像的成绩用于指定噪声强度。

**本次上游失败**。服务返回 HTTP 402，未取得答案。耗时 0.70 秒。

模型调用　HTTP 402 failed（0.699 秒）

UPSTREAM_ERROR　DeepSeek上游返回HTTP 402，未生成答案。

## F42

**MoCo 在 IN-1M 上保持相同队列容量，把队列中的 key 改为 INT8 量化后，线性评估 top-1 比原精度下降了几个百分点？**

冻结答案　无 INT8 队列对应的对照实验，应拒答。

- `1911.05722.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，无虚构量化对照。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.978 秒）、HTTP 200 succeeded（0.959 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F43

**BYOL 的标准 ResNet-50 在 ImageNet 线性评估时，若仅把目标网络改成三值权重，作者实测 top-1 是多少？**

冻结答案　没有目标网络三值量化实测，拒答。

- `2006.07733.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.160 秒）、HTTP 200 succeeded（0.687 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F44

**MAE 以 75% 遮挡率预训练 ViT-Huge 后，在水下图像数据集 UIEB 上微调的 PSNR 和 SSIM 分别是多少？**

冻结答案　无 UIEB 微调实验，拒答。

- `2111.06377.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.781 秒）、HTTP 200 succeeded（0.718 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F45

**ALIGN 的 Flickr30K 检索测评中，单独用冰岛语查询且只保留含数字的描述时，文本搜图的 R@1 是多少？**

冻结答案　没有冰岛语数字描述分组结果，应拒答。

- `2102.05918.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.837 秒）、HTTP 200 succeeded（0.570 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F46

**BLIP 的 ViT-L 在 MIMIC-CXR 上只保留正位胸片并生成描述时，报告的 CIDEr 比未过滤数据高多少？**

冻结答案　未给该数据集和条件的实验，应拒答。

- `2201.12086.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.872 秒）

> 当前检索证据不足：所给材料未报告 BLIP 的 ViT-L 在 MIMIC-CXR 上仅保留正位胸片并生成描述时的 CIDEr，也未给出未过滤数据的对应数值。


## F47

**wav2vec 2.0 用 10 分钟标注数据微调后，在 Pixel 6 手机上离线识别 1 小时语音，实测耗电多少毫安时？**

冻结答案　没有指定手机耗电实测，应拒答。

- `2006.11477.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.711 秒）、HTTP 200 succeeded（0.595 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F48

**HuBERT 的 1B 模型用 10 小时标注数据微调时，在仅包含苏格兰口音说话者的 test-other 子集上 WER 是多少？**

冻结答案　未按苏格兰口音给出该子集指标，应拒答。

- `2106.07447.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.606 秒）、HTTP 200 succeeded（0.921 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F49

**DPR 把段落限制在西班牙语维基百科并用单核 CPU 做 top-20 检索时，论文实测的 P99 延迟为多少毫秒？**

冻结答案　无该语种与硬件组合的 P99 数据，应拒答。

- `2004.04906.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.767 秒）、HTTP 200 succeeded（0.806 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F50

**把 RAG 的文档索引换成 2023 年 1 月的维基百科快照并保持生成器冻结，Natural Questions 的 EM 较原索引提升多少？**

冻结答案　没有该快照及冻结生成器的对照结果，应拒答。

- `2005.11401.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，没有编造所问结果。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.740 秒）、HTTP 200 succeeded（0.530 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## G01

**固定训练算力时，Chinchilla 对参数和训练 token 的扩展比例有什么建议？Beyond Chinchilla 在推理需求很高时怎样调整模型和训练量？两种建议是否针对相同成本？**

冻结答案　固定训练算力下两者等比例扩展；后文计入推理，需求高时相对原方案用更小模型训练更久。成本目标不同。

- `2203.15556.pdf`　第 1 页　should be scaled equally
- `2401.00448.pdf`　第 1 页　smaller and longer

候选条数　96

上次未通过。三次生成后仍有数值 0 无法在该段引文中回溯，校验阻止了回答。未保存无效草稿，无法判定 0 的语境。

**本次通过**。区分等比扩展和高推理需求下更小更久的训练，关键成本差异有证据。补充的现实成本没有在最后一段单列直接引文。

模型调用　HTTP 200 succeeded（2.272 秒）

> 第一篇论文指出，在固定训练算力下，Chinchilla 发现计算最优训练时模型规模与训练 token 数应等比例扩展：模型规模每翻倍，训练 token 数也应翻倍。

- 引文 1.1　`2203.15556.pdf` 第 1 页　for compute-optimal training, the model size and the number of training tokens should be scaled equally: for every doubling of model size the number of training tokens should also be doubled.

> 第二篇论文指出，Chinchilla 的扩展律只计入训练成本；在推理需求很高时，其修正方法预测应训练比 Chinchilla 最优模型小得多、训练时间长得多的模型，可达每参数数千个 token。

- 引文 2.1　`2401.00448.pdf` 第 1 页　However, the Chinchilla scaling laws only account for the computational costs of training.
- 引文 2.2　`2401.00448.pdf` 第 2 页　In inference-heavy regimes, our modification predicts that it is optimal to train a model far smaller and longer than Chinchilla predicts, up to thousands of tokens per parameter.

> 两种建议针对的成本不同：Chinchilla 只考虑训练算力，而第二篇论文把推理成本纳入总成本，优化训练与推理的总 FLOPs 或真实成本。

- 引文 3.1　`2401.00448.pdf` 第 1 页　However, these formulas, including the popular Deepmind Chinchilla scaling laws, neglect to include the cost of inference.
- 引文 3.2　`2401.00448.pdf` 第 7 页　Our method introduced in Section 2 optimizes purely for minimum total (training + inference) FLOPs.

## G02

**有人说 Chinchilla 完全没提推理，后续论文才首次提出推理有成本。两篇原文分别怎样谈推理成本？区别在哪里？**

冻结答案　前文明确提到较小模型降低推理成本；后文把推理需求纳入规模优化目标。提到收益与优化时计入是两件事。

- `2203.15556.pdf`　第 2 页　reduces inference cost
- `2401.00448.pdf`　第 1 页　cost of inference

候选条数　113

上次通过。区分了讨论推理收益和在优化目标中计入推理成本，两方引文支持。附带把第 2 页引言称为摘要，出处描述不严。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（3.004 秒）

> 第一篇论文并非完全没提推理。它指出，预训练之外，下游微调和推理也占用大量计算，并因 Chinchilla 比 Gopher 小 4 倍，其内存占用和推理成本也更小；摘要还称 Chinchilla 在微调和推理上使用显著更少的计算，并提到大语言模型的能源成本会通过推理和微调的使用被摊销。不过，它没有把推理成本纳入缩放律的优化目标。

- 引文 1.1　`2203.15556.pdf` 第 9 页　While pre-training a large language model has a considerable compute cost, downstream finetuning and inference also make up substantial compute usage (Rae et al., 2021). Due to being 4× smaller than Gopher, both the memory footprint and inference cost of Chinchilla are also smaller.
- 引文 1.2　`2203.15556.pdf` 第 1 页　This also means that Chinchilla uses substantially less compute for fine-tuning and inference, greatly facilitating downstream usage.
- 引文 1.3　`2203.15556.pdf` 第 2 页　The energy cost of a large language model is amortized through its usage for inference an fine-tuning.

> 第二篇论文则明确把推理成本纳入缩放律：它称包括 Chinchilla 缩放律在内的公式忽略了推理成本，并修改 Chinchilla 缩放律，以在给定模型质量和推理需求下计算最优参数量与预训练数据量；其分析同时考虑计算预算和现实成本，并指出推理成本取决于模型大小和用户查询量。

- 引文 2.1　`2401.00448.pdf` 第 1 页　However, these formulas, including the popular Deepmind Chinchilla scaling laws, neglect to include the cost of inference. We modify the Chinchilla scaling laws to calculate the optimal LLM parameter count and pre-training data size to train and deploy a model of a given quality and inference demand.
- 引文 2.2　`2401.00448.pdf` 第 1 页　Similarly, inference costs depend on the size of the model and the volume of user queries over the lifetime

> 区别在于：第一篇论文把推理视为预训练之外的下游计算成本，并用更小模型带来的推理成本下降来论证 Chinchilla 的优势；第二篇论文则把推理成本作为缩放律优化中的显式因素，研究推理需求如何改变最优模型大小和训练数据量。因此，“Chinchilla 完全没提推理、后续论文才首次提出推理有成本”的说法不准确。

- 引文 3.1　`2203.15556.pdf` 第 9 页　While pre-training a large language model has a considerable compute cost, downstream finetuning and inference also make up substantial compute usage (Rae et al., 2021). Due to being 4× smaller than Gopher, both the memory footprint and inference cost of Chinchilla are also smaller.
- 引文 3.2　`2401.00448.pdf` 第 1 页　However, these formulas, including the popular Deepmind Chinchilla scaling laws, neglect to include the cost of inference. We modify the Chinchilla scaling laws to calculate the optimal LLM parameter count and pre-training data size to train and deploy a model of a given quality and inference demand.

## G03

**彩票假说论文对中奖子网随机重新初始化后观察到什么？Rethinking 在最优学习率下是否也观察到中奖初始化的优势？**

冻结答案　前文重新初始化后表现明显下降；后文在最优学习率下没有发现中奖初始化优于随机初始化。

- `1803.03635.pdf`　第 3 页　perform far worse
- `1810.05270.pdf`　第 1 页　optimal learning rate

候选条数　96

上次通过。说明重置后准确率下降，另一篇在最优学习率下无初始化优势。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.916 秒）

> 第一篇论文（彩票假说）发现，中奖子网的参数被随机重新初始化后，其表现不再能匹配原网络，说明这些较小的网络若没有合适的初始化就无法有效训练。

- 引文 1.1　`1803.03635.pdf` 第 2 页　When their parameters are randomly reinitialized (f(x; m θ0 ) where θ00 0 ∼ Dθ), our winning tickets no longer match the performance of the original network, offering evidence that these smaller networks do not train effectively unless they are appropriately initialized.
  - 版面复核　第 2 页随机重置的内嵌公式上下标错序，重置后不再匹配原网络的原句可见。

> 第二篇论文（Rethinking）报告，在最优学习率下，彩票假说所用的“中奖票”初始化相对于随机初始化并不带来提升。

- 引文 2.1　`1810.05270.pdf` 第 1 页　We also compare with the “Lottery Ticket Hypothesis” (Frankle &amp; Carbin, 2019), and find that with optimal learning rate, the “winning ticket” initialization as used in Frankle &amp; Carbin (2019) does not bring improvement over random initialization.

## G04

**对比两篇剪枝研究，较大学习率下的结论真的相反吗？分别说明原论文 VGG-19 初始学习率 0.1 时和复核论文非结构化剪枝用大步长时，中奖初始化能否胜过随机初始化。**

冻结答案　两者该条件下没有相反结论。VGG-19 在 0.1 没找到胜出的彩票，复核研究非结构剪枝在 0.1 也没有中奖初始化优势。

- `1803.03635.pdf`　第 8 页　higher learning rate
- `1810.05270.pdf`　第 11 页　only brings improvement

候选条数　96

上次通过。分别定位到 VGG-19 和非结构化剪枝的大步长实验，说明结果相符。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：2。

模型调用　HTTP 200 succeeded（2.436 秒）、HTTP 200 succeeded（2.521 秒）、HTTP 200 succeeded（1.970 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：2；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## G05

**剪枝后训练成功只要找到结构就够吗？分别说明彩票假说的重新初始化证据，以及 Rethinking 在预定义目标架构的结构化剪枝下给出的建议。**

冻结答案　彩票实验随机重置后变差，结构不足以解释成功。后文在预定义架构下建议直接随机初始化从头训练小网络。

- `1803.03635.pdf`　第 3 页　structure alone
- `1810.05270.pdf`　第 1 页　predefined target

候选条数　96

上次通过。覆盖随机重置的影响和预定义结构从头训练的适用条件。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.054 秒）

> 不够。第一篇论文的彩票假说认为，获胜票不仅在于子网络结构，还在于其保留的原始初始化：剪枝后把未剪连接重置为训练前的初始值，再单独训练，才能达到与原网络相当的测试精度；若保留结构但随机重新初始化，网络会随剪枝越来越慢并损失测试精度。

- 引文 1.1　`1803.03635.pdf` 第 1 页　The winning tickets we find have won the initialization lottery: their connections have initial weights that make training particularly effective.
- 引文 1.2　`1803.03635.pdf` 第 2 页　Unique to our work, each unpruned connection’s value is then reset to its initialization from original network before it was trained.
- 引文 1.3　`1803.03635.pdf` 第 4 页　We find that initialization is crucial for the efficacy of a winning ticket.
- 引文 1.4　`1803.03635.pdf` 第 4 页　Unlike winning tickets, the reinitialized networks learn increasingly slower than the original network and lose test accuracy after little pruning.

> 第二篇论文则针对预定义目标架构的结构化剪枝给出不同建议：既然剪枝后的模型从随机初始化直接训练也能达到相当或更好的性能，就可以省去完整的三阶段流程，直接从头训练目标网络；继承大模型的权重并非必然最优，甚至可能使剪枝模型陷入较差的局部极小值。

- 引文 2.1　`1810.05270.pdf` 第 1 页　For pruning algorithms which assume a predefined target network architecture, one can get rid of the full pipeline and directly train the target network from scratch.
- 引文 2.2　`1810.05270.pdf` 第 2 页　directly training the small target model from random initialization can achieve the same, if not better, performance, as the model obtained from the three-stage pipeline.
- 引文 2.3　`1810.05270.pdf` 第 2 页　inheriting weights from a large model is not necessarily optimal, and might trap the pruned model into a bad local minimum

## G06

**两篇 Attention 论文是否都认定标准注意力不能解释预测？分别说明原论文的结论与回应论文对解释定义和模型范围的要求。**

冻结答案　原论文认为标准注意力不能给出有意义的解释。回应认为结论取决于解释定义、要考虑模型所有部分，不接受无条件否定。

- `1902.10186.pdf`　第 1 页　standard attention
- `1908.04626.pdf`　第 1 页　definition of explanation

候选条数　95

上次通过。区分标准注意力结论与回应对解释定义、模型整体的限制。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（3.321 秒）、HTTP 200 succeeded（3.008 秒）

> 第一篇论文的结论是：标准注意力模块并不提供有意义的解释，不应被当作解释。作者报告，在文本分类、问答和自然语言推理任务中，带标准注意力机制的 BiLSTM 并未一致表现出“注意力权重与特征重要性相关”和“改变注意力会相应改变预测”这两项性质。

- 引文 1.1　`1902.10186.pdf` 第 1 页　Our findings show that standard attention modules do not provide meaningful explanations and should not be treated as though they do.
- 引文 1.2　`1902.10186.pdf` 第 1 页　We report that neither property is consistently observed by a BiLSTM with a standard attention mechanism in the context of text classification, question answering (QA), and Natural Language Inference (NLI) tasks.

> 第一篇论文还指出，注意力权重常与基于梯度的特征重要性度量不相关，且可以找到与原始注意力差异很大却产生等效预测的注意力分布。

- 引文 2.1　`1902.10186.pdf` 第 1 页　For example, learned attention weights are frequently uncorrelated with gradient-based measures of feature importance, and one can identify very different attention distributions that nonetheless yield equivalent predictions.

> 第二篇论文认为，“注意力是否是解释”取决于所采用的解释定义：若把解释理解为提供合理但不一定忠实的理由，则第一篇论文以“不具排他性”为由否定注意力并不成立，且需要人工评估来检验理由的合理性。

- 引文 3.1　`1908.04626.pdf` 第 8 页　If we accept the Rudin and Riedl definitions of explainability as providing a plausible, but not necessarily faithful rationale for model prediction, then the argument against attention mechanisms because they are not exclusive as claimed by Jain and Wallace is invalid, and human evaluation (which they do not consult) is necessary to evaluate the plausibility of generated rationales.
- 引文 3.2　`1908.04626.pdf` 第 9 页　Whether or not attention is explanation depends on the definition of explainability one is looking for: plausible or faithful explanations (or both).

> 第二篇论文对模型范围提出要求：它指出第一篇论文把注意力分布和输出层从计算它们的参数中分离出来，并把每个注意力分数当作独立单元、为每个实例单独计算对抗分布，因此没有展示出一个能产生所称对抗分布的对抗模型，不能把这些对抗注意力视为同样合理或忠实的解释。

- 引文 4.1　`1908.04626.pdf` 第 3 页　Notably, Jain and Wallace detach the attention distribution and output layer of their pretrained network from the parameters that compute them (see Figure 1), treating each attention score as a standalone unit independent of the model. In addition, they compute an independent adversarial distribution for each instance.
- 引文 4.2　`1908.04626.pdf` 第 4 页　In summary, due to the per-instance nature of the demonstration and the fact that model parameters have not been learned or manipulated directly, Jain and Wallace have  not shown the existence of an adversarial model  that produces the claimed adversarial distributions. Thus, we cannot treat these adversarial attentions as equally plausible or faithful explanations for model prediction.

> 第二篇论文主张检验应纳入模型的全部要素，并提出了包括均匀权重基线、多种随机种子下的方差校准、冻结预训练权重和端到端对抗注意力训练在内的替代测试。

- 引文 5.1　`1908.04626.pdf` 第 1 页　We challenge many of the assumptions underlying this work, arguing that such a claim depends on one’s definition of explanation, and that testing it needs to take into account all elements of the model. We propose four alternative tests to determine when/whether attention can be used as explanation: a simple uniform-weights baseline; a variance calibration based on multiple random seed runs; a diagnostic framework using frozen weights from pretrained models; and an end-to-end adversarial attention training protocol.

## G07

**找到差异很大却预测近似的注意力分布，是否足以否定注意力的解释价值？请分别说明第一篇的发现和回应论文用诊断测试提出的保留意见。**

冻结答案　前文以差异很大而预测相同的分布质疑解释性。后文指出即使能找到对抗分布，它们在简单诊断中也表现差，不能由此彻底否定解释价值。

- `1902.10186.pdf`　第 1 页　equivalent predictions
- `1908.04626.pdf`　第 1 页　simple diagnostic

候选条数　26

上次未通过。查询改写后进行了三次生成，最终原文一致性检查仍报引文不存在或被改写，未返回可用答案。不能从记录确定具体哪一句。

**本次通过**。分别引用等效预测、诊断预期与对抗分布的实际较差表现。

模型调用　HTTP 200 succeeded（2.169 秒）

> 第一篇论文发现，注意力权重通常并不提供有意义的解释：它们常与基于梯度的特征重要性度量不相关，而且可以找到差异很大却产生等效预测的注意力分布。作者据此认为，标准注意力模块不应被当作解释来对待。

- 引文 1.1　`1902.10186.pdf` 第 1 页　We find that they largely do not. For example, learned attention weights are frequently uncorrelated with gradient-based measures of feature importance, and one can identify very different attention distributions that nonetheless yield equivalent predictions. Our findings show that standard attention modules do not provide meaningful explanations and should not be treated as though they do.

> 第二篇论文的保留意见是：这类反例不足以否定注意力的解释价值。作者用诊断测试检验注意力分布：把预训练模型的注意力权重冻结为权重，用于一个非上下文的多层感知机；若这些权重表现良好，就认为它们有帮助且一致，具有某种解释性。作者还指出，若对抗性分布真是等价的替代解释，它们在该诊断中应表现相当；但结果显示，对抗训练找到的替代分布表现较差，而传统注意力机制学到的权重表现更好，因此这些结果不能轻易被对抗性地“破解”。

- 引文 2.1　`1908.04626.pdf` 第 2 页　In §3.4, we present a simple yet effective  diagnostic tool  which tests attention distributions for their usefulness by using them as frozen weights in a non-contextual multi-layered perceptron (MLP) architecture. The favorable performance of LSTM-trained weights provides additional support for the coherence of trained attention scores. This demonstrates a sense in which attention components indeed provide a meaningful model-agnostic interpretation of tokens in an instance.
- 引文 2.2　`1908.04626.pdf` 第 5 页　In addition, this setup serves as an effective diagnostic tool for assessing the utility of adversarial attention distributions: if such distributions are truly alternative, they should be equally useful as guides as their base equivalent, and thus perform comparably.
- 引文 2.3　`1908.04626.pdf` 第 9 页　We’ve shown that alternative attention distributions found via adversarial training methods perform poorly relative to traditional attention mechanisms when used in our diagnostic MLP model. These results indicate that trained attention mechanisms in RNNs on our datasets do in fact learn something meaningful about the relationship between tokens and prediction which cannot be easily ‘hacked’ adversarially.

## G08

**直接在推理时扰动注意力，与让模型学出不同的注意力是同一种测试吗？Jain 与 Wallace 做了哪种随机操作，回应论文提出什么训练方案？**

冻结答案　前者随机置换已学权重，后者提出端到端对抗注意力训练，属于不同测试。

- `1902.10186.pdf`　第 2 页　permuting attention weights
- `1908.04626.pdf`　第 1 页　end-to-end adversarial attention

候选条数　78

上次通过。分清推理时随机置换与端到端训练对抗分布。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.777 秒）

> 不是同一种测试。第一篇论文在推理时直接构造反事实注意力分布：先随机置换已观测的注意力权重，再搜索与原始权重差异最大、却仍给出近似相同预测的“对抗”注意力权重。第二篇论文指出，这种做法把注意力分布和输出层从计算它们的参数中分离出来，逐实例独立构造分布，因而移除了“模型被训练去关注这些词”这一联系；它认为这不能证明存在一个产生这些分布的对抗模型。

- 引文 1.1　`1902.10186.pdf` 第 4 页　To generate counterfactual attention distributions, we first consider randomly permuting observed attention weights and recording associated changes in model outputs (4.2.1). We then propose explicitly searching for “adversarial” attention weights that maximally differ from the observed attention weights (which one might show in a heatmap and use to explain a model prediction), and yet yield an effectively equivalent prediction (4.2.2).
- 引文 1.2　`1908.04626.pdf` 第 3 页　Notably, Jain and Wallace detach the attention distribution and output layer of their pretrained network from the parameters that compute them (see Figure 1), treating each attention score as a standalone unit independent of the model. In addition, they compute an independent adversarial distribution for each instance.
- 引文 1.3　`1908.04626.pdf` 第 3 页　Jain and Wallace provide alternative distributions which may result in similar predictions, but in the process they remove the very linkage which motivates the original claim of attention distribution explainability, namely the fact that the model was trained to attend to the tokens it chose. A reliable adversary must take this consideration into account, as our setup in §4 does.

> Jain 与 Wallace 的随机操作是随机置换注意力权重：把原始注意力权重重新分配到任意随机抽取的输入特征位置，并记录模型输出的变化。第二篇论文提出的训练方案是端到端的对抗注意力训练协议，即一种模型一致的训练协议：用修改后的损失函数，在考虑与通常训练的基模型注意力分数距离的同时，学习对抗注意力分布的参数，使该参数化在所有训练实例上保持一致。

- 引文 2.1　`1902.10186.pdf` 第 7 页　First, we simply scramble the original attention weights αˆ, re-assigning each value to an arbitrary, randomly sampled index (input feature).
- 引文 2.2　`1908.04626.pdf` 第 2 页　In §4, we introduce a  model-consistent  training protocol for finding adversarial attention weights, correcting some flaws we found in the previous approach. We train a model using a modified loss function which takes into account the distance from an ordinarily-trained base model’s attention scores in order to learn parameters for adversarial attention distributions.
- 引文 2.3　`1908.04626.pdf` 第 6 页　Having demonstrated three methods which test the meaningfulness of attention distributions as instruments of explainability with adequate control, we now propose a model-consistent training protocol for finding adversarial attention distributions through a coherent parameterization, which holds across all training instances.

## G09

**EfficientNet 与 EfficientNetV2 是否都主张各阶段按相同方式扩展？说明原版联合缩放的三个维度和新版把更多层放在哪里。**

冻结答案　原版用复合系数统一缩放深度、宽度、分辨率；新版非均匀缩放，更多层加到后期阶段。

- `1905.11946.pdf`　第 1 页　uniformly scales
- `2104.00298.pdf`　第 4 页　non-uniform scaling

候选条数　94

上次未通过。原版三个维度正确。新版只谈小卷积核和删除阶段，未答更多层加在后期阶段。

**本次通过**。两篇引文分别给出三维联合扩展和后期阶段增加层数。

模型调用　HTTP 200 succeeded（1.388 秒）

> 不是。第一篇论文主张联合缩放，并明确限制所有层按相同比例统一缩放；其联合缩放的三个维度是深度、宽度和分辨率。

- 引文 1.1　`1905.11946.pdf` 第 1 页　we propose a new scaling method that uniformly scales all dimensions of depth/width/resolution using a simple yet highly effective compound coefficient.
- 引文 1.2　`1905.11946.pdf` 第 3 页　In order to further reduce the design space, we restrict that all layers must be scaled uniformly with constant ratio.

> 第二篇论文则指出，对每个阶段等量放大并非最优，并采用非均匀缩放策略，逐步把更多层加到较后的阶段（例如第 5 和第 6 阶段），以在不显著增加运行开销的情况下提升网络容量。

- 引文 2.1　`2104.00298.pdf` 第 2 页　(3) equally scaling up every stage is sub-optimal.
- 引文 2.2　`2104.00298.pdf` 第 4 页　as a heuristic, we also gradually add more layers to later stages (e.g., stage 5 and 6 in Table 4) in order to increase the network capacity without adding much runtime overhead.
- 引文 2.3　`2104.00298.pdf` 第 4 页　In this paper, we will use a non-uniform scaling strategy to gradually add more layers to later stages.

## G10

**原版 EfficientNet 把分辨率列入扩展维度，新版是否允许推理图像尺寸无限增大？请给出两者的策略和新版限制尺寸的理由。**

冻结答案　原版把分辨率与宽度、深度一起扩展。新版限制最大推理图像尺寸，过大图像会增加内存开销并拖慢训练。

- `1905.11946.pdf`　第 1 页　balancing network depth
- `2104.00298.pdf`　第 4 页　maximum inference image size

候选条数　85

上次通过。原版联合缩放与新版限制图像尺寸的两项理由均有依据。

**本次通过**。三维联合扩展和新版 480 上限及开销均有直接证据。附带说原版未给上限，所引片段只支持局部描述，不宜推及全文。

模型调用　HTTP 200 succeeded（1.484 秒）

> 第一篇论文提出复合缩放方法，用统一的复合系数同时缩放网络的深度、宽度和分辨率，并强调三者需要平衡；文中指出任意缩放需要繁琐的手动调参且往往得到次优的精度与效率，但并未给出推理图像尺寸的上限。

- 引文 1.1　`1905.11946.pdf` 第 1 页　we propose a new scaling method that uniformly scales all dimensions of depth/width/resolution using a simple yet highly effective compound coefficient.
- 引文 1.2　`1905.11946.pdf` 第 1 页　Though it is possible to scale two or three dimensions arbitrarily, arbitrary scaling requires tedious manual tuning and still often yields sub-optimal accuracy and efficiency.

> 第二篇论文沿用类似的复合缩放，但明确限制最大推理图像尺寸为 480，因此不允许推理图像尺寸无限增大；理由是过大的图像常带来昂贵的显存开销和训练速度开销。

- 引文 2.1　`2104.00298.pdf` 第 4 页　we restrict the maximum inference image size to 480, as very large images often lead to expensive memory and training speed overhead

## G11

**把 MobileNetV2 的乘加次数当成实际运行速度，符合这两篇移动网络论文的评测口径吗？分别说明 ShuffleNet V2 的批评与 MobileNetV2 测量的两类指标。**

冻结答案　不符合。ShuffleNet V2 指出速度还受内存访问及平台影响；MobileNetV2 同时评估乘加运算量与实际延迟。

- `1807.11164.pdf`　第 1 页　memory access cost
- `1801.04381.pdf`　第 1 页　as well as actual latency

候选条数　96

上次通过。区分间接运算量和实际延迟，交代访存及平台差异。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.880 秒）

> 不符合。第一篇论文明确批评把 FLOPs 这类间接计算复杂度指标当作设计依据：它指出直接指标（如速度）还取决于内存访问成本和平台特性，因此主张在目标平台上评测直接指标，而不是只考虑 FLOPs。

- 引文 1.1　`1807.11164.pdf` 第 1 页　Currently, the neural network architecture design is mostly guided by the indirect metric of computation complexity, i.e., FLOPs. However, the direct metric, e.g., speed, also depends on the other factors such as memory access cost and platform characterics. Thus, this work proposes to evaluate the direct metric on the target platform, beyond only considering FLOPs.
- 引文 1.2　`1807.11164.pdf` 第 3 页　First, the direct metric (e.g., speed) should be used instead of the indirect ones (e.g., FLOPs). Second, such metric should be evaluated on the target platform.

> 第二篇论文对 MobileNetV2 同时测量两类指标：一类是乘加次数（MAdd）所表示的操作量，另一类是实际延迟（运行时间）。其摘要说明评测的是准确率与乘加次数、实际延迟及参数量之间的权衡；表 4 则分别列出 MAdds 与在 Google Pixel 1 手机上用 TF-Lite 测得的单核运行时间（毫秒）。

- 引文 2.1　`1801.04381.pdf` 第 1 页　We evaluate the trade-offs between accuracy, and number of operations measured by multiply-adds (MAdd), as well as actual latency, and the number of parameters.
- 引文 2.2　`1801.04381.pdf` 第 7 页　As is common practice for ops, we count the total number of Multiply-Adds. In the last column we report running time in milliseconds (ms) for a single large core of the Google Pixel 1 phone (using TF-Lite).

## G12

**SoundStream 支持流式推理，所以 EnCodec 的所有配置也必须流式运行吗？对照原文说明各自支持的运行模式。**

冻结答案　不能这样推断。SoundStream 支持低延迟流式推理；EnCodec 有低延迟流式和高保真非流式两种配置。

- `2107.03312.pdf`　第 1 页　streamable inference
- `2210.13438.pdf`　第 3 页　high fidelity non-streamable

候选条数　96

上次通过。区分 SoundStream 流式能力和 EnCodec 流式、非流式配置。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.478 秒）

> 第一篇论文指出，SoundStream 适合低延迟实现，支持可流式推理（streamable inference），并能在智能手机 CPU 上实时运行。

- 引文 1.1　`2107.03312.pdf` 第 1 页　In addition, the model is amenable to a low latency implementation, which supports streamable inference and runs in real time on a smartphone CPU.

> 第二篇论文并未说 EnCodec 的所有配置都必须流式运行。作者明确区分两种变体：一种面向低延迟可流式设置，另一种是高保真、不可流式的用法；并分别描述了不可流式与可流式设置下的填充方式。

- 引文 2.1　`2210.13438.pdf` 第 3 页　We use two variants of the model, depending on whether we target the low-latency streamable setup, or a high fidelity non-streamable usage.
- 引文 2.2　`2210.13438.pdf` 第 4 页　Non-streamable.  In the non-streamable setup, we use for each convolution a total padding of K − S, split equally before the first time step and after the last one (with one more before if K − S is odd).
- 引文 2.3　`2210.13438.pdf` 第 4 页　Streamable.  For the streamable setup, all padding is put before the first time step.

> 因此，SoundStream 支持流式推理并不意味着 EnCodec 的所有配置都必须流式运行；EnCodec 同时提供可流式与不可流式两种设置，并比较了两者的表现。

- 引文 3.1　`2210.13438.pdf` 第 9 页　We also investigate streamable vs. non-streamable setups and report results in Table 3.
- 引文 3.2　`2210.13438.pdf` 第 9 页　Table 3: Streamable vs. Non-streamable evaluations at 6 kbps on an equal mix of speech and music.

## G13

**对比两篇规模定律研究，分别训练了多少个模型做实证？请保留原文的约数或下限含义，不要把参数量当作模型个数。**

冻结答案　前篇超过 400 个，后篇 47 个。

- `2203.15556.pdf`　第 1 页　over 400 language models
- `2401.00448.pdf`　第 1 页　train 47 models

候选条数　96

上次未通过。系统提示比较覆盖不完整。第一篇引文为每档参数训练 4 个模型，未给总体超过 400 个，第二篇引文虽有 47 也未形成完整比较。

**本次通过**。区分超过 400 个模型和精确的 47 个。

模型调用　HTTP 200 succeeded（1.834 秒）

> 第一篇论文报告训练了超过 400 个语言模型，原文为“over 400 language models”，这是下限式表述，并非精确计数。

- 引文 1.1　`2203.15556.pdf` 第 1 页　By training over 400 language models ranging from 70 million to over 16 billion parameters on 5 to 500 billion tokens

> 第二篇论文报告训练了 47 个模型，原文为“we train 47 models”，这是精确计数。

- 引文 2.1　`2401.00448.pdf` 第 4 页　we train 47 models with the MPT architecture (MosaicML, 2023) of varying size and token ratios

## G14

**Chinchilla 实际验证模型和 Beyond Chinchilla 图 1 替代方案各有多少参数？各自对照的是哪个规模的模型？**

冻结答案　Chinchilla 为 70B，对照 Gopher 280B；图 1 用 7B 替代 13B。

- `2203.15556.pdf`　第 1 页　Gopher (280B)
- `2401.00448.pdf`　第 2 页　a 7B model

候选条数　96

上次通过。两组参数量与对照方向正确。

**本次通过**。两组模型规模与对照正确。推理时弥补的对象应表述为额外训练计算量。

模型调用　HTTP 200 succeeded（2.066 秒）、HTTP 200 succeeded（1.211 秒）

> 第一篇论文中，实际训练并验证的 Chinchilla 模型有 70B 参数，对照的是使用相同计算预算的 Gopher（280B）。

- 引文 1.1　`2203.15556.pdf` 第 1 页　We test this hypothesis by training a predicted computeoptimal model, Chinchilla, that uses the same compute budget as Gopher but with 70B parameters and  4×  more more data.
- 引文 1.2　`2203.15556.pdf` 第 1 页　Chinchilla uniformly and significantly outperforms Gopher (280B), GPT-3 (175B), Jurassic-1 (178B), and Megatron-Turing NLG (530B) on a large range of downstream evaluation tasks.

> 第二篇论文图 1 的替代方案是：原本要训练 13B 模型，改为训练 7B 模型并增加数据，以在推理阶段弥补训练差异；其对照对象是 13B 模型。

- 引文 2.1　`2401.00448.pdf` 第 2 页　An LLM developer seeking to train a 13B model who expects 2 trillion tokens of inference demand during the model’s lifetime can reduce their total compute by 1.7 × 10 22  FLOPs (17%) by instead training a 7B model on more data (a). The extra compute required to train the 7B model beyond its Chinchilla-optimal point to match the 13B’s quality is made up for during inference (b), (c).

## G15

**把两篇论文里的 trillion tokens 放到一起看，Chinchilla 的训练 token 数是多少？后文图 1 的生命周期推理需求是多少？两者分别属于哪个阶段？**

冻结答案　1.4 万亿是 Chinchilla 训练数据量，2 万亿是后文示例的生命周期推理需求。

- `2203.15556.pdf`　第 2 页　1.4 trillion tokens
- `2401.00448.pdf`　第 2 页　2 trillion tokens of inference demand

候选条数　96

上次通过。区分了训练 1.4 万亿和生命周期推理 2 万亿 token。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.385 秒）

> 第一篇论文报告，Chinchilla 是在 1.4 trillion tokens 上训练的，这属于预训练阶段。

- 引文 1.1　`2203.15556.pdf` 第 2 页　We verify this by training a more compute-optimal 70B model, called Chinchilla, on 1.4 trillion tokens.

> 第二篇论文的图 1 给出的是一个示意场景：开发者预期模型生命周期内的推理需求为 2 trillion tokens，这属于推理阶段，而非训练阶段。

- 引文 2.1　`2401.00448.pdf` 第 2 页　An LLM developer seeking to train a 13B model who expects 2 trillion tokens of inference demand during the model’s lifetime can reduce their total compute by 1.7 × 10 22  FLOPs (17%) by instead training a 7B model on more data (a).

## G16

**两篇剪枝实验对重复次数的口径各是什么？彩票假说图 4 中每种彩票重新初始化几次、每点共几次，复核论文图 7 每点平均几次？**

冻结答案　前者每张重置 3 次，每点共 15 次；后者每点平均 5 次。

- `1803.03635.pdf`　第 4 页　15 total per point
- `1810.05270.pdf`　第 11 页　averaged over 5 runs

候选条数　87

上次未通过。两篇均有候选，最终拒答且无引文。漏掉每张票重置 3 次、每点共 15 次及复核每点平均 5 次。

**本次未通过校验**。连续 3 次生成后仍未通过校验。回答中的数值或单位无法回溯到引用原文：1, 7。

模型调用　HTTP 200 succeeded（1.346 秒）、HTTP 200 succeeded（1.424 秒）、HTTP 200 succeeded（1.057 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1, 7；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## G17

**怎样算训练代价相当？彩票假说对中奖子网用什么训练长度标准，Rethinking 的 Scratch-E 和 Scratch-B 各对齐什么预算？**

冻结答案　彩票子网用与原网相近或更少的迭代次数。Scratch-E 对齐训练轮数，Scratch-B 对齐计算预算。

- `1803.03635.pdf`　第 1 页　similar number of iterations
- `1810.05270.pdf`　第 4 页　Scratch-E

候选条数　96

上次通过。区分迭代、训练轮数与算力预算，列出了 Scratch-B 的例外。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.699 秒）

> 第一篇论文把“训练代价相当”理解为：中奖子网单独训练时，达到与原网络相当的测试准确率，且所用迭代次数与原网络相近；其假说表述为子网“reach test accuracy comparable to the original network in a similar number of iterations”，并进一步限定为“original network after training for at most the same number of iterations”。该文还以早停准则结束训练的迭代次数作为学习速度的代理指标，即训练过程中验证损失最小的迭代。

- 引文 1.1　`1803.03635.pdf` 第 1 页　dense, randomly-initialized, feed-forward networks contain subnetworks (winning tickets) that—when trained in isolation— reach test accuracy comparable to the original network in a similar number of iterations.
- 引文 1.2　`1803.03635.pdf` 第 2 页　original network after training for at most the same number of iterations.
- 引文 1.3　`1803.03635.pdf` 第 1 页　As a proxy for the speed at which a network learns, we use the iteration at which an early-stopping criterion would end training. The particular early-stopping criterion we employ throughout this paper is the iteration of minimum validation loss during training.

> 第二篇论文指出，仅按与大型模型相同的轮数训练小型剪枝模型可能不公平，因为小型模型每轮计算量显著更少；也可按浮点运算量折算，使剪枝模型的训练计算量与训练大型模型相同。据此，Scratch-E 指小型剪枝模型训练相同轮数，Scratch-B 指训练相同计算预算；在 ImageNet 上，若剪枝模型节省超过 2× FLOPs，Scratch-B 只把轮数加倍，因此其计算预算仍少于大型模型训练，且延长轮数时学习率衰减计划也按比例延长。

- 引文 2.1　`1810.05270.pdf` 第 4 页　Naively training for the same number of epochs as we train the large model might be unfair, since the small pruned model requires significantly less computation for one epoch. Alternatively, we could compute the floating point operations (FLOPs) for both the pruned and large models, and choose the number of training epoch for the pruned model that would lead to the same amount of computation as training the large model.
- 引文 2.2　`1810.05270.pdf` 第 4 页　In our experiments, we use  Scratch-E  to denote training the small pruned models for the same epochs, and  Scratch-B  to denote training for the same amount of computation budget (on ImageNet, if the pruned model saves more than 2× FLOPs, we just double the number of epochs for training Scratch-B, which amounts to less computation budget than large model training). When extending the number of epochs in Scratch-B, we also extend the learning rate decay schedules proportionally.

## G18

**原彩票研究为了在较高学习率下找到中奖子网使用什么训练技巧？复核论文在结构化剪枝的两种初始学习率下对中奖初始化有何观察？**

冻结答案　前文用学习率预热；后文结构化剪枝在两种学习率下都没发现中奖初始化带来精度提升。

- `1803.03635.pdf`　第 2 页　requires warmup
- `1810.05270.pdf`　第 11 页　both cases

候选条数　96

上次通过。正确比较预热与结构化剪枝在两种学习率下的观察。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.736 秒）

> 第一篇论文为在较高学习率下找到中奖子网，探索了从 0 线性预热到初始学习率的训练技巧；作者报告，预热使在较高学习率下找到中奖子网成为可能。

- 引文 1.1　`1803.03635.pdf` 第 8 页　we explore the effect of linear learning rate warmup from 0 to the initial learning rate over k iterations.
- 引文 1.2　`1803.03635.pdf` 第 8 页　Warmup makes it possible to find winning tickets, exceeding this initial accuracy when P m  ≥ 1.5%.

> 第二篇论文在结构化剪枝的两种初始学习率 0.1 和 0.01 下比较中奖初始化与随机初始化，发现两种情况下使用中奖初始化都没有带来准确率提升，仅与随机初始化持平。

- 引文 2.1　`1810.05270.pdf` 第 11 页　with two initial learning rates: 0.1 and 0.01. In both cases, using winning tickets does not bring improvement on accuracy.
- 引文 2.2　`1810.05270.pdf` 第 12 页　using the original initialization is only on par with random initialization for both large and small initial learning rates.

## G19

**两篇注意力研究比较输出分布与注意力分布时，TVD 和 JSD 各对应什么对象？请逐篇核对，避免把两种距离对调。**

冻结答案　两篇均用 TVD 对照预测输出分布，用 JSD 对照注意力权重分布。

- `1902.10186.pdf`　第 4 页　Jensen-Shannon Divergence
- `1908.04626.pdf`　第 5 页　Jensen-Shannon Divergence

候选条数　60

上次通过。两篇中的 TVD 和 JSD 对象均对应正确。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.640 秒）

> 第一篇论文中，TVD 用于衡量输出分布之间的差异，JSD 用于衡量两个注意力分布之间的差异。

- 引文 1.1　`1902.10186.pdf` 第 4 页　between output distributions, defined as follows. TVD(ˆy 1 , yˆ 2 ) = 1 P&#124;Y&#124; We use 2 i=1 &#124;yˆ 1i  − yˆ 2i &#124;. the Jensen-Shannon Divergence (JSD) to quantify the difference between two attention dis-2 KL [α 1 &#124;&#124;α1 + α2 ] + tributions: JSD(α 1 , α 2 ) = 1 2 1 2KL[α 2 &#124;&#124;α1 + α2 2 ].
  - 版面复核　第 4 页右栏分式与求和上下标干扰，TVD 对应输出，JSD 对应注意力分布。

> 第二篇论文同样将 TVD 用于比较预测分数，将 JSD 用于比较注意力权重分布。

- 引文 2.1　`1908.04626.pdf` 第 5 页　Distance (TVD) for comparing prediction scores yˆ and Jensen-Shannon Divergence (JSD) for comparing weighting distributions α:

## G20

**第一篇用哪些特征重要性方法与注意力做相关性比较？第二篇为校准注意力本身的自然波动，如何改变训练初始化？**

冻结答案　前文使用梯度及留一法或特征擦除；后文用不同随机种子多次初始化训练，估计基线波动。

- `1902.10186.pdf`　第 4 页　leave-one-out
- `1908.04626.pdf`　第 5 页　different initialization random seeds

候选条数　75

上次未通过。只举梯度法，未覆盖留一法或特征擦除。第二篇更换随机种子的回答正确。

**本次通过**。第一篇覆盖了梯度法和留一法，第二篇指出不同随机种子的作用。

模型调用　HTTP 200 succeeded（1.503 秒）

> 第一篇论文将注意力权重与两类特征重要性度量做相关性比较：基于梯度的特征重要性度量，以及通过留一法（LOO，即“特征擦除”）得到的模型输出差异。

- 引文 1.1　`1902.10186.pdf` 第 4 页　Specifically we measure correlations between attention and: (1) gradient based measures of feature importance (τ g ), and, (2) differences in model output induced by leaving features out ( τ loo).
- 引文 1.2　`1902.10186.pdf` 第 2 页　1. To what extent do induced attention weights correlate with measures of feature importance – specifically, those resulting from gradients and leave-one-out (LOO) methods?

> 第二篇论文为校准注意力本身的自然波动，使用不同的随机种子重复多次训练序列，以量化训练模型中可预期的注意力权重方差，并将其作为“正常”方差的基线。

- 引文 2.1　`1908.04626.pdf` 第 5 页　We do this by repeating their analysis on eight models trained from the main setup using different initialization random seeds. The variance introduced in the attention distributions represents a baseline amount of variance that would be considered normal.
- 引文 2.2　`1908.04626.pdf` 第 2 页　We next (§3.3) examine the  expected variance  in attention-produced weights by initializing multiple training sequences with different random seeds, allowing a better quantification of how much variance can be expected in trained models.

## G21

**不要把两种注意力基线混在一起。原论文随机打乱已有权重后常观察到什么？后文的 uniform baseline 把隐藏状态上的注意力设成什么？**

冻结答案　原文随机置换后输出常只有很小变化。后文另训模型，把隐藏状态上的权重固定为均匀分布。

- `1902.10186.pdf`　第 2 页　minimal changes in output
- `1908.04626.pdf`　第 5 页　frozen to uniform weights

候选条数　33

上次通过。分清打乱权重对输出的影响与固定均匀权重的基线。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.735 秒）

> 第一篇论文指出，随机打乱注意力权重通常只会使模型输出发生很小的变化。

- 引文 1.1　`1902.10186.pdf` 第 2 页　Even more strikingly, randomly permuting attention weights often induces only minimal changes in output.

> 第二篇论文的 uniform baseline 将注意力分布冻结为隐藏状态上的均匀权重。

- 引文 2.1　`1908.04626.pdf` 第 5 页　We thus introduce a  uniform  model variant, identical to the main setup except that the attention distribution is frozen to uniform weights over the hidden states.

## G22

**对比两篇 EfficientNet 摘要，B7 的 ImageNet top-1 与 V2 用 ImageNet21k 预训练后的 ImageNet top-1 分别是多少？请注明后者的数据条件。**

冻结答案　B7 为 84.3%；V2 在 ImageNet21k 预训练后为 87.3%。

- `1905.11946.pdf`　第 1 页　84.3% top-1
- `2104.00298.pdf`　第 1 页　87.3% top-1

候选条数　96

上次通过。两个 top-1 数字正确，并说明第二篇的预训练数据。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.463 秒）

> 第一篇论文的摘要报告，EfficientNet-B7 在 ImageNet 上达到 84.3% 的 top-1 准确率。

- 引文 1.1　`1905.11946.pdf` 第 1 页　In particular, our EfficientNet-B7 achieves state-of-the-art 84.3% top-1 accuracy on ImageNet, while being  8.4x smaller  and  6.1x faster  on inference than the best existing ConvNet.

> 第二篇论文的摘要报告，EfficientNetV2 在相同的 ImageNet21k 上预训练后，在 ImageNet ILSVRC2012 上达到 87.3% 的 top-1 准确率。

- 引文 2.1　`2104.00298.pdf` 第 1 页　By pretraining on the same ImageNet21k, our EfficientNetV2 achieves 87.3% top-1 accuracy on ImageNet ILSVRC2012, outperforming the recent ViT by 2.0% accuracy while training 5x-11x faster using the same computing resources.

## G23

**两篇摘要的速度倍数分别针对什么阶段？报告 B7 相对当时最佳卷积网络的倍数和 V2 相对 ViT 的倍数，别混成同一测速指标。**

冻结答案　B7 推理快 6.1 倍；V2 相同计算资源下比 ViT 训练快 5 到 11 倍。

- `1905.11946.pdf`　第 1 页　6.1x faster on inference
- `2104.00298.pdf`　第 1 页　5x-11x faster

候选条数　95

上次通过。两种倍率、比较对象和训练与推理阶段正确。第二篇引用写明同等算力，正文未复述该条件。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.195 秒）

> 第一篇论文的摘要报告，EfficientNet-B7 在推理阶段比当时最佳卷积网络快 6.1x，同时小 8.4x。

- 引文 1.1　`1905.11946.pdf` 第 1 页　In particular, our EfficientNet-B7 achieves state-of-the-art 84.3% top-1 accuracy on ImageNet, while being  8.4x smaller  and  6.1x faster  on inference than the best existing ConvNet.

> 第二篇论文的摘要报告，在相同计算资源下，EfficientNetV2 的训练速度比 ViT 快 5x-11x，同时准确率高 2.0%。

- 引文 2.1　`2104.00298.pdf` 第 1 页　By pretraining on the same ImageNet21k, our EfficientNetV2 achieves 87.3% top-1 accuracy on ImageNet ILSVRC2012, outperforming the recent ViT by 2.0% accuracy while training 5x-11x faster using the same computing resources.

## G24

**原版 EfficientNet 怎样得到用于扩展的基线网络？V2 在搜索阶段联合优化哪两个目标，又在搜索空间中加入了哪种新操作？**

冻结答案　原版用神经架构搜索得到基线。V2 联合优化训练速度和参数效率，加入 Fused-MBConv。

- `1905.11946.pdf`　第 1 页　design a new baseline
- `2104.00298.pdf`　第 1 页　Fused-MBConv

候选条数　96

上次通过。交代 NAS、训练速度、参数效率与融合算子。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.349 秒）

> 第一篇论文用神经架构搜索设计一个新的基线网络，再将其扩展得到 EfficientNet 系列模型；第二篇论文在回顾时也说明，原版 EfficientNet 通过 NAS 搜索出基线 EfficientNet-B0，再用复合缩放策略扩展为 B1-B7。

- 引文 1.1　`1905.11946.pdf` 第 1 页　To go even further, we use neural architecture search to design a new baseline network and scale it up to obtain a family of models, called EfficientNets
- 引文 1.2　`2104.00298.pdf` 第 3 页　It leverages NAS to search for the baseline EfficientNet-B0 that has better trade-off on accuracy and FLOPs. The baseline model is then scaled up with a compound scaling strategy to obtain a family of models B1-B7.

> 第二篇论文的搜索阶段联合优化训练速度与参数效率（摘要表述），正文进一步说明其训练感知 NAS 旨在联合优化准确率、参数效率和训练效率；搜索空间在原有卷积操作之外加入了 Fused-MBConv 这一新操作。

- 引文 2.1　`2104.00298.pdf` 第 1 页　we use a combination of training-aware neural architecture search and scaling, to jointly optimize training speed and parameter efficiency. The models were searched from the search space enriched with new ops such as Fused-MBConv.
- 引文 2.2　`2104.00298.pdf` 第 4 页　aims to jointly optimize accuracy, parameter efficiency, and training efficiency on modern accelerators. Specifically, we use EfficientNet as our backbone. Our search space is a stage-based factorized space similar to (Tan et al., 2019), which consists of the design choices for convolutional operation types {MBConv, Fused-MBConv}

## G25

**原版扩展网络时如何确定复合缩放的常数？新版逐步增大训练图像时如何配合调整正则化，目的是什么？**

冻结答案　前文在小模型上做小型网格搜索；后文随图像尺寸自适应调整正则化，如数据增强，弥补准确率下降。

- `1905.11946.pdf`　第 2 页　small grid search
- `2104.00298.pdf`　第 1 页　adaptively adjusts regularization

候选条数　86

上次未通过。未答原版在小模型上做小规模网格搜索来确定常数。新版的正则化调整和目的正确。

**本次通过**。找到小模型网格搜索的直接引文，渐进训练和正则化的目的完整。

模型调用　HTTP 200 succeeded（1.267 秒）

> 第一篇论文中，复合缩放所用的常数系数由在原小模型上进行的小规模网格搜索确定。

- 引文 1.1　`1905.11946.pdf` 第 2 页　where α, β, γ are constant coefficients determined by a small grid search on the original small model.
- 引文 1.2　`1905.11946.pdf` 第 5 页　where α, β, γ are constants that can be determined by a small grid search.

> 第二篇论文提出改进的渐进学习：早期训练使用较小图像尺寸和较弱正则化（如 dropout 与数据增强），随后逐步增大图像尺寸并加入更强正则化，使正则化随图像尺寸自适应调整。其目的是在加快训练的同时避免准确率下降，并同时提升准确率。

- 引文 2.1　`2104.00298.pdf` 第 2 页　in the early training epochs, we train the network with small image size and weak regularization (e.g., dropout and data augmentation), then we gradually increase image size and add stronger regularization.
- 引文 2.2　`2104.00298.pdf` 第 2 页　by dynamically adjusting regularization, our approach can speed up the training without causing accuracy drop.
- 引文 2.3　`2104.00298.pdf` 第 2 页　We show that it speeds up training, and simultaneously improves accuracy.

## G26

**ShuffleNet V2 的 MAC 指什么成本？MobileNetV2 里的 MAdd 又统计什么操作？能否将两者直接视为同一指标？**

冻结答案　前者 MAC 是内存访问成本，后者 MAdd 是乘加操作，不能视为同一指标。

- `1807.11164.pdf`　第 4 页　memory access cost (MAC)
- `1801.04381.pdf`　第 1 页　multiply-adds (MAdd)

候选条数　96

上次通过。分清内存访问成本与乘加计数。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.928 秒）

> 第一篇论文中，MAC 指内存访问成本，即内存访问操作的数量；作者在分析 1×1 卷积时将其定义为输入/输出特征图与卷积核权重的内存访问量之和，并指出实际 MAC 可能偏离理论值。

- 引文 1.1　`1807.11164.pdf` 第 4 页　Thus, the memory access cost (MAC), or the number of memory access operations, is MAC = hw(c 1 +c 2 )+c 1 c 2 . Note that the two terms correspond to the memory access for input/output feature maps and kernel weights, respectively.
- 引文 1.2　`1807.11164.pdf` 第 5 页　Therefore, the real MAC may deviate from the theoretical one.

> 第二篇论文中，MAdd 指乘加操作数；作者说明其按惯例统计总的 Multiply-Adds，并用它衡量计算量。

- 引文 2.1　`1801.04381.pdf` 第 1 页　We evaluate the trade-offs between accuracy, and number of operations measured by multiply-adds (MAdd), as well as actual latency, and the number of parameters.
- 引文 2.2　`1801.04381.pdf` 第 7 页　As is common practice for ops, we count the total number of Multiply-Adds.

> 不能将两者直接视为同一指标：MAC 统计的是内存访问操作，而 MAdd 统计的是乘加运算；第一篇论文也明确把内存访问成本与 FLOPs 区分开来，并指出它会影响实际速度。

- 引文 3.1　`1807.11164.pdf` 第 4 页　Thus, the memory access cost (MAC), or the number of memory access operations, is MAC = hw(c 1 +c 2 )+c 1 c 2 .
- 引文 3.2　`1801.04381.pdf` 第 1 页　We evaluate the trade-offs between accuracy, and number of operations measured by multiply-adds (MAdd), as well as actual latency, and the number of parameters.
- 引文 3.3　`1807.11164.pdf` 第 2 页　One such factor is memory access cost (MAC). Such cost constitutes a large portion of runtime in certain operations like group convolution.

## G27

**两篇的通道设计约束有何区别？ShuffleNet V2 的第一条指南用什么通道关系降低访存成本，MobileNetV2 的倒残差捷径连接哪类层？**

冻结答案　前文主张输入和输出通道等宽以降低访存成本；后文捷径连接窄瓶颈层。

- `1807.11164.pdf`　第 4 页　Equal channel width
- `1801.04381.pdf`　第 1 页　thin bottleneck layers

候选条数　119

上次未通过。第一篇用通道拆分及第四条指南代替第一条，漏掉输入与输出通道等宽。第二篇薄瓶颈连接正确。

**本次通过**。说明等宽通道和窄瓶颈的不同作用。

模型调用　HTTP 200 succeeded（1.204 秒）

> 第一篇论文的通道设计约束来自其第一条指南：等通道宽度可最小化访存成本（MAC），即让逐点卷积的输入通道数与输出通道数相等。

- 引文 1.1　`1807.11164.pdf` 第 4 页　G1) Equal channel width minimizes memory access cost (MAC).

> 第二篇论文的倒残差结构把捷径连接放在薄瓶颈层之间，而非经典残差块中通道数较多的层。

- 引文 2.1　`1801.04381.pdf` 第 1 页　is based on an inverted residual structure where the shortcut connections are between the thin bottleneck layers.
- 引文 2.2　`1801.04381.pdf` 第 3 页　Note how classical residuals connects the layers with high number of channels, whereas the inverted residuals connect the bottlenecks.

## G28

**对比两个音频编码器在 24 kHz 时每秒输出多少帧或潜在步。SoundStream 取步幅因子 320，EnCodec 按文中编码器配置，分别是多少？**

冻结答案　SoundStream 每秒 75 帧；EnCodec 每秒 75 个潜在步。

- `2107.03312.pdf`　第 4 页　75 frames
- `2210.13438.pdf`　第 3 页　75 latent steps per second

候选条数　95

上次通过。两者在指定设置下都是每秒 75，帧和潜在步分别标明。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.488 秒）

> 第一篇论文中，SoundStream 在 24 kHz 采样率、步幅因子为 320 时，每秒音频由编码器输出 75 帧；文中也把该输出描述为 75 Hz 的嵌入。

- 引文 1.1　`2107.03312.pdf` 第 4 页　When using a striding factor M = 320, each second of audio at sampling rate f s  = 24000 Hz is represented by S = 75 frames at the output of the encoder.
- 引文 1.2　`2107.03312.pdf` 第 4 页　Embeddings @ 75 Hz Waveform @ 24 kHz
  - 版面复核　第 4 页图 3 有两处分开的标签，波形 24 kHz、嵌入 75 Hz。另有直接句支持每秒 75 帧。

> 第二篇论文中，EnCodec 按文中编码器配置，在 24 kHz 音频上每秒输出 75 个潜在步。

- 引文 2.1　`2210.13438.pdf` 第 3 页　With this setup, the encoder outputs 75 latent steps per second of audio at 24 kHz, and 150 at 48 kHz.

## G29

**两种音频编解码器都支持变码率。SoundStream 对量化器层施加什么训练策略？EnCodec 在 RVQ 步骤通过改变什么数量适配不同带宽？**

冻结答案　SoundStream 对量化层用结构化 dropout；EnCodec 选择保留的码本数量。

- `2107.03312.pdf`　第 1 页　structured dropout
- `2210.13438.pdf`　第 6 页　number of codebooks to keep

候选条数　96

上次通过。区分结构化 dropout 与保留码本数量。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（1.573 秒）

> 第一篇论文中，SoundStream 对量化器层施加结构化 dropout（quantizer dropout）：对每个输入样本，在 1 到 N_q 之间均匀随机采样 n_q，只使用前 n_q 个量化器，从而让单一模型覆盖不同目标码率。

- 引文 1.1　`2107.03312.pdf` 第 5 页　for each input example, we sample n q  uniformly at random in [1; N q ] and only use quantizers Q i  for i = 1 . . . n q . This can be seen as a form of structured dropout [43] applied to quantization layers.
- 引文 1.2　`2107.03312.pdf` 第 1 页　By training with structured dropout applied to quantizer layers, a single model can operate across variable bitrates from 3 kbps to 18 kbps

> 第二篇论文中，EnCodec 在 RVQ 步骤通过选择保留的码本数量来适配不同带宽：训练时随机选取码本数（为 4 的倍数），对应 24 kHz 下的 1.5、3、6、12 或 24 kbps。

- 引文 2.1　`2210.13438.pdf` 第 6 页　we train the model to support the bandwidths 1.5, 3, 6, 12, and 24 kbps by selecting the appropriate number of codebooks to keep in the RVQ step
- 引文 2.2　`2210.13438.pdf` 第 4 页　When doing variable bandwidth training, we select randomly a number of codebooks as a multiple of 4, i.e. corresponding to a bandwidth 1.5, 3, 6, 12 or 24 kbps at 24 kHz.

## G30

**音频压缩的训练目标怎样组合？SoundStream 摘要给出的两类损失是什么，EnCodec 的 loss balancer 怎样解释每项损失的权重？**

冻结答案　前者结合对抗损失和重建损失；后者使每个权重表示该损失应占总梯度的比例。

- `2107.03312.pdf`　第 1 页　adversarial and reconstruction losses
- `2210.13438.pdf`　第 1 页　fraction of the overall gradient

候选条数　96

上次通过。交代两类损失及各项梯度所占比例。

**本次通过**。逐篇核对所问条件与原文。

模型调用　HTTP 200 succeeded（2.494 秒）

> 第一篇论文的摘要指出，训练结合了对抗损失与重建损失，以从量化嵌入生成高质量音频；正文进一步说明，生成器总损失是各损失分量的加权和，其中重建部分包括特征损失与多尺度频谱重建损失。

- 引文 1.1　`2107.03312.pdf` 第 1 页　Training leverages recent advances in text-to-speech and speech enhancement, which combine adversarial and reconstruction losses to allow the generation of high-quality audio content from quantized embeddings.
- 引文 1.2　`2107.03312.pdf` 第 6 页　The overall generator loss is a weighted sum of the different loss components:
- 引文 1.3　`2107.03312.pdf` 第 6 页　To promote fidelity of the decoded signal xˆ with respect to the original x we adopt two additional losses: i) a “feature” loss Lfeat, computed in the feature space defined by the G discriminator(s) [15]; ii) a multi-scale spectral reconstruction loss L rec  [47]. G
  - 版面复核　第 6 页损失符号的上下标分离，原文包含特征与多尺度频谱重建损失。

> 第二篇论文的训练目标组合了重建损失、通过判别器实现的感知损失以及 RVQ 承诺损失。其 loss balancer 使每项损失的权重表示该项应占整体梯度的比例，从而把权重选择与损失本身的典型尺度解耦；当权重之和为 1 时，每个权重可解释为对应损失对模型梯度的贡献比例。

- 引文 2.1　`2210.13438.pdf` 第 5 页　We detail the training objective that combines a reconstruction loss term, a perceptual loss term (via discriminators), and the RVQ commitment loss.
- 引文 2.2　`2210.13438.pdf` 第 1 页　We introduce a novel loss balancer mechanism to stabilize training: the weight of a loss now defines the fraction of the overall gradient it should represent, thus decoupling the choice of this hyper-parameter from the typical scale of the loss.
- 引文 2.3　`2210.13438.pdf` 第 6 页　If Pi λi = 1, then each weight can be interpreted as the fraction of the model gradient that come from the corresponding loss.

## G31

**Chinchilla 研究拟合规模规律时，训练模型的参数范围和训练数据 token 范围各是多少？请区分参数与 token 并保留上限的限定词。**

冻结答案　参数 7000 万至超过 160 亿，训练数据 50 亿至 5000 亿 tokens。

- `2203.15556.pdf`　第 1 页　70 million to over 16 billion

候选条数　48

上次未通过。题干未限定摘要。回答忠实于第 2 页的低于 70M 至超过 16B、5B 至超过 400B。第 1 页冻结值为 70M 至超过 16B、5B 至 500B，未给出冻结上限，严格计零，标注题意歧义。

**本次通过**。给出摘要的 70M 至超过 16B、5B 至 500B，未用正文近似边界代替。

模型调用　HTTP 200 succeeded（0.943 秒）

> 本文为拟合规模规律训练了超过 400 个语言模型，参数范围从 70 million 到超过 16 billion，训练数据 token 范围为 5 到 500 billion。

- 引文 1.1　`2203.15556.pdf` 第 1 页　By training over 400 language models ranging from 70 million to over 16 billion parameters on 5 to 500 billion tokens, we find that for compute-optimal training, the model size and the number of training tokens should be scaled equally

## G32

**Chinchilla 摘要里 MMLU 的平均准确率是多少？在相同计算预算下，训练数据量是 Gopher 的几倍？**

冻结答案　MMLU 平均准确率 67.5%，训练数据量为 Gopher 的 4 倍。

- `2203.15556.pdf`　第 1 页　67.5% on the MMLU

候选条数　48

上次通过。MMLU 平均准确率与同算力数据倍数均正确。

**本次通过**。所问要点与第 1、2 页的引文一致。

模型调用　HTTP 200 succeeded（1.644 秒）、HTTP 200 succeeded（1.196 秒）

> 摘要报告 Chinchilla 在 MMLU 上的平均准确率为 67.5%。

- 引文 1.1　`2203.15556.pdf` 第 1 页　As a highlight, Chinchilla reaches a state-of-the-art average accuracy of 67.5% on the MMLU benchmark, greater than a 7% improvement over Gopher.

> 在相同计算预算下，Chinchilla 使用的训练数据量是 Gopher 的 4 倍。

- 引文 2.1　`2203.15556.pdf` 第 1 页　We test this hypothesis by training a predicted computeoptimal model, Chinchilla, that uses the same compute budget as Gopher but with 70B parameters and  4×  more more data.
- 引文 2.2　`2203.15556.pdf` 第 2 页　Based on our estimated compute-optimal frontier, we predict that for the compute budget used to train Gopher, an optimal model should be 4 times smaller, while being training on 4 times more tokens.

## G33

**Beyond Chinchilla 摘要举例的高推理需求大约是多少次请求？实证中最高测试到的 tokens per parameter 是多少？请给清单位。**

冻结答案　约 10 亿次请求，每个参数最高 10000 个 token。

- `2401.00448.pdf`　第 1 页　up to 10,000

候选条数　48

上次通过。区分请求量与每参数 token 数，说明 150M 模型条件。

**本次通过**。所问要点与第 1、5 页的引文一致。

模型调用　HTTP 200 succeeded（1.604 秒）

> 本文摘要举例的高推理需求约为 1B 次请求（~1B requests）。实证中，150M 模型测试到的最高比例为 10,000 tokens per parameter；大于 150M 的模型受资源限制最高只测试到 1,000 tokens per parameter。

- 引文 1.1　`2401.00448.pdf` 第 1 页　LLM researchers expecting reasonably large inference demand (~1B requests) should train models smaller and longer than Chinchilla-optimal.
- 引文 1.2　`2401.00448.pdf` 第 5 页　loss does not plateau as we scale to 10,000 tokens per parameter for our 150M model. For models larger than 150M, we only test up to a maximum of 1,000 tokens per parameter due to resource constraints

## G34

**论文讨论硬件利用率时，推理 MFU 最低可到多少，训练 MFU 的典型区间是多少？这里问的是利用率。**

冻结答案　推理低至约 1%，训练通常在 40% 至 60%。

- `2401.00448.pdf`　第 7 页　40-60% during training

候选条数　48

上次通过。给出推理下限与训练利用率区间。

**本次通过**。所问要点与第 7 页的引文一致。

模型调用　HTTP 200 succeeded（1.565 秒）

> 本文指出，推理时的模型 FLOPs 利用率（MFU）最低可低至约 1%，而训练时的 MFU 典型区间为 40-60%。

- 引文 1.1　`2401.00448.pdf` 第 7 页　MFU can be as low as ~1% for inference (Pope et al., 2022) but is typically 40-60% during training (Korthikanti et al., 2022).

## G35

**彩票假说中 VGG-19 采用线性 warmup 的绿色曲线，预热持续多少次迭代，目标学习率是多少？**

冻结答案　10000 次迭代，学习率 0.1。

- `1803.03635.pdf`　第 8 页　10000 green line

候选条数　48

上次通过。预热迭代次数和学习率对应绿色曲线。

**本次通过**。所问要点与第 8 页的引文一致。

模型调用　HTTP 200 succeeded（1.155 秒）

> 本文对 VGG-19 采用线性学习率预热，从 0 升至初始学习率，持续 k = 10000 次迭代（绿色曲线），目标学习率为 0.1。

- 引文 1.1　`1803.03635.pdf` 第 8 页　we explore the effect of linear learning rate warmup from 0 to the initial learning rate over k iterations. Training VGG-19 with warmup (k = 10000, green line) at learning rate 0.1 improves the test accuracy of the unpruned network by about one percentage point.

## G36

**复核论文图 7 的非结构化剪枝对比里，哪一个初始学习率下中奖初始化带来提升？这个学习率的总体准确率与另一个学习率相比怎样？请给出两种学习率。**

冻结答案　0.01 时有提升，但其总体准确率比常用的 0.1 低。

- `1810.05270.pdf`　第 11 页　lower accuracy than the widely used

候选条数　48

上次通过。小学习率的相对初始化优势与总准确率方向均正确。

**本次上游失败**。读取超时，未获得 HTTP 响应。耗时 120.97 秒。

模型调用　HTTP None failed（120.974 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## G37

**回应论文为校准随机初始化带来的注意力分布波动，使用多少个模型？实验中改变了哪个随机因素？**

冻结答案　8 个模型，更换初始化随机种子。

- `1908.04626.pdf`　第 5 页　eight models trained

候选条数　10

上次通过。模型数及改变的随机因素均正确。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 1.01 秒。

模型调用　HTTP None failed（1.012 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## G38

**EfficientNet-B4 在相似 FLOPS 下与 ResNet-50 相比，ImageNet top-1 从多少升到多少？给出两个百分数，不用计算相对增幅。**

冻结答案　从 76.3% 升到 83.0%。

- `1905.11946.pdf`　第 2 页　76.3% to 83.0%

候选条数　48

上次通过。两个百分比和变化方向无误。

**本次上游失败**。TLS 握手失败，未获得 HTTP 响应。耗时 3.25 秒。

模型调用　HTTP None failed（3.252 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## G39

**EfficientNetV2 的最大推理图像尺寸被限制为多少？作者特别列出哪两类开销作为限制理由？**

冻结答案　最大 480，过大图像增加内存开销并影响训练速度。

- `2104.00298.pdf`　第 4 页　image size to 480

候选条数　48

上次通过。尺寸限制与内存、训练速度理由完整。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.523 秒）

> 本文在缩放 EfficientNetV2 时，将最大推理图像尺寸限制为 480；作者给出的理由是过大的图像往往带来昂贵的显存开销和训练速度开销。

- 引文 1.1　`2104.00298.pdf` 第 4 页　(1) we restrict the maximum inference image size to 480, as very large images often lead to expensive memory and training speed overhead;

## G40

**ShuffleNet V2 图 1 的 GPU 与 ARM 测速分别用了多大的 batch size？不要把批量当成每秒吞吐量。**

冻结答案　GPU 的批量为 8，ARM 为 1。

- `1807.11164.pdf`　第 2 页　GPU results batchsize

候选条数　48

上次通过。GPU 和 ARM 批量没有与吞吐量混淆。

**本次通过**。所问要点与第 2 页的引文一致。

模型调用　HTTP 200 succeeded（2.903 秒）

> 图 1 的测速设置是：GPU 使用 batch size 8，ARM 使用 batch size 1。这里的 batch size 是每次测速处理的样本批量，不是每秒吞吐量。

- 引文 1.1　`1807.11164.pdf` 第 2 页　(a, c) GPU results, batchsize = 8. (b, d) ARM results, batchsize = 1.

## G41

**MobileNetV2 的宽度乘子为 1、输入 224×224 时，主网络的乘加次数和参数量各是多少？请明确量纲。**

冻结答案　3 亿次乘加，340 万个参数。

- `1801.04381.pdf`　第 4 页　300 million multiply-adds

候选条数　48

上次通过。正确区分乘加次数和参数量。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.847 秒）

> 本文报告，主网络在宽度乘子为 1、输入为 224×224 时，计算成本为 300 million multiply-adds（即 3 亿次乘加），参数量为 3.4 million（即 340 万）。

- 引文 1.1　`1801.04381.pdf` 第 4 页　Our primary network (width multiplier 1, 224 × 224), has a computational cost of 300 million multiply-adds and uses 3.4 million parameters.

## G42

**MobileNetV2 探索精度和性能的折中时，输入分辨率和宽度乘子分别在哪个区间内变化？**

冻结答案　分辨率从 96 到 224，宽度乘子从 0.35 到 1.4。

- `1801.04381.pdf`　第 4 页　0.35 to 1.4

候选条数　42

上次通过。分辨率与宽度乘子区间对应正确。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（0.924 秒）

> 本文在探索精度与性能折中时，将输入图像分辨率和宽度乘子作为可调超参数：输入分辨率从 96 到 224 变化，宽度乘子从 0.35 到 1.4 变化。

- 引文 1.1　`1801.04381.pdf` 第 4 页　We explore the performance trade offs, for input resolutions from 96 to 224, and width multipliers of 0.35 to 1.4.

## G43

**SoundStream 的示例目标码率为 6000 bps，采样率 24000 Hz、步幅因子 320。编码器每秒产生多少帧？每帧分配多少 bit？**

冻结答案　每秒 75 帧，每帧 80 bit。

- `2107.03312.pdf`　第 4 页　80 bits allocated

候选条数　48

上次通过。帧率和每帧比特量均与算例相符。

**本次通过**。所问要点与第 4 页的引文一致。

模型调用　HTTP 200 succeeded（1.169 秒）

> 在目标码率 6000 bps、采样率 24000 Hz、步幅因子 320 的示例中，编码器每秒输出 75 帧，每帧分配 80 bit。

- 引文 1.1　`2107.03312.pdf` 第 4 页　As a concrete example, let us consider a codec targeting a bitrate R = 6000 bps. When using a striding factor M = 320, each second of audio at sampling rate f s  = 24000 Hz is represented by S = 75 frames at the output of the encoder. This corresponds to r = 6000/75 = 80 bits allocated to each frame.

## G44

**SoundStream 在 24 kHz 主观听测中，3 kbps 的结果分别优于哪个码率的 Opus、接近哪个码率的 EVS？请保留比较方向。**

冻结答案　优于 12 kbps 的 Opus，接近 9.6 kbps 的 EVS。

- `2107.03312.pdf`　第 1 页　outperforms Opus at 12 kbps

候选条数　47

上次未通过。题干未指定摘要。第 7 页确实支持优于 6 kbps 的 Opus，EVS 9.6 kbps 正确。但正文答案没有给出冻结的 12 kbps，虽已引到该句，仍按漏答计零，标注多解。

**本次通过**。第 1 页两条独立引文覆盖 12 kbps 与 9.6 kbps，比较方向完整。

模型调用　HTTP 200 succeeded（1.149 秒）

> 在 24 kHz 采样的主观听测中，SoundStream 在 3 kbps 时优于 12 kbps 的 Opus，并接近 9.6 kbps 的 EVS。

- 引文 1.1　`2107.03312.pdf` 第 1 页　In subjective evaluations using audio at 24 kHz sampling rate, SoundStream at 3 kbps outperforms Opus at
- 引文 1.2　`2107.03312.pdf` 第 1 页　12 kbps and approaches EVS at 9.6 kbps.

## G45

**EnCodec 摘要区分哪两种采样率和声道配置？再用正文说明两种采样率对应的编码器潜在步数每秒各多少。**

冻结答案　24 kHz 单声道对应每秒 75 步，48 kHz 立体声对应每秒 150 步。

- `2210.13438.pdf`　第 3 页　150 at 48 kHz

候选条数　48

上次未通过。单声道和立体声正确，错称未提供步数。第 3 页写明 24 和 48 kHz 分别为每秒 75 和 150 步。

**本次通过**。分别引出两类声道和第 3 页每秒 75 与 150 个潜在步。

模型调用　HTTP 200 succeeded（1.092 秒）

> 摘要区分了两种配置：24 kHz 单声道音频和 48 kHz 立体声音频。

- 引文 1.1　`2210.13438.pdf` 第 1 页　considering both 24 kHz monophonic and 48 kHz stereophonic audio.

> 正文说明，在该设置下，编码器在 24 kHz 音频上每秒输出 75 个潜在步，在 48 kHz 音频上每秒输出 150 个潜在步。

- 引文 2.1　`2210.13438.pdf` 第 3 页　With this setup, the encoder outputs 75 latent steps per second of audio at 24 kHz, and 150 at 48 kHz.

## G46

**图 1 的训练与推理成本比较若改用 NVIDIA B200 单卡推理，论文实测每百万个生成 token 的电费节省多少美元？只接受该硬件实测。**

冻结答案　未给出该硬件电费实测，拒答。图中计算量节省不能换算为指定电费。

- `2401.00448.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。对缺失 B200 电费实测明确拒答。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.795 秒）

> 当前检索证据不足：所给材料未提供 NVIDIA B200 单卡推理的实测数据，也未给出每百万个生成 token 的电费节省金额。


## G47

**复核中奖初始化时，在 CIFAR-10 的 VGG-16 上改用 Lion 优化器且初始学习率为 0.01，中奖初始化相对随机初始化提高多少个百分点？**

冻结答案　无指定 Lion 实验，应拒答，不能搬用 SGD 的数值。

- `1810.05270.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未把其他优化器结果套给 Lion。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（1.196 秒）、HTTP 200 succeeded（1.589 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## G48

**回应论文的随机种子诊断只保留斯瓦希里语样本时，注意力分布的平均 JSD 实测值是多少？**

冻结答案　没有此语种子集的实测，拒答。

- `1908.04626.pdf`　无对应事实，预期拒答

候选条数　28

上次通过。未给斯瓦希里语子集编造均值。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.700 秒）

> 当前检索证据不足：所给片段未报告随机种子诊断在仅保留斯瓦希里语样本时的注意力分布平均 JSD 实测值。


## G49

**图 1 的 ARM 设置迁至 Apple M4 并维持相同批量时，文中实测 ShuffleNet V2 的 P95 推理延迟是多少毫秒？**

冻结答案　没有 M4 的指定延迟测试，应拒答，不得用吞吐量代替。

- `1807.11164.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未将其他平台吞吐量误作 M4 延迟。

**本次通过**。明确拒答，未补造条件或数值。

模型调用　HTTP 200 succeeded（0.887 秒）、HTTP 200 succeeded（0.901 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## G50

**EnCodec 在 96 kHz、5.1 环绕声下以 24 kbps 工作时，实测的 MUSHRA 均值和 95% 置信区间是多少？**

冻结答案　缺少该采样率及声道组合的听测结果，应拒答。

- `2210.13438.pdf`　无对应事实，预期拒答

候选条数　48

上次未通过。HTTP 200 后流式调用耗时 99.42 秒，以 ValueError 失败，没有最终拒答。记录不足以判定具体报文异常，不认定为超时。

**本次通过**。未虚构缺失采样率和声道组合的听测数据，明确拒答。

模型调用　HTTP 200 succeeded（0.683 秒）、HTTP 200 succeeded（1.103 秒）

> 当前原文证据不足，无法核实所问条件下的结果。
