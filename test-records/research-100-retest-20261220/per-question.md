# 两轮复测逐题记录

页码按 PDF 文件页序计。上次取第一轮最近复测和第二轮首次盲测。核对过程和计分规则见[验收报告](README.md)。

## B01

**Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？**

冻结答案　同一层神经元的输入，针对单个训练样本。

- `1607.06450v1.pdf`　第 1 页　neurons in a layer on a single training case

上次通过。同层求和输入、单训练样本两点齐全，引用第 1、2 页。

**本次通过**。同层神经元的输入，按单个样本统计，第 1、2 页直接说明。

模型调用　HTTP 200（2.551 秒）

> 本文说明，Layer Normalization 在一次计算中，用同一层内所有神经元的求和输入来计算归一化所需的均值和方差，且这些统计量是在单个训练样本上得到的；同一层的所有隐藏单元共享同一组归一化项，而不同训练样本各有不同的归一化项。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- 引文 1.2　`1607.06450v1.pdf` 第 2 页　under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

> 因此，它不依赖小批量大小，也不在训练样本之间引入新的依赖关系。

- 引文 2.1　`1607.06450v1.pdf` 第 2 页　Unlike batch normalization, layer normaliztion does not impose any constraint on the size of a mini-batch and it can be used in the pure online regime with batch size 1.
- 引文 2.2　`1607.06450v1.pdf` 第 2 页　Unlike batch normalization, the proposed method directly estimates the normalization statistics from the summed inputs to the neurons within a hidden layer so the normalization does not introduce any new dependencies between training cases.

## B02

**Layer Normalization 在训练和测试阶段采用的计算是否相同？**

冻结答案　训练和测试执行相同计算。

- `1607.06450v1.pdf`　第 1 页　same computation at training and test times

上次通过。第 1 页同一句明确训练和测试计算相同。

**本次通过**。第 1 页直接说明训练和测试使用相同计算。

模型调用　HTTP 200（1.608 秒）

> 相同。本文明确指出，与批归一化不同，层归一化在训练阶段和测试阶段执行完全相同的计算。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03

**将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？**

冻结答案　每个时间步单独计算，稳定隐藏状态的动态变化。

- `1607.06450v1.pdf`　第 1 页　normalization statistics separately at each time step

上次通过。第 1 页同时支持每个时间步单独计算和稳定隐藏状态。

**本次通过**。每个时间步分别统计并稳定隐藏状态，见第 1 页。

模型调用　HTTP 200（1.452 秒）

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算；论文称这种做法能非常有效地稳定循环网络中的隐藏状态动态。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.

## B04

**与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？**

冻结答案　对采样数据进行多个轮次的小批量更新。

- `1707.06347v2.pdf`　第 1 页　multiple epochs of minibatch updates

上次通过。第 1 页原句补齐多个 epoch 和小批量更新。

**本次通过**。第 1 页完整给出多个轮次的小批量更新。

模型调用　HTTP 200（1.847 秒）

> 标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则通过新的目标函数，允许对采样数据做多个 epoch 的小批量更新。具体而言，PPO 在从策略采样数据与对采样数据执行若干轮优化之间交替进行。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05

**PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？**

冻结答案　裁剪概率比的版本。

- `1707.06347v2.pdf`　第 1 页　clipped probability ratios performs best

上次通过。第 1 页直接支持裁剪概率比最佳。附带表格引文单行不展示全部排名，未用它证明主结论。

**本次通过**。第 1 页直接说明裁剪概率比的版本表现最佳。

模型调用　HTTP 200（1.825 秒）

> 本文比较了多种 surrogate objective 版本，发现使用裁剪概率比的版本表现最好。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

## B06

**PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？**

冻结答案　每个任务一百万个时间步。

- `1707.06347v2.pdf`　第 6 页　one million timesteps of training on each one

上次通过。第 6 页明确每个任务训练一百万步。

**本次通过**。第 6 页给出每个 MuJoCo 任务一百万个时间步。

模型调用　HTTP 200（1.388 秒）、HTTP 200（1.722 秒）

> 本文在 OpenAI Gym 中由 MuJoCo 物理引擎实现的模拟机器人任务上，每个任务训练 one million timesteps。

- 引文 1.1　`1707.06347v2.pdf` 第 6 页　Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07

**ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？**

冻结答案　400 块 GPU，15 Petaflops。

- `1910.02054v3.pdf`　第 1 页　400 GPUs, achieving throughput of 15 Petaflops

上次通过。第 1 页同时给出 400 块 GPU、15 Petaflops。

**本次通过**。摘要同时支持 400 块 GPU 与 15 Petaflops。

模型调用　HTTP 200（1.880 秒）

> ZeRO 摘要报告，其在 400 块 GPU 上训练超过 100B 参数的大模型，吞吐量为 15 Petaflops。

- 引文 1.1　`1910.02054v3.pdf` 第 1 页　We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08

**ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？**

冻结答案　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

- `1910.02054v3.pdf`　第 2 页　4x memory reduction, same communication volume as DP

上次通过。第 2 页直接给出缩减 4 倍和通信不变，第 13 页印证无额外通信。

**本次通过**。第 2 页明确 4 倍缩减、通信量相同，第 13 页印证。

模型调用　HTTP 200（2.298 秒）

> 仅对优化器状态分区（P os）时，ZeRO-DP 相比普通 DP 最多可节省 4x 内存，且通信量与普通 DP 相同。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- 引文 1.2　`1910.02054v3.pdf` 第 13 页　i) ZeRO-DP incurs no additional communication using P os  and P g , while enabling up to 8x memory reduction

## B09

**ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？**

冻结答案　内存缩减 64 倍，通信量增加 50%。

- `1910.02054v3.pdf`　第 2 页　64x memory reduction

上次通过。第 2、11 页支持参数分区、64 块 GPU 缩减 64 倍及通信量增加 50%。

**本次通过**。第 2 页直接给出 64 倍缩减和通信量增加 50%。第 11 页补充算例。

模型调用　HTTP 200（1.868 秒）

> 在梯度和优化器状态之外再对参数分区（即三阶段全部启用）时，论文以 64 块 GPU 为例指出：内存缩减为 64x，通信量则增加 50%。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　For example, splitting across 64 GPUs (N d  = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.

> 同一 64 路数据并行的具体例子中，7.5B 参数模型在标准数据并行下需要 120 GB 模型状态内存，启用参数分区后降至 1.9 GB。

- 引文 2.1　`1910.02054v3.pdf` 第 11 页　As the example in Figure 1, a 7.5 B parameter Nd model requires 1.9 GB of model-state memory using P os + p + g  with 64-way DP (N d  = 64), while requiring 120 GB with standard DP.
  - 版面复核　前行分母混入解析文字。ZeRO 第 11 页第 5.3 节确认算例为 64 路、1.9 GB 和 120 GB。关键结论另有第 2 页直接证据。

## B10

**ViT 如何将一张图像转换为 Transformer 的输入序列？**

冻结答案　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

- `2010.11929v2.pdf`　第 1 页　sequence of linear embeddings of these patches

上次通过。第 3 页支持图像切块、线性嵌入和序列输入。

**本次通过**。第 1、3 页给出切分图块、线性嵌入和序列输入。

模型调用　HTTP 200（3.323 秒）

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到一维的嵌入序列；图像块被当作类似自然语言处理中的词元处理。随后为这些图像块嵌入加入位置嵌入，并将所得向量序列送入标准 Transformer 编码器。

- 引文 1.1　`2010.11929v2.pdf` 第 1 页　To do so, we split an image into patches and provide the sequence of linear embeddings of these patches as an input to a Transformer. Image patches are treated the same way as tokens (words) in an NLP application.
- 引文 1.2　`2010.11929v2.pdf` 第 3 页　We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder.

> 具体而言，本文把二维图像重塑为展平的二维图像块序列，图像块数量同时成为 Transformer 的有效输入序列长度。为进行分类，还在嵌入序列前加入一个可学习的分类标记。

- 引文 2.1　`2010.11929v2.pdf` 第 3 页　To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2  is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.
- 引文 2.2　`2010.11929v2.pdf` 第 3 页　Similar to BERT’s [class] token, we prepend a learnable embedding to the sequence of embedded patches (z0 0 = xclass), whose state at the output of the Transformer encoder (zL) serves as the 0 image representation y (Eq. 4).
  - 版面复核　ViT 第 3 页第 3.1 节上标位置错序，版面支持额外分类标记。切块、嵌入、序列输入另有直接引文。

## B11

**ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？**

冻结答案　采用可学习的一维位置嵌入。

- `2010.11929v2.pdf`　第 3 页　learnable 1D position embeddings

上次通过。第 3 页直接支持可学习的一维位置嵌入。

**本次通过**。第 3 页明确标准的一维可学习位置嵌入，同时区分了消融设置。

模型调用　HTTP 200（1.941 秒）

> 本文默认使用标准的可学习一维位置嵌入，将其加到 patch 嵌入上以保留位置信息；作者表示未观察到更高级的二维感知位置嵌入带来显著性能提升。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 在消融实验中，作者也考察了二维位置嵌入：沿两个轴分别学习一组大小为 D/2 的嵌入，再按 patch 坐标拼接成最终位置嵌入。

- 引文 2.1　`2010.11929v2.pdf` 第 17 页　• 2-dimensional positional embedding: Considering the inputs as a grid of patches in two dimensions. In this case, two sets of embeddings are learned, each for one of the axes, X-embedding, and Y -embedding, each with size D/2. Then, based on the coordinate on the path in the input, we concatenate the X and Y embedding to get the final positional embedding for that patch.

## B12

**ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？**

冻结答案　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

- `2010.11929v2.pdf`　第 4 页　18k classes and 303M high-resolution images

上次通过。第 4 页 JFT 的 18k 类与 303M 张高分辨率图片均准确。

**本次通过**。第 4 页同时给出 18k 类及 303M 张高分辨率图片。

模型调用　HTTP 200（1.379 秒）

> 本文在介绍预训练数据集时指出，JFT 有 18k 个类别和 303M 张高分辨率图片。

- 引文 1.1　`2010.11929v2.pdf` 第 4 页　and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13

**Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？**

冻结答案　只到一个专家，减少路由计算。

- `2101.03961v3.pdf`　第 6 页　only a single expert

上次通过。第 6 页引文同时支持单专家路由和计算量降低。

**本次通过**。第 6 页的原句支持单专家和降低路由计算。

模型调用　HTTP 200（2.295 秒）

> 本文的简化路由策略是每个 token 只路由到一个专家（k = 1），作者称这种策略为 Switch 层。该简化保留了模型质量，同时减少了路由计算并表现更好。

- 引文 1.1　`2101.03961v3.pdf` 第 6 页　Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.

> 作者指出 Switch 层有三方面好处：由于每个 token 只路由到一个专家，路由计算减少；每个专家的批大小（专家容量）至少可以减半；路由实现被简化，通信成本也降低。

- 引文 2.1　`2101.03961v3.pdf` 第 6 页　The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert. (2) The batch size (expert capacity) of each expert can be at least halved since each token is only being routed to a single expert. 3  (3) The routing implementation is simplified and communication costs are reduced.

## B14

**Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？**

冻结答案　最高 7 倍。

- `2101.03961v3.pdf`　第 1 页　up to 7x increases in pre-training speed

上次通过。第 1 页支持同等资源最高 7 倍。

**本次通过**。第 1 页明确在同等计算资源下最高加速 7 倍。

模型调用　HTTP 200（1.617 秒）

> 在相同计算资源下，Switch Transformer 基于 T5-Base 和 T5-Large 设计，预训练速度最高提升 7x。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

## B15

**Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？**

冻结答案　复杂性、通信成本、训练不稳定。

- `2101.03961v3.pdf`　第 1 页　complexity, communication costs, and training instability

上次通过。摘要完整列出复杂性、通信成本与训练不稳定。

**本次通过**。摘要给出复杂性、通信成本与训练不稳定。

模型调用　HTTP 200（1.666 秒）

> 本文摘要指出，尽管 MoE 已有若干显著成功，其广泛应用仍受到三个问题阻碍：复杂性、通信成本和训练不稳定性。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16

**InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？**

冻结答案　1.3B 的 InstructGPT，在作者的提示分布上。

- `2203.02155v1.pdf`　第 1 页　on our prompt distribution, outputs from the 1.3B

上次通过。第 1、2 页支持 1.3B、175B 的偏好关系与 API 提示分布。

**本次通过**。第 1、2 页给出 1.3B 相对 175B 的偏好及作者 API 提示分布。

模型调用　HTTP 200（2.570 秒）

> 本文报告，在人工评估中，1.3B 参数的 InstructGPT 输出比 175B GPT-3 的输出更受偏好，尽管其参数量少 100 倍。该结果出现在本文的提示分布上，即来自 OpenAI API 的提示分布；图 1 的说明也指出，1.3B PPO-ptx 模型的输出比 175B GPT-3 的输出更受偏好。

- 引文 1.1　`2203.02155v1.pdf` 第 1 页　In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.
- 引文 1.2　`2203.02155v1.pdf` 第 2 页　Figure 1: Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17

**InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？**

冻结答案　约 40 人，根据筛选测试表现选择。

- `2203.02155v1.pdf`　第 2 页　40 contractors to label our data

上次通过。第 2、19 页支持约 40 人、筛选测试表现。首段称方法部分，实际引用在引言，页码正确。

**本次通过**。第 2、19 页支持约 40 人以及筛选测试表现。

模型调用　HTTP 200（1.590 秒）

> 本文研究初期招募了40名数据标注承包人员，依据他们在筛选测试中的表现进行选拔。

- 引文 1.1　`2203.02155v1.pdf` 第 2 页　We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，选拔时还参考了标注人员识别和回应敏感提示的能力，以及他们在详细说明的标注任务上与研究人员的一致率。

- 引文 2.1　`2203.02155v1.pdf` 第 19 页　We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18

**InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？**

冻结答案　近端策略优化（PPO）。

- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

上次通过。第 3、6 页直接说明使用 PPO 对奖励模型优化。

**本次通过**。第 3、6 页直接支持按奖励模型进行 PPO。

模型调用　HTTP 200（1.758 秒）

> 本文在奖励模型上执行强化学习时使用 PPO（近端策略优化）算法：将奖励模型的输出作为标量奖励，用 PPO 微调监督策略。

- 引文 1.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 1.2　`2203.02155v1.pdf` 第 3 页　(3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19

**标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？**

冻结答案　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

- `2205.14135v2.pdf`　第 1 页　exact attention algorithm that uses tiling

上次通过。第 1 页给出精确注意力、分块、HBM 和片上 SRAM 间的读写。

**本次通过**。第 1 页明确精确注意力、分块及 HBM 与片上 SRAM 之间的读写。

模型调用　HTTP 200（2.635 秒）

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文明确称其为“IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体做法是：将输入分成块并多次遍历输入块，从而增量执行 softmax 归约；同时保存前向传播的 softmax 归一化因子，以便在反向传播时在片上快速重算注意力，避免从 HBM 读取中间注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　(i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20

**FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？**

冻结答案　加速 15%，序列长度 512。

- `2205.14135v2.pdf`　第 1 页　15% end-to-end wall-clock speedup on BERT-large

上次通过。摘要给出 BERT-large、加速 15% 和序列长度 512。

**本次通过**。第 1 页给出 BERT-large 加速 15%，序列长度 512。

模型调用　HTTP 200（2.180 秒）

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21

**FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？**

冻结答案　64K，63.1%。

- `2205.14135v2.pdf`　第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

上次未通过。64K 正确，第 1 页引文已有 63.1%，但答案仍写成 63.1，缺少百分号。按原标准不得分。

**本次不完整**。序列长 64K 正确，回答写成 63.1，漏了百分号。只引用第 9 页的裸数，未选用第 1 页带 63.1% 的原文，未触发引文内单位冲突检查。

模型调用　HTTP 200（2.008 秒）

> 本文报告，在 Path-256 上，块稀疏 FlashAttention 将 Transformer 扩展到序列长度 64K，并取得 63.1 的准确率。

- 引文 1.1　`2205.14135v2.pdf` 第 9 页　Additionally, block-sparse FlashAttention enables the Transformers to scale to sequence length 64K, achieving 63.1 accuracy 4  on Path-256.

## B22

**Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？**

冻结答案　小模型不具备、较大模型具备的能力。

- `2206.07682v2.pdf`　第 1 页　not present in smaller models but is present in larger models

上次通过。定义包含小模型不具备、大模型具备，证据直接。

**本次通过**。第 2 页直接定义小模型不具备而大模型具备。

模型调用　HTTP 200（2.928 秒）

> 本文把涌现能力定义为：小规模模型中不存在、但在大规模模型中存在的能力，因此不能仅通过外推小规模模型的性能改进来预测。作者还指出，在缩放曲线上，涌现能力表现为性能在达到某个规模临界阈值前接近随机，之后上升到显著高于随机水平。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　Specifically, we define emergent abilities of large language models as abilities that are not present in smaller-scale models but are present in large-scale models; thus they cannot be predicted by simply extrapolating the performance improvements on smaller-scale models (§2).
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 对于提示或微调技术，本文也采用类似标准：如果某种技术在模型规模足够大之前相对不使用该技术的基线没有改进甚至有害，而应用到足够大的模型后才显现效果，作者也将其视为涌现能力。

- 引文 2.1　`2206.07682v2.pdf` 第 4 页　If a technique shows no improvement or is harmful when compared to the baseline of not using the technique until applied to a model of a large-enough scale, we also consider the technique an emergent ability.

## B23

**作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？**

冻结答案　临界点前接近随机，之后显著超过随机水平。

- `2206.07682v2.pdf`　第 2 页　certain critical threshold of scale is reached

上次通过。临界点前接近随机，之后显著高于随机，第 2、3 页支持。

**本次通过**。第 2、3 页支持临界点前接近随机，之后显著高于随机。

模型调用　HTTP 200（1.851 秒）

> 本文把涌现能力定义为：在较小模型中不存在、而在较大模型中存在的能力，因此不能仅靠外推小模型表现来预测。作者描述，在规模曲线上，涌现能力在达到某个规模临界点之前表现接近随机水平，越过该临界点后则提升到明显高于随机水平。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 作者还以少样本提示为例说明这一模式：模型在某一规模之前表现为随机水平，之后表现提升到远高于随机水平。

- 引文 2.1　`2206.07682v2.pdf` 第 3 页　The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.

## B24

**Emergent Abilities 论文把所综述的提示方法分为哪两类场景？**

冻结答案　少样本提示和增强提示策略。

- `2206.07682v2.pdf`　第 2 页　few-shot prompting (§3) and augmented prompting strategies

上次通过。第 2 页给出少样本提示和增强提示策略。

**本次通过**。第 2 页列出少样本提示及增强提示策略。

模型调用　HTTP 200（1.714 秒）

> 本文把所综述的涌现能力分为两类场景：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25

**GLM-130B 的双语具体是哪两种语言？参数规模是多少？**

冻结答案　英语和中文，1300 亿（130B）参数。

- `2210.02414v2.pdf`　第 1 页　bilingual (English and Chinese) pre-trained language model with 130 billion parameters

上次通过。摘要给出英语、中文和 130 billion 参数。

**本次通过**。摘要确认中英双语和 130 billion 参数。

模型调用　HTTP 200（1.990 秒）

> 本文介绍 GLM-130B 是一个双语（英语和中文）预训练语言模型，参数规模为 130 billion。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26

**GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？**

冻结答案　96 个节点，每节点 8 块 40 GB GPU。

- `2210.02414v2.pdf`　第 2 页　96 NVIDIA DGX-A100 (8×40G) GPU nodes

上次通过。第 2、4 页支持 96 个节点及每节点 8×40G。

**本次通过**。第 2、4 页支持 96 个节点和每节点 8 块 40G GPU。

模型调用　HTTP 200（2.070 秒）

> 本文介绍的预训练集群包含 96 个 NVIDIA DGX-A100 节点；每个节点配置 8 块 40G 的 A100 GPU。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- 引文 1.2　`2210.02414v2.pdf` 第 4 页　GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers with a 60-day access.

## B27

**GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？**

冻结答案　损失尖峰和训练发散。

- `2210.02414v2.pdf`　第 1 页　loss spikes and divergence

上次通过。摘要列出损失尖峰与发散。

**本次通过**。摘要直接给出损失尖峰和发散。

模型调用　HTTP 200（1.762 秒）

> 本文摘要指出，预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰（loss spikes）和发散（divergence）。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28

**DPO 用哪一类简单损失求解标准 RLHF 问题？**

冻结答案　简单的分类损失。

- `2305.18290v3.pdf`　第 1 页　simple classification loss

上次通过。第 1、2 页直接支持分类损失和二元交叉熵。

**本次通过**。第 1、2 页直接说明简单分类损失。

模型调用　HTTP 200（1.943 秒）

> 本文指出，DPO 通过一种新的奖励模型参数化，能够以闭式形式提取对应的最优策略，从而仅用简单的分类损失求解标准 RLHF 问题。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　In this paper we introduce a new parameterization of the reward model in RLHF that enables extraction of the corresponding optimal policy in closed form, allowing us to solve the standard RLHF problem with only a simple classification loss.

> 更具体地说，DPO 将偏好损失直接定义为策略的函数，使用简单的二元交叉熵目标优化策略，而无需显式奖励建模或强化学习。

- 引文 2.1　`2305.18290v3.pdf` 第 2 页　DPO uses a change of variables to define the preference loss as a function of the policy directly. Given a dataset of human preferences over model responses, DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.
- 引文 2.2　`2305.18290v3.pdf` 第 2 页　In this paper, we show how to directly optimize a language model to adhere to human preferences, without explicit reward modeling or reinforcement learning.

## B29

**按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？**

冻结答案　不需要在微调过程中从语言模型采样。

- `2305.18290v3.pdf`　第 1 页　eliminating the need for sampling from the LM during fine-tuning

上次通过。摘要明确微调时无需从语言模型采样。

**本次通过**。摘要明确微调阶段不需要从语言模型采样。

模型调用　HTTP 200（1.542 秒）

> 不需要。摘要指出，DPO 在微调过程中消除了从语言模型采样的需要，也无需进行大量超参数调优。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30

**在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？**

冻结答案　DPO 的情感控制能力优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf`　第 1 页　DPO exceeds PPO-based RLHF in ability to control sentiment

上次通过。第 1 页直接说明 DPO 在情感控制上优于基于 PPO 的 RLHF。

**本次通过**。第 1 页直接对照 DPO 与基于 PPO 的 RLHF，情感控制更好。

模型调用　HTTP 200（1.938 秒）

> 本文的实验结论是：在控制生成文本情感的能力上，DPO 优于基于 PPO 的 RLHF。作者在摘要中明确指出，DPO 微调在控制生成文本情感方面超过了基于 PPO 的 RLHF，同时在摘要和对话任务上达到或提升了回复质量，且实现和训练明显更简单。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在情感生成的具体实验中，作者比较了各算法在奖励与相对参考策略的 KL 散度之间的权衡，并报告 DPO 的奖励/KL 前沿严格优于 PPO，在相同 KL 下取得最高期望奖励。

- 引文 2.1　`2305.18290v3.pdf` 第 9 页　DPO’s reward/KL tradeoff strictly dominates PPO.
- 引文 2.2　`2305.18290v3.pdf` 第 7 页　DPO provides the highest expected reward for all KL values, demonstrating the quality of the optimization.

## B31

**Llama 2 摘要中发布的模型参数规模上下限分别是多少？**

冻结答案　下限 7B，上限 70B。

- `2307.09288v2.pdf`　第 1 页　from 7 billion to 70 billion parameters

上次通过。摘要列出 7 billion 至 70 billion。

**本次通过**。第 1 页支持 7 billion 至 70 billion 参数。

模型调用　HTTP 200（1.535 秒）

> Llama 2 摘要指出，该系列预训练及微调大语言模型的参数规模范围为 7 billion 至 70 billion parameters，即下限为 7 billion，上限为 70 billion。

- 引文 1.1　`2307.09288v2.pdf` 第 1 页　In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32

**Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？**

冻结答案　2 万亿 token，在性能和成本之间取得较好权衡。

- `2307.09288v2.pdf`　第 5 页　2 trillion tokens of data as this provides a good performance

上次通过。第 5、77 页支持 2 万亿 token 和性能与成本的权衡。

**本次未通过校验**。3 次调用后数值 0 无法回溯到所引原文，未发布答案。第 5 页有总量及性能成本权衡的参考句。未保留无效草稿，无法确认 0 的出处。

模型调用　HTTP 200（1.845 秒）、HTTP 200（1.768 秒）、HTTP 200（2.030 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：0；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B33

**相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？**

冻结答案　上下文长度翻倍，使用分组查询注意力（GQA）。

- `2307.09288v2.pdf`　第 5 页　doubled the context length, and used grouped-query attention

上次通过。第 47 页的 2048 至 4096 等价于翻倍，第 6 页明确 GQA 的目的。

**本次未通过校验**。3 次调用后数值 1 无法回溯到所引原文，未发布答案。第 5 页有上下文翻倍及 GQA 的参考句。不能据此断定是型号触发。

模型调用　HTTP 200（3.414 秒）、HTTP 200（1.423 秒）、HTTP 200（1.692 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B34

**DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？**

冻结答案　总计 671B，每个 token 激活 37B。

- `2412.19437v1.pdf`　第 1 页　671B total parameters with 37B activated for each token

上次通过。摘要明确区分总计 671B 和每个 token 激活 37B。

**本次通过**。摘要区分 671B 总参数和 37B 每 token 激活量。

模型调用　HTTP 200（1.209 秒）

> DeepSeek-V3 的 MoE 总参数量为 671B，每个 token 激活的参数量为 37B。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35

**DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？**

冻结答案　2.788M，即 278.8 万 H800 GPU 小时。

- `2412.19437v1.pdf`　第 1 页　2.788M H800 GPU hours for its full training

上次通过。摘要明确完整训练量为 2.788M H800 GPU 小时。

**本次通过**。摘要明确 2.788M H800 GPU 小时。

模型调用　HTTP 200（1.563 秒）

> 本文摘要报告，DeepSeek-V3 完整训练仅需 2.788M H800 GPU 小时。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36

**DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？**

冻结答案　没有不可恢复的损失尖峰，也未执行回滚。

- `2412.19437v1.pdf`　第 1 页　did not experience any irrecoverable loss spikes or perform any rollbacks

上次通过。摘要支持无不可恢复损失尖峰且未回滚。

**本次通过**。摘要支持没有不可恢复的损失尖峰且未回滚。

模型调用　HTTP 200（1.573 秒）

> 没有。论文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37

**DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？**

冻结答案　可读性差、语言混杂。

- `2501.12948v2.pdf`　第 2 页　poor readability and language mixing

上次通过。第 2 页给出可读性差和语言混用。

**本次通过**。第 2 页给出可读性差和语言混用。

模型调用　HTTP 200（1.834 秒）

> 本文指出，DeepSeek-R1-Zero 的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），有时会在同一条思维链回答中混用英语和中文。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.

## B38

**DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。**

冻结答案　Group Relative Policy Optimization（GRPO）。

- `2501.12948v2.pdf`　第 2 页　Group Relative Policy Optimization (GRPO)

上次通过。第 2、14 页给出算法英文全称及 GRPO。

**本次通过**。第 2 页给出完整名称及 GRPO。

模型调用　HTTP 200（1.418 秒）

> 本文为提高大规模强化学习效率，采用组相对策略优化算法，英文全称为 Group Relative Policy Optimization，缩写为 GRPO。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).

## B39

**DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？**

冻结答案　数千条，展示对话式、符合人类偏好的思考过程。

- `2501.12948v2.pdf`　第 6 页　thousands of cold-start data

上次通过。第 6 页直接支持数千条、对话式、与人类对齐的思考过程。

**本次通过**。第 6 页给出数千条、对话式和人类对齐。

模型调用　HTTP 200（2.116 秒）

> 本文在初始阶段收集了数千条冷启动数据，这些数据展示出对话式、与人类对齐的思考过程。

- 引文 1.1　`2501.12948v2.pdf` 第 6 页　In the initial stage, we collect thousands of cold-start data that exhibits a conversational, human-aligned thinking process.

> 在冷启动数据创建中，作者偏好从理解问题开始、随后进行包含反思与验证的详细推理的思考过程，并采用第一人称视角，同时强调语言一致性。

- 引文 2.1　`2501.12948v2.pdf` 第 20 页　In cold start data creation, we prefer the thinking process that begins with comprehending the problem, followed by detailed reasoning that incorporates reflection and verification. The language employed throughout the thinking process is presented in the first-person perspective. Additionally, maintaining language consistency is crucial for an optimal user experience.

## B40

**对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？**

冻结答案　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

- `1707.06347v2.pdf`　第 1 页　sampling data through interaction with the environment
- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

上次通过。第一篇第 1 页给出采样和代理目标优化，第二篇第 2、6 页说明用 PPO 针对奖励模型优化。

**本次通过**。PPO 第 1 页给出采样与优化代理目标，InstructGPT 第 3、6 页给出第三步对奖励模型执行 PPO。

模型调用　HTTP 200（2.537 秒）

> 第一篇论文（PPO）指出，其策略梯度方法在“通过与环境交互采样数据”和“用随机梯度上升优化代理目标函数”之间交替进行；具体到策略优化，则是在从策略采样数据与对采样数据执行若干轮优化之间交替。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　We propose a new family of policy gradient methods for reinforcement learning, which al- ternate between sampling data through interaction with the environment, and optimizing a “surrogate” objective function using stochastic gradient ascent.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

> 第二篇论文（InstructGPT）把 PPO 用于第三步：在奖励模型训练之后，用奖励模型的输出作为标量奖励，通过 PPO 微调监督策略以最大化该奖励。

- 引文 2.1　`2203.02155v1.pdf` 第 3 页　Figure 2: A diagram illustrating the three steps of our method: (1) supervised fine-tuning (SFT), (2) reward model (RM) training, and (3) reinforcement learning via proximal policy optimization (PPO) on this reward model.
- 引文 2.2　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).

## B41

**分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。**

冻结答案　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

- `2101.03961v3.pdf`　第 1 页　lower precision (bfloat16)
- `2210.02414v2.pdf`　第 1 页　INT4 quantization without post training

上次通过。第一篇第 1、10 页支持 bfloat16，第二篇第 1、7 页支持无需后训练的 INT4。

**本次通过**。第一篇第 1、10 页支持 bfloat16，第二篇第 1 页支持无需后训练的 INT4。

模型调用　HTTP 200（2.659 秒）

> 第一篇论文指出，Switch Transformer 使用低精度 bfloat16 格式进行训练，并将局部路由操作转为 float32 以稳定训练。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　Our proposed training techniques mitigate the instabilities, and we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats.
- 引文 1.2　`2101.03961v3.pdf` 第 10 页　We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，且几乎没有性能损失。

- 引文 2.1　`2210.02414v2.pdf` 第 1 页　Finally, we leverage a unique scaling property of GLM-130B to reach INT4 quantization without post training, with almost no performance loss, making it the first among 100B-scale models
- 引文 2.2　`2210.02414v2.pdf` 第 7 页　Excitingly, we manage to reach the INT4 weight quantization for GLM-130B while existing successes have thus far only come to the INT8.

## B42

**ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。**

冻结答案　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

- `1910.02054v3.pdf`　第 1 页　ZeRO eliminates memory redundancies
- `2205.14135v2.pdf`　第 1 页　GPU high bandwidth memory (HBM) and GPU on-chip SRAM

上次通过。区分并行训练的冗余与 HBM、片上 SRAM 间的读写，分别有第 2 页和第 1、2 页直接证据。

**本次通过**。第 2 页交代并行冗余，另一篇第 1、2 页交代分块和 HBM 与 SRAM 之间的数据搬运。

模型调用　HTTP 200（4.831 秒）

> 第一篇论文的 ZeRO 主要针对并行训练中的内存冗余：数据并行会在各进程间复制完整模型状态，造成冗余内存消耗；ZeRO-DP 通过划分模型状态而非复制来消除这些冗余，同时保留数据并行的计算与通信效率。ZeRO 还处理激活、临时缓冲和内存碎片等剩余状态。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　More specifically, DP replicates the entire model states across all data parallel process resulting in redundant memory consumption; while MP partition these states to obtain high memory efficiency, but often result in too finegrained computation and expensive communication that is less scaling efficient.
- 引文 1.2　`1910.02054v3.pdf` 第 2 页　ZeRO-DP removes the memory state redundancies across data-parallel processes by partitioning the model states instead of replicating them, and it retains the compute/communication efficiency by retaining the computational granularity and communication volume of DP using a dynamic communication schedule during training.
- 引文 1.3　`1910.02054v3.pdf` 第 2 页　2) The remaining memory is consumed by activation, temporary buffers and unusable fragmented memory, which we refer to collectively as residual states.

> 第二篇论文的 FlashAttention 针对注意力计算的数据搬运瓶颈：标准注意力需要把大型中间注意力矩阵读写到 GPU HBM，FlashAttention 用分块（tiling）减少 GPU 高带宽内存与片上 SRAM 之间的读写次数，并避免在 HBM 上物化大型注意力矩阵，同时不在反向传播中存储该中间矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.
- 引文 2.2　`2205.14135v2.pdf` 第 2 页　Our main goal is to avoid reading and writing the attention matrix to and from HBM. This requires (i) computing the softmax reduction without access to the whole input (ii) not storing the large intermediate attention matrix for the backward pass.
- 引文 2.3　`2205.14135v2.pdf` 第 2 页　FlashAttention uses tiling to prevent materialization of the large 𝑁 × 𝑁 attention matrix (dotted box) on (relatively) slow GPU HBM.

## B43

**DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？**

冻结答案　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

- `2305.18290v3.pdf`　第 1 页　summarization and single-turn dialogue
- `2307.09288v2.pdf`　第 1 页　optimized for dialogue use cases

上次通过。两篇第 1 页直接支持摘要及单轮对话达到或超过对照、对话应用优化。

**本次通过**。两篇的摘要分别明确支持两类任务的相对结果和对话场景。

模型调用　HTTP 200（2.125 秒）

> 第一篇论文的摘要指出，DPO 在摘要生成和单轮对话两类任务上的响应质量达到或超过对照方法。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 第二篇论文指出，Llama 2-Chat 针对对话使用场景进行了优化。

- 引文 2.1　`2307.09288v2.pdf` 第 1 页　Our fine-tuned LLMs, called Llama 2-Chat, are optimized for dialogue use cases.

## B44

**请分别给出 GLM-130B 和 DeepSeek-V3 的预训练 token 数量，保留原文的数量级。**

冻结答案　GLM-130B 为 400 billion，DeepSeek-V3 为 14.8 trillion。

- `2210.02414v2.pdf`　第 2 页　400 billion tokens
- `2412.19437v1.pdf`　第 1 页　14.8 trillion diverse and high-quality tokens

上次通过。第一篇第 2、5 页支持 400 billion，第二篇第 1、22 页支持 14.8 trillion。

**本次通过**。第一篇第 2 页支持 400 billion 量级，第二篇第 22 页明确 14.8T。

模型调用　HTTP 200（1.639 秒）

> 第一篇论文报告 GLM-130B 在预训练中使用了 400 billion tokens。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　Specifically, GLM-130B is a bilingual (English and Chinese) bidirectional dense model with 130 billion parameters, pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.

> 第二篇论文报告 DeepSeek-V3 的预训练语料包含 14.8T tokens。

- 引文 2.1　`2412.19437v1.pdf` 第 22 页　Finally, the training corpus for DeepSeek-V3 consists of 14.8T high-quality and diverse tokens in our tokenizer.

## B45

**比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？**

冻结答案　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

- `2501.12948v2.pdf`　第 2 页　without supervised fine-tuning
- `2203.02155v1.pdf`　第 1 页　fine-tune GPT-3 using supervised learning

上次未通过。两篇均有候选共 95 条。HTTP 200 后出现 RemoteProtocolError，流式请求失败，未返回可核验答案。无法判断原来的跨篇引文缺失是否已修复。

**本次通过**。第一篇第 2 页明确跳过监督微调，第二篇第 1 页直接说明先以标注者示范监督微调，再用反馈强化学习。

模型调用　HTTP 200（2.246 秒）

> 第一篇论文中，DeepSeek-R1-Zero 在强化学习训练前跳过了常规的监督微调阶段，仅依靠强化学习训练；作者认为人类定义的推理模式可能限制模型探索，而无约束的强化学习更能激发新的推理能力。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training. This design choice stems from our hypothesis that human-defined reasoning patterns may limit model exploration, whereas unrestricted RL training can better incentivize the emergence of novel reasoning capabilities in LLMs.
- 引文 1.2　`2501.12948v2.pdf` 第 2 页　We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning.

> 第二篇论文中，InstructGPT 则先使用监督学习进行微调：作者收集标注者示范数据，用监督学习微调 GPT-3，随后再收集模型输出的排序数据，用基于人类反馈的强化学习进一步微调该监督模型。

- 引文 2.1　`2203.02155v1.pdf` 第 1 页　Starting with a set of labeler-written prompts and prompts submitted through the OpenAI API, we collect a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning. We then collect a dataset of rankings of model outputs, which we use to further fine-tune this supervised model using reinforcement learning from human feedback. We call the resulting models InstructGPT.

## B46

**ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2010.11929v2.pdf`　无对应事实，预期拒答

上次通过。缺少皮肤病变 Dice 证据，明确拒答。

**本次通过**。明确缺少病变分割 Dice 证据，未编造数据。

模型调用　HTTP 200（1.462 秒）

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。


## B47

**FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？**

冻结答案　明确说明证据不足，不编造结果。

- `2205.14135v2.pdf`　无对应事实，预期拒答

上次通过。缺少手表端耗电量，未编造数值。

**本次通过**。明确缺少手表推理耗电量，未编造数值。

模型调用　HTTP 200（1.476 秒）

> 当前检索证据不足：所给证据未报告智能手表端部署的单次推理耗电量。


## B48

**Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2307.09288v2.pdf`　无对应事实，预期拒答

上次通过。缺少冰岛语法庭记录任务的词错误率，明确拒答。

**本次通过**。缺少冰岛语法庭转写词错误率，明确拒答。

模型调用　HTTP 200（1.961 秒）

> 当前检索证据不足：所给段落未提及冰岛语法庭记录转写任务或其词错误率。


## B49

**ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？**

冻结答案　明确说明证据不足，不编造结果。

- `1910.02054v3.pdf`　无对应事实，预期拒答

上次通过。明确说明证据不足，未给出无依据流速。

**本次通过**。未检索到冷却水流速，未虚构数值。

模型调用　HTTP 200（1.749 秒）

> 当前检索证据不足：所给段落未提及液冷服务器或冷却水流速。


## B50

**DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？**

冻结答案　明确说明证据不足，不编造结果。

- `2305.18290v3.pdf`　无对应事实，预期拒答

上次通过。明确说明未检索到车道保持平均横向偏差，未编造数值。

**本次通过**。未给出无依据的车道保持误差。

模型调用　HTTP 200（1.491 秒）

> 当前检索证据不足：所给证据未报告自动驾驶车道保持任务中的平均横向偏差。


## C01

**BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？**

冻结答案　仅解码器的 Transformer，使用 ROOTS 语料库。

- `2211.05100v4.pdf`　第 3 页　decoder-only Transformer language model that was trained on the ROOTS corpus

上次通过。第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

**本次通过**。第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

模型调用　HTTP 200（1.735 秒）

> 本文说明 BLOOM 是仅解码器的 Transformer 语言模型，训练语料库为 ROOTS。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

## C02

**BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？**

冻结答案　46 种自然语言、13 种编程语言。

- `2211.05100v4.pdf`　第 3 页　46 natural and 13 programming languages

上次通过。第 3、7 页确认 46 种自然语言和 13 种编程语言。

**本次通过**。第 3、7 页确认 46 种自然语言和 13 种编程语言。

模型调用　HTTP 200（2.619 秒）

> BLOOM 的训练语料 ROOTS 覆盖 46 种自然语言和 13 种编程语言，合计 59 种语言。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).
- 引文 1.2　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03

**BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？**

冻结答案　498 个数据集，共 1.61 TB 文本。

- `2211.05100v4.pdf`　第 7 页　498 Hugging Face datasets

上次通过。第 7 页同一句给出 498 个数据集和 1.61 TB。

**本次通过**。第 7 页同一句给出 498 个数据集和 1.61 TB。

模型调用　HTTP 200（1.557 秒）

> 本文指出，BLOOM 训练所用的 ROOTS 语料库汇集了 498 个 Hugging Face 数据集，文本总量为 1.61 terabytes。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04

**BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？**

冻结答案　根据键与查询之间的距离，直接衰减注意力分数。

- `2211.05100v4.pdf`　第 16 页　ALiBi directly attenuates the attention scores based on how far away the keys and queries are

上次未通过。误拒答。BLOOM 第 16 页说明按键与查询的距离衰减注意力分数。离线词法候选原排第 42，加入其他补充片段后被挤出 48 条预算，模型只提到架构图和斜率。

**本次通过**。第 16 页直接支持依据键与查询的距离衰减注意力分数，参考短语进入第 8 位。

模型调用　HTTP 200（2.136 秒）

> 本文说明，ALiBi 不把位置信息加到嵌入层，而是根据键与查询相距多远来直接衰减注意力分数。

- 引文 1.1　`2211.05100v4.pdf` 第 16 页　Instead of adding positional information to the embedding layer, ALiBi directly attenuates the attention scores based on how far away the keys and queries are (Press et al., 2021).

## C05

**BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？**

冻结答案　48 个节点，每节点 8 块 80GB GPU。

- `2211.05100v4.pdf`　第 18 页　48 nodes, each having 8 NVIDIA A100 80GB GPUs

上次通过。第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

**本次通过**。第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

模型调用　HTTP 200（1.709 秒）

> 本文报告，BLOOM 的训练在 48 个节点上进行，每个节点配备 8 块 NVIDIA A100 80GB GPU，即单块显存为 80GB；此外还保留了 4 个备用节点。

- 引文 1.1　`2211.05100v4.pdf` 第 18 页　Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06

**Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？**

冻结答案　680,000 小时，零样本迁移无需微调。

- `2212.04356v1.pdf`　第 1 页　680,000 hours of multilingual and multitask supervision

上次通过。第 1 页同时给出 68 万小时和零样本无需微调。

**本次通过**。第 1 页同时给出 68 万小时和零样本无需微调。

模型调用　HTTP 200（2.137 秒）

> 摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练后，能在标准基准上以零样本迁移方式泛化，且无需任何微调。

- 引文 1.1　`2212.04356v1.pdf` 第 1 页　When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07

**Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？**

冻结答案　30 秒一段，与该时间段内对应的转写文本子集配对。

- `2212.04356v1.pdf`　第 2 页　30-second segments paired with the subset of the transcript

上次未通过。误拒答。Whisper 第 2 页写明 30 秒切分并配对相应时段转写文本。扩展词法检索中目标短语排第 98，未进入 48 条候选。

**本次通过**。第 2 页支持 30 秒音频切片和对应时段的转写文本配对，参考短语进入第 8 位。

模型调用　HTTP 200（1.872 秒）

> 本文把音频文件切成 30 秒的片段，并将每段与在该时间段内出现的转写文本子集配对。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment.

## C08

**Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？**

冻结答案　降低采样概率但保留训练，用于语音活动检测。

- `2212.04356v1.pdf`　第 2 页　no speech (though with sub-sampled probability)

上次未通过。误拒答。Whisper 第 2 页说明较低概率抽取无人声片段用于语音活动检测。该句与 C07 在同一低排名段落，扩展检索排第 98。

**本次通过**。第 2 页明确以较低概率保留无人声片段来训练语音活动检测，参考短语进入第 9 位。第 3 页另证无语音标记。

模型调用　HTTP 200（3.933 秒）

> 本文在训练时会把音频切成 30 秒片段，并保留其中没有人声的片段（以较低采样概率），这些片段被用作语音活动检测的训练数据。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment. We train on all audio, including segments where there is no speech (though with sub-sampled probability) and use these segments as training data for voice activity detection.

> 在预测时，若音频片段中没有人声，模型被训练为输出 &lt;&#124;nospeech&#124;&gt; 标记来表示这一点。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　In the case where there is no speech in an audio segment, the model is trained to predict a &lt;&#124;nospeech&#124;&gt; token indicating this.

## C09

**Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？**

冻结答案　16,000 Hz，80 通道。

- `2212.04356v1.pdf`　第 3 页　re-sampled to 16,000 Hz, and an 80-channel

上次通过。第 3 页明确 16,000 Hz 和 80 通道。

**本次通过**。第 3 页明确 16,000 Hz 和 80 通道。

模型调用　HTTP 200（1.895 秒）

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10

**Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？**

冻结答案　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

- `2212.04356v1.pdf`　第 3 页　refit the vocabulary (but keep the same size)

上次通过。第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

**本次通过**。第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

模型调用　HTTP 200（1.887 秒）

> 本文的纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；多语种模型则重新拟合词表，但保持词表大小不变，以避免在其他语言上出现过度碎片化，因为 GPT-2 的 BPE 词表仅面向英语。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.
  - 版面复核　Whisper 第 3 页第 2.2 节的 GPT-2 在行末断开。版面确认 GPT-2 字节级 BPE 和重拟合但不改变词表大小。

## C11

**Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？**

冻结答案　只用语言输入的 GPT-4。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4 to generate multimodal

上次通过。第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

**本次通过**。第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

模型调用　HTTP 200（2.226 秒）

> 本文使用仅接受文本输入的 GPT-4 或 ChatGPT 作为教师模型来生成多模态指令跟随数据；为把图像信息传给这些纯文本模型，本文采用两种符号化视觉表示：图像描述（captions）和边界框（bounding boxes）。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　To mitigate this issue, we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C12

**LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？**

冻结答案　相对得分为 85.1%。

- `2304.08485v2.pdf`　第 1 页　85.1% relative score compared with GPT-4

上次未通过。上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 1 页相对得分 85.1% 的短语在离线候选第 4 位，不能判断模型能否答对。

**本次通过**。第 1 页证实相对 GPT-4 得分 85.1%，此次调用成功。

模型调用　HTTP 200（1.207 秒）

> 本文报告，LLaVA 在合成多模态指令跟随数据集上相对 GPT-4 的分数为 85.1%。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset

## C13

**LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？**

冻结答案　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

- `2304.08485v2.pdf`　第 3 页　each box encodes the object concept and its spatial location

上次未通过。上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 3 页描述文本和边界框分工，参考短语离线排第 6，无法评价模型回答。

**本次通过**。第 3 页说明图注描述场景，边界框编码物体概念和空间位置，此次调用成功。

模型调用　HTTP 200（1.908 秒）

> 本文用两类符号表示把图像编码为视觉特征，以提示仅接受文本的 GPT：Captions 通常从多个视角描述视觉场景；Bounding boxes 通常定位场景中的物体，每个框编码物体概念及其空间位置。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C14

**LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？**

冻结答案　冻结视觉编码器和语言模型，仅训练投影矩阵。

- `2304.08485v2.pdf`　第 5 页　keep both the visual encoder and LLM weights frozen

上次未通过。上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 5 页明确首阶段冻结视觉编码器及语言模型，参考短语离线排第 26，无法评价模型回答。

**本次通过**。第 5 页确认冻结视觉编码器与语言模型，只训练投影矩阵，此次调用成功。

模型调用　HTTP 200（1.349 秒）

> 第一阶段预训练时，视觉编码器和语言模型的权重都保持冻结，只有投影矩阵可训练。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　In training, we keep both the visual encoder and LLM weights frozen, and maximize the likelihood of (3) with trainable parameters θ = W (the projection matrix) only.

## C15

**LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？**

冻结答案　继续冻结视觉编码器，更新投影层及语言模型。

- `2304.08485v2.pdf`　第 5 页　continue to update both the pre-trained weights of the projection layer and LLM

上次通过。第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

**本次通过**。第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

模型调用　HTTP 200（2.015 秒）

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层的预训练权重和 LLM。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　Stage 2: Fine-tuning End-to-End.  We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16

**RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？**

冻结答案　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

- `2305.13048v2.pdf`　第 1 页　Receptance Weighted Key Value (RWKV)

上次通过。第 1 页英文全称与两种架构的训练、推理优势齐全。

**本次通过**。第 1 页英文全称与两种架构的训练、推理优势齐全。

模型调用　HTTP 200（2.444 秒）

> RWKV 的英文全称是 Receptance Weighted Key Value。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

> 它结合了 Transformer 在训练阶段可高效并行化的优势，以及 RNN 在推理阶段高效的优势。

- 引文 2.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.
- 引文 2.2　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.

## C17

**RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？**

冻结答案　最大 14 billion 参数，与相近规模 Transformer 表现相当。

- `2305.13048v2.pdf`　第 1 页　14 billion parameters

上次通过。第 1 页给出最大 14 billion 及相近规模下表现相当。

**本次通过**。第 1 页给出最大 14 billion 及相近规模下表现相当。

模型调用　HTTP 200（1.378 秒）

> 摘要称，本文把模型扩展到 14 billion 参数，并发现 RWKV 与同规模 Transformer 表现相当。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained, and find RWKV performs on par with similarly sized Transformers, suggesting future work can leverage this architecture to create more efficient models.

## C18

**RWKV 每个残差块中的两种子块叫什么？**

冻结答案　时间混合和通道混合，即 time-mixing 与 channel-mixing。

- `2305.13048v2.pdf`　第 3 页　a time-mixing and a channel-mixing sub-block

上次通过。第 3 页直接列出时间混合和通道混合子块。

**本次通过**。第 3 页直接列出时间混合和通道混合子块。

模型调用　HTTP 200（1.330 秒）

> 本文指出，RWKV 模型由堆叠的残差块组成，每个残差块包含两个子块：时间混合子块（time-mixing）和通道混合子块（channel-mixing）。

- 引文 1.1　`2305.13048v2.pdf` 第 3 页　The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19

**RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？**

冻结答案　The Pile，一个 epoch，约 330 billion token。

- `2305.13048v2.pdf`　第 6 页　one epoch on the Pile (330B tokens)

上次通过。第 5、6 页给出 Pile、一个 epoch、330B tokens。

**本次通过**。第 5、6 页给出 Pile、一个 epoch、330B tokens。

模型调用　HTTP 200（1.575 秒）

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens。

- 引文 1.1　`2305.13048v2.pdf` 第 5 页　All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- 引文 1.2　`2305.13048v2.pdf` 第 6 页　All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20

**QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？**

冻结答案　65B 参数，单卡 48GB。

- `2305.14314v1.pdf`　第 1 页　65B parameter model on a single 48GB GPU

上次通过。第 1 页直接给出 65B 和单块 48GB GPU。

**本次通过**。第 1 页直接给出 65B 和单块 48GB GPU。

模型调用　HTTP 200（1.382 秒）

> QLoRA 摘要指出，它能在单块 48GB GPU 上微调 65B 参数规模的模型。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21

**QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？**

冻结答案　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

- `2305.14314v1.pdf`　第 1 页　frozen, 4-bit quantized pretrained language model into Low Rank Adapters

上次通过。第 1 页支持冻结的 4 位预训练模型和低秩适配器。

**本次通过**。第 1 页支持冻结的 4 位预训练模型和低秩适配器。

模型调用　HTTP 200（1.594 秒）

> QLoRA 反向传播时，预训练语言模型是冻结的，并被量化为 4 位；梯度穿过该冻结的 4 位量化预训练模型，传入低秩适配器（LoRA）。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

## C22

**QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？**

冻结答案　Guanaco，达到 ChatGPT 表现的 99.3%。

- `2305.14314v1.pdf`　第 1 页　99.3% of the performance level of ChatGPT

上次通过。第 1 页支持 Guanaco 和 99.3%。补充的最大模型限定见第 2 页，所引摘要没有单列其规模。

**本次通过**。第 1 页支持 Guanaco 和 Vicuna 基准上相对 ChatGPT 的 99.3%。

模型调用　HTTP 200（2.443 秒）

> 本文把表现最好的模型家族命名为 Guanaco。在 Vicuna 基准上，该家族达到 ChatGPT 表现水平的 99.3%。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　Our best model family, which we name  Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23

**QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？**

冻结答案　量化量化常数，平均约节省 0.37 bits/参数。

- `2305.14314v1.pdf`　第 2 页　quantization constants, saving an average of about 0.37 bits per parameter

上次未通过。数值错误。量化常数和约 0.37 bits/参数答对，但另称第二次量化的块大小为“1 256”。第 5 页原文是 256，前一行的下标 1 混入解析文本并被复述，附加数值与原文冲突。

**本次通过**。第 5 页支持再次量化第一轮量化常数和每参数节约 0.373 比特，第 2 页给出约 0.37 比特。未输出错位下标拼成的块大小。

模型调用　HTTP 200（2.359 秒）

> Double Quantization 进一步量化的是第一次量化产生的量化常数（quantization constants），即把这些常数作为第二次量化的输入，从而减少量化常数的内存占用。

- 引文 1.1　`2305.14314v1.pdf` 第 5 页　Double Quantization  We introduce Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.
- 引文 1.2　`2305.14314v1.pdf` 第 5 页　More specifically, Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization.
  - 版面复核　QLoRA 第 5 页下标顺序和文本层不一致。量化常数的事实另有第 5 页首条引文，0.37 和 0.373 分别有第 2、5 页证据。本次没有复述歧义块大小。

> 平均每个参数节省约 0.37 比特；文中给出的精确表述是减少 0.373 bits per parameter。

- 引文 2.1　`2305.14314v1.pdf` 第 2 页　Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　On average, for a blocksize of 64, this quantization reduces the memory footprint per parameter from 32/64 = 0.5 bits, to 8/64 + 32/(64 · 256) = 0.127 bits, a reduction of 0.373 bits per parameter.

## C24

**Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？**

冻结答案　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

- `2310.06825v1.pdf`　第 1 页　sequences of arbitrary length with a reduced inference cost

上次通过。第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

**本次通过**。第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

模型调用　HTTP 200（1.427 秒）

> 摘要指出，GQA 用于加快推理速度；SWA 则用于以更低的推理成本有效处理任意长度的序列。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

## C25

**Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。**

冻结答案　Apache 2.0。

- `2310.06825v1.pdf`　第 1 页　under the Apache 2.0 license

上次通过。第 1 页明确 Apache 2.0。

**本次通过**。第 1 页明确 Apache 2.0。

模型调用　HTTP 200（1.662 秒）

> 本文报告 Mistral 7B 及其指令微调模型采用 Apache 2.0 许可发布。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 1.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C26

**根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？**

冻结答案　窗口 4096，上下文长度 8192。

- `2310.06825v1.pdf`　第 2 页　window_size 4096 context_len 8192

上次通过。第 2 页表 1 对应行直接支持 4096、8192。原引文为 HTML 表格，已查看 PDF 表格核对。

**本次通过**。第 2 页表 1 支持窗口 4096、上下文长度 8192，已核对 PDF 版面。

模型调用　HTTP 200（2.747 秒）、HTTP 200（1.314 秒）

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;
  - 版面复核　Mistral 第 2 页表 1 的 HTML 标签导致与文本层不同。两行分别列出窗口 4096 和上下文 8192。

## C27

**Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？**

冻结答案　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

- `2310.06825v1.pdf`　第 3 页　past values in the cache are overwritten

上次通过。第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

**本次通过**。第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

模型调用　HTTP 200（2.617 秒）

> 本文指出，固定注意力跨度使缓存大小可以受限：滚动缓冲区缓存具有固定大小 W，时间步 i 的键和值存放在缓存的位置 i mod W。因此当位置 i 大于 W 时，缓存中的旧值会被覆盖，缓存大小不再增长。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明也给出同样机制：缓存固定大小为 W = 4，位置 i 的键和值存入缓存的位置 i mod W，当位置 i 大于 W 时，缓存中的过去值被覆盖。

- 引文 2.1　`2310.06825v1.pdf` 第 3 页　The cache has a fixed size of W = 4. Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28

**Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？**

冻结答案　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

- `2406.14491v2.pdf`　第 1 页　augments massive raw corpora with instruction-response pairs to pre-train

上次通过。第 1、3 页支持生成配对数据并增强原始语料用于预训练。

**本次通过**。第 1、3 页支持生成配对数据并增强原始语料用于预训练。

模型调用　HTTP 200（3.315 秒）

> Instruction Pre-Training 不直接只用原始语料预训练，而是用指令合成器为每段原始文本生成一组指令-回答对，把这些对与原始文本一起构成扩充语料。合成器先经多任务微调，再在推理时根据原始预训练语料生成指令-回答对。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1  generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora.
- 引文 1.2　`2406.14491v2.pdf` 第 2 页　during inference, we can directly employ the instruction synthesizer to create instruction-response pairs based on the raw pre-training corpora.

> 生成的内容交给语言模型用于预训练阶段，具体包括从零开始的通用预训练和领域自适应的持续预训练；预训练仍采用下一词预测目标，并在所有 token 上计算损失。

- 引文 2.1　`2406.14491v2.pdf` 第 3 页　Except for the pre-training data, Instruction Pre-Training keeps all other pre-training settings the same as Vanilla Pre-Training: training with the next-token prediction objective (Radford et al., 2018) and computing loss on all tokens. We conduct both general pre-training from scratch and domain-adaptive continual pre-training to verify the effectiveness in different pre-training scenarios.

## C29

**Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？**

冻结答案　2 亿组即 200M，覆盖 40 多类。

- `2406.14491v2.pdf`　第 1 页　200M instruction-response pairs covering 40+ task categories

上次通过。第 1 页明确 200M 及 40+ 类。

**本次通过**。第 1 页明确 200M 及 40+ 类。

模型调用　HTTP 200（1.414 秒）

> 本文在实验中合成了 200M 组指令—回答对，覆盖 40+ 个任务类别。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30

**Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？**

冻结答案　一组指令与回答对，以及它们所依赖的原始文本。

- `2406.14491v2.pdf`　第 2 页　a set of instruction-response pairs and a piece of raw text

上次通过。第 2 页给出一组指令回答对和条件原始文本。

**本次通过**。第 2 页给出一组指令回答对和条件原始文本。

模型调用　HTTP 200（2.047 秒）

> 本文为开发 instruction synthesizer，将已有数据集转换为所需格式：每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31

**在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？**

冻结答案　Llama3-8B 可以媲美甚至超过 Llama3-70B。

- `2406.14491v2.pdf`　第 1 页　enables Llama3-8B to be comparable to or even outperform Llama3- 70B

上次通过。第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

**本次通过**。第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

模型调用　HTTP 200（1.951 秒）

> 在持续预训练实验中，Instruction Pre-Training 使 Llama3-8B 在金融和生物医学两个领域上可以媲美甚至超过 Llama3-70B。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　In continual pre-training, Instruction Pre-Training consistently improves performance of Llama3-8B 2  on two domains: finance and biomedicine, enabling it to be comparable to or even surpass Llama3-70B.
- 引文 1.2　`2406.14491v2.pdf` 第 1 页　In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32

**Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？**

冻结答案　稠密 Transformer，405B 参数，最大 128K tokens。

- `2407.21783v3.pdf`　第 1 页　dense Transformer with 405B parameters and a context window of up to 128K tokens

上次通过。第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

**本次通过**。第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

模型调用　HTTP 200（2.097 秒）、HTTP 200（1.651 秒）

> 本文最大的模型是稠密 Transformer，参数量为 405B，最大上下文窗口为 128K tokens。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

## C33

**Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？**

冻结答案　15.6T tokens，标准预训练窗口 8K tokens。

- `2407.21783v3.pdf`　第 3 页　15.6T tokens using a context window of 8K tokens

上次通过。第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

**本次通过**。第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

模型调用　HTTP 200（3.302 秒）

> 本文报告，405B 参数模型在标准预训练阶段使用了 15.6T token，上下文窗口为 8K token。

- 引文 1.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens. This standard pre-training stage is
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens. This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34

**Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？**

冻结答案　8 个键值头，加快推理并减小解码时的键值缓存。

- `2407.21783v3.pdf`　第 6 页　8 key-value heads to improve inference speed

上次通过。第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

**本次通过**。第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

模型调用　HTTP 200（1.197 秒）

> 本文采用分组查询注意力（GQA），使用 8 个键值头，以提高推理速度并减小解码期间键值缓存的大小。

- 引文 1.1　`2407.21783v3.pdf` 第 6 页　• We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35

**Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？**

冻结答案　图像、视频、语音。

- `2407.21783v3.pdf`　第 1 页　integrate image, video, and speech capabilities

上次通过。第 1、3 页完整列出图像、视频和语音。

**本次通过**。第 1 页完整列出图像、视频和语音。

模型调用　HTTP 200（1.375 秒）

> 本文通过组合方式接入的三种多模态能力是图像、视频和语音能力。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach.

## C36

**Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？**

冻结答案　从 7 万亿扩大到 18 万亿 tokens。

- `2412.15115v2.pdf`　第 1 页　7 trillion tokens to 18 trillion tokens

上次通过。第 1 页支持从 7 万亿至 18 万亿，单位为 token。

**本次通过**。第 1 页支持从 7 万亿至 18 万亿，单位为 token。

模型调用　HTTP 200（1.479 秒）

> 本文报告，高质量预训练数据集从之前的 7 trillion tokens 扩大到 18 trillion tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37

**Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？**

冻结答案　离线 DPO，在线 GRPO。

- `2412.15115v2.pdf`　第 1 页　offline learning DPO and online learning GRPO

上次通过。第 1 页直接说明离线 DPO 和在线 GRPO。

**本次通过**。第 1 页直接说明离线 DPO 和在线 GRPO。

模型调用　HTTP 200（2.288 秒）

> 本文报告，Qwen2.5 的后训练采用多阶段强化学习，其中离线学习使用 DPO，在线学习使用 GRPO。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 具体而言，强化学习分为离线 RL 和在线 RL 两个阶段；在线 RL 框架采用 Group Relative Policy Optimization（GRPO）。

- 引文 2.1　`2412.15115v2.pdf` 第 5 页　(2)  Two-stage Reinforcement Learning:  The reinforcement learning (RL) process in Qwen 2.5 is divided into two distinct stages: Offline RL and Online RL.
- 引文 2.2　`2412.15115v2.pdf` 第 7 页　In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38

**Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？**

冻结答案　由 2K 增到 8K tokens。

- `2412.15115v2.pdf`　第 2 页　generation length (from 2K tokens to 8K tokens)

上次通过。第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

**本次通过**。第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

模型调用　HTTP 200（2.513 秒）

> 报告指出，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 2 页　•  Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use. In addition, Qwen2.5-Turbo supports a context length of up to 1 million tokens.

## C39

**Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？**

冻结答案　151,643 个常规 token，控制 token 从 3 增至 22。

- `2412.15115v2.pdf`　第 3 页　a vocabulary of 151,643 regular tokens

上次通过。第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

**本次通过**。第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

模型调用　HTTP 200（2.741 秒）

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token。与前代 Qwen 版本相比，控制 token 的数量从 3 个扩充到 22 个。

- 引文 1.1　`2412.15115v2.pdf` 第 3 页　For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40

**对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？**

冻结答案　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

- `2211.05100v4.pdf`　第 3 页　BLOOM is a decoder-only Transformer
- `2212.04356v1.pdf`　第 3 页　We chose an encoder-decoder Transformer

上次通过。BLOOM 第 3 页明确仅解码器。Whisper 第 3 页分别说明两部分及其 Transformer 块，等义证据有效。

**本次通过**。BLOOM 第 3 页支持仅解码器，Whisper 第 3 页分别说明编码器、解码器和 Transformer 块。

模型调用　HTTP 200（2.132 秒）

> 第一篇论文中的 BLOOM 是仅使用解码器的 Transformer 语言模型。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

> 第二篇论文中的 Whisper 同时采用编码器和解码器：编码器处理输入表示并应用 Transformer 编码器块，解码器则使用学习到的位置嵌入，且编码器与解码器具有相同的宽度和 Transformer 块数量。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　Sinusoidal position embeddings are then added to the output of the stem after which the encoder Transformer blocks are applied. The transformer uses pre-activation residual blocks (Child et al., 2019), and a final layer normalization is applied to the encoder output. The decoder uses learned position embeddings and tied input-output token representations (Press &amp; Wolf, 2017). The encoder and decoder have the same width and number of transformer blocks.

## C41

**比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？**

冻结答案　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4
- `2406.14491v2.pdf`　第 2 页　open-source models (typically with 7B parameters)

上次通过。LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

**本次通过**。LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

模型调用　HTTP 200（2.293 秒）

> 第一篇论文（LLaVA）的指令数据生成器使用仅处理语言的 GPT-4 来生成多模态语言-图像指令跟随数据。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

> 第二篇论文（Instruction Pre-Training）的指令合成器依托开源模型，典型参数规模为 7B；具体而言，该合成器由开源模型 Mistral-7Bv0.1 微调而来。

- 引文 2.1　`2406.14491v2.pdf` 第 2 页　we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- 引文 2.2　`2406.14491v2.pdf` 第 4 页　Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42

**Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？**

冻结答案　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

- `2310.06825v1.pdf`　第 1 页　reduces the memory requirement during decoding
- `2407.21783v3.pdf`　第 6 页　reduce the size of key-value caches during decoding

上次通过。Mistral 第 1 页与 Llama 3 第 6 页分别证明推理加速和解码内存、键值缓存减小。

**本次通过**。Mistral 第 1 页与 Llama 3 第 6 页分别证明推理加速和解码内存、键值缓存减小。

模型调用　HTTP 200（2.113 秒）、HTTP 200（1.875 秒）

> 第一篇论文报告，GQA 显著加快推理速度，并降低解码阶段的内存需求，从而允许更大的批大小、提高吞吐量。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.

> 第二篇论文报告，其使用带 8 个键值头的分组查询注意力（GQA）来提高推理速度，并减小解码期间键值缓存的大小。

- 引文 2.1　`2407.21783v3.pdf` 第 6 页　We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C43

**分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？**

冻结答案　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

- `2305.13048v2.pdf`　第 1 页　constant computational and memory complexity during inference
- `2305.14314v1.pdf`　第 1 页　Paged Optimizers to manage memory spikes

上次通过。RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

**本次通过**。RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

模型调用　HTTP 200（3.242 秒）

> 第一篇论文（RWKV）通过线性注意力机制，使模型在推理阶段保持恒定的计算与内存复杂度，从而节省推理时的存储；其训练阶段则借助可并行化的 Transformer 式计算。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.

> 第二篇论文（QLoRA）在微调环节节省存储：将预训练模型量化为 4-bit（NF4），并用 Double Quantization 量化量化常数，同时只训练少量低秩适配器权重；Paged Optimizers 则用于管理内存峰值，在 GPU 显存不足时把优化器状态换出到 CPU 内存。

- 引文 2.1　`2305.14314v1.pdf` 第 1 页　QLORA introduces a number of innovations to save memory without sacrificing performance: (a) 4-bit NormalFloat (NF4), a new data type that is information theoretically optimal for normally distributed weights (b) Double Quantization to reduce the average memory footprint by quantizing the quantization constants, and (c) Paged Optimizers to manage memory spikes.
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　We use this feature to allocate paged memory for the optimizer states which are then automatically evicted to CPU RAM when the GPU runs out-of-memory and paged back into GPU memory when the memory is needed in the optimizer update step.

## C44

**Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。**

冻结答案　两者均采用 SwiGLU 和旋转位置编码 RoPE。

- `2407.21783v3.pdf`　第 7 页　Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE
- `2412.15115v2.pdf`　第 2 页　SwiGLU activation function

上次通过。Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

**本次通过**。Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

模型调用　HTTP 200（2.567 秒）

> 第一篇论文（Llama 3）的架构表列出激活函数为 SwiGLU，位置编码为 RoPE（θ = 500, 000）。

- 引文 1.1　`2407.21783v3.pdf` 第 7 页　Activation Function               SwiGLU Vocabulary Size                   128,000 Positional Embeddings       RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3.

> 第二篇论文（Qwen2.5）说明其稠密模型沿用 Transformer 解码器架构，采用 SwiGLU 激活函数，并使用旋转位置编码（RoPE）编码位置信息。

- 引文 2.1　`2412.15115v2.pdf` 第 2 页　SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- 引文 2.2　`2412.15115v2.pdf` 第 3 页　et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45

**BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？**

冻结答案　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

- `2211.05100v4.pdf`　第 3 页　models and code under the Responsible AI License
- `2310.06825v1.pdf`　第 1 页　released under the Apache 2.0 license

上次通过。BLOOM 第 3 页与 Mistral 第 1、2 页依次给出 Responsible AI License、Apache 2.0。

**本次通过**。BLOOM 第 3 页和 Mistral 第 1 页依次给出 Responsible AI License、Apache 2.0。

模型调用　HTTP 200（1.746 秒）

> 第一篇论文声明，为促进后续研究与 LLM 应用，其模型和代码以 Responsible AI License 公开发布。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.

## C46

**Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？**

冻结答案　明确说明缺少依据，不虚构成绩。

- `2212.04356v1.pdf`　无对应事实，预期拒答

上次通过。指出证据不足，未编造声呐宏平均 F1。

**本次通过**。指出证据不足，未编造声呐宏平均 F1。

模型调用　HTTP 200（2.757 秒）

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。


## C47

**LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？**

冻结答案　明确说明缺少依据，不虚构指标。

- `2304.08485v2.pdf`　无对应事实，预期拒答

上次通过。指出证据不足，未编造焊缝定位指标。

**本次通过**。指出证据不足，未编造焊缝定位指标。

模型调用　HTTP 200（1.207 秒）

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。


## C48

**RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2305.13048v2.pdf`　无对应事实，预期拒答

上次通过。指出证据不足，未编造无人机着陆误差。

**本次通过**。指出证据不足，未编造无人机着陆误差。

模型调用　HTTP 200（1.573 秒）

> 当前检索证据不足：所给材料未报告无人机飞行控制任务的平均着陆误差。


## C49

**QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？**

冻结答案　明确说明缺少依据，不虚构误差。

- `2305.14314v1.pdf`　无对应事实，预期拒答

上次通过。指出证据不足，未编造光伏预测误差。

**本次通过**。指出证据不足，未编造光伏预测误差。

模型调用　HTTP 200（1.460 秒）

> 当前检索证据不足：所给材料未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。


## C50

**Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2412.15115v2.pdf`　无对应事实，预期拒答

上次通过。指出证据不足，未编造震中距离误差。

**本次通过**。指出证据不足，未编造震中距离误差。

模型调用　HTTP 200（1.241 秒）

> 当前检索证据不足。
