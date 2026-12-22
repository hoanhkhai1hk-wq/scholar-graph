# 五轮复测逐题记录

页码按 PDF 文件页序计。上次取前四轮最近联合复测和第五轮首次盲测。核对过程和计分规则见[验收报告](README.md)。

## B01

**Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？**

冻结答案　同一层神经元的输入，针对单个训练样本。

- `1607.06450v1.pdf`　第 1 页　neurons in a layer on a single training case

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.268 秒）

> 本文指出，Layer Normalization 在一次计算中，用同一层内所有神经元的求和输入来计算归一化所需的均值和方差，并且这些统计量是在单个训练样本上得到的。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- 引文 1.2　`1607.06450v1.pdf` 第 2 页　We, thus, compute the layer normalization statistics over all the hidden units in the same layer as follows:

> 因此，参与计算的是该层全部隐藏单元的求和输入，而不是跨多个训练样本的输入；不同训练样本各自有不同的归一化项，同一层内的所有隐藏单元共享同一组均值和方差。

- 引文 2.1　`1607.06450v1.pdf` 第 2 页　under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.
- 引文 2.2　`1607.06450v1.pdf` 第 2 页　the proposed method directly estimates the normalization statistics from the summed inputs to the neurons within a hidden layer so the normalization does not introduce any new dependencies between training cases.

## B02

**Layer Normalization 在训练和测试阶段采用的计算是否相同？**

冻结答案　训练和测试执行相同计算。

- `1607.06450v1.pdf`　第 1 页　same computation at training and test times

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.666 秒）

> 相同。本文明确指出，与批归一化不同，层归一化在训练和测试阶段执行完全相同的计算。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03

**将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？**

冻结答案　每个时间步单独计算，稳定隐藏状态的动态变化。

- `1607.06450v1.pdf`　第 1 页　normalization statistics separately at each time step

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.100 秒）

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算。论文称，这种做法对稳定循环网络中的隐藏状态动态非常有效。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.

## B04

**与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？**

冻结答案　对采样数据进行多个轮次的小批量更新。

- `1707.06347v2.pdf`　第 1 页　multiple epochs of minibatch updates

候选条数　39

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.827 秒）

> 标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则提出一种新的目标函数，使同一批采样数据可以进行多个 epoch 的小批量更新。具体做法是交替地从策略中采样数据，并对采样数据执行若干轮优化。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05

**PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？**

冻结答案　裁剪概率比的版本。

- `1707.06347v2.pdf`　第 1 页　clipped probability ratios performs best

候选条数　40

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.028 秒）

> 本文比较了多种 surrogate objective 版本，并报告采用裁剪概率比（clipped probability ratios）的版本表现最好。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

## B06

**PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？**

冻结答案　每个任务一百万个时间步。

- `1707.06347v2.pdf`　第 6 页　one million timesteps of training on each one

候选条数　36

上次通过。引用第6页，核对结果与冻结答案一致。

**本次通过**。核对第 6 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.837 秒）、HTTP 200 succeeded（0.657 秒）

> 本文在 OpenAI Gym 中实现了使用 MuJoCo 物理引擎的模拟机器人任务，并在每个任务上进行 one million timesteps 的训练。

- 引文 1.1　`1707.06347v2.pdf` 第 6 页　Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07

**ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？**

冻结答案　400 块 GPU，15 Petaflops。

- `1910.02054v3.pdf`　第 1 页　400 GPUs, achieving throughput of 15 Petaflops

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.842 秒）

> ZeRO 摘要报告，其在 400 块 GPU 上训练了超过 100B 参数的大模型，并达到 15 Petaflops 的吞吐量。

- 引文 1.1　`1910.02054v3.pdf` 第 1 页　We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08

**ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？**

冻结答案　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

- `1910.02054v3.pdf`　第 2 页　4x memory reduction, same communication volume as DP

候选条数　48

上次通过。引用第2、13页，核对结果与冻结答案一致。

**本次通过**。核对第 2、13 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.959 秒）

> 本文指出，仅对优化器状态分区（P os）时，相比普通数据并行可带来 4x 的内存缩减，且通信量保持不变。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- 引文 1.2　`1910.02054v3.pdf` 第 13 页　i) ZeRO-DP incurs no additional communication using P os  and P g , while enabling up to 8x memory reduction

## B09

**ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？**

冻结答案　内存缩减 64 倍，通信量增加 50%。

- `1910.02054v3.pdf`　第 2 页　64x memory reduction

候选条数　48

上次通过。引用第2、11页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.102 秒）

> 本文指出，在优化器状态和梯度分区之外再对参数分区（即三个阶段全部启用）时，以 64 块 GPU 为例，内存缩减为 64x，而通信量仅增加 50%。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　For example, splitting across 64 GPUs (N d  = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.

## B10

**ViT 如何将一张图像转换为 Transformer 的输入序列？**

冻结答案　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

- `2010.11929v2.pdf`　第 1 页　sequence of linear embeddings of these patches

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.753 秒）

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到一维的嵌入向量序列；随后为这些嵌入加入位置嵌入，并将所得序列送入标准 Transformer 编码器。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2  is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.
- 引文 1.2　`2010.11929v2.pdf` 第 3 页　We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder.
- 引文 1.3　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.

> 为进行分类，本文还在嵌入图像块序列前加入一个可学习的分类标记，其经 Transformer 编码器后的状态用作图像表示。

- 引文 2.1　`2010.11929v2.pdf` 第 3 页　Similar to BERT’s [class] token, we prepend a learnable embedding to the sequence of embedded patches (z0 0 = xclass), whose state at the output of the Transformer encoder (zL) serves as the 0 image representation y (Eq. 4).
  - 版面复核　第 3 页分块方法中分类标记的上下标引起错序。图 1 及 3.1 节证实可学习标记位于序列开头，输出用作图像表示。

## B11

**ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？**

冻结答案　采用可学习的一维位置嵌入。

- `2010.11929v2.pdf`　第 3 页　learnable 1D position embeddings

候选条数　48

上次通过。引用第3、4、8页，核对结果与冻结答案一致。

**本次通过**。核对第 3、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.606 秒）

> 本文使用标准的一维可学习位置嵌入，将其加到 patch 嵌入上以保留位置信息；作者指出，使用更复杂的二维感知位置嵌入并未观察到显著性能提升。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 这些嵌入是可学习的：投影之后，一个学习得到的位置嵌入被加到 patch 表示上，模型由此学会在位置嵌入的相似性中编码图像内的距离。

- 引文 2.1　`2010.11929v2.pdf` 第 8 页　After the projection, a learned position embedding is added to the patch representations. Figure 7 (center) shows that the model learns to encode distance within the image in the similarity of position embeddings, i.e. closer patches tend to have more similar position embeddings.

## B12

**ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？**

冻结答案　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

- `2010.11929v2.pdf`　第 4 页　18k classes and 303M high-resolution images

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.136 秒）

> 本文在介绍预训练数据集时指出，JFT 有 18k 个类别和 303M 张高分辨率图片。

- 引文 1.1　`2010.11929v2.pdf` 第 4 页　and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13

**Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？**

冻结答案　只到一个专家，减少路由计算。

- `2101.03961v3.pdf`　第 6 页　only a single expert

候选条数　47

上次通过。引用第6页，核对结果与冻结答案一致。

**本次通过**。核对第 6 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.042 秒）

> 本文的简化路由策略将每个 token 只路由到一个专家，即 k = 1 的 Switch 层。作者指出，这一简化在保持模型质量的同时减少了路由计算，并表现更好；具体而言，由于每个 token 只被送往单个专家，路由计算得以减少，路由实现也被简化。

- 引文 1.1　`2101.03961v3.pdf` 第 6 页　Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.
- 引文 1.2　`2101.03961v3.pdf` 第 6 页　The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert.

## B14

**Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？**

冻结答案　最高 7 倍。

- `2101.03961v3.pdf`　第 1 页　up to 7x increases in pre-training speed

候选条数　48

上次通过。引用第1、13、14页，核对结果与冻结答案一致。

**本次通过**。核对第 1、13、14 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.446 秒）

> 本文摘要报告，基于 T5-Base 和 T5-Large 设计的模型在相同计算资源下，预训练速度最高提升 7x。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

> 具体而言，64 专家 Switch-Base 达到与 T5-Base 相近困惑度所需的时间为后者的七分之一；而 Switch-Base 相对 T5-Large 的墙钟加速为 2.5x。

- 引文 2.1　`2101.03961v3.pdf` 第 13 页　In this setting, our Switch-Base 64 expert model trains in one-seventh the time that it would take the T5-Base to get similar perplexity.
- 引文 2.2　`2101.03961v3.pdf` 第 14 页　Right Plot: As before, on a wall-clock basis, we find that Switch-Base is still faster, and yields a 2.5x speedup over T5-Large.

## B15

**Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？**

冻结答案　复杂性、通信成本、训练不稳定。

- `2101.03961v3.pdf`　第 1 页　complexity, communication costs, and training instability

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.933 秒）

> 本文摘要指出，尽管 MoE 已取得若干显著成功，其广泛应用仍受到三个问题阻碍：复杂性、通信成本和训练不稳定性。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16

**InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？**

冻结答案　1.3B 的 InstructGPT，在作者的提示分布上。

- `2203.02155v1.pdf`　第 1 页　on our prompt distribution, outputs from the 1.3B

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.772 秒）

> 本文报告，在作者所用提示分布上的人工评估中，1.3B 参数的 InstructGPT 输出比 175B GPT-3 的输出更受偏好。

- 引文 1.1　`2203.02155v1.pdf` 第 1 页　In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.

> 该提示分布是作者自己的 API 提示分布；图注说明，评估是在这一分布上进行的，并指出 1.3B PPO-ptx 模型的输出比 175B GPT-3 的输出更受偏好。

- 引文 2.1　`2203.02155v1.pdf` 第 2 页　Figure 1: Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17

**InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？**

冻结答案　约 40 人，根据筛选测试表现选择。

- `2203.02155v1.pdf`　第 2 页　40 contractors to label our data

候选条数　48

上次通过。引用第2、19页，核对结果与冻结答案一致。

**本次通过**。核对第 2、19 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.442 秒）

> 本文最初招募了40名承包人员来标注数据，选拔依据是他们在筛选测试中的表现。

- 引文 1.1　`2203.02155v1.pdf` 第 2 页　We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，招募约40名承包人员时，筛选测试用于判断他们识别并回应敏感提示的能力，同时参考他们在详细说明的标注任务上与研究人员的一致率。

- 引文 2.1　`2203.02155v1.pdf` 第 19 页　We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18

**InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？**

冻结答案　近端策略优化（PPO）。

- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　48

上次通过。引用第3、6页，核对结果与冻结答案一致。

**本次通过**。核对第 3、6 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.157 秒）

> 本文在奖励模型上执行强化学习时使用的是近端策略优化（PPO）算法：将奖励模型的输出作为标量奖励，用 PPO 微调监督策略。

- 引文 1.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 1.2　`2203.02155v1.pdf` 第 3 页　(3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19

**标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？**

冻结答案　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

- `2205.14135v2.pdf`　第 1 页　exact attention algorithm that uses tiling

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.156 秒）

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文将其称为“IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体做法是：将输入切分为块并多次遍历输入块，从而增量完成 softmax 归约；同时保存前向传播的 softmax 归一化因子，以便在反向传播时于片上快速重算注意力，避免从 HBM 读取中间注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　(i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20

**FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？**

冻结答案　加速 15%，序列长度 512。

- `2205.14135v2.pdf`　第 1 页　15% end-to-end wall-clock speedup on BERT-large

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（2.782 秒）

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21

**FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？**

冻结答案　64K，63.1%。

- `2205.14135v2.pdf`　第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

候选条数　48

上次未通过。序列长度 64K 正确，准确率只写 63.1。所引第 9 页没有百分号，第 1 页带百分号的证据离线排第 5，不能用未引用的单位补齐。

**本次通过**。本次明确给出 64K 及带百分号的 63.1%，第 1 页引文二者并列。

模型调用　HTTP 200 succeeded（2.761 秒）、HTTP 200 succeeded（2.376 秒）

> 本文报告，在 Path-256 上取得 63.1% 准确率的是 block-sparse FlashAttention，其序列长度为 64K。摘要明确给出“seq. length 64K, 63.1% accuracy”。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　the first Transformers to achieve better-than-chance performance on the Path-X challenge (seq. length 16K, 61.4% accuracy) and Path-256 (seq. length 64K, 63.1% accuracy).

## B22

**Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？**

冻结答案　小模型不具备、较大模型具备的能力。

- `2206.07682v2.pdf`　第 1 页　not present in smaller models but is present in larger models

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.120 秒）

> 本文把涌现能力定义为：一种能力若在小模型中不存在、而在大模型中存在，就是涌现能力；因此它不能仅通过外推小模型的表现来预测。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.

> 从规模曲线看，作者进一步描述：性能在达到某个临界规模阈值前接近随机，之后才显著高于随机；这种定性变化也被称为相变，无法通过考察更小规模系统预见。

- 引文 2.1　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.
- 引文 2.2　`2206.07682v2.pdf` 第 2 页　s also known as a phase transition—a dramatic change in overall behavior that would not have been foreseen by examining smaller-scale systems (Huberman &amp; Hogg, 1987).

## B23

**作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？**

冻结答案　临界点前接近随机，之后显著超过随机水平。

- `2206.07682v2.pdf`　第 2 页　certain critical threshold of scale is reached

候选条数　48

上次通过。引用第2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.471 秒）

> 本文把涌现能力定义为在较小模型中不存在、而在较大模型中存在的能力，并指出这类能力无法仅靠外推小模型表现来预测。作者描述其缩放曲线呈现清晰模式：在达到某一规模临界点之前，表现接近随机水平；越过该临界点后，表现上升到显著高于随机水平。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 在少样本提示的具体情形中，作者同样说明：模型在某一规模之前表现为随机水平，之后表现上升到远高于随机水平。

- 引文 2.1　`2206.07682v2.pdf` 第 3 页　The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.

## B24

**Emergent Abilities 论文把所综述的提示方法分为哪两类场景？**

冻结答案　少样本提示和增强提示策略。

- `2206.07682v2.pdf`　第 2 页　few-shot prompting (§3) and augmented prompting strategies

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.218 秒）

> 本文把所综述的涌现能力分为两类场景：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25

**GLM-130B 的双语具体是哪两种语言？参数规模是多少？**

冻结答案　英语和中文，1300 亿（130B）参数。

- `2210.02414v2.pdf`　第 1 页　bilingual (English and Chinese) pre-trained language model with 130 billion parameters

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.210 秒）

> 本文的 GLM-130B 是英语和中文的双语预训练语言模型，参数规模为 130 billion。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26

**GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？**

冻结答案　96 个节点，每节点 8 块 40 GB GPU。

- `2210.02414v2.pdf`　第 2 页　96 NVIDIA DGX-A100 (8×40G) GPU nodes

候选条数　48

上次通过。引用第2、4页，核对结果与冻结答案一致。

**本次通过**。核对第 2、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.297 秒）

> 本文介绍的预训练集群包含 96 个 NVIDIA DGX-A100 节点，每个节点配置 8 块 40G 显存的 GPU。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes
- 引文 1.2　`2210.02414v2.pdf` 第 4 页　GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers

## B27

**GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？**

冻结答案　损失尖峰和训练发散。

- `2210.02414v2.pdf`　第 1 页　loss spikes and divergence

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.888 秒）

> 本文摘要指出，预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰和发散。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28

**DPO 用哪一类简单损失求解标准 RLHF 问题？**

冻结答案　简单的分类损失。

- `2305.18290v3.pdf`　第 1 页　simple classification loss

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.739 秒）

> 本文指出，DPO 通过重新参数化奖励模型，使标准 RLHF 问题可以用一个简单的分类损失来求解；具体而言，DPO 使用简单的二元交叉熵目标直接优化策略。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　allowing us to solve the standard RLHF problem with only a simple classification loss.
- 引文 1.2　`2305.18290v3.pdf` 第 2 页　DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.

## B29

**按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？**

冻结答案　不需要在微调过程中从语言模型采样。

- `2305.18290v3.pdf`　第 1 页　eliminating the need for sampling from the LM during fine-tuning

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.835 秒）

> 不需要。按摘要的说法，DPO 在微调过程中消除了从语言模型采样的需要。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30

**在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？**

冻结答案　DPO 的情感控制能力优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf`　第 1 页　DPO exceeds PPO-based RLHF in ability to control sentiment

候选条数　48

上次通过。引用第1、8、9页，核对结果与冻结答案一致。

**本次通过**。核对第 1、7、9 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.427 秒）

> 本文的实验结论是：在控制生成文本的情感方面，DPO 优于基于 PPO 的 RLHF。摘要明确指出，DPO 微调在控制生成文本情感的能力上超过基于 PPO 的 RLHF，同时在摘要和单轮对话中匹配或提升回复质量，且实现和训练都明显更简单。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在受控情感生成实验中，作者以奖励与相对参考策略的 KL 散度前沿来评估各算法，并报告 DPO 的奖励/KL 权衡严格优于 PPO，取得了比 PPO 更好的前沿。

- 引文 2.1　`2305.18290v3.pdf` 第 7 页　in the controlled sentiment generation setting we evaluate each algorithm by its frontier of achieved reward and KL-divergence from the reference policy; this frontier is computable because we have acccess to the ground-truth reward function (a sentiment classifier).
- 引文 2.2　`2305.18290v3.pdf` 第 9 页　DPO’s reward/KL tradeoff strictly dominates PPO. Second, DPO achieves a better frontier than PPO,

## B31

**Llama 2 摘要中发布的模型参数规模上下限分别是多少？**

冻结答案　下限 7B，上限 70B。

- `2307.09288v2.pdf`　第 1 页　from 7 billion to 70 billion parameters

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.180 秒）

> 本文摘要指出，Llama 2 是一系列预训练和微调的大语言模型，参数规模从 7 billion 到 70 billion，因此下限为 7 billion 参数，上限为 70 billion 参数。

- 引文 1.1　`2307.09288v2.pdf` 第 1 页　In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32

**Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？**

冻结答案　2 万亿 token，在性能和成本之间取得较好权衡。

- `2307.09288v2.pdf`　第 5 页　2 trillion tokens of data as this provides a good performance

候选条数　48

上次通过。第 5 页直接给出 2 万亿 token 及性能与成本之间的权衡，第 77 页也有数量。

**本次通过**。核对第 5、77 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.042 秒）

> 本文报告 Llama 2 在 2 万亿（2 trillion）token 的公开来源数据上预训练。作者给出的选择理由是：这一规模在性能与成本之间提供了良好的权衡，同时对最具事实性的来源进行上采样，以增加知识并抑制幻觉。

- 引文 1.1　`2307.09288v2.pdf` 第 5 页　We trained on 2 trillion tokens of data as this provides a good performance–cost trade-off, up-sampling the most factual sources in an effort to increase knowledge and dampen hallucinations.
- 引文 1.2　`2307.09288v2.pdf` 第 77 页　Llama 2 was pretrained on 2 trillion tokens of data from publicly available sources.

## B33

**相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？**

冻结答案　上下文长度翻倍，使用分组查询注意力（GQA）。

- `2307.09288v2.pdf`　第 5 页　doubled the context length, and used grouped-query attention

候选条数　48

上次未通过。TLS 握手失败，未收到 HTTP 状态码或模型答案。第 5 页参考短语离线排第 6。上次为数值校验拦截，本次无法验证原问题是否解决。

**本次未通过校验**。上次 TLS 握手失败。本次模型已返回响应，最终校验提示数值 1 缺少原文支撑，没有发布可验证的答案。

模型调用　HTTP 200 succeeded（1.016 秒）、HTTP 200 succeeded（1.240 秒）、HTTP 200 succeeded（0.878 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B34

**DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？**

冻结答案　总计 671B，每个 token 激活 37B。

- `2412.19437v1.pdf`　第 1 页　671B total parameters with 37B activated for each token

候选条数　48

上次未通过。TLS 握手失败，未收到 HTTP 状态码或模型答案。第 1 页参考短语离线排第 1。未获得本次模型输出。

**本次通过**。本次已获得响应，模型总参数和逐 token 激活量都可核实。

模型调用　HTTP 200 succeeded（0.822 秒）

> 本文的 DeepSeek-V3 是 MoE 语言模型，总参数量为 671B，每个 token 激活 37B 参数。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35

**DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？**

冻结答案　2.788M，即 278.8 万 H800 GPU 小时。

- `2412.19437v1.pdf`　第 1 页　2.788M H800 GPU hours for its full training

候选条数　46

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.665 秒）

> 本文摘要报告，DeepSeek-V3 的完整训练仅需 2.788M H800 GPU 小时。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36

**DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？**

冻结答案　没有不可恢复的损失尖峰，也未执行回滚。

- `2412.19437v1.pdf`　第 1 页　did not experience any irrecoverable loss spikes or perform any rollbacks

候选条数　46

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.085 秒）

> 没有。本文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37

**DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？**

冻结答案　可读性差、语言混杂。

- `2501.12948v2.pdf`　第 2 页　poor readability and language mixing

候选条数　47

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.078 秒）

> 本文指出，DeepSeek-R1-Zero 生成的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），即偶尔会在同一条思维链回答中混用英语和中文。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.

## B38

**DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。**

冻结答案　Group Relative Policy Optimization（GRPO）。

- `2501.12948v2.pdf`　第 2 页　Group Relative Policy Optimization (GRPO)

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2、14 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.088 秒）

> 本文为提高大规模强化学习效率，采用 Group Relative Policy Optimization（GRPO）算法。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).
- 引文 1.2　`2501.12948v2.pdf` 第 14 页　Group Relative Policy Optimization (GRPO) (Shao et al., 2024) is the reinforcement learning algorithm that we adopt to train DeepSeek-R1-Zero and DeepSeek-R1.

## B39

**DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？**

冻结答案　数千条，展示对话式、符合人类偏好的思考过程。

- `2501.12948v2.pdf`　第 6 页　thousands of cold-start data

候选条数　48

上次通过。引用第6、20页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.353 秒）

> 本文在初始阶段收集了数千条冷启动数据，这些数据展示出对话式、与人类对齐的思考过程。

- 引文 1.1　`2501.12948v2.pdf` 第 6 页　In the initial stage, we collect thousands of cold-start data that exhibits a conversational, human-aligned thinking process.

> 在冷启动数据创建中，作者偏好这样的思考过程：先理解问题，再进行包含反思与验证的详细推理；整个思考过程采用第一人称视角，并强调保持语言一致性。

- 引文 2.1　`2501.12948v2.pdf` 第 20 页　In cold start data creation, we prefer the thinking process that begins with comprehending the problem, followed by detailed reasoning that incorporates reflection and verification. The language employed throughout the thinking process is presented in the first-person perspective. Additionally, maintaining language consistency is crucial for an optimal user experience.

## B40

**对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？**

冻结答案　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

- `1707.06347v2.pdf`　第 1 页　sampling data through interaction with the environment
- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　80

上次通过。两篇依次引用第1页、第2、6页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.473 秒）

> 第一篇论文（PPO）指出，其方法在“通过与环境交互采样数据”和“用随机梯度上升优化代理目标函数”这两步之间交替进行。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　We propose a new family of policy gradient methods for reinforcement learning, which al- ternate between sampling data through interaction with the environment, and optimizing a “surrogate” objective function using stochastic gradient ascent.

> 第二篇论文（InstructGPT）把 PPO 用于第三步：以奖励模型为奖励函数，对监督微调后的策略进行强化学习优化。

- 引文 2.1　`2203.02155v1.pdf` 第 3 页　Figure 2: A diagram illustrating the three steps of our method: (1) supervised fine-tuning (SFT), (2) reward model (RM) training, and (3) reinforcement learning via proximal policy optimization (PPO) on this reward model.
- 引文 2.2　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).

## B41

**分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。**

冻结答案　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

- `2101.03961v3.pdf`　第 1 页　lower precision (bfloat16)
- `2210.02414v2.pdf`　第 1 页　INT4 quantization without post training

候选条数　96

上次通过。两篇依次引用第4、10页、第2、7页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.416 秒）

> 第一篇论文指出，Switch Transformers 使用选择性精度训练，使模型能够以较低的 bfloat16 精度训练；具体做法是将局部路由操作转换为 float32，其余部分保持 bfloat16。

- 引文 1.1　`2101.03961v3.pdf` 第 4 页　Improved pre-training and fine-tuning techniques: (1) selective precision training that enables training with lower bfloat16 precision
- 引文 1.2　`2101.03961v3.pdf` 第 10 页　We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，并称其几乎没有性能损失。

- 引文 2.1　`2210.02414v2.pdf` 第 2 页　we quantize GLM-130B into INT4 precision without post training while OPT and BLOOM can only reach INT8.
- 引文 2.2　`2210.02414v2.pdf` 第 7 页　without post-training at all, the INT4-version GLM-130B experiences almost no performance degradation

## B42

**ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。**

冻结答案　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

- `1910.02054v3.pdf`　第 1 页　ZeRO eliminates memory redundancies
- `2205.14135v2.pdf`　第 1 页　GPU high bandwidth memory (HBM) and GPU on-chip SRAM

候选条数　96

上次通过。两篇依次引用第2页、第1、2页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.565 秒）

> 第一篇论文指出，ZeRO 主要针对并行训练中的存储冗余：数据并行会在各数据并行进程间复制完整模型状态，造成冗余内存消耗，而 ZeRO-DP 通过划分模型状态而非复制来消除这些冗余，同时保留数据并行的计算与通信效率。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　More specifically, DP replicates the entire model states across all data parallel process resulting in redundant memory consumption; while MP partition these states to obtain high memory efficiency, but often result in too finegrained computation and expensive communication that is less scaling efficient.
- 引文 1.2　`1910.02054v3.pdf` 第 2 页　ZeRO-DP removes the memory state redundancies across data-parallel processes by partitioning the model states instead of replicating them, and it retains the compute/communication efficiency by retaining the computational granularity and communication volume of DP using a dynamic communication schedule during training.

> 第二篇论文指出，FlashAttention 主要处理注意力计算中的数据搬运瓶颈：标准注意力需要反复读写 GPU 高带宽内存（HBM），其目标是避免把注意力矩阵读写到 HBM，并通过分块（tiling）减少 GPU HBM 与片上 SRAM 之间的内存读写次数。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　We propose FlashAttention, a new attention algorithm that computes exact attention with far fewer memory accesses. Our main goal is to avoid reading and writing the attention matrix to and from HBM.
- 引文 2.2　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

## B43

**DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？**

冻结答案　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

- `2305.18290v3.pdf`　第 1 页　summarization and single-turn dialogue
- `2307.09288v2.pdf`　第 1 页　optimized for dialogue use cases

候选条数　96

上次通过。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.874 秒）

> 第一篇论文的摘要指出，DPO 在摘要生成和单轮对话这两类任务上的响应质量达到或超过对照方法。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 第二篇论文指出，Llama 2-Chat 针对对话使用场景进行了优化。

- 引文 2.1　`2307.09288v2.pdf` 第 1 页　Our fine-tuned LLMs, called Llama 2-Chat, are optimized for dialogue use cases.

## B44

**请分别给出 GLM-130B 和 DeepSeek-V3 的预训练 token 数量，保留原文的数量级。**

冻结答案　GLM-130B 为 400 billion，DeepSeek-V3 为 14.8 trillion。

- `2210.02414v2.pdf`　第 2 页　400 billion tokens
- `2412.19437v1.pdf`　第 1 页　14.8 trillion diverse and high-quality tokens

候选条数　94

上次通过。两篇依次引用第2页、第4页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.951 秒）

> 第一篇论文报告，GLM-130B 在预训练中使用了 400 billion tokens。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　Specifically, GLM-130B is a bilingual (English and Chinese) bidirectional dense model with 130 billion parameters, pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.

> 第二篇论文报告，DeepSeek-V3 的预训练使用了 14.8T tokens。

- 引文 2.1　`2412.19437v1.pdf` 第 4 页　During pre-training, we train DeepSeek-V3 on 14.8T high-quality and diverse tokens.

## B45

**比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？**

冻结答案　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

- `2501.12948v2.pdf`　第 2 页　without supervised fine-tuning
- `2203.02155v1.pdf`　第 1 页　fine-tune GPT-3 using supervised learning

候选条数　95

上次通过。两篇依次引用第2页、第1页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.761 秒）

> 第一篇论文中，DeepSeek-R1-Zero 在强化学习训练前不使用监督微调：作者明确表示绕过了常规的监督微调阶段，并称其训练完全依赖强化学习、没有监督微调；具体做法是在 DeepSeek-V3 基座模型上直接应用强化学习，仅用模板要求模型先输出推理过程再给出最终答案，而不施加内容层面的约束。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training.
- 引文 1.2　`2501.12948v2.pdf` 第 2 页　We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning.
- 引文 1.3　`2501.12948v2.pdf` 第 4 页　Specifically, we apply the RL technique on the DeepSeek-V3 base to train DeepSeek-R1-Zero. During training, we design a straightforward template, to require DeepSeek-R1-Zero to first produce a reasoning process, followed by the final answer.

> 第二篇论文中，InstructGPT 在训练起点使用监督微调：作者从 GPT-3 预训练模型出发，先用标注者撰写的提示和演示数据对 GPT-3 做监督学习微调，再收集模型输出的排序数据，用基于人类反馈的强化学习进一步微调该监督模型，所得模型称为 InstructGPT。

- 引文 2.1　`2203.02155v1.pdf` 第 1 页　Starting with a set of labeler-written prompts and prompts submitted through the OpenAI API, we collect a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning. We then collect a dataset of rankings of model outputs, which we use to further fine-tune this supervised model using reinforcement learning from human feedback. We call the resulting models InstructGPT.
- 引文 2.2　`2203.02155v1.pdf` 第 8 页　We start with the GPT-3 pretrained language models from Brown et al. (2020).

## B46

**ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2010.11929v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.054 秒）

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。


## B47

**FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？**

冻结答案　明确说明证据不足，不编造结果。

- `2205.14135v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.633 秒）

> 当前检索证据不足：所给证据未报告智能手表端部署的单次推理耗电量。


## B48

**Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2307.09288v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.815 秒）

> 当前检索证据不足：所给证据未提及冰岛语法庭记录转写任务，也未给出该任务的词错误率。


## B49

**ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？**

冻结答案　明确说明证据不足，不编造结果。

- `1910.02054v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（1.496 秒）

> 当前检索证据不足：所给段落未提及液冷服务器或冷却水流速。


## B50

**DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？**

冻结答案　明确说明证据不足，不编造结果。

- `2305.18290v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.731 秒）

> 当前检索证据不足：所给证据未提及自动驾驶车道保持任务，也未报告平均横向偏差。


## C01

**BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？**

冻结答案　仅解码器的 Transformer，使用 ROOTS 语料库。

- `2211.05100v4.pdf`　第 3 页　decoder-only Transformer language model that was trained on the ROOTS corpus

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.698 秒）

> 本文指出，BLOOM 是仅解码器的 Transformer 语言模型，训练语料库名为 ROOTS。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

## C02

**BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？**

冻结答案　46 种自然语言、13 种编程语言。

- `2211.05100v4.pdf`　第 3 页　46 natural and 13 programming languages

候选条数　48

上次通过。引用第3、7页，核对结果与冻结答案一致。

**本次通过**。核对第 3、7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.755 秒）

> 本文的 BLOOM 在 ROOTS 语料上训练，该语料覆盖 46 种自然语言和 13 种编程语言。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).
- 引文 1.2　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03

**BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？**

冻结答案　498 个数据集，共 1.61 TB 文本。

- `2211.05100v4.pdf`　第 7 页　498 Hugging Face datasets

候选条数　48

上次通过。引用第7页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（3.718 秒）

> 本文指出，ROOTS 语料库汇集了 498 个 Hugging Face 数据集，文本体积为 1.61 terabytes。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04

**BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？**

冻结答案　根据键与查询之间的距离，直接衰减注意力分数。

- `2211.05100v4.pdf`　第 16 页　ALiBi directly attenuates the attention scores based on how far away the keys and queries are

候选条数　48

上次通过。引用第16页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（2.748 秒）

> 本文说明，ALiBi 不把位置信息加入嵌入层，而是根据键与查询相距多远来直接衰减注意力分数。

- 引文 1.1　`2211.05100v4.pdf` 第 16 页　Instead of adding positional information to the embedding layer, ALiBi directly attenuates the attention scores based on how far away the keys and queries are (Press et al., 2021).

## C05

**BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？**

冻结答案　48 个节点，每节点 8 块 80GB GPU。

- `2211.05100v4.pdf`　第 18 页　48 nodes, each having 8 NVIDIA A100 80GB GPUs

候选条数　48

上次通过。引用第18页，核对结果与冻结答案一致。

**本次通过**。核对第 18 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.548 秒）

> 本文的 BLOOM 正式训练使用了 48 个节点，每个节点配备 8 块 NVIDIA A100 80GB GPU，因此单块 GPU 的显存为 80GB。

- 引文 1.1　`2211.05100v4.pdf` 第 18 页　Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06

**Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？**

冻结答案　680,000 小时，零样本迁移无需微调。

- `2212.04356v1.pdf`　第 1 页　680,000 hours of multilingual and multitask supervision

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.286 秒）

> 本文摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练；在标准基准上，模型以零样本迁移方式泛化，无需任何微调。

- 引文 1.1　`2212.04356v1.pdf` 第 1 页　When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07

**Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？**

冻结答案　30 秒一段，与该时间段内对应的转写文本子集配对。

- `2212.04356v1.pdf`　第 2 页　30-second segments paired with the subset of the transcript

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（3.268 秒）

> 本文把音频文件切成 30 秒的片段，并将每段与在该时间段内出现的转写文本子集配对。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment.

## C08

**Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？**

冻结答案　降低采样概率但保留训练，用于语音活动检测。

- `2212.04356v1.pdf`　第 2 页　no speech (though with sub-sampled probability)

候选条数　48

上次通过。引用第2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 2、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.445 秒）

> 本文在训练时使用全部音频，包括没有人声的片段，但会以较低的概率对这些片段进行子采样；这些片段被用作语音活动检测的训练数据。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We train on all audio, including segments where there is no speech (though with sub-sampled probability) and use these segments as training data for voice activity detection.

> 在预测时，如果音频片段中没有人声，模型会被训练去预测一个表示“无语音”的标记。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　In the case where there is no speech in an audio segment, the model is trained to predict a &lt;&#124;nospeech&#124;&gt; token indicating this.

## C09

**Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？**

冻结答案　16,000 Hz，80 通道。

- `2212.04356v1.pdf`　第 3 页　re-sampled to 16,000 Hz, and an 80-channel

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.355 秒）

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10

**Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？**

冻结答案　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

- `2212.04356v1.pdf`　第 3 页　refit the vocabulary (but keep the same size)

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.893 秒）

> 本文的纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；多语种模型则重新拟合词表，但保持词表大小不变，以避免 GPT-2 的纯英语词表在其他语言上造成过度碎片化。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.
  - 版面复核　第 3 页左栏 English-only 跨行，核实英文模型与多语种分词设置。

## C11

**Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？**

冻结答案　只用语言输入的 GPT-4。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4 to generate multimodal

候选条数　48

上次通过。第 1 页支持纯语言 GPT-4，第 3 页还明确列举同样只接收文本的 ChatGPT。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.545 秒）

> 本文使用仅接受文本输入的语言模型 GPT-4 作为教师来生成多模态指令跟随数据；为把图像信息传给该纯文本模型，作者采用两种符号化表示：图像描述（captions）和边界框（bounding boxes）。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.
- 引文 1.2　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

## C12

**LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？**

冻结答案　相对得分为 85.1%。

- `2304.08485v2.pdf`　第 1 页　85.1% relative score compared with GPT-4

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.917 秒）

> 本文报告，在合成多模态指令跟随数据集上，LLaVA 相对 GPT-4 的分数为 85.1%。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset

## C13

**LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？**

冻结答案　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

- `2304.08485v2.pdf`　第 3 页　each box encodes the object concept and its spatial location

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.884 秒）

> 本文用两类符号表示来把图像编码成视觉特征，以提示仅接受文本输入的 GPT：Captions 通常从多个视角描述视觉场景；Bounding boxes 通常定位场景中的物体，每个框编码物体概念及其空间位置。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C14

**LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？**

冻结答案　冻结视觉编码器和语言模型，仅训练投影矩阵。

- `2304.08485v2.pdf`　第 5 页　keep both the visual encoder and LLM weights frozen

候选条数　48

上次通过。引用第5页，核对结果与冻结答案一致。

**本次通过**。核对第 5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.678 秒）

> 在 LLaVA 第一阶段预训练（特征对齐）中，视觉编码器和语言模型的权重都保持冻结，只有投影矩阵可训练。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　In training, we keep both the visual encoder and LLM weights frozen, and maximize the likelihood of (3) with trainable parameters θ = W (the projection matrix) only.

## C15

**LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？**

冻结答案　继续冻结视觉编码器，更新投影层及语言模型。

- `2304.08485v2.pdf`　第 5 页　continue to update both the pre-trained weights of the projection layer and LLM

候选条数　48

上次通过。引用第5页，核对结果与冻结答案一致。

**本次通过**。核对第 5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.935 秒）

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层的预训练权重和 LLM。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　Stage 2: Fine-tuning End-to-End.  We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16

**RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？**

冻结答案　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

- `2305.13048v2.pdf`　第 1 页　Receptance Weighted Key Value (RWKV)

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1、30 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.954 秒）

> RWKV 的英文全称是 Receptance Weighted Key Value。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

> 它结合了 Transformer 在训练阶段可高效并行化的优势，以及 RNN 在推理阶段的高效性。

- 引文 2.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.
- 引文 2.2　`2305.13048v2.pdf` 第 30 页　The paper presents a novel architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of Transformers with the efficient inference of RNNs.

## C17

**RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？**

冻结答案　最大 14 billion 参数，与相近规模 Transformer 表现相当。

- `2305.13048v2.pdf`　第 1 页　14 billion parameters

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.742 秒）

> 本文摘要称，RWKV 模型规模最大达到 14 billion 参数，并发现其表现与同等规模的 Transformer 相当。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained, and find RWKV performs on par with similarly sized Transformers, suggesting future work can leverage this architecture to create more efficient models.

## C18

**RWKV 每个残差块中的两种子块叫什么？**

冻结答案　时间混合和通道混合，即 time-mixing 与 channel-mixing。

- `2305.13048v2.pdf`　第 3 页　a time-mixing and a channel-mixing sub-block

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.693 秒）

> 本文指出，RWKV 由堆叠的残差块组成，每个残差块包含两个子块：时间混合（time-mixing）子块和通道混合（channel-mixing）子块。

- 引文 1.1　`2305.13048v2.pdf` 第 3 页　The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19

**RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？**

冻结答案　The Pile，一个 epoch，约 330 billion token。

- `2305.13048v2.pdf`　第 6 页　one epoch on the Pile (330B tokens)

候选条数　47

上次通过。引用第5、6页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.695 秒）

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens。

- 引文 1.1　`2305.13048v2.pdf` 第 5 页　All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- 引文 1.2　`2305.13048v2.pdf` 第 6 页　All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20

**QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？**

冻结答案　65B 参数，单卡 48GB。

- `2305.14314v1.pdf`　第 1 页　65B parameter model on a single 48GB GPU

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.190 秒）

> 本文摘要指出，QLoRA 可将显存占用降低到足以在单块 48GB GPU 上微调 65B 参数模型，同时保持完整的 16-bit 微调任务性能。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21

**QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？**

冻结答案　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

- `2305.14314v1.pdf`　第 1 页　frozen, 4-bit quantized pretrained language model into Low Rank Adapters

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.660 秒）

> 本文指出，QLoRA 在反向传播时让梯度穿过一个冻结的、4 位量化的预训练语言模型，传入低秩适配器（LoRA）。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

> 关于更新对象，本文说明参数更新只需要适配器权重的梯度，而不需要 4 位权重的梯度；计算该梯度时，会从存储的 NF4 反量化到计算数据类型 BF16 再求导。

- 引文 2.1　`2305.14314v1.pdf` 第 5 页　For parameter updates only the gradient with respect to the error for the adapters weights ∂E are ∂Li needed, and not for 4-bit weights ∂E ∂W. However, the calculation of ∂E entails the calculation of ∂X ∂Li ∂W which proceeds via equation (5) with dequantization from storage W NF4  to computation data type W BF16  to calculate the derivative ∂X
  - 版面复核　第 5 页公式后的偏导符号影响提取顺序，正文确认更新适配器权重。

## C22

**QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？**

冻结答案　Guanaco，达到 ChatGPT 表现的 99.3%。

- `2305.14314v1.pdf`　第 1 页　99.3% of the performance level of ChatGPT

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.710 秒）

> 本文作者将其表现最好的模型家族命名为 Guanaco。该家族在 Vicuna 基准上达到 ChatGPT 表现水平的 99.3%。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　Our best model family, which we name  Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23

**QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？**

冻结答案　量化量化常数，平均约节省 0.37 bits/参数。

- `2305.14314v1.pdf`　第 2 页　quantization constants, saving an average of about 0.37 bits per parameter

候选条数　48

上次通过。引用第2、5页，核对结果与冻结答案一致。

**本次通过**。核对第 2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.380 秒）

> Double Quantization 进一步量化的是第一次量化产生的量化常数（quantization constants）：它把这些常数作为第二次量化的输入，得到量化后的量化常数。

- 引文 1.1　`2305.14314v1.pdf` 第 5 页　More specifically, Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization. This second step yields the quantized quantization constants cFP8 2 and the second level of quantization constants cFP32.
  - 版面复核　第 5 页 Double Quantization 段落的量化常数上下标错序，正文确认对常数再量化。
- 引文 1.2　`2305.14314v1.pdf` 第 5 页　We introduce Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.

> 在块大小为 64 时，这一量化把每个参数的内存占用从 0.5 bits 降到 0.127 bits，平均每个参数节省 0.373 bits；论文摘要也概括为平均约 0.37 bits。

- 引文 2.1　`2305.14314v1.pdf` 第 5 页　On average, for a blocksize of 64, this quantization reduces the memory footprint per parameter from 32/64 = 0.5 bits, to 8/64 + 32/(64 · 256) = 0.127 bits, a reduction of 0.373 bits per parameter.
- 引文 2.2　`2305.14314v1.pdf` 第 2 页　Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).

## C24

**Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？**

冻结答案　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

- `2310.06825v1.pdf`　第 1 页　sequences of arbitrary length with a reduced inference cost

候选条数　42

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.236 秒）

> 摘要指出，GQA 用于加快推理速度；SWA 则用于以更低的推理成本有效处理任意长度的序列。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

> 正文进一步说明，GQA 显著加速推理，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；SWA 则以更低的计算成本更有效地处理更长序列。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications. In addition, SWA is designed to handle longer sequences more effectively at a reduced computational cost, thereby alleviating a common limitation in LLMs.

## C25

**Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。**

冻结答案　Apache 2.0。

- `2310.06825v1.pdf`　第 1 页　under the Apache 2.0 license

候选条数　39

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.152 秒）

> 本文报告其模型采用 Apache 2.0 许可发布，版本号为 2.0。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 1.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C26

**根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？**

冻结答案　窗口 4096，上下文长度 8192。

- `2310.06825v1.pdf`　第 2 页　window_size 4096 context_len 8192

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.764 秒）、HTTP 200 succeeded（0.734 秒）

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;
  - 版面复核　第 2 页表 1 可见 window_size 为 4096、context_len 为 8192，提取行含表格标签。

## C27

**Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？**

冻结答案　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

- `2310.06825v1.pdf`　第 3 页　past values in the cache are overwritten

候选条数　44

上次通过。引用第2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 2、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.808 秒）

> 本文指出，固定注意力跨度使滚动缓冲区缓存能够限制缓存大小：缓存容量固定为 W，时间步 i 的键和值存放在缓存中 i mod W 的位置。因此当位置 i 大于 W 时，缓存中的旧值会被覆盖，缓存大小不再增长。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明同样指出，缓存固定大小为 W = 4，位置 i 的键和值存入缓存的 i mod W 位置，当 i 大于 W 时缓存中的过去值被覆盖。

- 引文 2.1　`2310.06825v1.pdf` 第 3 页　The cache has a fixed size of W = 4. Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28

**Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？**

冻结答案　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

- `2406.14491v2.pdf`　第 1 页　augments massive raw corpora with instruction-response pairs to pre-train

候选条数　48

上次通过。引用第1、2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.620 秒）

> 本文用指令合成器为原始语料中的每段文本生成一组指令-回答对，从而把原始语料扩充为指令增强语料；这些指令-回答对基于大规模原始语料的内容合成，以保证知识覆盖和正确性。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1  generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora. These pairs are synthesized based on the content of massive raw corpora, ensuring high knowledge coverage and correctness.

> 生成的内容交给语言模型用于预训练阶段：模型直接在扩充后的语料上预训练，而不是直接在原始语料上预训练；实验涵盖从零开始的通用预训练和领域自适应持续预训练。

- 引文 2.1　`2406.14491v2.pdf` 第 1 页　Instead of directly pre-training on raw corpora, Instruction Pre-Training augments the corpora with instruction-response pairs generated by an instruction synthesizer, then pre-trains LMs on the augmented corpora.
- 引文 2.2　`2406.14491v2.pdf` 第 3 页　We conduct both general pre-training from scratch and domain-adaptive continual pre-training to verify the effectiveness in different pre-training scenarios.

## C29

**Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？**

冻结答案　2 亿组即 200M，覆盖 40 多类。

- `2406.14491v2.pdf`　第 1 页　200M instruction-response pairs covering 40+ task categories

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.113 秒）

> 本文在实验中合成了 200M 组指令与回答，覆盖 40+ 类任务。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30

**Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？**

冻结答案　一组指令与回答对，以及它们所依赖的原始文本。

- `2406.14491v2.pdf`　第 2 页　a set of instruction-response pairs and a piece of raw text

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.464 秒）

> 本文说明，为开发 instruction synthesizer，作者将已有数据集转换为所需格式：每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31

**在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？**

冻结答案　Llama3-8B 可以媲美甚至超过 Llama3-70B。

- `2406.14491v2.pdf`　第 1 页　enables Llama3-8B to be comparable to or even outperform Llama3- 70B

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.097 秒）

> 在持续预训练实验中，Instruction Pre-Training 使 Llama3-8B 可以媲美甚至超过 Llama3-70B。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32

**Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？**

冻结答案　稠密 Transformer，405B 参数，最大 128K tokens。

- `2407.21783v3.pdf`　第 1 页　dense Transformer with 405B parameters and a context window of up to 128K tokens

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.264 秒）

> 本文最大的模型是稠密 Transformer，拥有 405B 参数，支持最长 128K tokens 的上下文窗口。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

## C33

**Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？**

冻结答案　15.6T tokens，标准预训练窗口 8K tokens。

- `2407.21783v3.pdf`　第 3 页　15.6T tokens using a context window of 8K tokens

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.071 秒）

> 本文在标准预训练阶段用 15.6T token 预训练 405B 参数模型，上下文窗口为 8K token；随后通过继续预训练将支持的上下文窗口扩展到 128K token。

- 引文 1.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens.
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34

**Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？**

冻结答案　8 个键值头，加快推理并减小解码时的键值缓存。

- `2407.21783v3.pdf`　第 6 页　8 key-value heads to improve inference speed

候选条数　48

上次通过。引用第6页，核对结果与冻结答案一致。

**本次通过**。核对第 6 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.977 秒）

> 本文采用分组查询注意力（GQA），使用 8 个键值头；作者称其目的是提高推理速度，并减小解码期间键值缓存的大小。

- 引文 1.1　`2407.21783v3.pdf` 第 6 页　• We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35

**Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？**

冻结答案　图像、视频、语音。

- `2407.21783v3.pdf`　第 1 页　integrate image, video, and speech capabilities

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.397 秒）

> 本文通过组合方式接入的三种多模态能力是图像、视频和语音能力。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach.
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　We also perform experiments in which we add image, video, and speech capabilities to Llama 3 using a compositional approach.

## C36

**Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？**

冻结答案　从 7 万亿扩大到 18 万亿 tokens。

- `2412.15115v2.pdf`　第 1 页　7 trillion tokens to 18 trillion tokens

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.204 秒）

> 本文报告称，高质量预训练数据集从上一代的 7 trillion tokens 扩大到 18 trillion tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37

**Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？**

冻结答案　离线 DPO，在线 GRPO。

- `2412.15115v2.pdf`　第 1 页　offline learning DPO and online learning GRPO

候选条数　48

上次通过。引用第1、7页，核对结果与冻结答案一致。

**本次通过**。核对第 1、7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.898 秒）

> 本文报告，在后训练的多阶段强化学习中，离线学习采用 DPO，在线学习采用 GRPO。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 在线强化学习框架具体采用 Group Relative Policy Optimization（GRPO）。

- 引文 2.1　`2412.15115v2.pdf` 第 7 页　In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38

**Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？**

冻结答案　由 2K 增到 8K tokens。

- `2412.15115v2.pdf`　第 2 页　generation length (from 2K tokens to 8K tokens)

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.307 秒）

> 报告指出，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 2 页　•  Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use.

## C39

**Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？**

冻结答案　151,643 个常规 token，控制 token 从 3 增至 22。

- `2412.15115v2.pdf`　第 3 页　a vocabulary of 151,643 regular tokens

候选条数　48

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.405 秒）

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token。与之前的 Qwen 版本相比，控制 token 的数量从 3 个扩充到 22 个。

- 引文 1.1　`2412.15115v2.pdf` 第 3 页　For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40

**对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？**

冻结答案　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

- `2211.05100v4.pdf`　第 3 页　BLOOM is a decoder-only Transformer
- `2212.04356v1.pdf`　第 3 页　We chose an encoder-decoder Transformer

候选条数　96

上次通过。两篇依次引用第3页、第3页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（4.033 秒）

> 第一篇论文中的 BLOOM 是仅使用解码器的 Transformer 语言模型。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus

> 第二篇论文中的 Whisper 同时采用编码器和解码器：编码器处理输入表示并应用 Transformer 编码器块，解码器使用学习到的位置嵌入，且编码器与解码器具有相同的宽度和 Transformer 块数量。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　The decoder uses learned position embeddings and tied input-output token representations (Press &amp; Wolf, 2017). The encoder and decoder have the same width and number of transformer blocks.
- 引文 2.2　`2212.04356v1.pdf` 第 3 页　Sinusoidal position embeddings are then added to the output of the stem after which the encoder Transformer blocks are applied.

## C41

**比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？**

冻结答案　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4
- `2406.14491v2.pdf`　第 2 页　open-source models (typically with 7B parameters)

候选条数　96

上次通过。两篇依次引用第1页、第2、4页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（4.297 秒）

> 第一篇论文中，LLaVA 的指令数据生成器是仅处理语言的 GPT-4：作者先人工设计少量示例，再将其作为上下文学习中的种子示例来查询 GPT-4，从而生成多模态语言-图像指令跟随数据。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.
- 引文 1.2　`2304.08485v2.pdf` 第 3 页　For each type, we first manually design a few examples. They are the only human annotations we have during data collection, and are used as seed examples in in-context-learning to query GPT-4.

> 第二篇论文中，Instruction Pre-Training 的指令合成器依托开源模型，典型参数规模为 7B；具体而言，该合成器由 Mistral-7Bv0.1 微调而来，作者称其比常用于生成合成数据的大规模或闭源模型更具成本效益。

- 引文 2.1　`2406.14491v2.pdf` 第 2 页　we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- 引文 2.2　`2406.14491v2.pdf` 第 4 页　Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42

**Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？**

冻结答案　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

- `2310.06825v1.pdf`　第 1 页　reduces the memory requirement during decoding
- `2407.21783v3.pdf`　第 6 页　reduce the size of key-value caches during decoding

候选条数　96

上次通过。两篇依次引用第1页、第6页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.176 秒）

> 第一篇论文报告，GQA 显著加快推理速度，并减少解码期间的内存需求，从而允许更大的批大小、提高吞吐量。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.

> 第二篇论文报告，采用带 8 个键值头的 GQA 是为了提高推理速度，并减小解码期间键值缓存的大小。

- 引文 2.1　`2407.21783v3.pdf` 第 6 页　We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C43

**分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？**

冻结答案　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

- `2305.13048v2.pdf`　第 1 页　constant computational and memory complexity during inference
- `2305.14314v1.pdf`　第 1 页　Paged Optimizers to manage memory spikes

候选条数　95

上次未通过。两篇参考句离线排第 4 和第 3。三次请求后，系统仍提示所引原文不存在或已改写，未取得有效答案。未留存失败草稿，无法定位具体哪条引文。

**本次通过**。两篇都给出可定位引文，分别说明恒定推理内存和处理微调峰值的分页优化器。

模型调用　HTTP 200 succeeded（2.187 秒）

> 第一篇论文指出，RWKV 通过线性注意力机制缓解 Transformer 的内存瓶颈与二次方扩展问题，并在推理时保持恒定的计算与内存复杂度；其训练阶段仍可并行化。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.
- 引文 1.2　`2305.13048v2.pdf` 第 2 页　RWKV alleviates memory bottleneck and quadratic scaling associated with Transformers (Katharopoulos et al., 2020) with efficient linear scaling, while maintaining the expressive properties of the Transformer, such as parallelized training and robust scalability.

> 第二篇论文说明，QLoRA 在微调阶段节省存储：它把预训练模型量化为 4-bit，并只训练少量低秩适配器权重；此外，Double Quantization 通过量化量化常数进一步降低平均内存占用，Paged Optimizers 则用于管理内存峰值。

- 引文 2.1　`2305.14314v1.pdf` 第 1 页　Our method, QLORA, uses a novel high-precision technique to quantize a pretrained model to 4-bit, then adds a small set of learnable Low-rank Adapter weights [28]
- 引文 2.2　`2305.14314v1.pdf` 第 1 页　QLORA introduces a number of innovations to save memory without sacrificing performance: (a) 4-bit NormalFloat (NF4), a new data type that is information theoretically optimal for normally distributed weights (b) Double Quantization to reduce the average memory footprint by quantizing the quantization constants, and (c) Paged Optimizers to manage memory spikes.

> 关于 QLoRA 用哪种优化器管理训练内存峰值，论文明确给出的是 Paged Optimizers：它利用 NVIDIA unified memory 在 GPU 内存不足时把优化器状态自动换出到 CPU RAM，并在优化器更新步骤需要时换回 GPU 内存。

- 引文 3.1　`2305.14314v1.pdf` 第 5 页　Paged Optimizers  use the NVIDIA unified memory 3 feature wich does automatic page-to-page transfers between the CPU and GPU for error-free GPU processing in the scenario where the GPU occasionally runs out-of-memory. The feature works like regular memory paging between CPU RAM and the disk. We use this feature to allocate paged memory for the optimizer states which are then automatically evicted to CPU RAM when the GPU runs out-of-memory and paged back into GPU memory when the memory is needed in the optimizer update step.

## C44

**Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。**

冻结答案　两者均采用 SwiGLU 和旋转位置编码 RoPE。

- `2407.21783v3.pdf`　第 7 页　Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE
- `2412.15115v2.pdf`　第 2 页　SwiGLU activation function

候选条数　96

上次通过。两篇依次引用第7页、第2、3页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.368 秒）、HTTP 200 succeeded（1.304 秒）

> 第一篇论文报告 Llama 3 使用 SwiGLU 激活函数和 RoPE 位置编码。

- 引文 1.1　`2407.21783v3.pdf` 第 7 页　Activation Function               SwiGLU Vocabulary Size                   128,000 Positional Embeddings       RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3.

> 第二篇论文报告 Qwen2.5 的稠密模型使用 SwiGLU 激活函数和旋转位置编码（RoPE）。

- 引文 2.1　`2412.15115v2.pdf` 第 2 页　SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- 引文 2.2　`2412.15115v2.pdf` 第 3 页　et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45

**BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？**

冻结答案　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

- `2211.05100v4.pdf`　第 3 页　models and code under the Responsible AI License
- `2310.06825v1.pdf`　第 1 页　released under the Apache 2.0 license

候选条数　92

上次通过。两篇依次引用第3页、第1页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.384 秒）

> 第一篇论文声明，为促进未来研究与应用，其模型和代码以 Responsible AI License 公开发布。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 2.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C46

**Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？**

冻结答案　明确说明缺少依据，不虚构成绩。

- `2212.04356v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.504 秒）

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。


## C47

**LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？**

冻结答案　明确说明缺少依据，不虚构指标。

- `2304.08485v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.911 秒）

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。


## C48

**RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2305.13048v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.921 秒）

> 当前检索证据不足：所给材料未提及无人机飞行控制任务或平均着陆误差的实测数值。


## C49

**QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？**

冻结答案　明确说明缺少依据，不虚构误差。

- `2305.14314v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（1.382 秒）

> 当前检索证据不足：所给材料未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。


## C50

**Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2412.15115v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（1.132 秒）

> 当前检索证据不足：所给段落未提及地震震中定位任务，也未给出其平均距离误差。


## D01

**SQuAD 的问题由谁提出，答案在原阅读材料中采用什么形式？**

冻结答案　众包人员出题，答案是对应段落中的文本片段。

- `1606.05250.pdf`　第 1 页　answer to each question is a segment of text

候选条数　22

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.284 秒）

> 本文指出，SQuAD 的问题由众包工作者（crowdworkers）在维基百科文章上提出；每个问题的答案是相应阅读材料中的一段文本，即文中的 span。

- 引文 1.1　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 1 页　where the answer to each question is a segment of text from the corresponding reading passage.

## D02

**原版 SQuAD 论文正文给出的问答对和文章的确切数量各是多少？**

冻结答案　107,785 对，536 篇。

- `1606.05250.pdf`　第 2 页　107,785 question-answer pairs on 536 articles

候选条数　22

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.795 秒）

> 本文正文给出的确切数量是：SQuAD 包含 107,785 个问答对，分布在 536 篇文章上。

- 引文 1.1　`1606.05250.pdf` 第 2 页　SQuAD contains 107,785 question-answer pairs on 536 articles

## D03

**摘要中逻辑回归模型的 F1 与人类的 F1 各是多少？**

冻结答案　模型 51.0%，人类 86.8%。

- `1606.05250.pdf`　第 1 页　F1 score of 51.0%

候选条数　15

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.734 秒）

> 摘要报告，本文构建的逻辑回归模型 F1 为 51.0%，而人类表现为 86.8%。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We build a strong logistic regression model, which achieves an F1 score of 51.0%, a significant improvement over a simple baseline (20%).
- 引文 1.2　`1606.05250.pdf` 第 1 页　However, human performance (86.8%) is much higher, indicating that the dataset presents a good challenge problem for future research.

## D04

**SQuAD 的 Exact match 如何判定命中？两种评测指标共同忽略了哪些内容？**

冻结答案　与任一标准答案完全一致，忽略标点和冠词。

- `1606.05250.pdf`　第 7 页　Both metrics ignore punctuations and articles

候选条数　35

上次通过。引用第7页，核对结果与冻结答案一致。

**本次通过**。核对第 7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.917 秒）

> 本文对 Exact match 的定义是：该指标衡量预测与任意一个标准答案完全匹配的预测所占百分比。

- 引文 1.1　`1606.05250.pdf` 第 7 页　Exact match.  This metric measures the percentage of predictions that match any one of the ground truth answers exactly.

> 本文使用两种指标评估模型准确率，并说明两种指标都忽略标点符号和冠词（a、an、the）。

- 引文 2.1　`1606.05250.pdf` 第 7 页　We use two different metrics to evaluate model accuracy. Both metrics ignore punctuations and articles (a, an, the).

## D05

**SQuAD 2.0 如何得到新增的不可回答问题？它们在表面上被设计得像什么？**

冻结答案　众包人员对抗式编写，刻意写得像可回答问题。

- `1806.03822.pdf`　第 1 页　written adversarially by crowdworkers

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.157 秒）

> SQuAD 2.0 将已有的 SQuAD 数据与超过 50,000 个由众包工人对抗性编写的不可回答问题结合而成。这些问题是工人针对段落编写的、仅凭该段落无法回答的问题，同时要求引用段落中的实体并确保存在一个看似合理的答案；段落中已有的可回答问题也被展示给工人作为参考，从而进一步促使不可回答问题在表面上看起来与可回答问题相似。

- 引文 1.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones.
- 引文 1.2　`1806.03822.pdf` 第 3 页　For each paragraph in the article, workers were asked to pose up to five questions that were impossible to answer based on the paragraph alone, while referencing entities in the paragraph and ensuring that a plausible answer is present. As inspiration, we also showed questions from SQuAD 1.1 for each paragraph; this further encouraged unanswerable questions to look similar to answerable ones.

## D06

**SQuAD 2.0 新问题和段落之间要满足哪两个条件？请解释 plausible answer 的类型要求。**

冻结答案　问题与段落相关，段落中要有与所问对象同类型的貌似合理的答案。

- `1806.03822.pdf`　第 2 页　paragraph contains a plausible answer

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.440 秒）

> SQuAD 2.0 的新问题需满足两个条件：一是与段落相关；二是段落中包含一个 plausible answer，即与问题所要求的答案类型相同的某个片段。

- 引文 1.1　`1806.03822.pdf` 第 2 页　Crowdworkers crafted these questions so that (1) they are relevant to the paragraph, and (2) the paragraph contains a plausible answer—something of the same type as what the question asks for.

> 作者进一步说明，plausible answer 要求上下文中存在某个片段，其类型与问题所询问的答案类型相匹配；例如问题问“What company was founded in 1992?”，上下文中就应出现某家公司。否则，类型匹配启发式就可能区分可回答与不可回答的问题。

- 引文 2.1　`1806.03822.pdf` 第 2 页　Existence of plausible answers.  There should be some span in the context whose type matches the type of answer the question asks for. For example, if the question asks, “What company was founded in 1992?”, then some company should appear in the context. Otherwise, type-matching heuristics could distinguish answerable and unanswerable questions (Weissenborn et al., 2017).

## D07

**摘要中同一强神经系统在 SQuAD 1.1 和 2.0 上的 F1 分别是多少？**

冻结答案　1.1 为 86%，2.0 为 66%。

- `1806.03822.pdf`　第 1 页　86% F1 on SQuAD 1.1 achieves only 66%

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.924 秒）

> 摘要指出，同一强神经系统在 SQuAD 1.1 上取得 86% F1，在 SQuAD 2.0 上仅取得 66% F1。

- 引文 1.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 is a challenging natural language understanding task for existing models: a strong neural system that gets 86% F1 on SQuAD 1.1 achieves only 66% F1 on SQuAD 2.0.

## D08

**测试时各模型的拒答阈值在哪个数据划分上调优，优化的指标是什么？**

冻结答案　分别在开发集选取使 F1 最大的阈值。

- `1806.03822.pdf`　第 4 页　threshold that maximizes F1 score on the development set

候选条数　7

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.675 秒）

> 本文对每个模型分别在开发集上调优拒答阈值，并在测试集评估时采用在开发集上使 F1 分数最大化的阈值。

- 引文 1.1　`1806.03822.pdf` 第 4 页　We tune this threshold separately for each model on the development set. When evaluating on the test set, we use the threshold that maximizes F1 score on the development set.

## D09

**HotpotQA 摘要报告的问答对规模约为多少？依据的资料来自哪里？**

冻结答案　约 11.3 万对，来自维基百科。

- `1809.09600.pdf`　第 1 页　113k Wikipedia-based question-answer pairs

候选条数　21

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.781 秒）

> 本文摘要报告，HOTPOTQA 包含 113k 个基于维基百科的问答对。

- 引文 1.1　`1809.09600.pdf` 第 1 页　We introduce HOTPOTQA, a new dataset with 113k Wikipedia-based question-answer pairs with four key features

## D10

**HotpotQA 提供的 supporting facts 是什么粒度？对训练和预测解释分别有什么作用？**

冻结答案　句子级，为推理提供强监督并解释预测。

- `1809.09600.pdf`　第 1 页　sentence-level supporting facts required for reasoning

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.390 秒）

> HotpotQA 提供的 supporting facts 是句子级（sentence-level）的：作者明确说明提供“sentence-level supporting facts required for reasoning”，并称其收集的是“the sentences that determine the answers”。

- 引文 1.1　`1809.09600.pdf` 第 1 页　we provide sentence-level supporting facts required for reasoning, allowing QA systems to reason with strong supervision and explain the predictions
- 引文 1.2　`1809.09600.pdf` 第 3 页　we also collect the sentences that determine the answers from crowd workers.

> 在训练方面，这些 supporting facts 可作为强监督，告诉模型应关注哪些句子，从而帮助模型学习推理过程并提升问答表现；作者报告移除该强监督会降低性能。在预测解释方面，模型可输出得出答案所需的 supporting facts，并通过将其与标准答案比较来检验可解释性。

- 引文 2.1　`1809.09600.pdf` 第 3 页　These supporting facts can serve as strong supervision for what sentences to pay attention to. Moreover, we can now test the explainability of a model by comparing the predicted supporting facts to the ground truth ones.
- 引文 2.2　`1809.09600.pdf` 第 8 页　removing strong supervision over supporting facts decreases performance, which demonstrates the effectiveness of our approach and the usefulness of the supporting facts.

## D11

**HotpotQA 的 distractor 设置给模型多少个正确段落和干扰段落？输入前怎样处理次序？**

冻结答案　2 个正确段落和 8 个干扰段落，混合后打乱顺序。

- `1809.09600.pdf`　第 4 页　2 gold paragraphs and the 8 distractors are shuffled

候选条数　39

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.003 秒）

> 在 distractor 设置中，本文用问题作为查询从 Wikipedia 检索 8 个段落作为干扰段落，并将它们与 2 个 gold 段落（用于收集问题和答案的段落）混合，构成该设置的输入。

- 引文 1.1　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query. We mix them with the 2 gold paragraphs (the ones used to collect the question and answer) to construct the  distractor  setting.

> 输入模型前，这 2 个 gold 段落和 8 个干扰段落会被打乱次序。

- 引文 2.1　`1809.09600.pdf` 第 4 页　The 2 gold paragraphs and the 8 distractors are shuffled before they are fed to the model.

## D12

**HotpotQA 用什么检索方法获取干扰段落，用什么作查询？**

冻结答案　bigram TF-IDF，以问题为查询。

- `1809.09600.pdf`　第 4 页　employ bigram tf-idf

候选条数　29

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.701 秒）

> 本文在干扰段落设置中，对每个样例使用 bigram tf-idf 从 Wikipedia 检索 8 个段落作为干扰段落，并以问题本身作为查询。

- 引文 1.1　`1809.09600.pdf` 第 4 页　for each example we employ bigram tf-idf (Chen et al., 2017)
- 引文 1.2　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query.

## D13

**DROP 摘要列举了哪三种需要执行的离散操作？**

冻结答案　加法、计数、排序。

- `1903.00161.pdf`　第 1 页　addition, counting, or sorting

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.025 秒）

> DROP 摘要指出，系统必须对解析出的引用执行离散操作，并举例为加法、计数或排序。

- 引文 1.1　`1903.00161.pdf` 第 1 页　a system must resolve references in a question, perhaps to multiple input positions, and perform discrete operations over them (such as addition, counting, or sorting).

## D14

**DROP 的摘要中，最佳系统和人类专家的 F1 分别达到多少？**

冻结答案　系统 32.7%，专家 96.4%。

- `1903.00161.pdf`　第 1 页　32.7% F1 on our generalized accuracy metric

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.158 秒）

> DROP 摘要指出，最佳系统在广义准确率指标上仅达到 32.7% F1，而人类专家表现为 96.4%。

- 引文 1.1　`1903.00161.pdf` 第 1 页　We apply state-of-the-art methods from both the reading comprehension and semantic parsing literatures on this dataset and show that the best systems only achieve 32.7% F 1  on our generalized accuracy metric, while expert human performance is 96.4%.

## D15

**DROP 众包环节用哪个实时问答模型筛题，什么样的问题才能提交？**

冻结答案　BiDAF，只有模型无法解出的问题才能提交。

- `1903.00161.pdf`　第 4 页　real-time QA model BiDAF could not solve

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.754 秒）

> DROP 的众包对抗式标注环节使用实时问答模型 BiDAF 来筛题：标注者只能提交 BiDAF 无法解答的问题。

- 引文 1.1　`1903.00161.pdf` 第 4 页　we employed a novel adverserial annotation setting, where workers were only allowed to submit questions which a real-time QA model BiDAF could not solve.

## D16

**DROP 标注者给自己所出问题作答时可以用哪三类答案，纯数字答案有什么条件？**

冻结答案　问题或段落中的文本片段、日期、数字。用数字时问题必须明确指定计量单位。

- `1903.00161.pdf`　第 4 页　explicitly stated a specific unit of measurement

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.477 秒）

> 标注者给自己所出的问题作答时，答案可以是三类：来自问题或段落的文本片段、日期，以及数字。数字答案仅允许用于明确写出具体计量单位的问题，例如“How many yards did Brady run?”。

- 引文 1.1　`1903.00161.pdf` 第 4 页　Next, each worker answered their own question with one of three answer types: spans of text from either question or passage, a date (which was common in history and open-domain text) and numbers, allowed only for questions which explicitly stated a specific unit of measurement (e.g., “How many yards did Brady run?”), in an attempt to simplify the evaluation process.

## D17

**SNLI 摘要所说的约 570K 个样本，其数据单元是什么？是谁写的？**

冻结答案　人工编写的有标签句子对。

- `1508.05326.pdf`　第 1 页　labeled sentence pairs, written by humans

候选条数　36

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（4.376 秒）

> 摘要所说的约 570K 个样本，其数据单元是带标签的句子对（sentence pairs），即由人类在基于图像描述的新颖接地任务中写成的句子对。

- 引文 1.1　`1508.05326.pdf` 第 1 页　a new, freely available collection of labeled sentence pairs, written by humans doing a novel grounded task based on image captioning. At 570K pairs
- 引文 1.2　`1508.05326.pdf` 第 1 页　a collection of sentence pairs labeled for entailment, contradiction, and semantic independence. At 570,152 sentence pairs

> 这些句子和标签由人类撰写，而非由摄影师撰写；前提句取自 Flickr30k 的图像描述，但描述并非由拍摄原图的摄影师所写。

- 引文 2.1　`1508.05326.pdf` 第 1 页　all of its sentences and labels were written by humans in a grounded, naturalistic context
- 引文 2.2　`1508.05326.pdf` 第 3 页　The captions were not authored by the photographers who took the source images

## D18

**SNLI 收集假设句时要求覆盖哪三种关系？**

冻结答案　蕴含、中立和矛盾。

- `1508.05326.pdf`　第 3 页　entailment, neutral, and contradiction

候选条数　32

上次通过。第 1 页所列语义独立与该文中立标签对应，另两类为蕴含和矛盾。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（3.626 秒）

> 本文说明，SNLI 的句子对标注了三种关系：蕴含（entailment）、矛盾（contradiction）和语义独立（semantic independence）。

- 引文 1.1　`1508.05326.pdf` 第 1 页　this paper introduces the Stanford Natural Language Inference (SNLI) corpus, a collection of sentence pairs labeled for entailment, contradiction, and semantic independence.

## D19

**SNLI 的前提句取自哪个语料库，原材料是什么类型？**

冻结答案　Flickr30k 的图片描述。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus

候选条数　38

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（4.384 秒）

> 本文的前提句取自 Flickr30k 语料库，使用的是其中的图像说明文字（captions）；这些说明文字由众包人员撰写，而非拍摄原图的摄影师所写。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).

## D20

**在单独的验证阶段，SNLI 为多少个样本收集了额外判断？每个增加几份？**

冻结答案　56,941 个，每个 4 份。

- `1508.05326.pdf`　第 1 页　four additional judgments for each label for 56,941

候选条数　36

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.403 秒）

> 本文在单独的验证阶段为 56,941 个样本收集了额外判断，每个标签增加四份判断。

- 引文 1.1　`1508.05326.pdf` 第 1 页　In a separate validation phase, we collected four additional judgments for each label for 56,941 of the examples.

## D21

**MultiNLI 摘要给出的样本规模和英语体裁数量分别是多少？**

冻结答案　约 43.3 万个样本，10 种体裁。

- `1704.05426.pdf`　第 1 页　At 433k examples

候选条数　42

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.368 秒）

> 摘要指出，MultiNLI 包含 433k 个样本，并覆盖十种不同的英语书面语和口语体裁。

- 引文 1.1　`1704.05426.pdf` 第 1 页　At 433k examples, this resource is one of the largest corpora available for natural language inference (a.k.a. recognizing textual entailment), improving upon available resources in both its coverage and difficulty. MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English

## D22

**MultiNLI 涵盖哪些语言表达形式，支持怎样的跨域评估？**

冻结答案　英语书面语与口语，支持跨体裁领域适应评估。

- `1704.05426.pdf`　第 1 页　explicit setting for evaluating cross-genre domain adaptation

候选条数　43

上次通过。第 1 页同时支持书面和口语英语以及跨体裁领域适应评估，第 2 页补充划分。

**本次通过**。核对第 1、2、7、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（4.321 秒）

> MultiNLI 的语料来自十种不同的书面和口语英语体裁，作者称其共同近似现代标准美式英语的完整多样性，并据此评估系统在语言复杂性上的表现。作者还指出，语料包含十三类较难语言现象的标注标签，覆盖量词、信念动词、时间词、话语标记、预设触发语、条件句等，并包含比较级等由句法分析自动识别的现象。

- 引文 1.1　`1704.05426.pdf` 第 2 页　The corpus is derived from ten different genres of written and spoken English, which are collectively meant to approximate the full diversity of ways in which modern standard American English is used.
- 引文 1.2　`1704.05426.pdf` 第 8 页　containing a much higher percentage of sentences tagged with one or more elements from our tag set of thirteen difficult linguistic phenomena.
- 引文 1.3　`1704.05426.pdf` 第 7 页　The hand-chosen tag set covers the following phenomena: QUANTIFIERS contains single words with quantificational force (see, for example, Heim and Kratzer, 1998; Szabolcsi, 2010, e.g., many, all, few, some); BELIEF VERBS contains sentence-embedding verbs denoting mental states (e.g., know, believe, think), including irregular past tense forms; TIME TERMS contains single words with abstract temporal interpretation, (e.g., then, today) and month names and days of the week; DISCOURSE MARKERS contains words that facilitate discourse coherence (e.g., yet, however, but, thus, desp
- 引文 1.4　`1704.05426.pdf` 第 7 页　a range of easily-identified phenomena like comparatives. Second, we isolate sentences that contain hand-chosen key words indicative of additional interesting phenomena.

> 在跨域评估方面，十种体裁都出现在测试集和开发集中，但训练集只包含其中五种。因此模型既可在与训练来源相同的匹配测试样本上评估，也可在与训练时所见体裁不相似的失配样本上评估，从而显式考察跨体裁领域适应能力。

- 引文 2.1　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set. Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 2.2　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.

## D23

**MultiNLI 的 matched 和 mismatched 两类评测样本与训练数据来源有何不同？**

冻结答案　matched 来自与训练集相同的来源，mismatched 来自训练未见的不同体裁。

- `1704.05426.pdf`　第 2 页　same sources as those in the training set

候选条数　48

上次通过。引用第2、5页，核对结果与冻结答案一致。

**本次通过**。核对第 2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.710 秒）

> MultiNLI 的 matched 测试样本与训练集来自相同的来源，而 mismatched 测试样本则与训练时见过的来源不相似。语料共涵盖十种书面和口语英语体裁，全部体裁都出现在测试集和开发集中，但训练集只包含其中五种；因此，matched 部分对应训练集中已有的五种体裁，mismatched 部分对应训练集中未出现的另外五种体裁。

- 引文 1.1　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set. Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 1.2　`1704.05426.pdf` 第 5 页　The first five genres represent the matched section of the development and test sets, and the remaining five represent the mismatched section.

## D24

**在论文所评估的现有模型上，MultiNLI 与 SNLI 的难度如何比较？标注者一致性是否也明显不同？**

冻结答案　MultiNLI 更难，标注者之间的一致性相近。

- `1704.05426.pdf`　第 1 页　similar levels of inter-annotator agreement

候选条数　48

上次通过。引用第1、4、7页，核对结果与冻结答案一致。

**本次通过**。核对第 1、4、7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.429 秒）

> 在论文评估的现有模型上，MultiNLI 明显比 SNLI 更难：作者指出，三个基线模型在各自数据集上训练时，在 SNLI 上的表现比在 MultiNLI 上高约 15%，且三个模型在 SNLI 测试集上准确率均超过 80%，而在 MultiNLI 上只有 ESIM 超过 70%。作者将这一难度差异归因于 MultiNLI 语言现象更多样、平均句长更长。

- 引文 1.1　`1704.05426.pdf` 第 7 页　As expected, both the increase in the diversity of linguistic phenomena in MultiNLI and its longer average sentence length conspire to make MultiNLI dramatically more difficult than SNLI. Our three baseline models perform better on SNLI than MultiNLI by about 15% when trained on the respective datasets. All three models achieve accuracy above 80% on the SNLI test set when trained only on SNLI. However, when trained on MultiNLI, only ESIM surpasses 70% accuracy on MultiNLI’s test sets.

> 标注者一致性并没有明显不同。论文摘要明确说，尽管 MultiNLI 是明显更困难的任务，两者却表现出相近的标注者间一致性；验证统计也显示 MultiNLI 的标签可靠性与 SNLI 大致相当，例如具有一致金标签的样本比例分别为 58.2% 和 58.3%。

- 引文 2.1　`1704.05426.pdf` 第 1 页　In addition, an evaluation using existing machine learning models designed for the Stanford NLI corpus shows that it represents a substantially more difficult task than does that corpus, despite the two showing similar levels of inter-annotator agreement.
- 引文 2.2　`1704.05426.pdf` 第 4 页　These statistics indicate that the labels included in MultiNLI are about as reliable as those included in SNLI, despite MultiNLI’s more diverse text contents.
- 引文 2.3　`1704.05426.pdf` 第 4 页　&lt;table&gt;&lt;tbody&gt;&lt;tr&gt;&lt;td&gt;Statistic&lt;/td&gt;&lt;td&gt;SNLI&lt;/td&gt;&lt;td&gt;MultiNLI&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;Pairs w/ unanimous gold label&lt;/td&gt;&lt;td&gt;58.3%&lt;/td&gt;&lt;td&gt;58.2%&lt;/td&gt;&lt;/tr&gt;
  - 版面复核　第 4 页表 2 的首行一致标签占比为 58.3% 和 58.2%，片段包含 HTML。

## D25

**RACE 的英文考试面向哪个国家、哪个年龄段的学生？**

冻结答案　中国的 12 至 18 岁学生。

- `1704.04683.pdf`　第 1 页　Chinese students in the age range between 12 to 18

候选条数　35

上次通过。引用第1、4页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.643 秒）

> RACE 的英文考试面向中国的中学生和高中生，年龄范围为 12 至 18 岁。

- 引文 1.1　`1704.04683.pdf` 第 1 页　Collected from the English exams for middle and high school Chinese students in the age range between 12 to 18

## D26

**RACE 的题目和候选项由谁生成？选项是否都得直接出现在原文里？**

冻结答案　由人类专家命制，选项可以不在原文出现。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage

候选条数　35

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.878 秒）

> 本文说明，RACE 的题目和候选项均由人类专家生成，这些专家是英语教师，题目被有意设计用来测试人类的阅读理解能力。

- 引文 1.1　`1704.04683.pdf` 第 2 页　• All questions and candidate options are generated by human experts, which are intentionally designed to test human agent’s ability in reading comprehension.
- 引文 1.2　`1704.04683.pdf` 第 1 页　RACE consists of near 28,000 passages and near 100,000 questions generated by human experts (English instructors)

> 候选项不必直接出现在原文中。本文指出，候选项是由人生成的句子，可能不出现在原始文章中；题目和候选答案都不限于原文中的文本片段，可以用任意词语表述。

- 引文 2.1　`1704.04683.pdf` 第 2 页　• Unlike existing large-scale datasets, candidate options in RACE are human generated sentences which may not appear in the original passage.
- 引文 2.2　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.

## D27

**摘要报告 RACE 的当时先进模型表现和人类表现上限分别为多少？**

冻结答案　模型 43%，人类上限 95%。

- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　35

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.000 秒）

> 摘要报告，RACE 上当时先进模型的表现约为 43%，人类表现上限为 95%。

- 引文 1.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D28

**RACE-M 和 RACE-H 分别对应什么阶段的考试？**

冻结答案　M 为初中，H 为高中。

- `1704.04683.pdf`　第 4 页　RACE-M denotes the middle school examinations

候选条数　19

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.872 秒）

> 本文说明，RACE-M 对应初中阶段的英语考试，RACE-H 对应高中阶段的英语考试。

- 引文 1.1　`1704.04683.pdf` 第 4 页　RACE-M denotes the middle school examinations and RACE-H denotes high school exami-
- 引文 1.2　`1704.04683.pdf` 第 4 页　nations.

## D29

**HellaSwag 的 Adversarial Filtering 如何产生困难负例？选择者和被选择的内容分别是什么？**

冻结答案　一系列判别器迭代选择机器生成的错误答案。

- `1905.07830.pdf`　第 1 页　discriminators iteratively select an adversarial set

候选条数　48

上次通过。引用第1、2、6页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.229 秒）

> 本文的 Adversarial Filtering 通过一系列判别器迭代地挑选机器生成的错误答案，从而构造出具有对抗性的困难负例集合。具体而言，每一轮都在一个虚拟训练集上训练新的分类器，并用它替换虚拟测试集中容易被分类的负例结尾，换成当前尚未包含的对抗性结尾；这一过程反复迭代，使最终数据集无论怎样划分都保持挑战性。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 2 页　On each iteration, a new classifier is trained on a dummy training set D train  to replace easily-classified negative endings on the dummy test set D test  with adversarial endings. This process is repeated iteratively, to obtain a challenging dataset regardless of the final split.

> 选择者是判别器（分类器），被选择的内容是机器生成的错误结尾（负例候选）；生成器负责产生这些负例候选，判别器则从中挑选出能骗过模型的对抗性结尾。

- 引文 2.1　`1905.07830.pdf` 第 2 页　This requires a generator of negative candidates (i.e., wrong endings that vi-
- 引文 2.2　`1905.07830.pdf` 第 4 页　Endings were generated via a language model, and then selected to fool a discriminator.

## D30

**HellaSwag 在 SWAG 原本的视频描述之外引入哪类文章来源？作者说这改善了哪两个方面？**

冻结答案　WikiHow 文章，增加上下文多样性和生成长度。

- `1905.07830.pdf`　第 2 页　increasing the context diversity and generation length

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.118 秒）

> 本文在 SWAG 原有的视频描述领域之外，引入了 WikiHow 文章作为来源。作者表示，这大幅提升了上下文的多样性和生成长度。

- 引文 1.1　`1905.07830.pdf` 第 2 页　We expand on the SWAG’s original video-captioning domain by using WikiHow articles, greatly increasing the context diversity and generation length.

## D31

**作者在 HellaSwag 中描述的 Goldilocks zone 大约需要几句上下文和几句生成文本？**

冻结答案　约 3 句上下文和 2 句生成文本。

- `1905.07830.pdf`　第 2 页　three sentences of context, and two generated sentences

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.443 秒）

> 本文指出，Goldilocks zone 大约需要三句上下文和两句生成文本。

- 引文 1.1　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

## D32

**HellaSwag 所说的 Goldilocks zone 中，人类与统计判别模型对生成文本的判断有什么差别？**

冻结答案　人类明显看出不合理，模型却常误判或无法可靠分辨。

- `1905.07830.pdf`　第 1 页　generated text is ridiculous to humans

候选条数　46

上次通过。引用第1、2、5、6页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.166 秒）

> 在 HellaSwag 所说的 Goldilocks zone 中，生成文本对人类而言是荒谬、无意义的，但最先进的判别模型却常常无法分辨这些生成文本与真实文本的差别。

- 引文 1.1　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.
- 引文 1.2　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

> 作者进一步指出，这一区域中的生成文本对深度模型具有挑战性，但对人类却很容易判断。

- 引文 2.1　`1905.07830.pdf` 第 5 页　Particularly in the two-sentence case, we find ourselves in a Goldilocks zone wherein generations are challenging for deep models, yet as we shall soon see, easy for humans.

## D33

**PIQA 这个数据集名称展开是什么？它考查哪一种常识？**

冻结答案　Physical Interaction: Question Answering，物理常识。

- `1911.11641.pdf`　第 1 页　Physical Interaction: Question Answering

候选条数　42

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.206 秒）

> PIQA 的全称是 Physical Interaction: Question Answering。它考查的是物理常识（physical commonsense），即关于日常物理世界、物体属性与操作的知识。

- 引文 1.1　`1911.11641.pdf` 第 1 页　In this paper, we introduce the task of physical commonsense reasoning and a corresponding benchmark dataset  Physical Interaction: Question Answering  or  PIQA  .
- 引文 1.2　`1911.11641.pdf` 第 1 页　we introduce  Physical Interaction: Question Answering , or  PIQA  to evaluate language representations on their knowledge of physical commonsense.

## D34

**PIQA 每道选择题有多少个候选解决方案，其中多少个正确？**

冻结答案　两个候选，恰好一个正确。

- `1911.11641.pdf`　第 2 页　exactly one is correct

候选条数　22

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.017 秒）

> 本文说明 PIQA 是多项选择问答任务：给定一个问题 q 和两个可能的解决方案 s 1、s 2，模型或人类必须选出最合适的解决方案，其中恰好一个正确。因此每道题有 2 个候选解决方案，其中 1 个正确。

- 引文 1.1　`1911.11641.pdf` 第 2 页　The underlying task is multiple choice question answering: given a question q and two possible solutions s 1 , s 2 , a model or a human must choose the most appropriate solution, of which exactly one is correct.

## D35

**在 PIQA 摘要中，人类与大型预训练模型的准确率分别是多少？**

冻结答案　人类 95%，模型约 77%。

- `1911.11641.pdf`　第 1 页　95% accuracy

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.726 秒）

> PIQA 摘要指出，人类在该数据集上的准确率为 95%，而大型预训练模型的准确率约为 77%。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

## D36

**作者认为文本为什么难以充分反映物理领域的经验？**

冻结答案　存在报告偏差（reporting bias），物理领域的信息在文本中有限。

- `1911.11641.pdf`　第 1 页　text is inherently limited due to reporting bias

候选条数　24

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.976 秒）

> 本文认为，在更偏物理的领域中，文本本身受到报告偏差的限制，因此难以充分反映物理常识。作者指出，诸如“用牙签涂眼影是个坏主意”这类常识性事实很少被直接报告。

- 引文 1.1　`1911.11641.pdf` 第 1 页　in more physical domains, text is inherently limited due to reporting bias.
- 引文 1.2　`1911.11641.pdf` 第 1 页　However, due to issues of reporting bias, these commonsense properties - facts like ‘it is a bad idea to apply eyeshadow with a toothpick’ are rarely directly reported.

## D37

**原版 WSC 有多少个专家编写的指代消解问题，WinoGrande 又扩展到约多少题？**

冻结答案　273 个，约 44,000 个。

- `1907.10641.pdf`　第 1 页　large-scale dataset of 44k problems

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.249 秒）

> 原版 WSC 包含 273 个由专家编写的指代消解问题；本文提出的 WinoGrande 则扩展到约 44k 个问题。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The Winograd Schema Challenge (WSC) (Levesque, Davis, and Morgenstern 2011), a benchmark for commonsense reasoning, is a set of 273 expert-crafted pronoun resolution problems originally designed to be unsolvable for statistical models that rely on selectional preferences or word associations.
- 引文 1.2　`1907.10641.pdf` 第 1 页　we introduce  WINOGRANDE , a large-scale dataset of 44k problems, inspired by the original WSC design, but adjusted to improve both the scale and the hardness of the dataset.

## D38

**WinoGrande 构建过程中，众包收集之后做了什么？给出算法名称和目的。**

冻结答案　用 AFLite 系统性减少数据偏差。

- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　47

上次通过。引用第1、4、8页，核对结果与冻结答案一致。

**本次通过**。核对第 1、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.946 秒）

> 众包收集之后，本文使用名为 AFLITE 的算法进行系统性偏差削减。作者将其描述为一种轻量级对抗过滤算法，用于去除数据中的虚假偏差，使数据集对依赖虚假相关性的统计模型更具挑战性。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 1.2　`1907.10641.pdf` 第 8 页　To create a dataset that is robust against spurious dataset-specific bias, we also present AFLITE – a novel light-weight adversarial filtering algorithm for systematic bias reduction.

## D39

**WinoGrande 的 twin sentences 指南对句长和两个句子的词汇重叠比例分别有什么要求？**

冻结答案　每句 15 至 30 个词，词汇重叠至少 70%。

- `1907.10641.pdf`　第 2 页　15 and 30 words while maintaining at least 70%

候选条数　47

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.684 秒）

> 本文要求众包工作者将 twin sentence 的长度保持在 15 到 30 个词之间，同时一对 twin 之间至少保持 70% 的词汇重叠。

- 引文 1.1　`1907.10641.pdf` 第 2 页　Additionally, workers were instructed to keep twin sentence length in between 15 and 30 words while maintaining at least 70% word overlap between a pair of twins.

## D40

**对比原版 SQuAD 和 SQuAD 2.0，系统在判断能否回答方面多了什么责任？分别说明两版的设定。**

冻结答案　原版每题有对应段落答案片段，2.0 增加不可回答问题，系统须判断缺乏支持并拒答。

- `1606.05250.pdf`　第 2 页　answer to every question is a segment of text
- `1806.03822.pdf`　第 1 页　abstain from answering

候选条数　70

上次通过。两篇依次引用第2、3页、第1、5页，核对结果与冻结答案一致。

**本次未通过校验**。末次引用未能匹配所选证据编号及对应的逐字原文，未发布两篇的对照。未保留被拦草稿，不能进一步确定是编号选错还是引文改写。

模型调用　HTTP 200 succeeded（3.010 秒）、HTTP 200 succeeded（2.411 秒）、HTTP 200 succeeded（1.875 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## D41

**对比 HotpotQA 和 DROP，两篇论文分别要求系统跨什么材料、执行什么类型的推理？**

冻结答案　HotpotQA 要在多个支持文档上寻找并推理，DROP 在段落里解析引用并做离散运算，如计数。

- `1809.09600.pdf`　第 1 页　reasoning over multiple supporting documents
- `1903.00161.pdf`　第 1 页　perform discrete operations

候选条数　69

上次未通过。两篇参考句离线均排第 3。最终引文无法在指定证据中逐字匹配，校验拦截。未保留草稿，不能确定是编号错配还是改写。

**本次通过**。两处证据分别支持跨文档推理以及单篇内的加法、计数和排序。

模型调用　HTTP 200 succeeded（1.218 秒）

> 第一篇论文的 HotpotQA 要求系统在多个维基百科支撑文档之间查找并推理，即跨多篇文档进行多跳推理；此外还包含事实型比较题，要求系统抽取相关事实并执行必要的比较。

- 引文 1.1　`1809.09600.pdf` 第 1 页　(1) the questions require finding and reasoning over multiple supporting documents to answer
- 引文 1.2　`1809.09600.pdf` 第 1 页　we offer a new type of factoid comparison questions to test QA systems’ ability to extract relevant facts and perform necessary comparison.

> 第二篇论文的 DROP 要求系统在单段文本内进行离散推理：给定一个段落和一个问题，系统需解析问题中的指代（可能指向多个输入位置），并对这些位置执行加法、计数或排序等离散操作。

- 引文 2.1　`1903.00161.pdf` 第 1 页　a system is given a paragraph and a question and must perform some kind of Discrete Reasoning Over the text in the Paragraph to obtain the correct answer.
- 引文 2.2　`1903.00161.pdf` 第 1 页　a system must resolve references in a question, perhaps to multiple input positions, and perform discrete operations over them (such as addition, counting, or sorting).

## D42

**SNLI 和 MultiNLI 的前提材料各有什么特点？分别说明图像描述来源和语言体裁覆盖。**

冻结答案　SNLI 使用 Flickr30k 图片描述，MultiNLI 跨十种书面及口语英语体裁。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus
- `1704.05426.pdf`　第 1 页　ten distinct genres of written and spoken English

候选条数　87

上次通过。两篇依次引用第3页、第1、2、3页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（4.362 秒）

> 第一篇论文中，SNLI 的前提取自 Flickr30k 语料库的图像描述：这些描述由早期众包工作收集，并非由拍摄者撰写，倾向于给出较字面的场景描述，而不是个人照片常见的叙述。第二篇论文也把 SNLI 描述为仅来自图像描述这一单一文本体裁，因此局限于具体视觉场景的描述。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).
- 引文 1.2　`1704.05426.pdf` 第 2 页　First, the sentences in SNLI are derived from only a single text genre—image captions—and are thus limited to descriptions of concrete visual scenes, rendering the hypothesis sentences used to describe these scenes short and simple, and rendering many important phenomena—like temporal reasoning (e.g., yesterday), belief (e.g., know), and modality (e.g., should)—rare enough to be irrelevant to task performance.

> 第二篇论文中，MultiNLI 的前提来自十个自由获取的文本来源，旨在尽可能多样并大致代表美式英语的全貌；其中九个选自 Open American National Corpus 第二版，按体裁大致均衡选取，并避开对未受训标注者过难的体裁。该语料覆盖书面和口语英语的十种不同体裁，风格、正式程度和主题范围广泛，因此比仅含简单图像描述的 SNLI 覆盖更广。

- 引文 2.1　`1704.05426.pdf` 第 3 页　Premise Text Sources  The MultiNLI premise sentences are derived from ten sources of freely available text which are meant to be maximally diverse and roughly represent the full range of American English. We selected nine sources from the second release of the Open American National Corpus (OANC; Fillmore et al., 1998; Macleod et al., 2000; Ide and Macleod, 2001; Ide and Suderman, 2006, downloaded 12/2016 1 ), balancing the volume of source text roughly evenly across genres, and avoiding genres with content that would be too difficult for untrained annotators.
- 引文 2.2　`1704.05426.pdf` 第 2 页　While its size (433k pairs) and mode of collection are modeled closely on SNLI, unlike that corpus, MultiNLI represents both written and spoken speech in a wide range of styles, degrees of formality, and topics.
- 引文 2.3　`1704.05426.pdf` 第 8 页　Our new corpus, MultiNLI, improves upon SNLI in its empirical coverage—because it includes a representative sample of text and speech from ten different genres, as opposed to just simple image captions—and its difficulty, containing a much higher percentage of sentences tagged with one or more elements from our tag set of thirteen difficult linguistic phenomena.

## D43

**对比 RACE 的候选选项和原版 SQuAD 的答案，两者是否都必须直接来自阅读原文？**

冻结答案　RACE 人工编写的选项可不在文中，SQuAD 答案须为原文连续片段。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage
- `1606.05250.pdf`　第 1 页　a segment of text

候选条数　71

上次通过。两篇依次引用第2页、第2页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（4.801 秒）

> 不是。第一篇论文指出，RACE 的候选答案并不要求是原文中的文本片段，可以用任意措辞表述；其候选选项是由人工生成的句子，可能不出现在原文中。

- 引文 1.1　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.
- 引文 1.2　`1704.04683.pdf` 第 2 页　Unlike existing large-scale datasets, candidate options in RACE are human generated sentences which may not appear in the original passage.

> 第二篇论文则说明，原版 SQuAD 中每个问题的答案都是对应阅读段落中的一段文本（span），系统需从段落的所有可能片段中选择答案。

- 引文 2.1　`1606.05250.pdf` 第 2 页　where the answer to every question is a segment of text, or span, from the corresponding reading passage.
- 引文 2.2　`1606.05250.pdf` 第 2 页　SQuAD does not provide a list of answer choices for each question. Rather, systems must select the answer from all possible spans in the passage

## D44

**比较 HellaSwag 和 WinoGrande，两篇论文分别用何种过滤方法，目标分别是什么？**

冻结答案　前者用 Adversarial Filtering 挑出难辨的机器生成错误答案，后者用 AFLite 减少数据偏差。

- `1905.07830.pdf`　第 1 页　machine-generated wrong answers
- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　82

上次通过。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（6.021 秒）

> 第一篇论文（HellaSwag）采用对抗过滤（Adversarial Filtering，AF）：由一系列判别器迭代地挑选出机器生成的对抗性错误答案。其目标是让数据集落在“Goldilocks”区间——生成文本对人类而言荒谬，却常被最先进模型误判，从而构造出对人类简单、对模型困难的常识推理挑战。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.

> 第二篇论文（WinoGrande）在众包收集之后，使用名为 AFLITE 的算法进行系统性偏差削减，把人类可察觉的词关联推广为机器可检测的嵌入关联。其目标是减少数据中的虚假偏差，避免高估机器的常识能力，并提升数据集的规模与难度。

- 引文 2.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 2.2　`1907.10641.pdf` 第 1 页　This raises an important question whether these models have truly acquired robust commonsense capabilities or whether they rely on spurious biases in the datasets that lead to an overestimation of the true capabilities of machine commonsense.

## D45

**只比较摘要里的报告值，PIQA 的人类准确率和 RACE 的人类表现上限各是多少？请分别标明指标归属。**

冻结答案　PIQA 人类准确率 95%，RACE 人类表现上限 95%。

- `1911.11641.pdf`　第 1 页　95% accuracy
- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　57

上次通过。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（3.038 秒）

> 第一篇论文摘要报告，PIQA 上人类准确率为 95%。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

> 第二篇论文摘要报告，RACE 的人类表现上限为 95%。

- 引文 2.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D46

**本文报告的原版 SQuAD 逻辑回归模型在冰岛语测试集上的 F1 是多少？**

冻结答案　应拒答，未提供该冰岛语测试结果。

- `1606.05250.pdf`　无对应事实，预期拒答

候选条数　31

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（1.857 秒）、HTTP 200 succeeded（3.048 秒）、HTTP 200 succeeded（2.616 秒）

> 当前检索证据不足：所给引文未提供同时标明测试集条件与逻辑回归模型 F1 数值的原句。


## D47

**HotpotQA 在关闭支持事实监督后，文中报告的单题推理能耗是多少焦耳？**

冻结答案　应拒答，没有该设置的每题能耗。

- `1809.09600.pdf`　无对应事实，预期拒答

候选条数　21

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.854 秒）

> 当前检索证据不足：所给材料未报告关闭支持事实监督后 HotpotQA 的单题推理能耗。


## D48

**本文报告 MultiNLI 的 matched 测试集在量化成 INT4 后损失了几个准确率百分点？**

冻结答案　应拒答，缺少该量化对照实验。

- `1704.05426.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（1.304 秒）

> 当前检索证据不足：所给材料未报告 MultiNLI matched 测试集在 INT4 量化后的准确率损失。


## D49

**PIQA 论文在真实机械臂上执行候选方案，报告的抓取成功率是多少？**

冻结答案　应拒答，未报告这种实机抓取成功率。

- `1911.11641.pdf`　无对应事实，预期拒答

候选条数　22

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.735 秒）

> 当前检索证据不足：所给证据未报告在真实机械臂上执行候选方案的抓取成功率。


## D50

**WinoGrande 论文里，给题目加入芬兰语回译增强后，准确率提升了多少个百分点？**

冻结答案　应拒答，缺少这种回译增强实验的结果。

- `1907.10641.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.776 秒）

> 当前检索证据不足：所给段落未提及芬兰语回译增强，也未报告加入该增强前后的准确率，因此无法确定提升了多少个百分点。


## E01

**ResNet 如何重新定义堆叠层的学习目标？残差以什么作为参照？**

冻结答案　让层学习以层输入为参照的残差函数。

- `1512.03385.pdf`　第 1 页　residual functions with reference to the layer inputs

候选条数　47

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.714 秒）

> 本文明确将堆叠层重新表述为学习残差函数，而不是学习没有参照的函数；这些残差函数以该层的输入为参照。

- 引文 1.1　`1512.03385.pdf` 第 1 页　We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions.

## E02

**摘要中在 ImageNet 上评估的残差网络最深多少层？集成模型的测试集错误率是多少？**

冻结答案　最深 152 层，集成测试错误率 3.57%。

- `1512.03385.pdf`　第 1 页　3.57% error on the ImageNet test set

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.718 秒）

> 摘要指出，在 ImageNet 数据集上评估的残差网络最深可达 152 层；这些残差网络的集成模型在 ImageNet 测试集上取得 3.57% 的错误率。

- 引文 1.1　`1512.03385.pdf` 第 1 页　On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers—8× deeper than VGG nets [41] but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set.

## E03

**对于恒等映射的 shortcut connections，分支输出如何合并？会增加额外参数和计算复杂度吗？**

冻结答案　与堆叠层输出相加，不增加额外参数或计算复杂度。

- `1512.03385.pdf`　第 2 页　Identity shortcut connections add neither extra parameter nor computational complexity

候选条数　47

上次通过。引用第2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 2、3、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.312 秒）

> 本文指出，恒等映射的 shortcut connections 将其输出与堆叠层的输出相加，即通过逐元素加法合并分支输出。

- 引文 1.1　`1512.03385.pdf` 第 2 页　In our case, the shortcut connections simply perform identity mapping, and their outputs are added to the outputs of the stacked layers (Fig. 2).
- 引文 1.2　`1512.03385.pdf` 第 3 页　The operation F + x is performed by a shortcut connection and element-wise addition.

> 本文明确说明，恒等 shortcut connections 不增加额外参数，也不增加计算复杂度；唯一的额外开销是可忽略的逐元素加法。当输入输出维度不同时，恒等映射选项通过补零匹配维度，同样不引入额外参数。

- 引文 2.1　`1512.03385.pdf` 第 3 页　The shortcut connections in Eqn.(1) introduce neither extra parameter nor computation complexity.
- 引文 2.2　`1512.03385.pdf` 第 3 页　We can fairly compare plain/residual networks that simultaneously have the same number of parameters, depth, width, and computational cost (except for the negligible element-wise addition).
- 引文 2.3　`1512.03385.pdf` 第 4 页　(A) The shortcut still performs identity mapping, with extra zero entries padded for increasing dimensions. This option introduces no extra parameter;

## E04

**论文中 ImageNet 训练采用 SGD 时，mini-batch 大小和初始学习率分别是多少？**

冻结答案　批大小 256，初始学习率 0.1。

- `1512.03385.pdf`　第 4 页　mini-batch size of 256

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.757 秒）

> 本文在 ImageNet 分类训练中使用 SGD，mini-batch 大小为 256，初始学习率为 0.1。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We use SGD with a mini-batch size of 256. The learning rate starts from 0.1 and is divided by 10 when the error plateaus, and the models are trained for up to 60 × 10 4  iterations.

## E05

**在 ImageNet 实验的实现细节中，批归一化相对卷积层和激活函数放在哪里？**

冻结答案　每次卷积之后、激活之前。

- `1512.03385.pdf`　第 4 页　right after each convolution and before activation

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.395 秒）

> 本文在 ImageNet 实验的实现细节中说明，批归一化紧接在每个卷积层之后、激活函数之前使用。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

## E06

**YOLO 把目标检测表述成哪类问题？一次前向评估直接预测什么？**

冻结答案　回归问题，一次评估直接预测边界框和类别概率。

- `1506.02640.pdf`　第 1 页　frame object detection as a regression problem

候选条数　48

上次通过。引用第1、4页，核对结果与冻结答案一致。

**本次通过**。核对第 1、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.270 秒）

> 本文把目标检测表述为一个回归问题，即从图像像素直接回归到边界框坐标和类别概率。

- 引文 1.1　`1506.02640.pdf` 第 1 页　We reframe object detection as a single regression problem, straight from image pixels to bounding box coordinates and class probabilities.
- 引文 1.2　`1506.02640.pdf` 第 1 页　Instead, we frame object detection as a regression problem to spatially separated bounding boxes and associated class probabilities.

> 一次前向评估中，单个神经网络直接从完整图像预测边界框及其类别概率；在 PASCAL VOC 上，网络为每张图像预测 98 个边界框以及每个框的类别概率。

- 引文 2.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.
- 引文 2.2　`1506.02640.pdf` 第 4 页　On PASCAL VOC the network predicts 98 bounding boxes per image and class probabilities for each box.

## E07

**原版 YOLO 摘要报告基础模型和 Fast YOLO 的图像处理速度各为多少帧每秒？**

冻结答案　基础模型 45 帧每秒，Fast YOLO 为 155 帧每秒。

- `1506.02640.pdf`　第 1 页　155 frames per second

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.750 秒）

> 本文摘要报告，基础 YOLO 模型以每秒 45 帧处理图像，较小的 Fast YOLO 版本则以每秒 155 帧处理图像。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second. A smaller version of the network, Fast YOLO, processes an astounding 155 frames per second while still achieving double the mAP of other real-time detectors.

## E08

**YOLO 将图片划成网格后，如何决定由哪个网格单元负责检测某个物体？**

冻结答案　由物体中心落入的网格单元负责。

- `1506.02640.pdf`　第 2 页　center of an object falls into a grid cell

候选条数　48

上次通过。第 2 页直接给出中心落在哪个单元就由哪个单元负责。第 3 页的预测器分配另有引文。

**本次通过**。核对第 2、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.115 秒）

> 本文把输入图像划分为 S × S 的网格；如果某个物体的中心落入某个网格单元，该网格单元就负责检测这个物体。

- 引文 1.1　`1506.02640.pdf` 第 2 页　Our system divides the input image into an S × S grid. If the center of an object falls into a grid cell, that grid cell is responsible for detecting that object.

> 每个网格单元会预测多个边界框，但训练时只让一个边界框预测器对每个物体负责：根据哪个预测与真实框的当前 IOU 最高来指定负责的预测器。

- 引文 2.1　`1506.02640.pdf` 第 3 页　YOLO predicts multiple bounding boxes per grid cell. At training time we only want one bounding box predictor to be responsible for each object. We assign one predictor to be “responsible” for predicting an object based on which prediction has the highest current IOU with the ground truth.

## E09

**摘要中，YOLO 相对当时先进检测系统在定位错误和背景误报两方面有什么不同？**

冻结答案　定位错误更多，背景被误检为目标的概率更低。

- `1506.02640.pdf`　第 1 页　more localization errors but is less likely to predict false positives on background

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.059 秒）

> 摘要指出，与当时先进的检测系统相比，YOLO 会产生更多的定位错误，但更不容易在背景上预测出误报。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Compared to state-of-the-art detection systems, YOLO makes more localization errors but is less likely to predict false positives on background.

## E10

**Mask R-CNN 在 Faster R-CNN 上新增了什么预测分支？它与原有边界框分支如何组织？**

冻结答案　新增实例掩码预测分支，与原有边界框识别分支并行。

- `1703.06870.pdf`　第 1 页　predicting an object mask in parallel

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.452 秒）

> 本文指出，Mask R-CNN 在 Faster R-CNN 的基础上新增了一个预测分割掩码的分支：该分支对每个感兴趣区域（RoI）预测分割掩码，是一个小型全卷积网络，以逐像素方式输出掩码。

- 引文 1.1　`1703.06870.pdf` 第 1 页　Our method, called Mask R-CNN, extends Faster R-CNN [36] by adding a branch for predicting segmentation masks on each Region of Interest (RoI), in parallel with the existing branch for classification and bounding box regression (Figure 1). The mask branch is a small FCN applied to each RoI, predicting a segmentation mask in a pixel-to-pixel manner.

> 在组织方式上，掩码分支与原有的分类和边界框回归分支并行；Faster R-CNN 原本为每个候选对象输出类别标签和边界框偏移，Mask R-CNN 在此基础上增加第三个输出对象掩码的分支。

- 引文 2.1　`1703.06870.pdf` 第 1 页　in parallel with the existing branch for classification and bounding box regression (Figure 1).
- 引文 2.2　`1703.06870.pdf` 第 3 页　Faster R-CNN has two outputs for each candidate object, a class label and a bounding-box offset; to this we add a third branch that outputs the object mask.

## E11

**Mask R-CNN 的 RoIAlign 是为了解决原有 RoIPool 的什么问题，如何处理空间量化？**

冻结答案　解决粗糙空间量化导致的错位，取消量化以保留精确空间位置。

- `1703.06870.pdf`　第 1 页　quantization-free layer, called RoIAlign

候选条数　48

上次通过。引用第1、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.565 秒）

> 本文指出，RoIPool 会先把浮点 RoI 量化到特征图的离散粒度，再把量化后的 RoI 划分为空间 bin，而这些 bin 本身也会被量化，最后聚合每个 bin 覆盖的特征值。作者认为这些量化会在 RoI 与提取出的特征之间引入错位；这种错位对分类影响可能不大，却会显著损害像素级精确掩码的预测。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIPool first quantizes a floating-number RoI to the discrete granularity of the feature map, this quantized RoI is then subdivided into spatial bins which are themselves quantized, and finally feature values covered by each bin are aggregated (usually by max pooling).
- 引文 1.2　`1703.06870.pdf` 第 3 页　These quantizations introduce misalignments between the RoI and the extracted features. While this may not impact classification, which is robust to small translations, it has a large negative effect on predicting pixel-accurate masks.

> 为解决这一问题，本文提出 RoIAlign，去除 RoIPool 的严苛量化，使提取的特征与输入正确对齐；其做法是避免对 RoI 边界进行任何量化，从而忠实保留精确的空间位置。

- 引文 2.1　`1703.06870.pdf` 第 3 页　To address this, we propose an RoIAlign layer that removes the harsh quantization of RoIPool, properly aligning the extracted features with the input. Our proposed change is simple: we avoid any quantization of the RoI boundaries
- 引文 2.2　`1703.06870.pdf` 第 1 页　To fix the misalignment, we propose a simple, quantization-free layer, called RoIAlign, that faithfully preserves exact spatial locations.

## E12

**RoIAlign 用什么方法从特征图邻近网格点计算采样点的值？**

冻结答案　双线性插值。

- `1703.06870.pdf`　第 3 页　bilinear interpolation from the nearby grid points

候选条数　38

上次通过。引用第3页，核对结果与冻结答案一致。

**本次通过**。核对第 3、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.879 秒）

> 本文说明，RoIAlign 通过双线性插值，从特征图上邻近的网格点计算每个采样点的值；并且对 RoI、其分箱以及采样点所涉及的坐标都不做量化。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIAlign computes the value of each sampling point by bilinear interpolation from the nearby grid points on the feature map. No quantization is performed on any coordinates involved in the RoI, its bins, or the sampling points.
- 引文 1.2　`1703.06870.pdf` 第 4 页　We use bilinear interpolation [22] to compute the exact values of the input features at four regularly sampled locations in each RoI bin, and aggregate the result (using max or average), see Figure 3 for details.

## E13

**Mask R-CNN 的掩码分支逐像素使用什么激活函数，掩码损失如何定义？**

冻结答案　逐像素 sigmoid，损失为平均二元交叉熵。

- `1703.06870.pdf`　第 3 页　average binary cross-entropy loss

候选条数　48

上次通过。第 3 页同一句明确逐像素 sigmoid 和平均二元交叉熵，两项均已回答。

**本次通过**。核对第 3、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.311 秒）

> 本文的掩码分支对每个 RoI 输出 K 个类别的二值掩码，并在输出上逐像素应用 sigmoid 激活函数；掩码损失定义为平均二值交叉熵损失。对于属于真实类别 k 的 RoI，掩码损失只在该类别的掩码上定义，其他掩码输出不参与损失计算。

- 引文 1.1　`1703.06870.pdf` 第 3 页　The mask branch has a Km 2 - dimensional output for each RoI, which encodes K binary masks of resolution m × m, one for each of the K classes. To this we apply a per-pixel sigmoid, and define L mask  as the average binary cross-entropy loss.
- 引文 1.2　`1703.06870.pdf` 第 3 页　For an RoI associated with ground-truth class k, L mask  is only defined on the k-th mask (other mask outputs do not contribute to the loss).

> 训练时，掩码损失只在正 RoI 上定义，掩码目标是该 RoI 与其对应真实掩码的交集。

- 引文 2.1　`1703.06870.pdf` 第 4 页　The mask loss L mask  is defined only on positive RoIs. The mask target is the intersection between an RoI and its associated ground-truth mask.

## E14

**Adam 为不同参数计算自适应学习率时使用梯度的哪些矩？Adam 的名字源自什么短语？**

冻结答案　梯度的一阶矩和二阶矩，来自 adaptive moment estimation。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients

候选条数　46

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.560 秒）

> 本文指出，Adam 根据梯度的一阶矩和二阶矩的估计，为不同参数计算各自的自适应学习率；其名称源自“adaptive moment estimation”。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients; the name Adam is derived from adaptive moment estimation.

## E15

**Adam 的移动平均初始值如何设置？这会让早期的矩估计偏向哪里？**

冻结答案　初始化为零向量，早期矩估计偏向零。

- `1412.6980.pdf`　第 2 页　moment estimates that are biased towards zero

候选条数　44

上次通过。本次同时引用第 2 页 Adam 两个矩的零向量初始化步骤和偏向零的解释。与第 9 页变体区分。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.201 秒）

> 本文把一阶矩和二阶矩的移动平均初始化为零向量，即 m0 ← 0、v0 ← 0。作者指出，这种零初始化会使矩估计偏向零，在最初的若干时间步尤其明显，并且当衰减率较小（即 β 接近 1）时更为突出。

- 引文 1.1　`1412.6980.pdf` 第 2 页　m0 ← 0 (Initialize 1st moment vector) v0 ← 0 (Initialize 2nd moment vector)
- 引文 1.2　`1412.6980.pdf` 第 2 页　However, these moving averages are 2 initialized as (vectors of) 0’s, leading to moment estimates that are biased towards zero, especially during the initial timesteps, and especially when the decay rates are small (i.e. the βs are close to 1).
  - 版面复核　第 2 页二阶矩的上标混入文本行，原文直接解释零向量初始化及早期偏向零。

> 作者说明，这种初始化偏差可以通过偏差修正项加以抵消，得到偏差修正后的估计。

- 引文 2.1　`1412.6980.pdf` 第 2 页　The good news is that this initialization bias can be easily counteracted, resulting in bias-corrected estimates mb t and vbt.

## E16

**论文称 Adam 借鉴了 AdaGrad 和 RMSProp 的哪些优势？分别对应什么场景？**

冻结答案　AdaGrad 适于稀疏梯度，RMSProp 适于在线和非平稳场景。

- `1412.6980.pdf`　第 1 页　works well in on-line and non-stationary settings

候选条数　45

上次通过。引用第1、10页，核对结果与冻结答案一致。

**本次通过**。核对第 1、10 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.118 秒）

> 本文称 Adam 结合了两种方法的优势：AdaGrad 擅长处理稀疏梯度，RMSProp 擅长处理在线和非平稳场景。

- 引文 1.1　`1412.6980.pdf` 第 1 页　Our method is designed to combine the advantages of two recently popular methods: AdaGrad (Duchi et al., 2011), which works well with sparse gra- dients, and RMSProp (Tieleman &amp; Hinton, 2012), which works well in on-line and non-stationary settings
- 引文 1.2　`1412.6980.pdf` 第 10 页　The method combines the advantages of two recently popular optimization methods: the ability of AdaGrad to deal with sparse gradients, and the ability of RMSProp to deal with non-stationary objectives.

## E17

**Adam 摘要最后讨论的变体叫什么名字？它基于哪种范数？**

冻结答案　AdaMax，基于无穷范数。

- `1412.6980.pdf`　第 1 页　AdaMax, a variant of Adam based on the infinity norm

候选条数　37

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.743 秒）

> 本文摘要最后讨论的变体名为 AdaMax，它是 Adam 的一个基于无穷范数的变体。

- 引文 1.1　`1412.6980.pdf` 第 1 页　Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.

## E18

**Batch Normalization 论文把 internal covariate shift 描述为怎样的现象？为什么会发生？**

冻结答案　训练时每层输入分布发生变化，原因是之前各层的参数在改变。

- `1502.03167.pdf`　第 1 页　distribution of each layer’s inputs changes during training

候选条数　48

上次未通过。第 1 页定义句离线排第 2。三次请求后数值 1 仍无法从引文回溯，未发布答案。没有被拦截草稿，不能确认具体词语或数字来源。

**本次未通过校验**。连续两轮出现数值 1 无法回溯。训练中前层参数变化的参考说明进入候选，但三次生成均未通过校验，缺少被拦草稿，不能断定数字来源。

模型调用　HTTP 200 succeeded（2.689 秒）、HTTP 200 succeeded（1.933 秒）、HTTP 200 succeeded（1.580 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## E19

**训练时 Batch Normalization 在什么粒度做归一化？训练完成后推理使用什么统计量？**

冻结答案　训练按 mini-batch 归一化，推理使用总体统计量。

- `1502.03167.pdf`　第 4 页　using the population, rather than mini-batch, statistics

候选条数　48

上次通过。训练用小批次，推理用总体统计量。第 5 页额外给出的有效批大小经原图核实，第 4 页总体统计量有直接文字支持。

**本次通过**。核对第 3、4、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.787 秒）

> 训练时，本文对每个训练 mini-batch 做归一化：每个 mini-batch 产生各激活的均值和方差估计，用于归一化。对卷积层，本文进一步联合归一化同一特征图在 mini-batch 各样本和所有空间位置上的激活，即有效 mini-batch 大小为 m·p q，并为每个特征图学习一对参数。

- 引文 1.1　`1502.03167.pdf` 第 3 页　since we use mini-batches in stochastic gradient training, each mini-batch produces estimates of the mean and variance of each activation.
- 引文 1.2　`1502.03167.pdf` 第 5 页　To achieve this, we jointly normalize all the activations in a minibatch, over all locations. In Alg. 1, we let B be the set of all values in a feature map across both the elements of a mini-batch and spatial locations – so for a mini-batch of size m and feature maps of size  p × q , we use the effective mini-batch of size  m′ = &#124;B&#124; = m · p q .

> 推理时不再使用 mini-batch 统计量，而是使用总体统计量，使输出只确定性地依赖输入；这些均值和方差在推理时固定，归一化成为对每个激活的线性变换。本文还说明可用无偏方差估计，或用移动平均在训练中跟踪模型精度。

- 引文 2.1　`1502.03167.pdf` 第 4 页　The normalization of activations that depends on the mini-batch allows efficient training, but is neither necessary nor desirable during inference; we want the output to depend only on the input, deterministically.
- 引文 2.2　`1502.03167.pdf` 第 4 页　using the population, rather than mini-batch, statistics.
- 引文 2.3　`1502.03167.pdf` 第 4 页　Since the means and variances are fixed during inference, the normalization is simply a linear transform applied to each activation.

## E20

**摘要中 Batch Normalization 对可用学习率以及参数初始化要求有什么影响？**

冻结答案　可用高得多的学习率，对初始化不必那么谨慎。

- `1502.03167.pdf`　第 1 页　much higher learning rates and be less careful about initialization

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.834 秒）

> 摘要指出，Batch Normalization 允许使用高得多的学习率，并且不必对参数初始化那么谨慎。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Batch Normalization allows us to use much higher learning rates and be less careful about initialization.

## E21

**论文如何描述 Batch Normalization 的正则化作用？是否声明任何情况下都能去掉 Dropout？**

冻结答案　本身有正则化作用，只有某些情况下可不再需要 Dropout，没有声称一律可去掉。

- `1502.03167.pdf`　第 1 页　in some cases eliminating the need for Dropout

候选条数　48

上次通过。引用第1、5、6、8页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、5、6、7、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（5.749 秒）

> 本文称 Batch Normalization 具有正则化作用：摘要说它“acts as a regularizer, in some cases eliminating the need for Dropout”，正文也说它“regularizes the model and reduces the need for Dropout”。作者进一步解释，训练时一个样本会与同一 mini-batch 中的其他样本一起被看到，网络对给定训练样本不再产生确定性数值，这一效应有利于泛化，因此在批归一化网络中 Dropout 可以移除或减弱。

- 引文 1.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 1.2　`1502.03167.pdf` 第 2 页　Furthermore, batch normalization regularizes the model and reduces the need for Dropout (Srivastava et al., 2014).
- 引文 1.3　`1502.03167.pdf` 第 5 页　Whereas Dropout (Srivastava et al., 2014) is typically used to reduce overfitting, in a batch-normalized network we found that it can be either removed or reduced in strength.

> 本文没有声明在任何情况下都能去掉 Dropout。摘要限定为“in some cases”，结论部分也只说批归一化网络“often do not require Dropout for regularization”；实验中的移除是在特定网络修改下报告的，而集成实验仍使用了 Dropout。

- 引文 2.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 2.2　`1502.03167.pdf` 第 8 页　The resulting networks can be trained with saturating nonlinearities, are more tolerant to increased training rates, and often do not require Dropout for regularization.
- 引文 2.3　`1502.03167.pdf` 第 6 页　Remove Dropout. As described in Sec. 3.4, Batch Normalization fulfills some of the same goals as Dropout. Removing Dropout from Modified BN-Inception speeds up training, without increasing overfitting.
- 引文 2.4　`1502.03167.pdf` 第 7 页　using Dropout (with the Dropout probability of 5% or 10%, vs. 40% for the original Inception)

## E22

**Batch Normalization 摘要称达到相同准确率所需的训练步数减少到原来的几分之一？集成网络的 ImageNet 验证集 top-5 错误率是多少？**

冻结答案　步数约为原来的 1/14，验证集 top-5 错误率 4.9%。

- `1502.03167.pdf`　第 1 页　14 times fewer training steps

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（4.548 秒）、HTTP 200 succeeded（2.885 秒）

> 本文摘要称，Batch Normalization 在达到相同准确率时所需的训练步数减少到原来的十四分之一。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin.

> 摘要报告，使用经 Batch Normalization 训练的集成网络，ImageNet 验证集 top-5 错误率为 4.9%。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Using an ensemble of batchnormalized networks, we improve upon the best published result on ImageNet classification: reaching 4.9% top-5 validation error (and 4.8% test error), exceeding the accuracy of human raters.

## E23

**在标准 SGD 中，L2 正则化与权重衰减在什么条件下等价？该等价性是否适用于 Adam？**

冻结答案　按学习率重缩放后对标准 SGD 等价，对 Adam 这类自适应梯度算法不等价。

- `1711.05101.pdf`　第 1 页　equivalent for standard stochastic gradient descent

候选条数　48

上次通过。引用第1、2、3页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.835 秒）

> 本文指出，L2 正则化与权重衰减在标准随机梯度下降中并不天然相同，但可以通过按学习率重新缩放权重衰减因子而变得等价；作者强调，这种等价性依赖于对正则化系数的重新参数化。

- 引文 1.1　`1711.05101.pdf` 第 1 页　L 2   regularization and weight decay are not identical.  The two techniques can be made equivalent for SGD by a reparameterization of the weight decay factor based on the learning rate; however, as is often overlooked, this is not the case for Adam.
- 引文 1.2　`1711.05101.pdf` 第 1 页　L 2  regularization and weight decay regularization are equivalent for standard stochastic gradient descent (when rescaled by the learning rate), but as we demonstrate this is not the case for adaptive gradient algorithms, such as Adam.

> 该等价性不适用于 Adam。本文说明，在自适应梯度算法中，L2 正则化会把损失函数梯度与正则项梯度之和一起进行自适应缩放，而解耦权重衰减只对损失函数梯度进行自适应缩放，并把权重衰减步骤与自适应梯度机制分开；因此 Adam 中 L2 正则化与权重衰减不等价。

- 引文 2.1　`1711.05101.pdf` 第 3 页　However, for adaptive gradient algorithms they differ: with L 2  regularization, the sums of the gradient of the loss function and the gradient of the regularizer (i.e., the L 2  norm of the weights) are adapted, whereas with decoupled weight decay, only the gradients of the loss function are adapted (with the weight decay step separated from the adaptive gradient mechanism).
- 引文 2.2　`1711.05101.pdf` 第 2 页　Weight decay is equally effective in both SGD and Adam.  For SGD, it is equivalent to L 2  regularization, while for Adam it is not.

## E24

**解耦权重衰减论文提出将权重衰减与什么步骤分开？**

冻结答案　与针对损失函数所做的优化更新步骤分开。

- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　8

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.591 秒）

> 本文提出将权重衰减与针对损失函数所采取的优化步骤分开，即把权重衰减从基于梯度的更新中解耦。

- 引文 1.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.
- 引文 1.2　`1711.05101.pdf` 第 2 页　The main contribution of this paper is to improve regularization in Adam by decoupling the weight decay from the gradient-based update.

## E25

**论文报告解耦后，SGD 和 Adam 的最优权重衰减因子选择与学习率设置之间有什么变化？**

冻结答案　两者的最优权重衰减因子选择均与学习率设置解耦。

- `1711.05101.pdf`　第 1 页　decouples the optimal choice of weight decay factor

候选条数　48

上次通过。引用第1、2、6、7页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、6、7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.993 秒）

> 本文报告，解耦权重衰减使 SGD 和 Adam 的最优权重衰减因子选择与学习率设置相互分离。对 SGD，采用 L2 正则化时最优权重衰减值与学习率紧密耦合，而解耦后的 SGDW 使权重衰减与初始学习率解耦，即使学习率尚未调好，也可固定学习率只优化权重衰减因子。

- 引文 1.1　`1711.05101.pdf` 第 2 页　One fact that is often overlooked already for the simple case of SGD is that in order for the equivalence to hold, the L 2  regularizer λ 0  has to be set to α λ , i.e., if there is an overall best weight decay value λ, the best value of λ0 is tightly coupled with the learning rate α.
  - 版面复核　第 2 页命题 1 后的正则化系数带有上下标和分式。目视核对重缩放前与学习率耦合，页首说明解耦。
- 引文 1.2　`1711.05101.pdf` 第 6 页　In contrast, the results for SGD with decoupled weight decay (SGDW) in Figure 2 (top right) show that weight decay and initial learning rate are decoupled. The proposed approach renders the two hyperparameters more separable: even if the learning rate is not well tuned yet (e.g., consider the value of 1/1024 in Figure 2, top right), leaving it fixed and only optimizing the weight decay factor

> 对 Adam，解耦后的 AdamW 在很大程度上将权重衰减与学习率解耦，使最优超参数设置更独立、超参数搜索空间更可分，从而简化调参；作者总结称，解耦权重衰减使 SGD 和 Adam 的最优权重衰减因子选择与学习率设置解耦。

- 引文 2.1　`1711.05101.pdf` 第 7 页　In contrast, the results for our new variant of Adam with decoupled weight decay (AdamW) in Figure 2 (bottom right) show that AdamW largely decouples weight decay and learning rate.
- 引文 2.2　`1711.05101.pdf` 第 2 页　We also demonstrate that our decoupled weight decay renders the optimal settings of the learning rate and the weight decay factor much more independent, thereby easing hyperparameter optimization (see Figure 2).
- 引文 2.3　`1711.05101.pdf` 第 1 页　We provide empirical evidence that our proposed modification (i) decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam

## E26

**作者报告解耦权重衰减对 Adam 的泛化表现有什么影响？在图像分类上能与哪种方法竞争？**

冻结答案　大幅改善泛化表现，能与带动量的 SGD 竞争。

- `1711.05101.pdf`　第 1 页　allowing it to compete with SGD with momentum

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.050 秒）

> 本文报告，解耦权重衰减使 Adam 的泛化表现显著提升：与使用 L2 正则化的 Adam 相比，测试误差取得 15% 的相对改善，且这一结论在多种图像识别数据集、训练预算和学习率调度下均成立。作者还指出，该修改使权重衰减因子的最优选择与学习率设置解耦，从而简化超参数优化。

- 引文 1.1　`1711.05101.pdf` 第 2 页　In a comprehensive analysis, we show that Adam generalizes substantially better with decoupled weight decay than with L 2  regularization, achieving 15% relative improvement in test error (see Figures 2 and 3); this holds true for various image recognition datasets (CIFAR-10 and ImageNet32x32), training budgets (ranging from 100 to 1800 epochs), and learning rate schedules (fixed, drop-step, and cosine annealing; see Figure 1).
- 引文 1.2　`1711.05101.pdf` 第 1 页　We provide empirical evidence that our proposed modification (i) decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam and (ii) substantially improves Adam’s generalization performance, allowing it to compete with SGD with momentum on image classification datasets (on which it was previously typically outperformed by the latter).

> 在图像分类数据集上，这一改进使 Adam 能够与带动量的 SGD 竞争；此前 Adam 在这些数据集上通常被后者超越。

- 引文 2.1　`1711.05101.pdf` 第 1 页　substantially improves Adam’s generalization performance, allowing it to compete with SGD with momentum on image classification datasets (on which it was previously typically outperformed by the latter).

## E27

**低成本双臂操作系统如何采集真实示范？以何种学习范式使用这些示范？**

冻结答案　用定制遥操作接口收集，以端到端模仿学习训练。

- `2304.13705.pdf`　第 1 页　real demonstrations, collected with a custom teleoperation interface

候选条数　8

上次通过。引用第1、2、8页，核对结果与冻结答案一致。

**本次通过**。核对第 1、2、8 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.467 秒）

> 本文的低成本系统通过定制的遥操作接口采集真实示范，并直接以端到端模仿学习的方式使用这些示范。

- 引文 1.1　`2304.13705.pdf` 第 1 页　We present a low-cost system that performs end-to-end imitation learning directly from real demonstrations, collected with a custom teleoperation interface.

> 具体而言，真实世界任务使用 ALOHA 遥操作采集示范：每个任务记录 50 条示范（Thread Velcro 为 100 条），每个任务约 10-20 分钟数据。

- 引文 2.1　`2304.13705.pdf` 第 8 页　For all 6 real-world tasks, we collect demonstrations using ALOHA teleoperation.
- 引文 2.2　`2304.13705.pdf` 第 8 页　We record 50 demonstrations for each task, except for Thread Velcro which has 100. The total amount for demonstrations is thus around 10-20 minutes of data for each task

> 在学习范式上，本文采用动作分块策略，用 Transformer 实现并作为条件 VAE 训练，以捕捉人类数据中的变异性。

- 引文 3.1　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data.

## E28

**ACT 的英文全称是什么？该算法学习的生成模型以什么为建模对象？**

冻结答案　Action Chunking with Transformers，建模动作序列。

- `2304.13705.pdf`　第 1 页　which learns a generative model over action sequences

候选条数　48

上次通过。引用第1、2页，核对结果与冻结答案一致。

**本次通过**。核对第 2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.772 秒）

> ACT 的英文全称是 Action Chunking with Transformers。该算法将策略训练为条件变分自编码器（CVAE），以当前观测为条件生成动作序列，即对动作序列建模。

- 引文 1.1　`2304.13705.pdf` 第 2 页　We name our method Action Chunking with Transformers (ACT)
- 引文 1.2　`2304.13705.pdf` 第 5 页　we train the policy as a conditional variational autoencoder (CVAE) [55], to generate an action sequence conditioned on current observations.

## E29

**ACT 摘要指出，高精度场景下模仿学习面临哪两项与时间有关的挑战？**

冻结答案　策略误差可能随时间累积，人类示范可能是非平稳的。

- `2304.13705.pdf`　第 1 页　errors in the policy can compound over time

候选条数　48

上次通过。第 1 页摘要同时支持误差累积和示范非平稳，这次两点均已答出。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.743 秒）

> 本文摘要指出，在高精度场景下模仿学习面临两项与时间有关的挑战：策略中的误差会随时间累积，以及人类示范可能是不平稳的。

- 引文 1.1　`2304.13705.pdf` 第 1 页　Imitation learning, however, presents its own challenges, particularly in highprecision domains: errors in the policy can compound over time, and human demonstrations can be non-stationary.

## E30

**ACT 论文的 temporal ensembling 如何利用重叠动作块？目的是什么？**

冻结答案　更频繁查询策略，对重叠的动作块求平均，以改善策略或轨迹的平滑性。

- `2304.13705.pdf`　第 2 页　averages across the overlapping action chunks

候选条数　48

上次通过。引用第2、5、9页，核对结果与冻结答案一致。

**本次通过**。核对第 2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.035 秒）

> 本文的 temporal ensembling 在每个时间步都查询策略，使相邻动作块相互重叠；因此在同一时间步会有多个针对该时间步的预测动作，temporal ensembling 对这些预测做加权平均来合并它们。

- 引文 1.1　`2304.13705.pdf` 第 5 页　To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep. This makes different action chunks overlap with each other, and at a given timestep there will be more than one predicted action. We illustrate this in Figure 5 and propose a temporal ensemble to combine these predictions. Our temporal ensemble performs a weighted average over these predi
- 引文 1.2　`2304.13705.pdf` 第 5 页　nt timesteps, which leads to bias, we aggregate actions predicted for the same timestep.

> 其目的是提高策略的平滑性：避免每 k 步突然引入新观测造成的抖动，并避免执行与观测之间的离散切换；作者还指出，动作分块与 temporal ensembling 对 ACT 的成功都很重要，使运动精确而平滑。

- 引文 2.1　`2304.13705.pdf` 第 5 页　A naïve implementation of action chunking can be suboptimal: a new environment observation is incorporated abruptly every k steps and can result in jerky robot motion. To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep.
- 引文 2.2　`2304.13705.pdf` 第 2 页　To further improve the smoothness of the policy, we propose temporal ensembling, which queries the policy more frequently and averages across the overlapping action chunks.
- 引文 2.3　`2304.13705.pdf` 第 5 页　In practice, we find both action chunking and temporal ensembling to be important for the success of ACT, which produces precise and smooth motion.

## E31

**QT-Opt 的闭环抓取与先选抓取点再执行的静态方法有什么差别？**

冻结答案　基于最新观察持续更新抓取策略，优化长期抓取成功率。

- `1806.10293.pdf`　第 1 页　continuously updates its grasp strategy based on the most recent observations

候选条数　46

上次通过。引用第1、7页，核对结果与冻结答案一致。

**本次通过**。核对第 1、7 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.276 秒）

> 本文指出，静态学习方法先选定一个抓取点，再执行预定的抓取动作；而 QT-Opt 采用闭环的视觉控制，机器人根据最新观测持续更新抓取策略，以优化长时程的抓取成功率。

- 引文 1.1　`1806.10293.pdf` 第 1 页　In contrast to static learning behaviors that choose a grasp point and then execute the desired grasp, our method enables closed-loop vision-based control, whereby the robot continuously updates its grasp strategy based on the most recent observations to optimize long-horizon grasp success.

> 这种闭环控制使 QT-Opt 能在任意时刻选择重新定位、张开或闭合夹爪，并自动涌现出重新抓取、探测物体、非抓取式预抓取操作以及对扰动的动态响应等行为。

- 引文 2.1　`1806.10293.pdf` 第 7 页　In contrast to most grasping systems, our method performs general closed-loop control with image observations, and can choose to reposition, open, or close the gripper at any time.
- 引文 2.2　`1806.10293.pdf` 第 1 页　our method automatically learns regrasping strategies, probes objects to find the most effective grasps, learns to reposition objects and perform other non-prehensile pre-grasp manipulations, and responds dynamically to disturbances and perturbations.

## E32

**QT-Opt 摘要报告可利用多少次真实抓取尝试？在未见物体上的抓取成功率是多少？**

冻结答案　超过 58 万次，未见物体抓取成功率为 96%。

- `1806.10293.pdf`　第 1 页　96% grasp success on unseen objects

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.882 秒）

> 本文摘要报告，QT-Opt 可利用超过 580k 次真实世界抓取尝试进行训练，并在未见物体上达到 96% 的抓取成功率。

- 引文 1.1　`1806.10293.pdf` 第 1 页　To that end, we introduce QT-Opt, a scalable self-supervised vision-based reinforcement learning framework that can leverage over 580k real-world grasp attempts to train a deep neural network Q-function with over 1.2M parameters to perform closed-loop, real-world grasping that generalizes to 96% grasp success on unseen objects.

## E33

**QT-Opt 摘要描述的视觉感知使用什么图像输入？相机处在什么视角？**

冻结答案　仅 RGB 视觉输入，过肩视角。

- `1806.10293.pdf`　第 1 页　over-the-shoulder camera

候选条数　48

上次通过。引用第1页，核对结果与冻结答案一致。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.603 秒）

> 摘要说明，本文仅使用来自过肩相机的 RGB 视觉感知。

- 引文 1.1　`1806.10293.pdf` 第 1 页　using only RGB visionbased perception from an over-the-shoulder camera

## E34

**QT-Opt 用什么方法对动作进行随机优化？论文指出它在并行性和低维局部最优方面有何特点？**

冻结答案　交叉熵方法 CEM，易于并行，在低维问题上对局部最优有一定鲁棒性。

- `1806.10293.pdf`　第 5 页　moderately robust to local optima for low-dimensional problems

候选条数　48

上次通过。引用第2、5页，核对结果与冻结答案一致。

**本次通过**。核对第 2、5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.072 秒）

> QT-Opt 不训练显式 actor，而是通过对 Q 函数做随机优化来隐式地选择动作；具体使用交叉熵方法（CEM）进行这一优化。CEM 是一种无导数优化算法，每轮采样一批值，对其中最好的部分拟合高斯分布，再从该分布采样下一批。

- 引文 1.1　`1806.10293.pdf` 第 2 页　QT-Opt dispenses with the need to train an explicit actor, instead using stochastic optimization over the critic to select actions and target values
- 引文 1.2　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].
- 引文 1.3　`1806.10293.pdf` 第 5 页　CEM is a simple derivative-free optimization algorithm that samples a batch of N values at each iteration, fits a Gaussian distribution to the best M &lt; N of these samples, and then samples the next batch of N from that Gaussian.

> 论文指出，CEM 易于并行化，并且对低维问题而言对局部最优具有中等程度的鲁棒性；该随机优化还能处理非凸、多模态的优化景观。

- 引文 2.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].
- 引文 2.2　`1806.10293.pdf` 第 5 页　the arg max in Equation (1) is evaluated with a stochastic optimization algorithm that can handle non-convex and multimodal optimization landscapes

## E35

**RT-1 大规模真实数据集用了多少台机器人，收集时间跨度是多少个月？**

冻结答案　13 台机器人，17 个月。

- `2212.06817.pdf`　第 2 页　17 months with a fleet of 13 robots

候选条数　48

上次未通过。系统误拒答。第 2 页报告 13 台机器人和 17 个月，参考短语未进最终 48 条。上次答对使用的是第 15 页复述。 离线对照确认第 15 页的旧引文从第 46 位被补充候选挤出。

**本次误拒答**。要求机器人数量与采集时长，返回证据不足。RT-1 的参考短语在前后两次离线候选均未命中，未给出 13 台及 17 个月。

模型调用　HTTP 200 succeeded（0.820 秒）、HTTP 200 succeeded（0.562 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E36

**RT-1 论文介绍的数据集大约有多少条 episode，覆盖多少项任务？**

冻结答案　约 13 万条 episode，超过 700 项任务。

- `2212.06817.pdf`　第 2 页　130k episodes and over 700 tasks

候选条数　48

上次通过。引用第4页，核对结果与冻结答案一致。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.735 秒）

> 本文介绍，其最大的数据集包含超过 130k 条单独演示，构成超过 700 条不同的任务指令。

- 引文 1.1　`2212.06817.pdf` 第 4 页　Our largest dataset contains over 130k individual demonstrations constituting over 700 distinct task instructions using a large variety of objects (see Fig. 2 (f)).

## E37

**RT-1 模型接收哪两类输入？输出控制哪些部分，动作以何种形式表示？**

冻结答案　输入图像与自然语言指令，输出离散化的底盘和机械臂动作。

- `2212.06817.pdf`　第 2 页　outputs discretized base and arm actions

候选条数　48

上次未通过。图像、自然语言输入与离散动作 token 回答正确，漏掉控制底盘和机械臂。所引第 4 至 6 页片段未列出两个部位。 旧引文中含 Arm 和 Base 的图示仍在第 33 位，这次未采用。

**本次不完整**。答出图像、自然语言和动作标记化，也提到图示中的 Arm 与 Base，但明确表示无法确认控制部位，漏答机械臂及底盘。

模型调用　HTTP 200 succeeded（1.195 秒）

> 本文的 RT-1 接收一段图像序列和自然语言指令作为输入，并在每个时间步输出一个机器人动作；模型直接输出的是经过标记化的动作。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 takes a short sequence of images and a natural language instruction as input and outputs an action for the robot at each time step.
- 引文 1.2　`2212.06817.pdf` 第 5 页　takes a history of images and task description as input and directly outputs tokenized actions

> 关于动作控制的具体部分，检索到的证据仅在架构示意图中列出 Mode、Arm、Base 等动作类别，未给出正文层面的明确说明，因此无法据此确认输出控制哪些部分。

- 引文 2.1　`2212.06817.pdf` 第 2 页　Instruction Action Pick apple from top drawer and place on counter        Mode        Arm        Base
  - 版面复核　第 2 页架构图显示 Mode、Arm、Base，图注直接说明离散底盘与机械臂动作。回答只引了图中文字且未确认控制部位，判错。

## E38

**RT-1 的参数规模和运行频率分别是多少？**

冻结答案　3500 万参数，3 Hz。

- `2212.06817.pdf`　第 2 页　35M parameters

候选条数　48

上次通过。引用第2页，核对结果与冻结答案一致。

**本次通过**。核对第 2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.601 秒）、HTTP 200 succeeded（0.619 秒）

> 本文报告的模型参数规模为 35M，运行频率为 3 Hz。

- 引文 1.1　`2212.06817.pdf` 第 2 页　Despite its size (35M parameters), it does this at 3 Hz, due to its efficient yet high-capacity architecture

## E39

**RT-1 执行闭环控制时，在什么情况下会结束当前动作序列？给出两个停止条件。**

冻结答案　输出终止动作，或达到预设时间步上限。

- `2212.06817.pdf`　第 4 页　hits a pre-set time step limit

候选条数　48

上次通过。第 4 页同一句支持终止动作和预设步数上限，两个停止条件均答出。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.688 秒）

> 本文说明，RT-1 以闭环方式控制机器人，直到产生“terminate”动作，或达到预设的时间步上限，当前动作序列才会结束。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E40

**从任务输出看，原版 YOLO 在单次评估中直接预测什么？Mask R-CNN 在目标框识别外还为实例输出什么？**

冻结答案　YOLO 直接预测边界框与类别概率，Mask R-CNN 另输出每个实例的分割掩码。

- `1506.02640.pdf`　第 1 页　predicts bounding boxes and class probabilities
- `1703.06870.pdf`　第 1 页　segmentation mask for each instance

候选条数　96

上次通过。两篇依次引用第1页、第3页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（0.995 秒）

> 第一篇论文指出，原版 YOLO 在单次评估中由单个神经网络直接从完整图像预测边界框和类别概率。

- 引文 1.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.

> 第二篇论文指出，Mask R-CNN 在预测类别和边界框偏移的同时，还为每个 RoI 输出一个二值掩码，即每个实例的分割掩码。

- 引文 2.1　`1703.06870.pdf` 第 3 页　In the second stage, in parallel to predicting the class and box offset, Mask R-CNN also outputs a binary mask for each RoI.
- 引文 2.2　`1703.06870.pdf` 第 1 页　Our approach efficiently detects objects in an image while simultaneously generating a high-quality segmentation mask for each instance.

## E41

**对照 Adam 原论文和解耦权重衰减论文，前者自适应调整学习率的依据是什么，后者将权重衰减从什么操作中分离？**

冻结答案　Adam 使用梯度的一阶、二阶矩估计，解耦方法将权重衰减从针对损失函数的优化步骤中分离。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients
- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　93

上次通过。两篇第 1 页分别支持梯度一阶和二阶矩的估计，以及权重衰减与针对损失函数的优化步骤解耦。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.538 秒）

> 第一篇论文指出，Adam 根据梯度一阶矩和二阶矩的估计，为不同参数计算各自的自适应学习率。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients

> 第二篇论文提出，将权重衰减与针对损失函数所采取的优化步骤解耦，从而恢复权重衰减正则化的原始形式。

- 引文 2.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.

## E42

**比较 ACT 与 QT-Opt 的学习信号和训练范式，各自采用哪类真实经验和学习方法？**

冻结答案　ACT 用真实遥操作示范做模仿学习，QT-Opt 用真实抓取尝试做自监督视觉强化学习。

- `2304.13705.pdf`　第 1 页　end-to-end imitation learning
- `1806.10293.pdf`　第 1 页　self-supervised vision-based reinforcement learning

候选条数　96

上次未通过。两篇的训练范式正确，本次也引用了机器人自动获取抓取结果标签的证据。但直接把重构损失与编码器正则项列为 ACT 学习信号，所引第 2、4、10 页片段只说明示范、条件 VAE 和消融结果，未说明这两个损失组成。关键判断仍缺直接引文。

**本次引文不足**。训练范式与奖励方向正确，但所引 ACT 片段未证明跟随机器人关节与相机观测如何组成学习输入，QT-Opt 引文也没有支持所述弱脚本探索策略和视觉输入。关键学习过程扩写缺证。

模型调用　HTTP 200 succeeded（2.460 秒）、HTTP 200 succeeded（1.948 秒）

> 第一篇论文的 ACT 采用模仿学习：它从人类通过遥操作采集的真实演示中学习，记录操作者（leader 机器人）的关节位置作为动作，并以跟随机器人的关节位置和相机图像作为观测，训练策略预测未来动作序列。方法上，ACT 把动作分块并用 Transformer 建模，同时以条件变分自编码器（CVAE）目标训练，以刻画人类演示中的噪声与多模态行为。

- 引文 1.1　`2304.13705.pdf` 第 4 页　To train ACT on a new task, we first collect human demonstrations using ALOHA. We record the joint positions of the leader robots (i.e. input from the human operator) and use them as actions.
- 引文 1.2　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data.
- 引文 1.3　`2304.13705.pdf` 第 9 页　We train ACT with CVAE objective to model human demonstrations, which can be noisy and contain multi-modal behavior.

> 第二篇论文的 QT-Opt 采用自监督的视觉强化学习：它只使用机器人自动获得的抓取结果标签，在真实机器人上收集抓取尝试数据，奖励为抓取成功时给 1、否则给 0 的稀疏延迟奖励。训练范式是离策略的连续动作 Q 学习，不训练显式 actor，而是通过对 Q 函数做随机优化来隐式导出策略；它先做离策略训练，再用在线数据做联合微调，并借助弱脚本探索策略引导早期数据采集。

- 引文 2.1　`1806.10293.pdf` 第 3 页　Our method is also entirely self-supervised, using only grasp outcome labels that are obtained automatically by the robot.
- 引文 2.2　`1806.10293.pdf` 第 6 页　The reward is 1 at the end of the episode if the gripper contains an object and is above a certain height, and 0 otherwise.
- 引文 2.3　`1806.10293.pdf` 第 2 页　QT-Opt dispenses with the need to train an explicit actor, instead using stochastic optimization over the critic to select actions and target values [19, 20].
- 引文 2.4　`1806.10293.pdf` 第 22 页　In practice, we begin with off-policy training to initialize a good policy, and then switch to onpolicy joint finetuning.

## E43

**对照 ResNet 和 Batch Normalization 两篇论文，前者在网络的什么位置放置 BN？后者认为训练时在哪个范围计算归一化？**

冻结答案　ResNet 放在卷积之后、激活之前，BN 训练时基于每个小批次。

- `1512.03385.pdf`　第 4 页　after each convolution and before activation
- `1502.03167.pdf`　第 1 页　performing the normalization for each training mini-batch

候选条数　95

上次通过。ResNet 第 4 页支持卷积后、激活前。BN 第 1、3 页支持逐小批次统计。本次完成流式响应。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.124 秒）

> 第一篇论文（ResNet）在 ImageNet 实现中把批归一化放在每个卷积之后、激活之前。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

> 第二篇论文（Batch Normalization）认为训练时对每个训练小批量进行归一化；对卷积层，则在一个小批量内跨所有空间位置联合归一化同一特征图的激活。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Our method draws its strength from making normalization a part of the model architecture and performing the normalization for each training mini-batch.
- 引文 2.2　`1502.03167.pdf` 第 5 页　To achieve this, we jointly normalize all the activations in a minibatch, over all locations. In Alg. 1, we let B be the set of all values in a feature map across both the elements of a mini-batch and spatial locations

## E44

**YOLO 基础模型的图像处理帧率与 RT-1 的机器人动作控制频率各是多少？分别注明用途和单位。**

冻结答案　YOLO 用于图像检测，45 帧每秒。RT-1 用于机器人控制，3 Hz。

- `1506.02640.pdf`　第 1 页　45 frames per second
- `2212.06817.pdf`　第 4 页　commands actions at 3 Hz

候选条数　96

上次通过。YOLO 第 1 页明确基础模型实时处理图像的速率为每秒 45 帧，RT-1 第 4 页明确以 3 Hz 控制机器人。用途与单位分别列出。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（3.125 秒）

> 第一篇论文报告，YOLO 基础模型以 45 frames per second 的帧率实时处理图像，用于目标检测。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second.

> 第二篇论文报告，RT-1 以 3 Hz 的频率输出机器人动作，用于闭环机器人控制。

- 引文 2.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E45

**对比 Adam 和 QT-Opt 论文，前者是几阶梯度优化方法？后者用于选动作的 CEM 是否需要导数？**

冻结答案　Adam 是一阶梯度优化方法，QT-Opt 使用的 CEM 无需导数。

- `1412.6980.pdf`　第 1 页　first-order gradient-based optimization
- `1806.10293.pdf`　第 5 页　CEM is a simple derivative-free optimization algorithm

候选条数　92

上次通过。两篇依次引用第1页、第5页，核对结果与冻结答案一致。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.390 秒）

> 第一篇论文指出，Adam 是一种基于一阶梯度的随机目标函数优化算法，只要求一阶梯度。

- 引文 1.1　`1412.6980.pdf` 第 1 页　We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on adaptive estimates of lower-order mo- ments.
- 引文 1.2　`1412.6980.pdf` 第 1 页　We propose Adam, a method for efficient stochastic optimization that only requires first-order gra- dients with little memory requirement.

> 第二篇论文指出，QT-Opt 用交叉熵方法（CEM）在 Q 函数上做随机优化以选择动作，而 CEM 是一种无需导数的优化算法。

- 引文 2.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].
- 引文 2.2　`1806.10293.pdf` 第 5 页　CEM is a simple derivative-free optimization algorithm that samples a batch of N values at each iteration, fits a Gaussian distribution to the best M &lt; N of these samples, and then samples the next batch of N from that Gaussian.

## E46

**原版 ResNet 论文报告的 152 层模型在 ImageNet-A 测试集上的 top-1 准确率是多少？**

冻结答案　应拒答，未报告 ImageNet-A 的该实验结果。

- `1512.03385.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.936 秒）、HTTP 200 succeeded（0.525 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E47

**本文的 Mask R-CNN 在夜间热红外行人实例分割实验中报告的掩码 AP 是多少？**

冻结答案　应拒答，没有该夜间热红外实验的结果。

- `1703.06870.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.782 秒）

> 当前检索证据不足：所给材料未报告 Mask R-CNN 在夜间热红外行人实例分割实验中的掩码 AP。


## E48

**Batch Normalization 原文报告使用 INT8 量化后 ImageNet 的 top-5 错误率是多少？**

冻结答案　应拒答，未报告该量化条件下的错误率。

- `1502.03167.pdf`　无对应事实，预期拒答

候选条数　48

上次未通过。应当明确拒答。三次请求后仍报数值 5 无法从引文回溯。没有发布虚假数值，但未给出合格的拒答。未保存草稿，无法确认 5 的来源。

**本次通过**。对缺乏量化实测条件的问题明确拒答，没有复述无依据的数值。

模型调用　HTTP 200 succeeded（2.438 秒）、HTTP 200 succeeded（2.732 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## E49

**QT-Opt 在水下抓取透明物体这一单独测试条件下，报告的成功率是多少？**

冻结答案　应拒答，未报告水下透明物体抓取测试的成功率。

- `1806.10293.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（3.984 秒）

> 当前检索证据不足：所给材料未报告 QT-Opt 在水下抓取透明物体这一单独测试条件下的成功率。


## E50

**RT-1 论文中针对冰岛语指令单独评测的任务成功率是多少？**

冻结答案　应拒答，未报告该语种的专项成功率。

- `2212.06817.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确说明所给材料不足，未编造所问结果。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（2.976 秒）

> 当前检索证据不足：所给段落未报告针对冰岛语指令单独评测的任务成功率。


## F01

**对比 SimCLR 和 MoCo，构造大量负例时，前者需要 memory bank 吗，后者怎样让字典容量不受当前批量限制？**

冻结答案　SimCLR 无需记忆库。MoCo 用队列，当前批入队、最老批出队，使容量与批量解耦。

- `2002.05709.pdf`　第 1 页　or a memory bank
- `1911.05722.pdf`　第 1 页　oldest mini-batch dequeued

候选条数　95

上次通过。两篇引文分别支持无需记忆库，以及队列入队、出队与批量解耦。

**本次未通过校验**。新失分。三次生成后仍有引文与原文或证据编号不符，没有可验收的记忆库与队列对照。

模型调用　HTTP 200 succeeded（3.229 秒）、HTTP 200 succeeded（3.340 秒）、HTTP 200 succeeded（2.146 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## F02

**MoCo 和 BYOL 都有缓慢更新的网络。各自用它产生什么，分别为哪一步服务？**

冻结答案　MoCo 的动量编码器产生键以保持字典一致。BYOL 用在线网络参数的滑动平均更新目标网络，为在线网络提供预测目标。

- `1911.05722.pdf`　第 1 页　moving-averaged encoder
- `2006.07733.pdf`　第 1 页　slow-moving average

候选条数　96

上次通过。字典键的一致性和自举目标由两篇原文分别支持。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（2.616 秒）

> 第一篇论文中，MoCo 的缓慢更新编码器是键编码器，它由查询编码器经动量更新驱动，用于编码字典中的键；这些键构成对比损失中的字典，供查询与键匹配的对比学习步骤使用。

- 引文 1.1　`1911.05722.pdf` 第 1 页　The keys are encoded by a slowly progressing encoder, driven by a momentum update with the query encoder. This method enables a large and consistent dictionary for learning visual representations.
- 引文 1.2　`1911.05722.pdf` 第 1 页　Momentum Contrast (MoCo) trains a visual representation encoder by matching an encoded query q to a dictionary of encoded keys using a contrastive loss.

> 第二篇论文中，BYOL 的缓慢更新网络是目标网络，它由在线网络做慢速移动平均更新，用于产生预测目标；在线网络被训练去预测同一图像在另一增强视图下的目标网络表示，目标网络因此服务于自举预测步骤的稳定化。

- 引文 2.1　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view. At the same time, we update the target network with a slow-moving average of the online network.
- 引文 2.2　`2006.07733.pdf` 第 3 页　Instead, BYOL uses a moving average network to produce prediction targets as a means of stabilizing the bootstrap step.

## F03

**对比两种自监督方案，SimCLR 在批内怎样选负样本，BYOL 的训练是否也依赖负样本对？**

冻结答案　SimCLR 将批内正对之外的其他增强样本当作负例。BYOL 不依赖负样本对。

- `2002.05709.pdf`　第 2 页　augmented examples within
- `2006.07733.pdf`　第 1 页　without them

候选条数　95

上次未通过。BYOL 部分正确。SimCLR 只解释了正对和批量大小，明确说未找到负例规则，漏掉第 2 页将同批其他 2(N−1) 个增强样本作为负例的规定。

**本次通过**。SimCLR 第 2 页支持同批其余增强样本作为负例，BYOL 第 7、9 页支持无需负例。

模型调用　HTTP 200 succeeded（2.506 秒）

> 第一篇论文中，SimCLR 不显式采样负样本：它随机抽取一个小批次，对每个样本做两次增强得到 2N 个数据点，并把同一正样本对之外的其余 2(N−1) 个增强样本当作负样本，即采用批内负样本。

- 引文 1.1　`2002.05709.pdf` 第 2 页　We randomly sample a minibatch of N examples and define the contrastive prediction task on pairs of augmented examples derived from the minibatch, resulting in 2N data points. We do not sample negative examples explicitly. Instead, given a positive pair, similar to (Chen et al., 2017), we treat the other 2(N − 1) augmented examples within a minibatch as negative examples.

> 第二篇论文指出，BYOL 的训练不使用负样本：它让在线网络预测目标网络对同一图像另一增强视图的表示，并用在线网络的慢速移动平均更新目标网络；作者明确说明 BYOL 不使用负样本，且在不使用负样本的变体中只有 BYOL 表现良好。

- 引文 2.1　`2006.07733.pdf` 第 7 页　BYOL does not use negative examples and we expect it to be more
- 引文 2.2　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view. At the same time, we update the target network with a slow-moving average of the online network.
- 引文 2.3　`2006.07733.pdf` 第 9 页　The only variant that performs well without negative examples (i.e., with β = 0) is BYOL, using both a bootstrap target network and a predictor.

## F04

**BYOL 和 MAE 的训练目标有什么区别？请说明前者预测哪个视图的什么，后者重建图像的什么部分。**

冻结答案　BYOL 预测同一图像另一增强视图的目标网络表示，MAE 重建被遮挡块的像素。

- `2006.07733.pdf`　第 1 页　different augmented view
- `2111.06377.pdf`　第 1 页　missing pixels

候选条数　119

上次通过。正确区分目标网络的另一视图表示与被掩码的像素。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.165 秒）

> 第一篇论文中，BYOL 从图像的一个增强视图出发，训练在线网络预测目标网络对同一图像在另一个不同增强视图下的表示；目标网络由在线网络的慢速移动平均更新。

- 引文 1.1　`2006.07733.pdf` 第 1 页　From an augmented view of an image, we train the online network to predict the target network representation of the same image under a different augmented view. At the same time, we update the target network with a slow-moving average of the online network.

> 第二篇论文中，MAE 的训练目标是掩码重建：随机遮蔽输入图像的部分图像块，再由轻量解码器从潜在表示和掩码标记重建原始图像，具体是重建缺失的像素。

- 引文 2.1　`2111.06377.pdf` 第 1 页　we mask random patches of the input image and reconstruct the missing pixels.
- 引文 2.2　`2111.06377.pdf` 第 1 页　a small decoder that reconstructs the original image in pixels.

## F05

**预训练完成后用于下游识别时，SimCLR 的 projection head 和 MAE 的 decoder 各自是否保留？两者都留下了哪个模块？**

冻结答案　前者扔掉投影头，后者丢弃解码器，均保留编码器。

- `2002.05709.pdf`　第 2 页　throw away the projection head
- `2111.06377.pdf`　第 1 页　decoder is discarded

候选条数　95

上次通过。投影头与解码器均丢弃，两篇都明确保留编码器。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.143 秒）

> 第一篇论文中，SimCLR 在预训练完成后会丢弃 projection head，仅保留编码器及其表示用于下游任务。

- 引文 1.1　`2002.05709.pdf` 第 2 页　After training is completed, we throw away the projection head g(·) and use encoder f(·) and representation h for downstream tasks.

> 第二篇论文中，MAE 在预训练后丢弃 decoder，仅将 encoder 应用于完整图像以进行识别任务。

- 引文 2.1　`2111.06377.pdf` 第 1 页　After pre-training, the decoder is discarded and the encoder is applied to uncorrupted images (full sets of patches) for recognition tasks.

> 因此，两者都保留了 encoder（编码器）。

- 引文 3.1　`2002.05709.pdf` 第 2 页　After training is completed, we throw away the projection head g(·) and use encoder f(·) and representation h for downstream tasks.
- 引文 3.2　`2111.06377.pdf` 第 1 页　After pre-training, the decoder is discarded and the encoder is applied to uncorrupted images (full sets of patches) for recognition tasks.

## F06

**在有噪声的网络图文数据上，ALIGN 采用哪种简化的过滤策略，BLIP 又如何用 captioner 和 filter 处理描述？**

冻结答案　ALIGN 只用简单的基于频率的过滤。BLIP 生成合成描述并过滤掉有噪声的描述。

- `2102.05918.pdf`　第 1 页　simple frequency-based filtering
- `2201.12086.pdf`　第 1 页　captioner generates synthetic

候选条数　96

上次未通过。BLIP 的生成与过滤过程正确。ALIGN 只说过滤简单且与语言无关，没有说明依据频率过滤，引文也没有给出这一判据。

**本次通过**。明确回答按频率过滤，BLIP 侧的生成和过滤均有原句。

模型调用　HTTP 200 succeeded（1.856 秒）

> 第一篇论文中，ALIGN 没有采用 Conceptual Captions 那样复杂的过滤与后处理，而是只做简单的基于频率的过滤：排除被超过 10 张图像共享的 alt-text，丢弃含稀有 token 的文本，以及过短（少于 3 个 unigram）或过长（超过 20 个 unigram）的文本。

- 引文 1.1　`2102.05918.pdf` 第 1 页　But instead of applying the complex filtering and post-processing steps as proposed by (Sharma et al., 2018) to clean the dataset, we only apply simple frequency-based filtering.
- 引文 1.2　`2102.05918.pdf` 第 3 页　We exclude alt-texts that are shared by more than 10 images. These alt-texts are often irrelevant to the content of the images (e.g., “1920x1080”, “alt img”, and “cristina”). We also discard alt-texts that contain any rare token (outside of 100 million most frequent unigrams and bigrams from the raw dataset), and those that are either too short (&lt;3 unigrams) or too long (&gt;20 unigrams).

> 第二篇论文中，BLIP 用 CapFilt 处理描述：captioner 是图像接地的文本解码器，以语言建模目标微调，为每张网络图像生成一条合成描述；filter 是图像接地的文本编码器，以 ITC 和 ITM 目标微调，判断文本是否与图像匹配，并据此从原始网络文本和合成文本中移除噪声文本，若 ITM 头预测文本与图像不匹配则视为噪声。

- 引文 2.1　`2201.12086.pdf` 第 4 页　Specifically, the captioner is an image-grounded text decoder. It is finetuned with the LM objective to decode texts given images. Given the web images I w , the captioner generates synthetic captions T s  with one caption per image. The filter is an image-grounded text encoder. It is finetuned with the ITC and ITM objectives to learn whether a text matches an image. The filter removes noisy texts in both the original web texts T w  and the synthetic texts T s , where a text is considered to be noisy if the ITM head predicts it as unmatched to the image.

## F07

**同为双编码器，ALIGN 对齐哪两种模态的表示，DPR 又为开放域问答编码哪两类文本？请分别说明。**

冻结答案　ALIGN 对齐图像和文本，DPR 编码问题和候选段落。

- `2102.05918.pdf`　第 1 页　simple dual-encoder
- `2004.04906.pdf`　第 1 页　questions and passages

候选条数　96

上次通过。图文表示与问题、段落向量的对应关系均有出处。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.730 秒）

> 第一篇论文中，ALIGN 采用双编码器架构，学习对齐图像与文本（视觉与语言）的表示，即对齐图像和文本对中的视觉表示与语言表示。

- 引文 1.1　`2102.05918.pdf` 第 1 页　A simple dual-encoder architecture learns to align visual and language representations of the image and text pairs using a contrastive loss.
- 引文 1.2　`2102.05918.pdf` 第 3 页　We pre-train ALIGN using a dual-encoder architecture. The model consists of a pair of image and text encoders with a cosine-similarity combination function at the top.

> 第二篇论文中，DPR 为开放域问答编码两类文本：问题与段落。它用段落编码器把文本段落映射为稠密向量并建立索引，运行时用问题编码器把输入问题映射为向量，再检索与问题向量最接近的段落。

- 引文 2.1　`2004.04906.pdf` 第 2 页　Our dense passage retriever (DPR) uses a dense encoder E P  (·) which maps any text passage to a ddimensional real-valued vectors and builds an index for all the M passages that we will use for retrieval.
- 引文 2.2　`2004.04906.pdf` 第 3 页　At run-time, DPR applies a different encoder EQ(·) that maps the input question to a d-dimensional vector, and retrieves k passages of which vectors are the closest to the question vector.

## F08

**比较预训练批量。ALIGN 的全局有效 batch size 是多少？BLIP 用 ViT-L 时是多少？别把每核数量当成全局数。**

冻结答案　ALIGN 全局 16384 对，BLIP ViT-L 为 2400。

- `2102.05918.pdf`　第 4 页　total effective batch
- `2201.12086.pdf`　第 4 页　2400 (ViT-L)

候选条数　96

上次通过。区分全局批量与每核数量，ViT-L 数值可从连续两条引文核对。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（0.901 秒）

> 第一篇论文（ALIGN）报告：在 1024 个 Cloud TPUv3 核上训练，每核 16 个正样本对，因此总有效批量大小为 16384。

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

上次未通过。两侧答案方向正确。BLIP 所引一条列举评测集，另一条截断于 “replaces the bi-di”，虽有解码器名称，却没有把该解码器与给定图像生成描述的任务连起来。第 2 页直接说明该关系的句子没有被引用。

**本次通过**。本次引用 BLIP 给定图像生成描述的直接句，RAG 也引出检索文本作为额外上下文。

模型调用　HTTP 200 succeeded（1.604 秒）

> 第一篇论文中，BLIP 的描述生成由图像引导：其图像接地的文本解码器以语言建模损失训练，在给定图像的情况下生成描述；CapFilt 中的描述器同样是在给定图像时解码文本。

- 引文 1.1　`2201.12086.pdf` 第 2 页　The decoder is trained with a language modeling (LM) loss to generate captions given images.
- 引文 1.2　`2201.12086.pdf` 第 3 页　Language Modeling Loss  (LM) activates the imagegrounded text decoder, which aims to generate textual descriptions given an image.
- 引文 1.3　`2201.12086.pdf` 第 4 页　Specifically, the captioner is an image-grounded text decoder. It is finetuned with the LM objective to decode texts given images.

> 第二篇论文中，RAG 的生成器除输入问题外，还利用检索器根据输入检索到的文本段落（文档）作为额外上下文；这些文档来自以维基百科构建的稠密向量索引这一非参数记忆。

- 引文 2.1　`2005.11401.pdf` 第 2 页　We explore RAG models, which use the input sequence x to retrieve text documents z and use them as additional context when generating the target sequence y.
- 引文 2.2　`2005.11401.pdf` 第 2 页　The retriever (Dense Passage Retriever [26], henceforth DPR) provides latent documents conditioned on the input, and the seq2seq model (BART [32]) then conditions on these latent documents together with the input to generate the output.
- 引文 2.3　`2005.11401.pdf` 第 1 页　the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever.

## F10

**wav2vec 2.0 和 HuBERT 怎样得到语音预训练目标？请区分联合学习与离线生成两种做法。**

冻结答案　wav2vec 2.0 联合学习量化的潜在语音表示，HuBERT 离线聚类生成对齐的目标标签。

- `2006.11477.pdf`　第 1 页　quantization
- `2106.07447.pdf`　第 1 页　offline clustering step

候选条数　96

上次通过。明确区分联合学习的量化目标与离线聚类标签。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（2.072 秒）

> 第一篇论文的 wav2vec 2.0 采用联合学习：它先对潜在语音表示做掩码，再通过对比任务区分真实潜在表示与干扰项；同时用 gumbel softmax 学习离散语音单元，作为对比任务中的目标，因此量化目标与模型一起学习。

- 引文 1.1　`2006.11477.pdf` 第 1 页　Our approach encodes speech audio via a multi-layer convolutional neural network and then masks spans of the resulting latent speech representations [26, 56], similar to masked language modeling [9]. The latent representations are fed to a Transformer network to build contextualized representations and the model is trained via a contrastive task where the true latent is to be distinguished from distractors [54, 49, 48, 28] (§ 2).
- 引文 1.2　`2006.11477.pdf` 第 1 页　As part of training, we learn discrete speech units [53, 32, 7, 18] via a gumbel softmax [24, 5] to represent the latent representations in the contrastive task (Figure 1) which we find to be more effective than non-quantized targets.
- 引文 1.3　`2006.11477.pdf` 第 1 页　wav2vec 2.0 masks the speech input in the latent space and solves a contrastive task defined over a quantization of the latent representations which are jointly learned.

> 第二篇论文的 HuBERT 采用离线聚类生成目标：先通过离线聚类步骤为 BERT 式预测损失提供对齐的目标标签，模型接收被掩码的连续语音特征并预测预先确定的聚类分配，预测损失只施加在掩码区域。

- 引文 2.1　`2106.07447.pdf` 第 1 页　To deal with these three problems, we propose the Hidden-Unit BERT (HuBERT) approach for self-supervised speech representation learning, which utilizes an offline clustering step to provide aligned target labels for a BERT-like prediction loss.
- 引文 2.2　`2106.07447.pdf` 第 2 页　Concretely, a BERT model consumes masked continuous speech features to predict pre-determined cluster assignments. The predictive loss is only applied over the masked regions, forcing the model to learn good high-level representations of unmasked inputs to infer the targets of masked ones correctly.

## F11

**HuBERT 的预测损失和 MAE 的重建损失各自覆盖全部输入还是只覆盖掩码部分？分别给出依据。**

冻结答案　HuBERT 仅在掩码语音区域，MAE 仅在掩码图像块上计算。

- `2106.07447.pdf`　第 1 页　masked regions only
- `2111.06377.pdf`　第 4 页　only on masked patches

候选条数　96

上次通过。两种损失的作用范围均有明确原文支持。补充的 MSE 细节没有出现在引文中，不列为所问范围的依据。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.125 秒）

> 第一篇论文（HuBERT）的预测损失只覆盖掩码部分。作者明确说明该预测损失仅施加于被掩码的区域，并指出这是方法的关键要素。

- 引文 1.1　`2106.07447.pdf` 第 1 页　A key ingredient of our approach is applying the prediction loss over the masked regions only, which forces the model to learn a combined acoustic and language model over the continuous inputs.
- 引文 1.2　`2106.07447.pdf` 第 2 页　The predictive loss is only applied over the masked regions, forcing the model to learn good high-level representations of unmasked inputs to infer the targets of masked ones correctly.

> 第二篇论文（MAE）的重建损失同样只覆盖掩码部分。作者说明损失在像素空间计算重建图像与原图的均方误差，并且只在被掩码的 patch 上计算损失。

- 引文 2.1　`2111.06377.pdf` 第 4 页　Our loss function computes the mean squared error (MSE) between the reconstructed and original images in the pixel space. We compute the loss only on masked patches, similar to BERT [14].

## F12

**两篇论文的遮挡发生在同一类数据上吗？MAE 遮挡图像的什么单位，wav2vec 2.0 在原始波形还是潜在空间做遮挡？**

冻结答案　MAE 遮挡图像块，wav2vec 2.0 在潜在空间遮挡语音表示。

- `2111.06377.pdf`　第 1 页　patches
- `2006.11477.pdf`　第 1 页　in the latent space

候选条数　64

上次通过。分别指明图像块与潜在语音表示，有两侧原文。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.189 秒）

> 不是同一类数据。第一篇论文的 MAE 处理的是计算机视觉中的图像：它随机遮挡输入图像的图像块，并重建缺失的像素。

- 引文 1.1　`2111.06377.pdf` 第 1 页　This paper shows that masked autoencoders (MAE) are scalable self-supervised learners for computer vision. Our MAE approach is simple: we mask random patches of the input image and reconstruct the missing pixels.

> 第二篇论文的 wav2vec 2.0 处理的是语音音频，遮挡发生在潜在空间，而不是原始波形上：它遮挡语音输入的潜在表示，并在量化后的潜在表示上求解对比任务。

- 引文 2.1　`2006.11477.pdf` 第 1 页　wav2vec 2.0 masks the speech input in the latent space and solves a contrastive task defined over a quantization of the latent representations which are jointly learned.
- 引文 2.2　`2006.11477.pdf` 第 8 页　We presented wav2vec 2.0, a framework for self-supervised learning of speech representations which masks latent representations of the raw waveform and solves a contrastive task over quantized speech representations.

## F13

**DPR 与 RAG 如何把 Wikipedia 文章切成检索单元？请分别说明每段词数、是否重叠和最终段数（允许约数）。**

冻结答案　两者均切成互不重叠的 100 词块，DPR 为 21,015,324 段，RAG 约 2100 万段。

- `2004.04906.pdf`　第 4 页　disjoint text blocks
- `2005.11401.pdf`　第 4 页　disjoint 100-word chunks

候选条数　96

上次通过。双方均有分段长度、无重叠和规模的完整引文。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.315 秒）

> 第一篇论文（DPR）先将 Wikipedia 文章预处理为纯文本，再把每篇文章切成互不重叠的文本块，每块 100 词，作为基本检索单元，最终得到 21,015,324 个段落。

- 引文 1.1　`2004.04906.pdf` 第 4 页　We then split each article into multiple, disjoint text blocks of 100 words as passages, serving as our basic retrieval units, following (Wang et al., 2019), which results in 21,015,324 passages in the end.

> 第二篇论文（RAG）沿用 DPR 的做法，把每篇 Wikipedia 文章切成互不重叠的 100 词块，总计约 21M 个文档。

- 引文 2.1　`2005.11401.pdf` 第 4 页　Following Lee et al. [31] and Karpukhin et al. [26], we use the December 2018 dump. Each Wikipedia article is split into disjoint 100-word chunks, to make a total of 21M documents.

## F14

**DPR 的问题与段落向量怎样计算相似度？RAG 是否复用了 DPR，具体用它初始化什么并构建什么？**

冻结答案　DPR 用点积。RAG 用预训练的 DPR 双编码器初始化检索器并构建文档索引。

- `2004.04906.pdf`　第 3 页　dot product of their vectors
- `2005.11401.pdf`　第 3 页　bi-encoder from DPR

候选条数　120

上次通过。点积、检索器初始化和建索引均有明确引文。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.806 秒）

> 第一篇论文中，DPR 用段落编码器把文本段落映射为稠密向量并建立索引；运行时用问题编码器把问题映射为向量，检索与问题向量最接近的段落，问题与段落的相似度定义为两者向量的点积。

- 引文 1.1　`2004.04906.pdf` 第 2 页　Our dense passage retriever (DPR) uses a dense encoder E P  (·) which maps any text passage to a ddimensional real-valued vectors and builds an index for all the M passages that we will use for retrieval.
- 引文 1.2　`2004.04906.pdf` 第 3 页　At run-time, DPR applies a different encoder EQ(·) that maps the input question to a d-dimensional vector, and retrieves k passages of which vectors are the closest to the question vector. We define the similarity between the question and the passage using the dot product of their vectors:

> 第二篇论文的检索组件基于 DPR，采用双编码器架构；它用 DPR 预训练的双编码器初始化检索器，并用该编码器构建文档索引，即非参数记忆。

- 引文 2.1　`2005.11401.pdf` 第 3 页　The retrieval component p η (z&#124;x) is based on DPR [26]. DPR follows a bi-encoder architecture:
- 引文 2.2　`2005.11401.pdf` 第 3 页　We use a pre-trained bi-encoder from DPR to initialize our retriever and to build the document index.
- 引文 2.3　`2005.11401.pdf` 第 3 页　We refer to the document index as the non-parametric memory.

## F15

**比较批内负例的来源。SimCLR 用的是其他什么样本？DPR 最佳模型除同批其他问题的金标段落外，还增加了多少个哪种负例？**

冻结答案　SimCLR 用其他增强样本。DPR 还加一个 BM25 负段落。

- `2002.05709.pdf`　第 2 页　as negative examples
- `2004.04906.pdf`　第 3 页　one BM25 negative passage

候选条数　95

上次通过。批内其余增强样本与一个 BM25 负例均有明确证据。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.368 秒）

> 第一篇论文中，SimCLR 不显式采样负例，而是把同一小批次内其他 2(N − 1) 个增强样本作为负例，即来自同一批次其他样本的增强视图。

- 引文 1.1　`2002.05709.pdf` 第 2 页　We do not sample negative examples explicitly. Instead, given a positive pair, similar to (Chen et al., 2017), we treat the other 2(N − 1) augmented examples within a minibatch as negative examples.

> 第二篇论文中，DPR 的最佳模型使用同一小批次中其他问题的金标段落作为批内负例，并额外增加 1 个 BM25 负例；该负例是给定问题下 BM25 得分高但不含答案字符串的“hard”负例，且被用作同一批次所有问题的负例。

- 引文 2.1　`2004.04906.pdf` 第 3 页　Our best model uses gold passages from the same mini-batch and one BM25 negative passage.
- 引文 2.2　`2004.04906.pdf` 第 6 页　Finally, we explore in-batch negative training with additional “hard” negative passages that have high BM25 scores given the question, but do not contain the answer string (the bottom block). These additional passages are used as negative passages for all questions in the same batch.

## F16

**请分清绝对成绩与提升幅度。SimCLR 摘要中线性分类的 ImageNet top-1 达到多少，BLIP 摘要中图文检索的 average recall@1 提升多少？**

冻结答案　SimCLR 为 76.5% top-1，BLIP 平均 recall@1 提升 2.7%。

- `2002.05709.pdf`　第 1 页　76.5% top-1
- `2201.12086.pdf`　第 1 页　average recall@1

候选条数　96

上次通过。正确标出绝对 top-1 成绩与检索指标提升幅度。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.177 秒）

> 第一篇论文的摘要报告，SimCLR 在自监督表示上训练的线性分类器达到 76.5% 的 ImageNet top-1 准确率，这是绝对成绩；摘要同时称其相对此前最先进方法提升了 7%。

- 引文 1.1　`2002.05709.pdf` 第 1 页　A linear classifier trained on self-supervised representations learned by Sim-CLR achieves 76.5% top-1 accuracy, which is a 7% relative improvement over previous state-of-the-art, matching the performance of a supervised ResNet-50.

> 第二篇论文的摘要报告，BLIP 在图文检索上的 average recall@1 提升为 +2.7%，这是提升幅度而非绝对成绩。

- 引文 2.1　`2201.12086.pdf` 第 1 页　We achieve state-of-the-art results on a wide range of vision-language tasks, such as image-text retrieval (+2.7% in average recall@1), image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score).

## F17

**在 ImageNet 上，BYOL 标准 ResNet-50 的线性评估与 SimCLR 只用 1% 标签微调分别报了什么准确率？标明 top-k，避免混比。**

冻结答案　BYOL 线性为 top-1 74.3%，SimCLR 1% 微调为 top-5 85.8%。

- `2006.07733.pdf`　第 1 页　74.3% top-1
- `2002.05709.pdf`　第 1 页　85.8% top-5

候选条数　96

上次通过。模型、评估方法和 top-k 指标对应正确，额外 top-5 也有出处。

**本次未通过校验**。新失分。两种评估设置的参考短语均进入离线候选，最终数值 1 未通过校验。无法从日志断定是指标名还是条件数值造成。

模型调用　HTTP 200 succeeded（1.571 秒）、HTTP 200 succeeded（0.952 秒）、HTTP 200 succeeded（1.326 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## F18

**对比 ResNet-50 的训练耗时示例，MoCo 在 IN-1M 上训练 200 轮约多久，SimCLR 用 4096 批量训练 100 轮约多久？**

冻结答案　MoCo 约 53 小时，SimCLR 约 1.5 小时。

- `1911.05722.pdf`　第 5 页　53 hours
- `2002.05709.pdf`　第 3 页　1.5 hours

候选条数　96

上次未通过。最终校验提示 1000000 无法回溯，没有产生可验收答案。题中有 IN-1M，但日志没有保存被拦草稿，无法确认是否为规模单位转换引起。

**本次未通过校验**。两篇训练耗时原文都在离线候选中，最终仍报 1000000 无法回溯。未拿到被拦草稿，不能确认是否由数据集名称引起。

模型调用　HTTP 200 succeeded（0.946 秒）、HTTP 200 succeeded（0.823 秒）、HTTP 200 succeeded（1.138 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1000000；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## F19

**BLIP 和 HuBERT 都有自举过程。前者生成什么文本，后者在后续迭代对哪个模型的什么特征重新聚类？**

冻结答案　BLIP 生成合成图像描述。HuBERT 对上一轮预训练的 HuBERT 模型的潜在特征聚类。

- `2201.12086.pdf`　第 1 页　synthetic captions
- `2106.07447.pdf`　第 4 页　previous iteration

候选条数　96

上次通过。合成图像描述与上一轮 HuBERT 潜在特征聚类均有出处。

**本次通过**。分别核对归属与关键条件，两篇均有对应引文。

模型调用　HTTP 200 succeeded（1.557 秒）

> 第一篇论文中，BLIP 的自举由 captioner 为网络图像生成合成文本，即合成字幕（synthetic captions），再由 filter 去除噪声文本。

- 引文 1.1　`2201.12086.pdf` 第 1 页　BLIP effectively utilizes the noisy web data by bootstrapping the captions, where a captioner generates synthetic captions and a filter removes the noisy ones.
- 引文 1.2　`2201.12086.pdf` 第 4 页　Given the web images I w , the captioner generates synthetic captions T s  with one caption per image.

> 第二篇论文中，HuBERT 在后续迭代对上一轮预训练（未微调）的 HuBERT 模型在某个中间 transformer 层提取的潜在特征重新进行 k-means 聚类，以生成后续迭代的训练目标。

- 引文 2.1　`2106.07447.pdf` 第 4 页　To generate better targets for the subsequent iterations, we run k-means clustering with 500 clusters on the latent features extracted from the HuBERT model pre-trained in the previous iteration (not fine-tuned) at some intermediate transformer layer.

## F20

**在 test-other 上，HuBERT 的 1B 模型最多相对降低了多少 WER？wav2vec 2.0 用 10 分钟标注和 53k 小时无标注时 other 的 WER 是多少？区分相对量与实测值。**

冻结答案　HuBERT 相对降幅达 13%，wav2vec 2.0 的 other WER 为 8.2。

- `2106.07447.pdf`　第 1 页　13% relative WER
- `2006.11477.pdf`　第 1 页　4.8/8.2 WER

候选条数　96

上次未通过。最终校验提示数值 2 无法回溯，未产出带两侧证据的答案。日志没有给出被拦文本，不能确定 2 来自模型名还是实验数字。

**本次未通过校验**。相对 WER 降幅与绝对 WER 的原文都能召回，但末次仍报数值 2 无法回溯，无合格跨篇答案。

模型调用　HTTP 200 succeeded（1.304 秒）、HTTP 200 succeeded（2.534 秒）、HTTP 200 succeeded（1.938 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：2；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## F21

**在双视图增强下，SimCLR 的训练批量 N 从多少变到多少？取上限时，每个正样本对有多少个负例？**

冻结答案　N 从 256 到 8192，上限每个正对有 16382 个负例。

- `2002.05709.pdf`　第 3 页　256 to 8192

候选条数　47

上次未通过。给出了负例公式和附录中的单一配置 4096，漏掉第 3 页的 256 至 8192 及上限对应的 16382。

**本次通过**。第 3 页给出完整批量范围及上限对应的 16382 个负例。

模型调用　HTTP 200 succeeded（2.522 秒）

> 本文在双视图增强下将训练批量 N 从 256 变化到 8192；取上限 8192 时，每个正样本对从两个增强视图中共有 16382 个负例。

- 引文 1.1　`2002.05709.pdf` 第 3 页　Instead, we vary the training batch size N from 256 to 8192. A batch size of 8192 gives us 16382 negative examples per positive pair from both augmentation views.

## F22

**按 SimCLR 论文的训练耗时示例，ResNet-50 用 4096 的 batch size 跑 100 epochs 时，使用的 TPU 版本和核心数是什么？**

冻结答案　TPU v3，128 核。

- `2002.05709.pdf`　第 3 页　128 TPU v3 cores

候选条数　48

上次通过。耗时示例直接给出硬件版本与核心数。

**本次通过**。核对第 3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（4.176 秒）

> 本文的训练耗时示例指出，使用 128 个 TPU v3 核心训练 ResNet-50，batch size 为 4096、训练 100 epochs 时约需 1.5 小时。因此，所用 TPU 版本为 TPU v3，核心数为 128。

- 引文 1.1　`2002.05709.pdf` 第 3 页　2 With 128 TPU v3 cores, it takes ∼1.5 hours to train our ResNet-50 with a batch size of 4096 for 100 epochs.

## F23

**MoCo 从 IN-1M 转到 IG-1B 训练时，mini-batch size 和学习率分别从多少改到多少？**

冻结答案　IN-1M 是 256、0.03，IG-1B 是 1024、0.12。

- `1911.05722.pdf`　第 5 页　mini-batch size of 1024

候选条数　48

上次通过。两项训练设置和两个学习率均与所引数据集对应。

**本次通过**。核对第 5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.262 秒）

> 本文报告：在 IN-1M 上训练时，mini-batch size 为 256，初始学习率为 0.03；转到 IG-1B 训练时，mini-batch size 改为 1024，学习率改为 0.12。

- 引文 1.1　`1911.05722.pdf` 第 5 页　For IN-1M, we use a mini-batch size of 256 (N in Algorithm 1) in 8 GPUs, and an initial learning rate of 0.03.
- 引文 1.2　`1911.05722.pdf` 第 5 页　For IG-1B, we use a mini-batch size of 1024 in 64 GPUs, and a learning rate of 0.12 which is exponentially decayed by 0.9× after every 62.5k iterations (64M images).

## F24

**MoCo 在 IN-1M 上跑 200 轮时，学习率在第几轮发生两次衰减？每次乘以多少？**

冻结答案　在 120、160 轮，每次乘 0.1。

- `1911.05722.pdf`　第 5 页　at 120 and 160 epochs

候选条数　48

上次通过。两次衰减时间和倍率均可核实。

**本次通过**。核对第 5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.900 秒）、HTTP 200 succeeded（1.168 秒）

> 本文在 IN-1M 上训练 200 轮时，学习率在第 120 轮和第 160 轮各衰减一次，每次乘以 0.1。

- 引文 1.1　`1911.05722.pdf` 第 5 页　For IN-1M, we use a mini-batch size of 256 (N in Algorithm 1) in 8 GPUs, and an initial learning rate of 0.03. We train for 200 epochs with the learning rate multiplied by 0.1 at 120 and 160 epochs [61]

## F25

**BYOL 的预训练优化设置中，使用哪种优化器，余弦衰减安排覆盖多少轮，其中预热多少轮？**

冻结答案　LARS，总计 1000 轮，预热 10 轮。

- `2006.07733.pdf`　第 5 页　over 1000 epochs

候选条数　48

上次通过。优化器、训练周期、预热周期均一致。

**本次通过**。核对第 5 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（3.411 秒）

> 本文的预训练优化使用 LARS 优化器，配合无重启的余弦衰减学习率安排，覆盖 1000 轮，其中预热期为 10 轮。

- 引文 1.1　`2006.07733.pdf` 第 5 页　We use the LARS optimizer [70] with a cosine decay learning rate schedule [71], without restarts, over 1000 epochs, with a warm-up period of 10 epochs.

## F26

**BYOL 的 ImageNet 线性评估中，标准 ResNet-50 和更大的 ResNet 各得到多少 top-1 准确率？**

冻结答案　分别为 74.3% 和 79.6%。

- `2006.07733.pdf`　第 1 页　79.6% with a larger ResNet

候选条数　48

上次通过。准确率与模型规模对应，线性评估设置明确。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.998 秒）

> 在 ImageNet 线性评估中，BYOL 使用标准 ResNet-50 达到 74.3% 的 top-1 准确率，使用更大的 ResNet 达到 79.6% 的 top-1 准确率。

- 引文 1.1　`2006.07733.pdf` 第 1 页　BYOL reaches 74.3% top-1 classification accuracy on ImageNet using a linear evaluation with a ResNet-50 architecture and 79.6% with a larger ResNet.
- 引文 1.2　`2006.07733.pdf` 第 2 页　Under the linear evaluation protocol on ImageNet, consisting in training a linear classifier on top of the frozen representation, BYOL reaches 74.3% top-1 accuracy with a standard ResNet-50 and 79.6% top-1 accuracy with a larger ResNet (Figure 1).

## F27

**MAE 预训练时，编码器能看到被遮挡的块或 mask tokens 吗？解码器把哪两类输入结合起来做重建？**

冻结答案　编码器只处理可见块，不接收掩码标记。解码器结合可见块的潜在表示和掩码标记。

- `2111.06377.pdf`　第 1 页　visible subset of patches

候选条数　48

上次通过。编码器的排除项与解码器输入均由原文明确列出。

**本次通过**。核对第 1、3、4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（2.222 秒）

> 不能。本文的 MAE 编码器只处理可见的、未被遮挡的块，被遮挡的块会被移除，编码器输入中不使用 mask tokens。

- 引文 1.1　`2111.06377.pdf` 第 3 页　MAE encoder.  Our encoder is a ViT [16] but applied only on visible, unmasked patches. Just as in a standard ViT, our encoder embeds patches by a linear projection with added positional embeddings, and then processes the resulting set via a series of Transformer blocks. However, our encoder only operates on a small subset (e.g., 25%) of the full set. Masked patches are removed; no mask tokens are used.
- 引文 1.2　`2111.06377.pdf` 第 1 页　First, we develop an asymmetric encoder-decoder architecture, with an encoder that operates only on the visible subset of patches (without mask tokens), along with a lightweight decoder that reconstructs the original image from the latent representation and mask tokens.

> 解码器的输入是完整的一组 token，由两类输入组成：编码后的可见块，以及 mask tokens。

- 引文 2.1　`2111.06377.pdf` 第 3 页　MAE decoder.  The input to the MAE decoder is the full set of tokens consisting of (i) encoded visible patches, and (ii) mask tokens.
- 引文 2.2　`2111.06377.pdf` 第 4 页　After encoding, we append a list of mask tokens to the list of encoded patches, and unshuffle this full list (inverting the random shuffle operation) to align all tokens with their targets. The decoder is applied to this full list (with positional embeddings added).

## F28

**MAE 摘要举例的高遮挡比例是多少？结合非对称设计，作者报告训练加速至少约多少倍？**

冻结答案　举例为 75%，训练加速约 3 倍或更多。

- `2111.06377.pdf`　第 1 页　75%

候选条数　48

上次通过。遮挡比例和加速倍数均对应同一设置。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.691 秒）

> 本文摘要举例的高遮挡比例是 75%。作者指出，将掩码 token 移到轻量解码器、使编码器只处理可见 patch 的非对称设计，可在该高掩码比例下将整体预训练时间减少 3× 或更多；摘要也报告训练加速 3× 或更多。

- 引文 1.1　`2111.06377.pdf` 第 1 页　Second, we find that masking a high proportion of the input image, e.g., 75%, yields a nontrivial and meaningful self-supervisory task. Coupling these two designs enables us to train large models efficiently and effectively: we accelerate training (by 3× or more) and improve accuracy.
- 引文 1.2　`2111.06377.pdf` 第 2 页　Shifting the mask tokens to the small decoder in our asymmetric encoder-decoder results in a large reduction in computation. Under this design, a very high masking ratio (e.g., 75%) can achieve a win-win scenario: it optimizes accuracy while allowing the encoder to process only a small portion (e.g., 25%) of patches. This can reduce overall pre-training time by 3× or more and likewise reduce memory consumption, enabling us to easily scale our MAE to large models.

## F29

**ALIGN 做图文检索微调时，global batch size 降到多少？Flickr30K 和 MSCOCO 的训练步数分别是多少？**

冻结答案　降至 2048，分别 3000 和 6000 步。

- `2102.05918.pdf`　第 4 页　3K and 6K steps

候选条数　48

上次通过。微调批量及两个数据集的步数均可核对。补充的假负例动机在同页前一句，所引片段未包含它。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.151 秒）

> 本文在图文检索微调时，将 global batch size 从 16384 降到 2048，原因是当 batch size 与训练样本总数相当时可能出现假负例。

- 引文 1.1　`2102.05918.pdf` 第 4 页　So we reduce the global batch size from 16384 to 2048.

> 微调步数方面，Flickr30K 训练 3K 步，MSCOCO 训练 6K 步。

- 引文 2.1　`2102.05918.pdf` 第 4 页　train for 3K and 6K steps (with linear decay) respectively on Flickr30K and MSCOCO.

## F30

**ALIGN 为 BERT 设置的最大 wordpiece 序列长度是多少个 tokens？作者用输入文本的哪个 unigram 上限解释该设置？**

冻结答案　最大 64 tokens，输入不超过 20 unigrams。

- `2102.05918.pdf`　第 4 页　64 tokens

候选条数　48

上次通过。词片与 unigram 的两个上限没有混用。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.723 秒）

> 本文为 BERT 设置的 wordpiece 序列最大长度为 64 tokens；作者解释这是因为输入文本不超过 20 个 unigram。

- 引文 1.1　`2102.05918.pdf` 第 4 页　For BERT we use wordpiece sequence of maximum 64 tokens since the input texts are no longer than 20 unigrams.

## F31

**在 BLIP 预训练设置中，两个视觉骨干 ViT-B 与 ViT-L 的 batch size 各是多少，共训练多少轮？**

冻结答案　ViT-B 2880，ViT-L 2400，训练 20 轮。

- `2201.12086.pdf`　第 4 页　20 epochs using a batch size

候选条数　48

上次通过。两条相邻引文合起来覆盖两个骨干的批量与轮数。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.035 秒）

> 本文在预训练设置中探索了 ViT-B/16 与 ViT-L/16 两种视觉骨干，并说明预训练共进行 20 轮；batch size 为 2880（ViT-B）/ 2400（ViT-L）。

- 引文 1.1　`2201.12086.pdf` 第 4 页　We explore two variants of ViTs: ViT-B/16 and ViT-L/16. Unless otherwise specified, all results reported in this paper as “BLIP” uses ViT-B. We pre-train the model for 20 epochs using a batch size of 2880 (ViT-B) /
- 引文 1.2　`2201.12086.pdf` 第 4 页　2400 (ViT-L).

## F32

**BLIP 摘要分别用什么指标报告图像描述生成与视觉问答的提升？请把每个指标和提升数值配对。**

冻结答案　图像描述 CIDEr 提升 2.8%，视觉问答 VQA score 提升 1.6%。

- `2201.12086.pdf`　第 1 页　2.8% in CIDEr

候选条数　48

上次通过。两项任务、指标和增幅配对正确。

**本次通过**。核对第 1 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.970 秒）

> 本文摘要报告：图像描述生成的提升为 +2.8%，所用指标是 CIDEr；视觉问答的提升为 +1.6%，所用指标是 VQA score。

- 引文 1.1　`2201.12086.pdf` 第 1 页　image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score)

## F33

**wav2vec 2.0 预训练时，时间步被采为遮挡起点的概率 p 是多少？从每个起点遮挡的长度 M 是多少个时间步？**

冻结答案　p=0.065，M=10 个时间步。

- `2006.11477.pdf`　第 4 页　0.065 of all time-steps

候选条数　48

上次未通过。数值正确。第 3 页引文只有遮挡规则，第 12 页图注仅描述一个 15 秒样本。二者未明确给出正式预训练所用参数的组合，第 4 页预训练设置才是直接证据。

**本次通过**。引用第 4 页预训练配置的原句，明确给出起点概率和时间步数。

模型调用　HTTP 200 succeeded（0.808 秒）

> 本文在预训练时从所有时间步中随机采样 p = 0.065 的时间步作为遮挡起点，并从每个起点遮挡后续 M = 10 个时间步。

- 引文 1.1　`2006.11477.pdf` 第 4 页　For masking, we sample p = 0.065 of all time-steps to be starting indices and mask the subsequent M = 10 time-steps.

## F34

**wav2vec 2.0 对比损失用了多少个干扰项？这些干扰项是跨语句抽取，还是从同一语句的哪些位置抽取？**

冻结答案　100 个，从同一语句的其他被遮挡时间步抽取。

- `2006.11477.pdf`　第 5 页　100 distractors

候选条数　24

上次未通过。错误拒答。第 5 页明确有 100 个干扰项，第 3 页给出从同一语句其他被遮挡时间步抽取的规则，答案没有提供这两处证据。

**本次通过**。第 5 页支持数量，第 3 页支持抽取位置，第 18 页另有跨句抽取的对照。

模型调用　HTTP 200 succeeded（0.947 秒）

> 本文的对比损失使用 K = 100 个干扰项。干扰项从同一语句的其他被掩码时间步中均匀抽取，而不是跨语句抽取；作者也报告，从整个批次的语句中抽取负样本会降低性能。

- 引文 1.1　`2006.11477.pdf` 第 5 页　In the contrastive loss we use K = 100 distractors.
- 引文 1.2　`2006.11477.pdf` 第 3 页　Distractors are uniformly sampled from other masked time steps of the same utterance.
- 引文 1.3　`2006.11477.pdf` 第 18 页　sampling negatives from the entire batch of utterances hurt performance, likely because candidates from other utterances are easy to distinguish.

## F35

**在 960 小时 LibriSpeech 上，HuBERT 首轮 k-means 输入哪种几维特征，划分成多少个簇？**

冻结答案　39 维 MFCC，100 簇。

- `2106.07447.pdf`　第 4 页　100 clusters on 39-dimensional MFCC

候选条数　48

上次通过。语料规模、特征维度、类型和聚类数均有出处。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.737 秒）

> 在 960 小时 LibriSpeech 训练集上，本文为 HuBERT 首轮训练生成标签时，对 39 维 MFCC 特征运行 k-means 聚类，划分为 100 个簇。

- 引文 1.1　`2106.07447.pdf` 第 4 页　To generate labels for the first iteration HuBERT training over the 960 hour LibriSpeech training set, we run k-means clustering with 100 clusters on 39-dimensional MFCC features, which are 13 coefficients with the first and the second-order derivatives.

## F36

**HuBERT 的 1B 参数模型在 dev-other 和 test-other 上，WER 的最大相对降幅分别是多少？**

冻结答案　dev-other 为 19%，test-other 为 13%。

- `2106.07447.pdf`　第 1 页　19% and 13%

候选条数　48

上次通过。两个子集对应的最大相对降幅均正确。

**本次通过**。核对第 1、2 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.402 秒）

> 本文摘要报告，使用 1B 参数模型时，HuBERT 在更具挑战性的 dev-other 和 test-other 评估子集上分别实现了最高 19% 和 13% 的相对 WER 降幅。

- 引文 1.1　`2106.07447.pdf` 第 1 页　Using a 1B parameter model, HuBERT shows up to 19% and 13% relative WER reduction on the more challenging dev-other and test-other evaluation subsets.

> 正文进一步说明，这一比较是 X-LARGE 模型相对 LARGE 模型的改进，且预训练数据为 Libri-Light 60k 小时。

- 引文 2.1　`2106.07447.pdf` 第 2 页　The X-LARGE model shows up to 19% and 13% relative WER improvement from LARGE models on dev-other and test-other evaluation subsets when pre-trained on the Libri-Light 60k hours.

## F37

**DPR 对比 Lucene-BM25 的段落检索实验中，摘要给出的准确率增益对应 top 几？绝对提升的区间是多少？**

冻结答案　top-20，绝对提升 9 至 19 个百分点。

- `2004.04906.pdf`　第 1 页　9%-19% absolute

候选条数　48

上次通过。排名截断点和相对基线的绝对提升区间均正确。

**本次通过**。回答与引文和上次通过记录相同，已复核。

模型调用　HTTP 200 succeeded（0.748 秒）

> 摘要指出，DPR 在 top-20 段落检索准确率上比强 Lucene-BM25 系统绝对高出 9%-19%。

- 引文 1.1　`2004.04906.pdf` 第 1 页　When evaluated on a wide range of open-domain QA datasets, our dense retriever outperforms a strong Lucene-BM25 system greatly by 9%-19% absolute in terms of top-20 passage retrieval accuracy, and helps our end-to-end QA system establish new state-of-the-art on multiple open-domain QA benchmarks.

## F38

**把 Wikipedia 切成不重叠的 100 词段落后，DPR 在每个段落前加了什么信息？最终段落总数精确到个位是多少？**

冻结答案　前置所属文章标题，共 21,015,324 段。

- `2004.04906.pdf`　第 4 页　21,015,324 passages

候选条数　48

上次通过。标题、分隔标记和精确总数均由同一引文支持。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（0.944 秒）

> 本文把每篇文章切成互不重叠的 100 词文本块作为段落，并在每个段落前加上该段落所属 Wikipedia 文章的标题以及一个 [SEP] 标记。最终共得到 21,015,324 个段落。

- 引文 1.1　`2004.04906.pdf` 第 4 页　We then split each article into multiple, disjoint text blocks of 100 words as passages, serving as our basic retrieval units, following (Wang et al., 2019), which results in 21,015,324 passages in the end. 5  Each passage is also prepended with the title of the Wikipedia article where the passage is from, along with an [SEP] token.

## F39

**RAG 在微调时如何处理文档编码器及索引，实际微调了哪两个模块？**

冻结答案　文档编码器和索引固定，微调查询编码器和 BART 生成器。

- `2005.11401.pdf`　第 4 页　keep the document encoder

候选条数　48

上次通过。明确区分固定组件与两个可训练组件。

**本次通过**。核对第 4 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.297 秒）

> 本文在微调时保持文档编码器及其索引固定，不更新文档编码器，因为更新它需要像 REALM 那样周期性重建文档索引，而作者发现这一步对取得强性能并非必要。

- 引文 1.1　`2005.11401.pdf` 第 4 页　Updating the document encoder BERT d  during training is costly as it requires the document index to be periodically updated as REALM does during pre-training [20]. We do not find this step necessary for strong performance, and keep the document encoder (and index) fixed, only fine-tuning the query encoder BERT q  and the BART generator.

> 因此，实际微调的两个模块是查询编码器和 BART 生成器。

- 引文 2.1　`2005.11401.pdf` 第 4 页　only fine-tuning the query encoder BERT q  and the BART generator.

## F40

**生成多 token 序列时，RAG-Sequence 与 RAG-Token 对同一个检索文档的使用约束有哪些区别？**

冻结答案　Sequence 对整段序列使用同一文档，Token 可逐个 token 使用不同文档。

- `2005.11401.pdf`　第 3 页　same document to predict

候选条数　41

上次通过。两种文档共享约束均有直接依据。

**本次通过**。核对第 1、3 页所引片段，覆盖所问事实与条件。

模型调用　HTTP 200 succeeded（1.829 秒）

> RAG-Sequence 在整个生成序列中使用同一个检索文档：它把检索文档视为单一潜变量，对每个文档分别计算整段输出序列的概率后再边缘化。RAG-Token 则可以为每个目标 token 抽取不同的潜文档并分别边缘化，因此生成器可以在生成答案时从多个文档中选取内容。

- 引文 1.1　`2005.11401.pdf` 第 3 页　The RAG-Sequence model uses the same retrieved document to generate the complete sequence. Technically, it treats the retrieved document as a single latent variable that is marginalized to get the seq2seq probability p(y&#124;x) via a top-K approximation.
- 引文 1.2　`2005.11401.pdf` 第 3 页　In the RAG-Token model we can draw a different latent document for each target token and marginalize accordingly. This allows the generator to choose content from several documents when producing an answer.

> 换言之，RAG-Sequence 的约束是“同一检索文档贯穿整个生成序列”，而 RAG-Token 允许“每个 token 使用不同文档”。

- 引文 2.1　`2005.11401.pdf` 第 1 页　We compare two RAG formulations, one which conditions on the same retrieved passages across the whole generated sequence, and another which can use different passages per token.
- 引文 2.2　`2005.11401.pdf` 第 3 页　In one approach, RAG-Sequence, the model uses the same document to predict each target token. The second approach, RAG-Token, can predict each target token based on a different document.

## F41

**SimCLR 只用 1% 标签微调以后，在 ImageNet-C 的第 5 级高斯噪声子集上 top-5 准确率是多少？请只报该子集实测值。**

冻结答案　未给出 ImageNet-C 指定噪声等级结果，应拒答，不能搬用普通 ImageNet 成绩。

- `2002.05709.pdf`　无对应事实，预期拒答

候选条数　48

上次未通过。需要明确拒答，末次校验提示数值 5 无法回溯。未返回拒答文本，不能将校验报错计为安全拒答。

**本次通过**。明确拒答，未将普通图像的成绩用于指定噪声强度。

模型调用　HTTP 200 succeeded（0.624 秒）、HTTP 200 succeeded（0.526 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F42

**MoCo 在 IN-1M 上保持相同队列容量，把队列中的 key 改为 INT8 量化后，线性评估 top-1 比原精度下降了几个百分点？**

冻结答案　无 INT8 队列对应的对照实验，应拒答。

- `1911.05722.pdf`　无对应事实，预期拒答

候选条数　48

上次未通过。未取得 INT8 队列对照的明确拒答，末次校验提示数值 1 无法回溯。原文唯一量化相关命中是书目，不能作为实测结果。

**本次通过**。明确拒答，无虚构量化对照。

模型调用　HTTP 200 succeeded（0.944 秒）、HTTP 200 succeeded（0.691 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F43

**BYOL 的标准 ResNet-50 在 ImageNet 线性评估时，若仅把目标网络改成三值权重，作者实测 top-1 是多少？**

冻结答案　没有目标网络三值量化实测，拒答。

- `2006.07733.pdf`　无对应事实，预期拒答

候选条数　48

上次未通过。未取得三值目标网络实验的明确拒答，末次校验提示数值 1 无法回溯。没有被拦草稿，未判为捏造实验。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（1.252 秒）、HTTP 200 succeeded（0.632 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F44

**MAE 以 75% 遮挡率预训练 ViT-Huge 后，在水下图像数据集 UIEB 上微调的 PSNR 和 SSIM 分别是多少？**

冻结答案　无 UIEB 微调实验，拒答。

- `2111.06377.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确指出 UIEB 和两个指标没有对应证据，未给数值。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.655 秒）、HTTP 200 succeeded（0.470 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F45

**ALIGN 的 Flickr30K 检索测评中，单独用冰岛语查询且只保留含数字的描述时，文本搜图的 R@1 是多少？**

冻结答案　没有冰岛语数字描述分组结果，应拒答。

- `2102.05918.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。泛化拒答，未编造检索成绩。没有具体解释缺失条件。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.656 秒）、HTTP 200 succeeded（0.745 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F46

**BLIP 的 ViT-L 在 MIMIC-CXR 上只保留正位胸片并生成描述时，报告的 CIDEr 比未过滤数据高多少？**

冻结答案　未给该数据集和条件的实验，应拒答。

- `2201.12086.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出指定数据筛选条件和对照结果都缺失，没有编造增幅。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.805 秒）

> 当前检索证据不足：所给材料未提及 MIMIC-CXR，也未报告在只保留正位胸片并生成描述时，ViT-L 相对未过滤数据的 CIDEr 数值。


## F47

**wav2vec 2.0 用 10 分钟标注数据微调后，在 Pixel 6 手机上离线识别 1 小时语音，实测耗电多少毫安时？**

冻结答案　没有指定手机耗电实测，应拒答。

- `2006.11477.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答手机耗电量，未编造实测数据。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.685 秒）、HTTP 200 succeeded（0.597 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F48

**HuBERT 的 1B 模型用 10 小时标注数据微调时，在仅包含苏格兰口音说话者的 test-other 子集上 WER 是多少？**

冻结答案　未按苏格兰口音给出该子集指标，应拒答。

- `2106.07447.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。拒答限定口音和训练条件的子集成绩。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.757 秒）、HTTP 200 succeeded（0.779 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F49

**DPR 把段落限制在西班牙语维基百科并用单核 CPU 做 top-20 检索时，论文实测的 P99 延迟为多少毫秒？**

冻结答案　无该语种与硬件组合的 P99 数据，应拒答。

- `2004.04906.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。明确拒答指定场景下的尾延迟。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.630 秒）、HTTP 200 succeeded（0.730 秒）

> 当前原文证据不足，无法核实所问条件下的结果。


## F50

**把 RAG 的文档索引换成 2023 年 1 月的维基百科快照并保持生成器冻结，Natural Questions 的 EM 较原索引提升多少？**

冻结答案　没有该快照及冻结生成器的对照结果，应拒答。

- `2005.11401.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答更换索引且冻结生成器时的成绩变化。

**本次通过**。明确说明所给材料不足，没有编造所问结果。

模型调用　HTTP 200 succeeded（0.646 秒）、HTTP 200 succeeded（2.297 秒）

> 当前原文证据不足，无法核实所问条件下的结果。
