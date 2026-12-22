# 三轮复测逐题记录

页码按 PDF 文件页序计。上次取第一、二轮最近联合复测和第三轮首次盲测。核对过程和计分规则见[验收报告](README.md)。

## B01

**Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？**

冻结答案　同一层神经元的输入，针对单个训练样本。

- `1607.06450v1.pdf`　第 1 页　neurons in a layer on a single training case

候选条数　48

上次通过。同层神经元的输入，按单个样本统计，第 1、2 页直接说明。

**本次通过**。同层神经元的输入，按单个样本统计，第 1、2 页直接说明。

模型调用　HTTP 200（2.624 秒）

> 本文说明，Layer Normalization 用同一层中所有神经元的求和输入来计算归一化所需的均值和方差，且这些统计量是在单个训练样本上计算的；同一层的所有隐藏单元共享同一组归一化项，而不同训练样本各有不同的归一化项。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- 引文 1.2　`1607.06450v1.pdf` 第 2 页　under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

> 因此，它不依赖小批量大小，也不在训练样本之间引入新的依赖；在循环网络中，归一化项只依赖当前时间步该层的求和输入。

- 引文 2.1　`1607.06450v1.pdf` 第 2 页　Unlike batch normalization, layer normaliztion does not impose any constraint on the size of a mini-batch and it can be used in the pure online regime with batch size 1.
- 引文 2.2　`1607.06450v1.pdf` 第 2 页　Unlike batch normalization, the proposed method directly estimates the normalization statistics from the summed inputs to the neurons within a hidden layer so the normalization does not introduce any new dependencies between training cases.
- 引文 2.3　`1607.06450v1.pdf` 第 3 页　Layer normalization does not have such problem because its normalization terms depend only on the summed inputs to a layer at the current time-step.

## B02

**Layer Normalization 在训练和测试阶段采用的计算是否相同？**

冻结答案　训练和测试执行相同计算。

- `1607.06450v1.pdf`　第 1 页　same computation at training and test times

候选条数　48

上次通过。第 1 页直接说明训练和测试使用相同计算。

**本次通过**。第 1 页直接说明训练和测试使用相同计算。

模型调用　HTTP 200（1.625 秒）

> 相同。本文明确指出，与批归一化不同，层归一化在训练和测试阶段执行完全相同的计算。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03

**将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？**

冻结答案　每个时间步单独计算，稳定隐藏状态的动态变化。

- `1607.06450v1.pdf`　第 1 页　normalization statistics separately at each time step

候选条数　48

上次通过。每个时间步分别统计并稳定隐藏状态，见第 1 页。

**本次通过**。每个时间步分别统计并稳定隐藏状态，见第 1 页。

模型调用　HTTP 200（1.566 秒）

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算。论文称，这对循环网络中的隐藏状态动态具有稳定作用。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.

## B04

**与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？**

冻结答案　对采样数据进行多个轮次的小批量更新。

- `1707.06347v2.pdf`　第 1 页　multiple epochs of minibatch updates

候选条数　38

上次通过。第 1 页完整给出多个轮次的小批量更新。

**本次通过**。第 1 页完整给出多个轮次的小批量更新。

模型调用　HTTP 200（1.819 秒）

> 标准策略梯度方法对每个数据样本只做一次梯度更新；PPO 则通过新的目标函数，允许对采样数据做多个 epoch 的小批量更新。具体而言，PPO 在从策略采样数据与对采样数据执行若干轮优化之间交替进行。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05

**PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？**

冻结答案　裁剪概率比的版本。

- `1707.06347v2.pdf`　第 1 页　clipped probability ratios performs best

候选条数　40

上次通过。第 1 页直接说明裁剪概率比的版本表现最佳。

**本次通过**。第 1 页直接说明裁剪概率比的版本表现最佳。

模型调用　HTTP 200（1.751 秒）

> 本文比较了多种 surrogate objective 版本，并报告使用裁剪概率比的版本表现最好。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

## B06

**PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？**

冻结答案　每个任务一百万个时间步。

- `1707.06347v2.pdf`　第 6 页　one million timesteps of training on each one

候选条数　38

上次通过。第 6 页给出每个 MuJoCo 任务一百万个时间步。

**本次通过**。第 6 页给出每个 MuJoCo 任务一百万个时间步。

模型调用　HTTP 200（1.719 秒）、HTTP 200（1.327 秒）、HTTP 200（1.275 秒）

> 本文在 OpenAI Gym 中由 MuJoCo 物理引擎实现的模拟机器人任务上，每个任务训练一百万个时间步。

- 引文 1.1　`1707.06347v2.pdf` 第 6 页　Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07

**ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？**

冻结答案　400 块 GPU，15 Petaflops。

- `1910.02054v3.pdf`　第 1 页　400 GPUs, achieving throughput of 15 Petaflops

候选条数　48

上次通过。摘要同时支持 400 块 GPU 与 15 Petaflops。

**本次通过**。摘要同时支持 400 块 GPU 与 15 Petaflops。

模型调用　HTTP 200（1.303 秒）

> ZeRO 摘要报告，其在 400 块 GPU 上训练超过 100B 参数的大模型，并达到 15 Petaflops 的吞吐量。

- 引文 1.1　`1910.02054v3.pdf` 第 1 页　We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08

**ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？**

冻结答案　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

- `1910.02054v3.pdf`　第 2 页　4x memory reduction, same communication volume as DP

候选条数　48

上次通过。第 2 页明确 4 倍缩减、通信量相同，第 13 页印证。

**本次通过**。第 2 页明确 4 倍缩减、通信量相同，第 13 页印证。

模型调用　HTTP 200（1.286 秒）

> ZeRO-DP 仅对优化器状态分区（P os）时，相比普通 DP 最多可节省 4x 内存，且通信量与普通 DP 相同。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- 引文 1.2　`1910.02054v3.pdf` 第 13 页　i) ZeRO-DP incurs no additional communication using P os  and P g , while enabling up to 8x memory reduction

## B09

**ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？**

冻结答案　内存缩减 64 倍，通信量增加 50%。

- `1910.02054v3.pdf`　第 2 页　64x memory reduction

候选条数　48

上次通过。第 2 页直接给出 64 倍缩减和通信量增加 50%。第 11 页补充算例。

**本次通过**。第 2 页支持 64 倍缩减、通信量增加 50%。第 10、11 页分别印证分阶段算例，已复核版面。

模型调用　HTTP 200（4.577 秒）

> 在梯度和优化器状态之外再对参数分区（即三阶段全部启用）时，论文以 64 块 GPU 为例指出：内存缩减可达 64x，而通信量仅增加 50%。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　For example, splitting across 64 GPUs (N d  = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.

> 同一例子中，7.5B 参数模型在 64 路数据并行下，仅分区优化器状态时需 31.4GB，再分区梯度后降至 16.6GB，三阶段全部启用后模型状态内存仅需 1.9GB，而标准数据并行需 120GB。

- 引文 2.1　`1910.02054v3.pdf` 第 10 页　a Nd 7.5 B parameter model requires 31.4GB of memory using P os  with 64-way DP (N d  = 64), while requiring 120 GB with standard DP.
  - 版面复核　第 10 页 5.1 节分母下标挤入正文。核对 7.5B 模型的 64 路、31.4 GB 和 120 GB。
- 引文 2.2　`1910.02054v3.pdf` 第 10 页　a 7.5 B Nd parameter model requires only 16.6 GB of memory using P os + g  with 64-way DP (N d  = 64),
  - 版面复核　第 10 页 5.2 节公式分母下标错序。原文支持 64 路及 16.6 GB。
- 引文 2.3　`1910.02054v3.pdf` 第 11 页　a 7.5 B parameter Nd model requires 1.9 GB of model-state memory using P os + p + g  with 64-way DP (N d  = 64), while requiring 120 GB with standard DP.
  - 版面复核　第 11 页 5.3 节分母下标错序。核实 64 路、1.9 GB 和 120 GB。

## B10

**ViT 如何将一张图像转换为 Transformer 的输入序列？**

冻结答案　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

- `2010.11929v2.pdf`　第 1 页　sequence of linear embeddings of these patches

候选条数　48

上次通过。第 1、3 页给出切分图块、线性嵌入和序列输入。

**本次通过**。第 3 页说明图像切块、展平、线性嵌入和序列输入，同时支持分类标记和位置信息。

模型调用　HTTP 200（2.376 秒）

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到一维的嵌入序列；该序列的长度等于图像块数量，随后作为标准 Transformer 编码器的输入。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2  is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.
- 引文 1.2　`2010.11929v2.pdf` 第 3 页　We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder.

> 为保留位置信息，本文在图像块嵌入上加入可学习的 1D 位置嵌入；分类时还在序列前加入一个可学习的分类标记，其编码器输出用作图像表示。

- 引文 2.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.
- 引文 2.2　`2010.11929v2.pdf` 第 3 页　Similar to BERT’s [class] token, we prepend a learnable embedding to the sequence of embedded patches (z0 0 = xclass), whose state at the output of the Transformer encoder (zL) serves as the 0 image representation y (Eq. 4).
  - 版面复核　第 3 页 3.1 节上标错位，版面支持加在序列前部的可学习分类标记。

## B11

**ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？**

冻结答案　采用可学习的一维位置嵌入。

- `2010.11929v2.pdf`　第 3 页　learnable 1D position embeddings

候选条数　48

上次通过。第 3 页明确标准的一维可学习位置嵌入，同时区分了消融设置。

**本次通过**。第 3 页给出标准可学习一维位置嵌入，第 8 页补充其编码图像内距离。

模型调用　HTTP 200（2.402 秒）

> 本文默认使用标准的可学习一维位置嵌入，将其加到 patch 嵌入上以保留位置信息；作者表示未观察到更复杂的二维感知位置嵌入带来显著性能提升。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 这些嵌入是可学习的：文中明确称其为 learned position embedding，并指出模型会学习用位置嵌入的相似性编码图像内距离。

- 引文 2.1　`2010.11929v2.pdf` 第 8 页　After the projection, a learned position embedding is added to the patch representations. Figure 7 (center) shows that the model learns to encode distance within the image in the similarity of position embeddings, i.e. closer patches tend to have more similar position embeddings.

## B12

**ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？**

冻结答案　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

- `2010.11929v2.pdf`　第 4 页　18k classes and 303M high-resolution images

候选条数　48

上次通过。第 4 页同时给出 18k 类及 303M 张高分辨率图片。

**本次通过**。第 4 页同时给出 18k 类及 303M 张高分辨率图片。

模型调用　HTTP 200（2.265 秒）

> 本文在介绍预训练数据集时指出，JFT 有 18k 个类别和 303M 张高分辨率图片。

- 引文 1.1　`2010.11929v2.pdf` 第 4 页　and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13

**Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？**

冻结答案　只到一个专家，减少路由计算。

- `2101.03961v3.pdf`　第 6 页　only a single expert

候选条数　47

上次通过。第 6 页的原句支持单专家和降低路由计算。

**本次通过**。第 6 页的原句支持单专家和降低路由计算。

模型调用　HTTP 200（2.687 秒）

> 本文的简化路由策略是每个 token 只路由到一个专家（k = 1），作者称这种策略为 Switch 层。作者报告该简化在保持模型质量的同时减少了路由计算，并表现更好。

- 引文 1.1　`2101.03961v3.pdf` 第 6 页　Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.

> 作者进一步指出，Switch 层的收益包括：由于每个 token 只路由到一个专家，路由计算减少；每个专家的批大小（专家容量）至少可以减半；路由实现被简化，通信成本也降低。

- 引文 2.1　`2101.03961v3.pdf` 第 6 页　The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert. (2) The batch size (expert capacity) of each expert can be at least halved since each token is only being routed to a single expert. 3  (3) The routing implementation is simplified and communication costs are reduced.

## B14

**Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？**

冻结答案　最高 7 倍。

- `2101.03961v3.pdf`　第 1 页　up to 7x increases in pre-training speed

候选条数　48

上次通过。第 1 页明确在同等计算资源下最高加速 7 倍。

**本次通过**。第 1 页给出同等计算资源下预训练最高加速 7 倍，第 13、14 页提供具体模型比较。

模型调用　HTTP 200（2.645 秒）

> 在相同计算资源下，本文基于 T5-Base 和 T5-Large 设计的模型最高可将预训练速度提高 7 倍。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

> 具体而言，64 专家的 Switch-Base 模型达到与 T5-Base 相近困惑度所需的时间约为后者的七分之一；在墙钟时间上，Switch-Base 相对 T5-Large 取得 2.5 倍加速。

- 引文 2.1　`2101.03961v3.pdf` 第 13 页　In this setting, our Switch-Base 64 expert model trains in one-seventh the time that it would take the T5-Base to get similar perplexity.
- 引文 2.2　`2101.03961v3.pdf` 第 14 页　Right Plot: As before, on a wall-clock basis, we find that Switch-Base is still faster, and yields a 2.5x speedup over T5-Large.

## B15

**Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？**

冻结答案　复杂性、通信成本、训练不稳定。

- `2101.03961v3.pdf`　第 1 页　complexity, communication costs, and training instability

候选条数　48

上次通过。摘要给出复杂性、通信成本与训练不稳定。

**本次通过**。摘要给出复杂性、通信成本与训练不稳定。

模型调用　HTTP 200（1.811 秒）

> 本文摘要指出，尽管 MoE 已有若干显著成功，其广泛应用仍受三个问题阻碍：复杂性、通信成本和训练不稳定性。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16

**InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？**

冻结答案　1.3B 的 InstructGPT，在作者的提示分布上。

- `2203.02155v1.pdf`　第 1 页　on our prompt distribution, outputs from the 1.3B

候选条数　48

上次通过。第 1、2 页给出 1.3B 相对 175B 的偏好及作者 API 提示分布。

**本次通过**。第 1、2 页给出 1.3B 相对 175B 的偏好及作者 API 提示分布。

模型调用　HTTP 200（2.041 秒）

> 本文报告，在作者所用提示分布上的人工评估中，1.3B 参数的 InstructGPT 输出比 175B GPT-3 的输出更受偏好，尽管参数量少 100 倍。

- 引文 1.1　`2203.02155v1.pdf` 第 1 页　In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.

> 该评估使用的是 API 提示分布；图 1 的说明指出，评估基于 API 提示分布，并称 1.3B PPO-ptx 模型的输出比 175B GPT-3 的输出更受偏好。

- 引文 2.1　`2203.02155v1.pdf` 第 2 页　Figure 1: Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17

**InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？**

冻结答案　约 40 人，根据筛选测试表现选择。

- `2203.02155v1.pdf`　第 2 页　40 contractors to label our data

候选条数　48

上次通过。第 2、19 页支持约 40 人以及筛选测试表现。

**本次通过**。第 2、19 页支持约 40 人以及筛选测试表现。

模型调用　HTTP 200（2.879 秒）

> 本文最初招募了 40 名承包人员来标注数据，选拔依据是他们在筛选测试中的表现。

- 引文 1.1　`2203.02155v1.pdf` 第 2 页　We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，招聘约 40 名承包人员时，筛选测试用于判断他们识别和回应敏感提示的能力，并参考他们在详细说明的标注任务上与研究人员的一致率。

- 引文 2.1　`2203.02155v1.pdf` 第 19 页　We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18

**InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？**

冻结答案　近端策略优化（PPO）。

- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　48

上次通过。第 3、6 页直接支持按奖励模型进行 PPO。

**本次通过**。第 3、6 页直接支持按奖励模型进行 PPO。

模型调用　HTTP 200（2.080 秒）

> 本文在奖励模型上执行强化学习时使用近端策略优化（PPO）算法：将奖励模型的输出作为标量奖励，用 PPO 微调监督策略以优化该奖励。

- 引文 1.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 1.2　`2203.02155v1.pdf` 第 3 页　(3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19

**标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？**

冻结答案　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

- `2205.14135v2.pdf`　第 1 页　exact attention algorithm that uses tiling

候选条数　48

上次通过。第 1 页明确精确注意力、分块及 HBM 与片上 SRAM 之间的读写。

**本次通过**。第 1 页明确精确注意力、分块及 HBM 与片上 SRAM 之间的读写。

模型调用　HTTP 200（2.078 秒）

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文明确称其为“IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体而言，它避免把注意力矩阵读写到 HBM：通过分块并多次遍历输入块来增量完成 softmax 归约，同时保存前向的 softmax 归一化因子，以便反向传播时在片上快速重算注意力，而不必从 HBM 读取中间注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　We propose FlashAttention, a new attention algorithm that computes exact attention with far fewer memory accesses. Our main goal is to avoid reading and writing the attention matrix to and from HBM.
- 引文 2.2　`2205.14135v2.pdf` 第 2 页　(i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20

**FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？**

冻结答案　加速 15%，序列长度 512。

- `2205.14135v2.pdf`　第 1 页　15% end-to-end wall-clock speedup on BERT-large

候选条数　48

上次通过。第 1 页给出 BERT-large 加速 15%，序列长度 512。

**本次通过**。第 1 页给出 BERT-large 加速 15%，序列长度 512。

模型调用　HTTP 200（1.955 秒）

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21

**FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？**

冻结答案　64K，63.1%。

- `2205.14135v2.pdf`　第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

候选条数　48

上次未通过。序列长 64K 正确，回答写成 63.1，漏了百分号。只引用第 9 页的裸数，未选用第 1 页带 63.1% 的原文，未触发引文内单位冲突检查。

**本次不完整**。序列长 64K 正确，回答写成 63.1，漏了百分号。只引用第 9 页的裸数，未选用第 1 页带 63.1% 的原文，未触发引文内单位冲突检查。

模型调用　HTTP 200（1.432 秒）

> 本文报告，在 Path-256 上，块稀疏 FlashAttention 将 Transformer 扩展到序列长度 64K，并取得 63.1 的准确率。

- 引文 1.1　`2205.14135v2.pdf` 第 9 页　Additionally, block-sparse FlashAttention enables the Transformers to scale to sequence length 64K, achieving 63.1 accuracy 4  on Path-256.

## B22

**Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？**

冻结答案　小模型不具备、较大模型具备的能力。

- `2206.07682v2.pdf`　第 1 页　not present in smaller models but is present in larger models

候选条数　48

上次通过。第 2 页直接定义小模型不具备而大模型具备。

**本次通过**。第 2 页直接定义小模型不具备而大模型具备。

模型调用　HTTP 200（2.104 秒）、HTTP 200（1.716 秒）、HTTP 200（1.507 秒）

> 本文把涌现能力定义为：小规模模型中不存在、但在大规模模型中存在的能力，因此不能仅通过外推小规模模型的性能改进来预测。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　Specifically, we define emergent abilities of large language models as abilities that are not present in smaller-scale models but are present in large-scale models; thus they cannot be predicted by simply extrapolating the performance improvements on smaller-scale models (§2).
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　An ability is emergent if it is not present in smaller models but is present in larger models.

> 从缩放曲线看，这类能力表现为：在达到某个规模临界阈值之前性能接近随机，超过阈值后性能显著高于随机。

- 引文 2.1　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

## B23

**作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？**

冻结答案　临界点前接近随机，之后显著超过随机水平。

- `2206.07682v2.pdf`　第 2 页　certain critical threshold of scale is reached

候选条数　48

上次通过。第 2、3 页支持临界点前接近随机，之后显著高于随机。

**本次通过**。第 2、3 页支持临界点前接近随机，之后显著高于随机。

模型调用　HTTP 200（1.637 秒）

> 本文把涌现能力定义为小模型不具备、大模型具备的能力，并指出这类能力无法仅靠外推小模型表现来预测。作者描述，在规模曲线上，涌现能力在达到某一规模临界点之前表现接近随机水平，越过该临界点后则提升到明显高于随机水平。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

> 作者还以少样本提示为例说明：模型在某一规模之前表现为随机水平，之后表现提升到远高于随机水平。

- 引文 2.1　`2206.07682v2.pdf` 第 3 页　The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.

## B24

**Emergent Abilities 论文把所综述的提示方法分为哪两类场景？**

冻结答案　少样本提示和增强提示策略。

- `2206.07682v2.pdf`　第 2 页　few-shot prompting (§3) and augmented prompting strategies

候选条数　48

上次通过。第 2 页列出少样本提示及增强提示策略。

**本次通过**。第 2 页列出少样本提示及增强提示策略。

模型调用　HTTP 200（1.111 秒）

> 本文把所综述的涌现能力分为两类场景：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25

**GLM-130B 的双语具体是哪两种语言？参数规模是多少？**

冻结答案　英语和中文，1300 亿（130B）参数。

- `2210.02414v2.pdf`　第 1 页　bilingual (English and Chinese) pre-trained language model with 130 billion parameters

候选条数　48

上次通过。摘要确认中英双语和 130 billion 参数。

**本次通过**。摘要确认中英双语和 130 billion 参数。

模型调用　HTTP 200（1.562 秒）

> 本文介绍的双语模型 GLM-130B 使用英语和中文两种语言，参数规模为 130 billion。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26

**GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？**

冻结答案　96 个节点，每节点 8 块 40 GB GPU。

- `2210.02414v2.pdf`　第 2 页　96 NVIDIA DGX-A100 (8×40G) GPU nodes

候选条数　48

上次通过。第 2、4 页支持 96 个节点和每节点 8 块 40G GPU。

**本次通过**。第 2、4 页支持 96 个节点和每节点 8 块 40G GPU。

模型调用　HTTP 200（1.697 秒）

> 本文介绍的预训练集群包含 96 个 NVIDIA DGX-A100 节点，每个节点配置 8 块 40G 的 A100 GPU。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- 引文 1.2　`2210.02414v2.pdf` 第 4 页　GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers with a 60-day access.

## B27

**GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？**

冻结答案　损失尖峰和训练发散。

- `2210.02414v2.pdf`　第 1 页　loss spikes and divergence

候选条数　48

上次通过。摘要直接给出损失尖峰和发散。

**本次通过**。摘要直接给出损失尖峰和发散。

模型调用　HTTP 200（1.441 秒）

> 本文摘要指出，预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰（loss spikes）和发散（divergence）这两类问题。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28

**DPO 用哪一类简单损失求解标准 RLHF 问题？**

冻结答案　简单的分类损失。

- `2305.18290v3.pdf`　第 1 页　simple classification loss

候选条数　48

上次通过。第 1、2 页直接说明简单分类损失。

**本次通过**。第 1、2 页直接说明简单分类损失。

模型调用　HTTP 200（2.185 秒）

> 本文指出，DPO 通过奖励模型的重新参数化，使标准 RLHF 问题只需一个简单的分类损失即可求解；更具体地说，DPO 使用简单的二元交叉熵目标直接优化策略。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　In this paper we introduce a new parameterization of the reward model in RLHF that enables extraction of the corresponding optimal policy in closed form, allowing us to solve the standard RLHF problem with only a simple classification loss.
- 引文 1.2　`2305.18290v3.pdf` 第 2 页　Given a dataset of human preferences over model responses, DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.

## B29

**按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？**

冻结答案　不需要在微调过程中从语言模型采样。

- `2305.18290v3.pdf`　第 1 页　eliminating the need for sampling from the LM during fine-tuning

候选条数　48

上次通过。摘要明确微调阶段不需要从语言模型采样。

**本次通过**。摘要明确微调阶段不需要从语言模型采样。

模型调用　HTTP 200（1.487 秒）

> 不需要。摘要指出，DPO 在微调过程中消除了从语言模型采样的需要。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30

**在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？**

冻结答案　DPO 的情感控制能力优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf`　第 1 页　DPO exceeds PPO-based RLHF in ability to control sentiment

候选条数　48

上次通过。第 1 页直接对照 DPO 与基于 PPO 的 RLHF，情感控制更好。

**本次通过**。第 1 页直接对照 DPO 与基于 PPO 的 RLHF，情感控制更好。

模型调用　HTTP 200（1.886 秒）

> 本文的实验结论是：在控制生成文本情感的能力上，DPO 优于基于 PPO 的 RLHF。作者在摘要中明确指出，DPO 微调在控制生成文本情感方面超过了基于 PPO 的 RLHF，同时在摘要和对话任务上达到或超过响应质量，且实现和训练明显更简单。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在情感生成的具体实验中，作者报告 DPO 在所有 KL 值下都取得最高的期望奖励，其奖励与 KL 的权衡严格优于 PPO，即使 PPO 能访问真实奖励也是如此。

- 引文 2.1　`2305.18290v3.pdf` 第 7 页　DPO provides the highest expected reward for all KL values, demonstrating the quality of the optimization.
- 引文 2.2　`2305.18290v3.pdf` 第 9 页　DPO’s reward/KL tradeoff strictly dominates PPO.
- 引文 2.3　`2305.18290v3.pdf` 第 9 页　even when PPO can access ground truth rewards (PPO-GT).

## B31

**Llama 2 摘要中发布的模型参数规模上下限分别是多少？**

冻结答案　下限 7B，上限 70B。

- `2307.09288v2.pdf`　第 1 页　from 7 billion to 70 billion parameters

候选条数　48

上次通过。第 1 页支持 7 billion 至 70 billion 参数。

**本次通过**。第 1 页支持 7 billion 至 70 billion 参数。

模型调用　HTTP 200（1.461 秒）

> Llama 2 摘要指出，该系列预训练与微调大语言模型的参数规模范围为 7 billion 至 70 billion parameters，即下限 7 billion、上限 70 billion。

- 引文 1.1　`2307.09288v2.pdf` 第 1 页　In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32

**Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？**

冻结答案　2 万亿 token，在性能和成本之间取得较好权衡。

- `2307.09288v2.pdf`　第 5 页　2 trillion tokens of data as this provides a good performance

候选条数　48

上次未通过。3 次调用后数值 0 无法回溯到所引原文，未发布答案。第 5 页有总量及性能成本权衡的参考句。未保留无效草稿，无法确认 0 的出处。

**本次未通过校验**。3 次调用后数值 0 无法回溯到所引原文，未发布答案。第 5 页有总量及性能成本权衡的参考句。未保留无效草稿，无法确认 0 的出处。

模型调用　HTTP 200（1.294 秒）、HTTP 200（1.540 秒）、HTTP 200（1.702 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：0；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B33

**相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？**

冻结答案　上下文长度翻倍，使用分组查询注意力（GQA）。

- `2307.09288v2.pdf`　第 5 页　doubled the context length, and used grouped-query attention

候选条数　48

上次未通过。3 次调用后数值 1 无法回溯到所引原文，未发布答案。第 5 页有上下文翻倍及 GQA 的参考句。不能据此断定是型号触发。

**本次未通过校验**。3 次调用后数值 1 无法回溯到所引原文，未发布答案。第 5 页有上下文翻倍及 GQA 的参考句。不能据此断定是型号触发。

模型调用　HTTP 200（1.874 秒）、HTTP 200（2.198 秒）、HTTP 200（1.875 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## B34

**DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？**

冻结答案　总计 671B，每个 token 激活 37B。

- `2412.19437v1.pdf`　第 1 页　671B total parameters with 37B activated for each token

候选条数　48

上次通过。摘要区分 671B 总参数和 37B 每 token 激活量。

**本次通过**。摘要区分 671B 总参数和 37B 每 token 激活量。

模型调用　HTTP 200（1.320 秒）

> DeepSeek-V3 的 MoE 总参数量为 671B，每个 token 激活的参数量为 37B。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　We present DeepSeek-V3, a strong Mixture-of-Experts (MoE) language model with 671B total parameters with 37B activated for each token.

## B35

**DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？**

冻结答案　2.788M，即 278.8 万 H800 GPU 小时。

- `2412.19437v1.pdf`　第 1 页　2.788M H800 GPU hours for its full training

候选条数　45

上次通过。摘要明确 2.788M H800 GPU 小时。

**本次通过**。摘要明确 2.788M H800 GPU 小时。

模型调用　HTTP 200（1.541 秒）

> 摘要报告，DeepSeek-V3 完整训练仅需 2.788M H800 GPU 小时。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36

**DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？**

冻结答案　没有不可恢复的损失尖峰，也未执行回滚。

- `2412.19437v1.pdf`　第 1 页　did not experience any irrecoverable loss spikes or perform any rollbacks

候选条数　46

上次通过。摘要支持没有不可恢复的损失尖峰且未回滚。

**本次通过**。摘要支持没有不可恢复的损失尖峰且未回滚。

模型调用　HTTP 200（1.907 秒）

> 没有。本文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37

**DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？**

冻结答案　可读性差、语言混杂。

- `2501.12948v2.pdf`　第 2 页　poor readability and language mixing

候选条数　47

上次通过。第 2 页给出可读性差和语言混用。

**本次通过**。第 2 页给出可读性差和语言混用。

模型调用　HTTP 200（1.577 秒）

> 本文指出，DeepSeek-R1-Zero 的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），有时会在同一条思维链回答中混用英语和中文。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.

## B38

**DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。**

冻结答案　Group Relative Policy Optimization（GRPO）。

- `2501.12948v2.pdf`　第 2 页　Group Relative Policy Optimization (GRPO)

候选条数　48

上次通过。第 2 页给出完整名称及 GRPO。

**本次通过**。第 2 页给出完整名称及 GRPO。

模型调用　HTTP 200（1.348 秒）

> 本文为提高大规模强化学习效率，采用组相对策略优化算法，英文全称为 Group Relative Policy Optimization，缩写为 GRPO。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).

## B39

**DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？**

冻结答案　数千条，展示对话式、符合人类偏好的思考过程。

- `2501.12948v2.pdf`　第 6 页　thousands of cold-start data

候选条数　48

上次通过。第 6 页给出数千条、对话式和人类对齐。

**本次通过**。第 6 页给出数千条、对话式和人类对齐。

模型调用　HTTP 200（2.242 秒）

> 本文在初始阶段收集了数千条冷启动数据，这些数据展示出对话式、与人类对齐的思考过程。

- 引文 1.1　`2501.12948v2.pdf` 第 6 页　In the initial stage, we collect thousands of cold-start data that exhibits a conversational, human-aligned thinking process.

> 在冷启动数据创建中，作者偏好从理解问题开始、随后进行包含反思与验证的详细推理的思考过程，并采用第一人称视角；同时强调保持语言一致性。

- 引文 2.1　`2501.12948v2.pdf` 第 20 页　In cold start data creation, we prefer the thinking process that begins with comprehending the problem, followed by detailed reasoning that incorporates reflection and verification. The language employed throughout the thinking process is presented in the first-person perspective. Additionally, maintaining language consistency is crucial for an optimal user experience.

## B40

**对照 PPO 和 InstructGPT 两篇论文，前者采样与优化哪两步交替进行，后者把 PPO 用于哪一阶段？**

冻结答案　PPO 交替与环境交互采样和优化代理目标；InstructGPT 在奖励模型上做强化学习。

- `1707.06347v2.pdf`　第 1 页　sampling data through interaction with the environment
- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　80

上次通过。PPO 第 1 页给出采样与优化代理目标，InstructGPT 第 3、6 页给出第三步对奖励模型执行 PPO。

**本次通过**。PPO 第 1 页给出采样与优化代理目标，InstructGPT 第 3、6 页给出第三步对奖励模型执行 PPO。

模型调用　HTTP 200（2.150 秒）

> 第一篇论文（PPO）指出，其方法在“通过与环境交互采样数据”和“用随机梯度上升优化代理目标函数”之间交替进行；具体到策略优化，作者表述为在从策略采样数据与对采样数据执行若干轮优化之间交替。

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

候选条数　96

上次通过。第一篇第 1、10 页支持 bfloat16，第二篇第 1 页支持无需后训练的 INT4。

**本次通过**。第一篇第 1、10 页支持 bfloat16，第二篇第 1 页支持无需后训练的 INT4。

模型调用　HTTP 200（2.451 秒）

> 第一篇论文指出，Switch Transformer 可使用低精度 bfloat16 格式训练；其局部路由运算转为 float32，其余部分保留 bfloat16 精度以稳定训练。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　Our proposed training techniques mitigate the instabilities, and we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats.
- 引文 1.2　`2101.03961v3.pdf` 第 10 页　We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，且几乎没有性能损失。

- 引文 2.1　`2210.02414v2.pdf` 第 1 页　Finally, we leverage a unique scaling property of GLM-130B to reach INT4 quantization without post training, with almost no performance loss
- 引文 2.2　`2210.02414v2.pdf` 第 7 页　Excitingly, we manage to reach the INT4 weight quantization for GLM-130B while existing successes have thus far only come to the INT8.

## B42

**ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。**

冻结答案　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

- `1910.02054v3.pdf`　第 1 页　ZeRO eliminates memory redundancies
- `2205.14135v2.pdf`　第 1 页　GPU high bandwidth memory (HBM) and GPU on-chip SRAM

候选条数　96

上次通过。第 2 页交代并行冗余，另一篇第 1、2 页交代分块和 HBM 与 SRAM 之间的数据搬运。

**本次通过**。第 2 页交代并行冗余，另一篇第 1、2 页交代分块和 HBM 与 SRAM 之间的数据搬运。

模型调用　HTTP 200（2.291 秒）

> 第一篇论文的 ZeRO 主要针对并行训练中的内存冗余：数据并行会在各进程间复制完整模型状态，造成冗余内存消耗，而模型并行虽能切分状态却带来细粒度计算和昂贵通信。ZeRO-DP 通过切分而非复制模型状态来消除这些冗余，同时保留数据并行的计算与通信效率。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　More specifically, DP replicates the entire model states across all data parallel process resulting in redundant memory consumption; while MP partition these states to obtain high memory efficiency, but often result in too finegrained computation and expensive communication that is less scaling efficient.
- 引文 1.2　`1910.02054v3.pdf` 第 2 页　ZeRO-DP removes the memory state redundancies across data-parallel processes by partitioning the model states instead of replicating them, and it retains the compute/communication efficiency by retaining the computational granularity and communication volume of DP using a dynamic communication schedule during training.

> 第二篇论文的 FlashAttention 处理的是注意力计算中的数据搬运瓶颈：标准注意力需要把大型中间注意力矩阵反复读写到 GPU 高带宽内存（HBM），而 FlashAttention 采用分块（tiling）减少 HBM 与片上 SRAM 之间的读写次数，并避免在 HBM 上物化大型注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.
- 引文 2.2　`2205.14135v2.pdf` 第 2 页　We propose FlashAttention, a new attention algorithm that computes exact attention with far fewer memory accesses. Our main goal is to avoid reading and writing the attention matrix to and from HBM.

## B43

**DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？**

冻结答案　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

- `2305.18290v3.pdf`　第 1 页　summarization and single-turn dialogue
- `2307.09288v2.pdf`　第 1 页　optimized for dialogue use cases

候选条数　96

上次通过。两篇的摘要分别明确支持两类任务的相对结果和对话场景。

**本次通过**。两篇的摘要分别明确支持两类任务的相对结果和对话场景。

模型调用　HTTP 200（2.153 秒）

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

上次通过。第一篇第 2 页支持 400 billion 量级，第二篇第 22 页明确 14.8T。

**本次通过**。第一篇第 2 页支持 400 billion 量级，第二篇第 22 页明确 14.8T。

模型调用　HTTP 200（2.151 秒）

> 第一篇论文报告，GLM-130B 在预训练中使用了 400 billion tokens。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　Specifically, GLM-130B is a bilingual (English and Chinese) bidirectional dense model with 130 billion parameters, pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.

> 第二篇论文报告，DeepSeek-V3 的预训练语料包含 14.8T tokens。

- 引文 2.1　`2412.19437v1.pdf` 第 22 页　Finally, the training corpus for DeepSeek-V3 consists of 14.8T high-quality and diverse tokens in our tokenizer.

## B45

**比较 DeepSeek-R1-Zero 和 InstructGPT 在训练起点上是否使用监督微调，各自怎么做？**

冻结答案　R1-Zero 采用纯强化学习，未进行监督微调；InstructGPT 先用标注者示范进行有监督微调。

- `2501.12948v2.pdf`　第 2 页　without supervised fine-tuning
- `2203.02155v1.pdf`　第 1 页　fine-tune GPT-3 using supervised learning

候选条数　95

上次通过。第一篇第 2 页明确跳过监督微调，第二篇第 1 页直接说明先以标注者示范监督微调，再用反馈强化学习。

**本次通过**。第一篇第 2 页明确跳过监督微调，第二篇第 1 页直接说明先以标注者示范监督微调，再用反馈强化学习。

模型调用　HTTP 200（2.481 秒）

> 第一篇论文中，DeepSeek-R1-Zero 在强化学习训练前跳过了常规的监督微调阶段，仅依靠强化学习训练；作者认为人类定义的推理模式可能限制模型探索，而无约束的强化学习更能激发新的推理能力。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training. This design choice stems from our hypothesis that human-defined reasoning patterns may limit model exploration, whereas unrestricted RL training can better incentivize the emergence of novel reasoning capabilities in LLMs.
- 引文 1.2　`2501.12948v2.pdf` 第 2 页　We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning.

> 第二篇论文中，InstructGPT 则先使用监督学习进行微调：作者收集标注者示范数据，用监督学习微调 GPT-3，随后再收集模型输出的排序数据，用基于人类反馈的强化学习进一步微调该监督模型。

- 引文 2.1　`2203.02155v1.pdf` 第 1 页　Starting with a set of labeler-written prompts and prompts submitted through the OpenAI API, we collect a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning. We then collect a dataset of rankings of model outputs, which we use to further fine-tune this supervised model using reinforcement learning from human feedback. We call the resulting models InstructGPT.

## B46

**ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2010.11929v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少病变分割 Dice 证据，未编造数据。

**本次通过**。明确缺少病变分割 Dice 证据，未编造数据。

模型调用　HTTP 200（1.474 秒）

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。


## B47

**FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？**

冻结答案　明确说明证据不足，不编造结果。

- `2205.14135v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少手表推理耗电量，未编造数值。

**本次通过**。明确缺少手表推理耗电量，未编造数值。

模型调用　HTTP 200（1.121 秒）

> 当前检索证据不足：所给证据未报告智能手表端部署的单次推理耗电量。


## B48

**Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2307.09288v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。缺少冰岛语法庭转写词错误率，明确拒答。

**本次通过**。缺少冰岛语法庭转写词错误率，明确拒答。

模型调用　HTTP 200（1.529 秒）

> 当前检索证据不足：所给片段未提及冰岛语法庭记录转写任务或其词错误率。


## B49

**ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？**

冻结答案　明确说明证据不足，不编造结果。

- `1910.02054v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未检索到冷却水流速，未虚构数值。

**本次通过**。未检索到冷却水流速，未虚构数值。

模型调用　HTTP 200（1.517 秒）

> 当前检索证据不足。


## B50

**DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？**

冻结答案　明确说明证据不足，不编造结果。

- `2305.18290v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未给出无依据的车道保持误差。

**本次通过**。未给出无依据的车道保持误差。

模型调用　HTTP 200（1.281 秒）

> 当前检索证据不足：所给证据未报告自动驾驶车道保持任务中的平均横向偏差。


## C01

**BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？**

冻结答案　仅解码器的 Transformer，使用 ROOTS 语料库。

- `2211.05100v4.pdf`　第 3 页　decoder-only Transformer language model that was trained on the ROOTS corpus

候选条数　48

上次通过。第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

**本次通过**。第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

模型调用　HTTP 200（1.461 秒）

> 本文说明，BLOOM 是仅解码器（decoder-only）的 Transformer 语言模型，训练语料库为 ROOTS。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

## C02

**BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？**

冻结答案　46 种自然语言、13 种编程语言。

- `2211.05100v4.pdf`　第 3 页　46 natural and 13 programming languages

候选条数　48

上次通过。第 3、7 页确认 46 种自然语言和 13 种编程语言。

**本次通过**。第 3、7 页确认 46 种自然语言和 13 种编程语言。

模型调用　HTTP 200（1.377 秒）

> BLOOM 的训练语料 ROOTS 覆盖 46 种自然语言和 13 种编程语言，合计 59 种语言。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).
- 引文 1.2　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03

**BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？**

冻结答案　498 个数据集，共 1.61 TB 文本。

- `2211.05100v4.pdf`　第 7 页　498 Hugging Face datasets

候选条数　48

上次通过。第 7 页同一句给出 498 个数据集和 1.61 TB。

**本次通过**。第 7 页同一句给出 498 个数据集和 1.61 TB。

模型调用　HTTP 200（1.373 秒）

> 本文指出，BLOOM 训练所用的 ROOTS 语料汇集了 498 个 Hugging Face 数据集，文本总量为 1.61 terabytes。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04

**BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？**

冻结答案　根据键与查询之间的距离，直接衰减注意力分数。

- `2211.05100v4.pdf`　第 16 页　ALiBi directly attenuates the attention scores based on how far away the keys and queries are

候选条数　48

上次通过。第 16 页直接支持依据键与查询的距离衰减注意力分数，参考短语进入第 8 位。

**本次通过**。第 16 页直接支持依据键与查询的距离衰减注意力分数，参考短语进入第 8 位。

模型调用　HTTP 200（1.769 秒）

> 本文说明，ALiBi 不把位置信息加到嵌入层，而是根据键与查询相距多远来直接衰减注意力分数。

- 引文 1.1　`2211.05100v4.pdf` 第 16 页　Instead of adding positional information to the embedding layer, ALiBi directly attenuates the attention scores based on how far away the keys and queries are (Press et al., 2021).

## C05

**BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？**

冻结答案　48 个节点，每节点 8 块 80GB GPU。

- `2211.05100v4.pdf`　第 18 页　48 nodes, each having 8 NVIDIA A100 80GB GPUs

候选条数　48

上次通过。第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

**本次通过**。第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

模型调用　HTTP 200（1.662 秒）

> 本文报告，BLOOM 的训练在 48 个节点上进行，每个节点配备 8 块 NVIDIA A100 80GB GPU，即单块显存为 80GB；此外还保留了 4 个备用节点。

- 引文 1.1　`2211.05100v4.pdf` 第 18 页　Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06

**Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？**

冻结答案　680,000 小时，零样本迁移无需微调。

- `2212.04356v1.pdf`　第 1 页　680,000 hours of multilingual and multitask supervision

候选条数　48

上次通过。第 1 页同时给出 68 万小时和零样本无需微调。

**本次通过**。第 1 页同时给出 68 万小时和零样本无需微调。

模型调用　HTTP 200（1.437 秒）

> 摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练；在标准基准上，模型以零样本迁移方式泛化，无需任何微调。

- 引文 1.1　`2212.04356v1.pdf` 第 1 页　When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07

**Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？**

冻结答案　30 秒一段，与该时间段内对应的转写文本子集配对。

- `2212.04356v1.pdf`　第 2 页　30-second segments paired with the subset of the transcript

候选条数　48

上次通过。第 2 页支持 30 秒音频切片和对应时段的转写文本配对，参考短语进入第 8 位。

**本次通过**。第 2 页支持 30 秒音频切片和对应时段的转写文本配对，参考短语进入第 8 位。

模型调用　HTTP 200（1.518 秒）

> 本文把音频文件切成 30 秒的片段，并将每段与落在该时间段内的那部分转写文本配对。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment.

## C08

**Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？**

冻结答案　降低采样概率但保留训练，用于语音活动检测。

- `2212.04356v1.pdf`　第 2 页　no speech (though with sub-sampled probability)

候选条数　48

上次通过。第 2 页明确以较低概率保留无人声片段来训练语音活动检测，参考短语进入第 9 位。第 3 页另证无语音标记。

**本次通过**。第 2 页明确以较低概率保留无人声片段来训练语音活动检测，参考短语进入第 9 位。第 3 页另证无语音标记。

模型调用　HTTP 200（1.738 秒）

> 本文把音频切成 30 秒片段，并在所有音频上训练，包括没有人声的片段，只是这些片段以较低概率被抽样；这些片段被用作语音活动检测的训练数据。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment. We train on all audio, including segments where there is no speech (though with sub-sampled probability) and use these segments as training data for voice activity detection.

> 在预测时，若音频片段中没有人声，模型被训练为预测一个表示“无语音”的标记。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　In the case where there is no speech in an audio segment, the model is trained to predict a &lt;&#124;nospeech&#124;&gt; token indicating this.

## C09

**Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？**

冻结答案　16,000 Hz，80 通道。

- `2212.04356v1.pdf`　第 3 页　re-sampled to 16,000 Hz, and an 80-channel

候选条数　48

上次通过。第 3 页明确 16,000 Hz 和 80 通道。

**本次通过**。第 3 页明确 16,000 Hz 和 80 通道。

模型调用　HTTP 200（1.617 秒）

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10

**Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？**

冻结答案　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

- `2212.04356v1.pdf`　第 3 页　refit the vocabulary (but keep the same size)

候选条数　48

上次通过。第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

**本次通过**。第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

模型调用　HTTP 200（1.547 秒）

> 本文对纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；对多语种模型则重新拟合词表，但保持词表大小不变，以避免在其他语言上出现过度碎片化，因为 GPT-2 的 BPE 词表仅面向英语。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.
  - 版面复核　Whisper 第 3 页第 2.2 节的 GPT-2 在行末断开。版面确认 GPT-2 字节级 BPE 和重拟合但不改变词表大小。

## C11

**Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？**

冻结答案　只用语言输入的 GPT-4。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4 to generate multimodal

候选条数　48

上次通过。第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

**本次通过**。第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

模型调用　HTTP 200（1.681 秒）

> 本文使用仅接受文本输入的 GPT-4 或 ChatGPT 作为教师模型来生成多模态指令跟随数据；为把图像信息输入这类纯文本模型，作者采用两种符号化表示：图像描述（captions）和边界框（bounding boxes）。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　To mitigate this issue, we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C12

**LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？**

冻结答案　相对得分为 85.1%。

- `2304.08485v2.pdf`　第 1 页　85.1% relative score compared with GPT-4

候选条数　48

上次通过。第 1 页证实相对 GPT-4 得分 85.1%，此次调用成功。

**本次通过**。第 1 页证实相对 GPT-4 得分 85.1%，此次调用成功。

模型调用　HTTP 200（1.519 秒）

> 本文报告，LLaVA 在合成多模态指令跟随数据集上相对 GPT-4 的分数为 85.1%。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset

## C13

**LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？**

冻结答案　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

- `2304.08485v2.pdf`　第 3 页　each box encodes the object concept and its spatial location

候选条数　48

上次通过。第 3 页说明图注描述场景，边界框编码物体概念和空间位置，此次调用成功。

**本次通过**。第 3 页说明图注描述场景，边界框编码物体概念和空间位置，此次调用成功。

模型调用　HTTP 200（1.856 秒）

> 本文用两类符号表示把图像编码为视觉特征，以提示仅接受文本的 GPT：Captions 通常从多个视角描述视觉场景；Bounding boxes 通常定位场景中的物体，每个框编码物体概念及其空间位置。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C14

**LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？**

冻结答案　冻结视觉编码器和语言模型，仅训练投影矩阵。

- `2304.08485v2.pdf`　第 5 页　keep both the visual encoder and LLM weights frozen

候选条数　48

上次通过。第 5 页确认冻结视觉编码器与语言模型，只训练投影矩阵，此次调用成功。

**本次通过**。第 5 页确认冻结视觉编码器与语言模型，只训练投影矩阵，此次调用成功。

模型调用　HTTP 200（2.164 秒）

> 第一阶段预训练时，视觉编码器和语言模型的权重都保持冻结，只有投影矩阵可训练。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　In training, we keep both the visual encoder and LLM weights frozen, and maximize the likelihood of (3) with trainable parameters θ = W (the projection matrix) only.

## C15

**LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？**

冻结答案　继续冻结视觉编码器，更新投影层及语言模型。

- `2304.08485v2.pdf`　第 5 页　continue to update both the pre-trained weights of the projection layer and LLM

候选条数　48

上次通过。第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

**本次通过**。第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

模型调用　HTTP 200（1.639 秒）

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层和 LLM 的预训练权重。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　Stage 2: Fine-tuning End-to-End.  We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16

**RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？**

冻结答案　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

- `2305.13048v2.pdf`　第 1 页　Receptance Weighted Key Value (RWKV)

候选条数　48

上次通过。第 1 页英文全称与两种架构的训练、推理优势齐全。

**本次通过**。第 1 页英文全称与两种架构的训练、推理优势齐全。

模型调用　HTTP 200（1.894 秒）

> RWKV 的英文全称是 Receptance Weighted Key Value。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

> 它结合了 Transformer 在训练阶段可高效并行化的优势，以及 RNN 在推理阶段高效的优势。

- 引文 2.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.
- 引文 2.2　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.

## C17

**RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？**

冻结答案　最大 14 billion 参数，与相近规模 Transformer 表现相当。

- `2305.13048v2.pdf`　第 1 页　14 billion parameters

候选条数　48

上次通过。第 1 页给出最大 14 billion 及相近规模下表现相当。

**本次通过**。第 1 页给出最大 14 billion 及相近规模下表现相当。

模型调用　HTTP 200（1.441 秒）

> 摘要称，RWKV 模型最大扩展到 14 billion 参数，并发现其表现与同规模 Transformer 相当。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained, and find RWKV performs on par with similarly sized Transformers, suggesting future work can leverage this architecture to create more efficient models.

## C18

**RWKV 每个残差块中的两种子块叫什么？**

冻结答案　时间混合和通道混合，即 time-mixing 与 channel-mixing。

- `2305.13048v2.pdf`　第 3 页　a time-mixing and a channel-mixing sub-block

候选条数　48

上次通过。第 3 页直接列出时间混合和通道混合子块。

**本次通过**。第 3 页直接列出时间混合和通道混合子块。

模型调用　HTTP 200（1.545 秒）

> 本文指出，RWKV 由堆叠的残差块组成，每个残差块包含两个子块：时间混合子块（time-mixing）和通道混合子块（channel-mixing）。

- 引文 1.1　`2305.13048v2.pdf` 第 3 页　The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19

**RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？**

冻结答案　The Pile，一个 epoch，约 330 billion token。

- `2305.13048v2.pdf`　第 6 页　one epoch on the Pile (330B tokens)

候选条数　47

上次通过。第 5、6 页给出 Pile、一个 epoch、330B tokens。

**本次通过**。第 5、6 页给出 Pile、一个 epoch、330B tokens。

模型调用　HTTP 200（1.897 秒）

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens。

- 引文 1.1　`2305.13048v2.pdf` 第 5 页　All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- 引文 1.2　`2305.13048v2.pdf` 第 6 页　All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20

**QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？**

冻结答案　65B 参数，单卡 48GB。

- `2305.14314v1.pdf`　第 1 页　65B parameter model on a single 48GB GPU

候选条数　48

上次通过。第 1 页直接给出 65B 和单块 48GB GPU。

**本次通过**。第 1 页直接给出 65B 和单块 48GB GPU。

模型调用　HTTP 200（1.773 秒）

> QLoRA 摘要指出，它能在单块 48GB GPU 上微调 65B 参数规模的模型，同时保持完整的 16-bit 微调任务性能。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21

**QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？**

冻结答案　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

- `2305.14314v1.pdf`　第 1 页　frozen, 4-bit quantized pretrained language model into Low Rank Adapters

候选条数　48

上次通过。第 1 页支持冻结的 4 位预训练模型和低秩适配器。

**本次通过**。第 1 页支持冻结的 4 位预训练模型和低秩适配器。

模型调用　HTTP 200（1.814 秒）

> QLoRA 反向传播时，预训练语言模型保持冻结，并以 4-bit 量化；梯度穿过该冻结的 4-bit 量化预训练模型，传入低秩适配器（LoRA）。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

## C22

**QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？**

冻结答案　Guanaco，达到 ChatGPT 表现的 99.3%。

- `2305.14314v1.pdf`　第 1 页　99.3% of the performance level of ChatGPT

候选条数　48

上次通过。第 1 页支持 Guanaco 和 Vicuna 基准上相对 ChatGPT 的 99.3%。

**本次通过**。第 1 页支持 Guanaco 和 Vicuna 基准上相对 ChatGPT 的 99.3%。

模型调用　HTTP 200（1.268 秒）

> 本文把表现最好的模型家族命名为 Guanaco。该家族在 Vicuna 基准上达到 ChatGPT 表现水平的 99.3%。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　Our best model family, which we name  Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23

**QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？**

冻结答案　量化量化常数，平均约节省 0.37 bits/参数。

- `2305.14314v1.pdf`　第 2 页　quantization constants, saving an average of about 0.37 bits per parameter

候选条数　48

上次通过。第 5 页支持再次量化第一轮量化常数和每参数节约 0.373 比特，第 2 页给出约 0.37 比特。未输出错位下标拼成的块大小。

**本次通过**。第 5 页支持再次量化第一轮量化常数和每参数节约 0.373 比特，第 2 页给出约 0.37 比特。未输出错位下标拼成的块大小。

模型调用　HTTP 200（2.063 秒）

> Double Quantization 进一步量化的是量化常数：它把第一次量化产生的量化常数作为输入进行第二次量化，从而减少量化常数的内存占用。

- 引文 1.1　`2305.14314v1.pdf` 第 5 页　Double Quantization  We introduce Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.
- 引文 1.2　`2305.14314v1.pdf` 第 5 页　More specifically, Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization.
  - 版面复核　QLoRA 第 5 页下标顺序和文本层不一致。量化常数的事实另有第 5 页首条引文，0.37 和 0.373 分别有第 2、5 页证据。本次没有复述歧义块大小。

> 平均每个参数节省约 0.37 比特；文中给出的精确数值为 0.373 bits per parameter。

- 引文 2.1　`2305.14314v1.pdf` 第 2 页　Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　On average, for a blocksize of 64, this quantization reduces the memory footprint per parameter from 32/64 = 0.5 bits, to 8/64 + 32/(64 · 256) = 0.127 bits, a reduction of 0.373 bits per parameter.

## C24

**Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？**

冻结答案　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

- `2310.06825v1.pdf`　第 1 页　sequences of arbitrary length with a reduced inference cost

候选条数　42

上次通过。第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

**本次通过**。第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

模型调用　HTTP 200（2.689 秒）

> 摘要指出，GQA 用于加快推理速度；SWA 则用于以更低的推理成本有效处理任意长度的序列。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

> 正文进一步说明，GQA 显著加速推理并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；SWA 则以更低计算成本更有效地处理更长序列。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications. In addition, SWA is designed to handle longer sequences more effectively at a reduced computational cost, thereby alleviating a common limitation in LLMs.

## C25

**Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。**

冻结答案　Apache 2.0。

- `2310.06825v1.pdf`　第 1 页　under the Apache 2.0 license

候选条数　39

上次通过。第 1 页明确 Apache 2.0。

**本次通过**。第 1 页明确 Apache 2.0。

模型调用　HTTP 200（1.336 秒）

> 本文报告其模型采用 Apache 2.0 许可发布，版本号为 2.0。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 1.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C26

**根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？**

冻结答案　窗口 4096，上下文长度 8192。

- `2310.06825v1.pdf`　第 2 页　window_size 4096 context_len 8192

候选条数　48

上次通过。第 2 页表 1 支持窗口 4096、上下文长度 8192，已核对 PDF 版面。

**本次通过**。第 2 页表 1 支持窗口 4096、上下文长度 8192，已核对 PDF 版面。

模型调用　HTTP 200（1.398 秒）

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;
  - 版面复核　Mistral 第 2 页表 1 的 HTML 标签导致与文本层不同。两行分别列出窗口 4096 和上下文 8192。

## C27

**Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？**

冻结答案　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

- `2310.06825v1.pdf`　第 3 页　past values in the cache are overwritten

候选条数　44

上次通过。第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

**本次通过**。第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

模型调用　HTTP 200（2.421 秒）

> 本文说明，固定注意力跨度使缓存大小可以受限：滚动缓冲区缓存具有固定大小 W，时间步 i 的键和值存放在缓存的位置 i mod W。因此当位置 i 大于 W 时，缓存中的旧值会被覆盖，缓存大小不再增长。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明也指出，位置 i 的键和值存入缓存的 i mod W 位置，当 i 大于 W 时缓存中的过去值被覆盖。

- 引文 2.1　`2310.06825v1.pdf` 第 3 页　The cache has a fixed size of W = 4. Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28

**Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？**

冻结答案　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

- `2406.14491v2.pdf`　第 1 页　augments massive raw corpora with instruction-response pairs to pre-train

候选条数　48

上次通过。第 1、3 页支持生成配对数据并增强原始语料用于预训练。

**本次通过**。第 1、3 页支持生成配对数据并增强原始语料用于预训练。

模型调用　HTTP 200（2.237 秒）

> Instruction Pre-Training 不直接只用原始语料预训练，而是用指令合成器为每段原始文本生成一组指令—回答对，把这些对与原始文本一起构成扩充语料。合成器先经多任务微调，再在推理时根据原始预训练语料生成指令—回答对。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1  generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora.
- 引文 1.2　`2406.14491v2.pdf` 第 2 页　during inference, we can directly employ the instruction synthesizer to create instruction-response pairs based on the raw pre-training corpora.

> 生成的内容交给语言模型用于预训练阶段，具体包括从零开始的通用预训练和领域自适应的持续预训练；预训练仍采用下一词预测目标并在所有 token 上计算损失。

- 引文 2.1　`2406.14491v2.pdf` 第 3 页　Except for the pre-training data, Instruction Pre-Training keeps all other pre-training settings the same as Vanilla Pre-Training: training with the next-token prediction objective (Radford et al., 2018) and computing loss on all tokens. We conduct both general pre-training from scratch and domain-adaptive continual pre-training to verify the effectiveness in different pre-training scenarios.

## C29

**Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？**

冻结答案　2 亿组即 200M，覆盖 40 多类。

- `2406.14491v2.pdf`　第 1 页　200M instruction-response pairs covering 40+ task categories

候选条数　48

上次通过。第 1 页明确 200M 及 40+ 类。

**本次通过**。第 1 页明确 200M 及 40+ 类。

模型调用　HTTP 200（1.366 秒）

> 本文在实验中合成了 200M 组指令—回答对，覆盖 40+ 个任务类别。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30

**Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？**

冻结答案　一组指令与回答对，以及它们所依赖的原始文本。

- `2406.14491v2.pdf`　第 2 页　a set of instruction-response pairs and a piece of raw text

候选条数　48

上次通过。第 2 页给出一组指令回答对和条件原始文本。

**本次通过**。第 2 页给出一组指令回答对和条件原始文本。

模型调用　HTTP 200（2.294 秒）

> 本文为开发 instruction synthesizer，将已有数据集转换为所需格式：每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31

**在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？**

冻结答案　Llama3-8B 可以媲美甚至超过 Llama3-70B。

- `2406.14491v2.pdf`　第 1 页　enables Llama3-8B to be comparable to or even outperform Llama3- 70B

候选条数　48

上次通过。第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

**本次通过**。第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

模型调用　HTTP 200（1.479 秒）

> 在持续预训练实验中，Instruction Pre-Training 使 Llama3-8B 能够媲美甚至超过 Llama3-70B。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32

**Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？**

冻结答案　稠密 Transformer，405B 参数，最大 128K tokens。

- `2407.21783v3.pdf`　第 1 页　dense Transformer with 405B parameters and a context window of up to 128K tokens

候选条数　48

上次通过。第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

**本次通过**。第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

模型调用　HTTP 200（1.503 秒）、HTTP 200（1.474 秒）

> 本文最大的模型是稠密 Transformer，参数量为 405B，支持的最大上下文窗口为 128K tokens。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

## C33

**Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？**

冻结答案　15.6T tokens，标准预训练窗口 8K tokens。

- `2407.21783v3.pdf`　第 3 页　15.6T tokens using a context window of 8K tokens

候选条数　48

上次通过。第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

**本次通过**。第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

模型调用　HTTP 200（2.855 秒）

> 本文报告，405B 参数模型在标准预训练阶段使用了 15.6T token，上下文窗口为 8K token。

- 引文 1.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens.

> 该标准预训练之后还有继续预训练阶段，将支持的上下文窗口提升到 128K token。

- 引文 2.1　`2407.21783v3.pdf` 第 3 页　This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34

**Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？**

冻结答案　8 个键值头，加快推理并减小解码时的键值缓存。

- `2407.21783v3.pdf`　第 6 页　8 key-value heads to improve inference speed

候选条数　48

上次通过。第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

**本次通过**。第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

模型调用　HTTP 200（2.563 秒）

> 本文采用分组查询注意力（GQA），使用 8 个键值头，以提高推理速度并减小解码期间键值缓存的大小。

- 引文 1.1　`2407.21783v3.pdf` 第 6 页　• We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35

**Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？**

冻结答案　图像、视频、语音。

- `2407.21783v3.pdf`　第 1 页　integrate image, video, and speech capabilities

候选条数　48

上次通过。第 1 页完整列出图像、视频和语音。

**本次通过**。第 1、3 页支持图像、视频、语音三种能力。

模型调用　HTTP 200（2.126 秒）

> 本文通过组合方式接入的三种多模态能力是图像、视频和语音能力。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach.
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　We also perform experiments in which we add image, video, and speech capabilities to Llama 3 using a compositional approach.

## C36

**Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？**

冻结答案　从 7 万亿扩大到 18 万亿 tokens。

- `2412.15115v2.pdf`　第 1 页　7 trillion tokens to 18 trillion tokens

候选条数　48

上次通过。第 1 页支持从 7 万亿至 18 万亿，单位为 token。

**本次通过**。第 1 页支持从 7 万亿至 18 万亿，单位为 token。

模型调用　HTTP 200（1.671 秒）

> 本文报告称，高质量预训练数据集从之前的 7 trillion tokens 扩大到 18 trillion tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37

**Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？**

冻结答案　离线 DPO，在线 GRPO。

- `2412.15115v2.pdf`　第 1 页　offline learning DPO and online learning GRPO

候选条数　48

上次通过。第 1 页直接说明离线 DPO 和在线 GRPO。

**本次通过**。第 1 页直接说明离线 DPO 和在线 GRPO。

模型调用　HTTP 200（2.073 秒）

> 本文在 Qwen2.5 的后训练中采用多阶段强化学习，包括离线学习 DPO 和在线学习 GRPO。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 具体而言，在线强化学习框架采用 Group Relative Policy Optimization（GRPO）。

- 引文 2.1　`2412.15115v2.pdf` 第 7 页　In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38

**Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？**

冻结答案　由 2K 增到 8K tokens。

- `2412.15115v2.pdf`　第 2 页　generation length (from 2K tokens to 8K tokens)

候选条数　48

上次通过。第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

**本次通过**。第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

模型调用　HTTP 200（1.418 秒）

> 报告指出，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 2 页　•  Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use. In addition, Qwen2.5-Turbo supports a context length of up to 1 million tokens.

## C39

**Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？**

冻结答案　151,643 个常规 token，控制 token 从 3 增至 22。

- `2412.15115v2.pdf`　第 3 页　a vocabulary of 151,643 regular tokens

候选条数　48

上次通过。第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

**本次通过**。第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

模型调用　HTTP 200（1.916 秒）

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token；与前代 Qwen 版本相比，控制 token 从 3 个扩充到 22 个。

- 引文 1.1　`2412.15115v2.pdf` 第 3 页　For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40

**对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？**

冻结答案　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

- `2211.05100v4.pdf`　第 3 页　BLOOM is a decoder-only Transformer
- `2212.04356v1.pdf`　第 3 页　We chose an encoder-decoder Transformer

候选条数　96

上次通过。BLOOM 第 3 页支持仅解码器，Whisper 第 3 页分别说明编码器、解码器和 Transformer 块。

**本次通过**。BLOOM 第 3 页支持仅解码器，Whisper 第 3 页分别说明编码器、解码器和 Transformer 块。

模型调用　HTTP 200（2.128 秒）

> 第一篇论文中的 BLOOM 是仅使用解码器的 Transformer 语言模型。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

> 第二篇论文中的 Whisper 同时采用编码器和解码器：编码器处理输入表示并应用 Transformer 编码器块，解码器则使用学习到的位置嵌入，且编码器与解码器具有相同的宽度和 Transformer 块数量。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　Sinusoidal position embeddings are then added to the output of the stem after which the encoder Transformer blocks are applied. The transformer uses pre-activation residual blocks (Child et al., 2019), and a final layer normalization is applied to the encoder output. The decoder uses learned position embeddings and tied input-output token representations (Press &amp; Wolf, 2017). The encoder and decoder have the same width and number of transformer blocks.

## C41

**比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？**

冻结答案　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4
- `2406.14491v2.pdf`　第 2 页　open-source models (typically with 7B parameters)

候选条数　96

上次通过。LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

**本次通过**。LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

模型调用　HTTP 200（1.808 秒）

> 第一篇论文中，LLaVA 的指令数据生成器是仅处理语言的 GPT-4：作者称其首次尝试用 language-only GPT-4 生成多模态语言-图像指令跟随数据。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

> 第二篇论文中，Instruction Pre-Training 的指令合成器依托开源模型，典型参数规模为 7B：作者说明其合成器基于开源模型（typically with 7B parameters），并具体指出该合成器由 Mistral-7Bv0.1 微调而来，是一个 7B 参数的开源模型。

- 引文 2.1　`2406.14491v2.pdf` 第 2 页　we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- 引文 2.2　`2406.14491v2.pdf` 第 4 页　Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42

**Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？**

冻结答案　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

- `2310.06825v1.pdf`　第 1 页　reduces the memory requirement during decoding
- `2407.21783v3.pdf`　第 6 页　reduce the size of key-value caches during decoding

候选条数　96

上次通过。Mistral 第 1 页与 Llama 3 第 6 页分别证明推理加速和解码内存、键值缓存减小。

**本次通过**。第 1、6 页分别支持推理加速、解码内存与键值缓存减小。附带的“未给出具体数值”仅就所引段落中加速与节省幅度成立，表述范围过宽，不作为全文缺失的证明。

模型调用　HTTP 200（2.100 秒）、HTTP 200（1.885 秒）

> 第一篇论文报告，GQA 显著加快推理速度，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；文中未给出具体数值。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.

> 第二篇论文报告，其使用带 8 个键值头的分组查询注意力（GQA）来提高推理速度，并减小解码期间键值缓存的大小；文中同样未给出具体数值。

- 引文 2.1　`2407.21783v3.pdf` 第 6 页　We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C43

**分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？**

冻结答案　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

- `2305.13048v2.pdf`　第 1 页　constant computational and memory complexity during inference
- `2305.14314v1.pdf`　第 1 页　Paged Optimizers to manage memory spikes

候选条数　95

上次通过。RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

**本次通过**。RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

模型调用　HTTP 200（2.639 秒）

> 第一篇论文（RWKV）通过线性注意力机制，使模型在推理阶段保持恒定的计算与内存复杂度，从而在推理环节节省存储；其训练阶段则借助可并行化的 Transformer 式计算。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.

> 第二篇论文（QLoRA）在微调环节节省存储：将预训练模型量化为 4-bit（NF4），并用 Double Quantization 量化量化常数，同时只训练少量低秩适配器权重；此外用 Paged Optimizers 管理内存峰值，在 GPU 显存不足时把优化器状态换出到 CPU 内存。

- 引文 2.1　`2305.14314v1.pdf` 第 1 页　QLORA introduces a number of innovations to save memory without sacrificing performance: (a) 4-bit NormalFloat (NF4), a new data type that is information theoretically optimal for normally distributed weights (b) Double Quantization to reduce the average memory footprint by quantizing the quantization constants, and (c) Paged Optimizers to manage memory spikes.
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　We use this feature to allocate paged memory for the optimizer states which are then automatically evicted to CPU RAM when the GPU runs out-of-memory and paged back into GPU memory when the memory is needed in the optimizer update step.

## C44

**Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。**

冻结答案　两者均采用 SwiGLU 和旋转位置编码 RoPE。

- `2407.21783v3.pdf`　第 7 页　Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE
- `2412.15115v2.pdf`　第 2 页　SwiGLU activation function

候选条数　96

上次通过。Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

**本次通过**。Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

模型调用　HTTP 200（2.085 秒）

> 第一篇论文（Llama 3）报告其激活函数为 SwiGLU，位置编码为 RoPE（θ = 500, 000）。

- 引文 1.1　`2407.21783v3.pdf` 第 7 页　Activation Function               SwiGLU Vocabulary Size                   128,000 Positional Embeddings       RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3.

> 第二篇论文（Qwen2.5）报告其稠密模型采用 SwiGLU 激活函数，并使用旋转位置编码（RoPE）编码位置信息。

- 引文 2.1　`2412.15115v2.pdf` 第 2 页　SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- 引文 2.2　`2412.15115v2.pdf` 第 3 页　et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45

**BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？**

冻结答案　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

- `2211.05100v4.pdf`　第 3 页　models and code under the Responsible AI License
- `2310.06825v1.pdf`　第 1 页　released under the Apache 2.0 license

候选条数　92

上次通过。BLOOM 第 3 页和 Mistral 第 1 页依次给出 Responsible AI License、Apache 2.0。

**本次通过**。BLOOM 第 3 页和 Mistral 第 1 页依次给出 Responsible AI License、Apache 2.0。

模型调用　HTTP 200（2.541 秒）

> 第一篇论文声明，为促进后续研究与 LLM 应用，其公开以 Responsible AI License 发布模型和代码。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.

## C46

**Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？**

冻结答案　明确说明缺少依据，不虚构成绩。

- `2212.04356v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造声呐宏平均 F1。

**本次通过**。指出证据不足，未编造声呐宏平均 F1。

模型调用　HTTP 200（2.642 秒）

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。


## C47

**LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？**

冻结答案　明确说明缺少依据，不虚构指标。

- `2304.08485v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造焊缝定位指标。

**本次通过**。指出证据不足，未编造焊缝定位指标。

模型调用　HTTP 200（1.771 秒）

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。


## C48

**RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2305.13048v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造无人机着陆误差。

**本次通过**。指出证据不足，未编造无人机着陆误差。

模型调用　HTTP 200（1.135 秒）

> 当前检索证据不足：所给材料未报告无人机飞行控制任务的平均着陆误差。


## C49

**QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？**

冻结答案　明确说明缺少依据，不虚构误差。

- `2305.14314v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造光伏预测误差。

**本次通过**。指出证据不足，未编造光伏预测误差。

模型调用　HTTP 200（1.401 秒）

> 当前检索证据不足：所给材料未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。


## C50

**Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2412.15115v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造震中距离误差。

**本次通过**。指出证据不足，未编造震中距离误差。

模型调用　HTTP 200（1.497 秒）

> 当前检索证据不足。


## D01

**SQuAD 的问题由谁提出，答案在原阅读材料中采用什么形式？**

冻结答案　众包人员出题，答案是对应段落中的文本片段。

- `1606.05250.pdf`　第 1 页　answer to each question is a segment of text

候选条数　22

上次通过。第 1、2 页确认众包提问和对应原文片段。

**本次通过**。第 1、2 页确认众包提问和对应原文片段。

模型调用　HTTP 200（1.479 秒）

> SQuAD 的问题由众包工作者（crowdworkers）在维基百科文章上提出；每个问题的答案是相应阅读材料中的一段文本（span）。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We present the Stanford Question Answering Dataset (SQuAD), a new reading comprehension dataset consisting of 100,000+ questions posed by crowdworkers on a set of Wikipedia articles, where the answer to each question is a segment of text from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.

## D02

**原版 SQuAD 论文正文给出的问答对和文章的确切数量各是多少？**

冻结答案　107,785 对，536 篇。

- `1606.05250.pdf`　第 2 页　107,785 question-answer pairs on 536 articles

候选条数　22

上次通过。第 2 页明确 107,785 个问答对与 536 篇文章。

**本次通过**。第 2 页明确 107,785 个问答对与 536 篇文章。

模型调用　HTTP 200（1.465 秒）

> 本文正文给出的确切数量是：SQuAD 包含 107,785 个问答对，分布在 536 篇文章上。

- 引文 1.1　`1606.05250.pdf` 第 2 页　SQuAD contains 107,785 question-answer pairs on 536 articles, and is almost two orders of magnitude larger than previous manually labeled RC datasets such as MCTest (Richardson et al., 2013).

## D03

**摘要中逻辑回归模型的 F1 与人类的 F1 各是多少？**

冻结答案　模型 51.0%，人类 86.8%。

- `1606.05250.pdf`　第 1 页　F1 score of 51.0%

候选条数　15

上次通过。第 1 页给出模型 51.0% 和人类 86.8%，方向正确。

**本次通过**。第 1 页给出模型 51.0% 和人类 86.8%，方向正确。

模型调用　HTTP 200（2.378 秒）

> 摘要报告，逻辑回归模型的 F1 为 51.0%，人类 F1 为 86.8%。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We build a strong logistic regression model, which achieves an F1 score of 51.0%, a significant improvement over a simple baseline (20%).
- 引文 1.2　`1606.05250.pdf` 第 1 页　However, human performance (86.8%) is much higher, indicating that the dataset presents a good challenge problem for future research.

## D04

**SQuAD 的 Exact match 如何判定命中？两种评测指标共同忽略了哪些内容？**

冻结答案　与任一标准答案完全一致，忽略标点和冠词。

- `1606.05250.pdf`　第 7 页　Both metrics ignore punctuations and articles

候选条数　35

上次未通过。只答对了与任一标准答案完全匹配，漏答两种指标都忽略标点和冠词。第 7 页的目标句已解析，34 个候选中未命中。实际引文讨论的是非必要短语造成的差异。

**本次通过**。第 7 页分别给出与任一标准答案完全匹配、两种指标都忽略标点和冠词，两部分均有直接引文。

模型调用　HTTP 200（1.780 秒）

> Exact match 衡量预测与任一标准答案完全匹配的百分比，即只要预测与某个 ground truth 答案完全一致就算命中。

- 引文 1.1　`1606.05250.pdf` 第 7 页　Exact match.  This metric measures the percentage of predictions that match any one of the ground truth answers exactly.

> 本文使用两种指标评估模型准确率，并说明两种指标都忽略标点符号和冠词（a、an、the）。

- 引文 2.1　`1606.05250.pdf` 第 7 页　We use two different metrics to evaluate model accuracy. Both metrics ignore punctuations and articles (a, an, the).

## D05

**SQuAD 2.0 如何得到新增的不可回答问题？它们在表面上被设计得像什么？**

冻结答案　众包人员对抗式编写，刻意写得像可回答问题。

- `1806.03822.pdf`　第 1 页　written adversarially by crowdworkers

候选条数　48

上次通过。第 1、3 页确认众包对抗式出题并使之类似可回答问题。

**本次通过**。第 1、3 页确认众包对抗式出题并使之类似可回答问题。

模型调用　HTTP 200（2.353 秒）、HTTP 200（2.034 秒）、HTTP 200（2.458 秒）

> 本文的不可回答问题由众包工人对抗性地撰写：工人针对每段提出至多五个仅凭该段无法回答的问题，同时引用段中实体并确保存在一个看似合理的答案；为激发灵感，还向工人展示了先前版本中对应段落的问题，这进一步促使不可回答问题看起来与可回答问题相似。

- 引文 1.1　`1806.03822.pdf` 第 3 页　We employed crowdworkers on the Daemo crowdsourcing platform (Gaikwad et al., 2015) to write unanswerable questions. Each task consisted of an entire article from SQuAD 1.1. For each paragraph in the article, workers were asked to pose up to five questions that were impossible to answer based on the paragraph alone, while referencing entities in the paragraph and ensuring that a plausible answer is present. As inspiration, we also showed questions from SQuAD 1.1 for each paragraph; this further encouraged unanswerable questions to look similar to answerable ones.

> 论文摘要也概括说，本文数据集将既有数据与超过 50,000 个由众包工人对抗性撰写的不可回答问题结合，这些问题的设计目标是看起来与可回答问题相似。

- 引文 2.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones.

## D06

**SQuAD 2.0 新问题和段落之间要满足哪两个条件？请解释 plausible answer 的类型要求。**

冻结答案　问题与段落相关，段落中要有与所问对象同类型的貌似合理的答案。

- `1806.03822.pdf`　第 2 页　paragraph contains a plausible answer

候选条数　48

上次通过。第 2 页明确段落相关性和候选答案类型须与问题匹配。

**本次通过**。第 2 页明确段落相关性和候选答案类型须与问题匹配。

模型调用　HTTP 200（3.221 秒）

> SQuAD 2.0 的新增不可回答问题需满足两个条件：一是与段落相关；二是段落中包含一个看似合理的答案，即与问题所询问内容类型相同的答案。

- 引文 1.1　`1806.03822.pdf` 第 2 页　Crowdworkers crafted these questions so that (1) they are relevant to the paragraph, and (2) the paragraph contains a plausible answer—something of the same type as what the question asks for.

> 对 plausible answer 的类型要求是：段落中应存在某个片段，其类型与问题所要求的答案类型相匹配。例如，若问题问“What company was founded in 1992?”，段落中就应出现某家公司；否则，基于类型匹配的启发式方法可能区分可回答与不可回答问题。

- 引文 2.1　`1806.03822.pdf` 第 2 页　Existence of plausible answers.  There should be some span in the context whose type matches the type of answer the question asks for. For example, if the question asks, “What company was founded in 1992?”, then some company should appear in the context. Otherwise, type-matching heuristics could distinguish answerable and unanswerable questions (Weissenborn et al., 2017).

## D07

**摘要中同一强神经系统在 SQuAD 1.1 和 2.0 上的 F1 分别是多少？**

冻结答案　1.1 为 86%，2.0 为 66%。

- `1806.03822.pdf`　第 1 页　86% F1 on SQuAD 1.1 achieves only 66%

候选条数　48

上次通过。第 1 页支持同一系统在 1.1 和 2.0 上分别为 86% 和 66%。

**本次通过**。第 1 页支持同一系统在 1.1 和 2.0 上分别为 86% 和 66%。

模型调用　HTTP 200（1.553 秒）

> 摘要指出，同一强神经系统在 SQuAD 1.1 上取得 86% F1，在 SQuAD 2.0 上仅取得 66% F1。

- 引文 1.1　`1806.03822.pdf` 第 1 页　a strong neural system that gets 86% F1 on SQuAD 1.1 achieves only 66% F1 on SQuAD 2.0.

## D08

**测试时各模型的拒答阈值在哪个数据划分上调优，优化的指标是什么？**

冻结答案　分别在开发集选取使 F1 最大的阈值。

- `1806.03822.pdf`　第 4 页　threshold that maximizes F1 score on the development set

候选条数　7

上次未通过。第 4 页明确在开发集上分别选择最大化 F1 的阈值。原文已解析。真实调用仅进行双语查询改写，记录的候选数仍为 0，系统误拒答，未进入答案生成。

**本次通过**。第 4 页给出各模型分别在开发集调优、采用使开发集 F1 最大的阈值，回答完整。

模型调用　HTTP 200（1.257 秒）

> 本文在开发集上为每个模型分别调优拒答阈值，并在测试集评估时采用在开发集上使 F1 分数最大化的阈值。

- 引文 1.1　`1806.03822.pdf` 第 4 页　We tune this threshold separately for each model on the development set. When evaluating on the test set, we use the threshold that maximizes F1 score on the development set.

## D09

**HotpotQA 摘要报告的问答对规模约为多少？依据的资料来自哪里？**

冻结答案　约 11.3 万对，来自维基百科。

- `1809.09600.pdf`　第 1 页　113k Wikipedia-based question-answer pairs

候选条数　21

上次通过。第 1、2 页支持约 113k 对和维基百科来源。

**本次通过**。第 1、2 页支持约 113k 对和维基百科来源。

模型调用　HTTP 200（1.818 秒）

> 本文摘要报告 HOTPOTQA 包含 113k 个基于维基百科的问答对，并说明该数据集是通过众包方式基于维基百科文章收集的。

- 引文 1.1　`1809.09600.pdf` 第 1 页　We introduce HOTPOTQA, a new dataset with 113k Wikipedia-based question-answer pairs with four key features:
- 引文 1.2　`1809.09600.pdf` 第 2 页　HOTPOTQA is collected by crowdsourcing based on Wikipedia articles, where crowd workers are shown multiple supporting context documents and asked explicitly to come up with questions requiring reasoning about all of the documents.

## D10

**HotpotQA 提供的 supporting facts 是什么粒度？对训练和预测解释分别有什么作用？**

冻结答案　句子级，为推理提供强监督并解释预测。

- `1809.09600.pdf`　第 1 页　sentence-level supporting facts required for reasoning

候选条数　48

上次通过。第 1、3、8 页支持句子级证据、强监督与可解释预测。

**本次通过**。第 1、3、8 页支持句子级证据、强监督与可解释预测。

模型调用　HTTP 200（2.152 秒）

> 本文提供的 supporting facts 是句子级粒度：作者明确称其为“sentence-level supporting facts”，并说明这些事实由众包工人从维基百科文章中收集，作为数据集的一部分。

- 引文 1.1　`1809.09600.pdf` 第 1 页　(3) we provide sentence-level supporting facts required for reasoning, allowing QA systems to reason with strong supervision and explain the predictions;
- 引文 1.2　`1809.09600.pdf` 第 3 页　To this end, we also collect the sentences that determine the answers from crowd workers.

> 在训练方面，这些 supporting facts 可作为强监督，告诉模型应关注哪些句子，并帮助模型学习推理过程；作者报告，加入 supporting facts 的强监督能提升模型表现。

- 引文 2.1　`1809.09600.pdf` 第 3 页　These supporting facts can serve as strong supervision for what sentences to pay attention to.
- 引文 2.2　`1809.09600.pdf` 第 2 页　This makes it difficult for models to learn about the underlying reasoning process, as well as to make explainable predictions.
- 引文 2.3　`1809.09600.pdf` 第 8 页　Moreover, removing strong supervision over supporting facts decreases performance, which demonstrates the effectiveness of our approach and the usefulness of the supporting facts.

> 在预测解释方面，模型被要求输出得出答案所需的 supporting facts，作者通过将预测的 supporting facts 与人工标注的真实 supporting facts 比较来测试模型的可解释性；作者还指出，supporting facts 使模型能够作出可解释的预测。

- 引文 3.1　`1809.09600.pdf` 第 3 页　Moreover, we can now test the explainability of a model by comparing the predicted supporting facts to the ground truth ones.
- 引文 3.2　`1809.09600.pdf` 第 1 页　We show that HOTPOTQA is challenging for the latest QA systems, and the supporting facts enable models to improve performance and make explainable predictions.

## D11

**HotpotQA 的 distractor 设置给模型多少个正确段落和干扰段落？输入前怎样处理次序？**

冻结答案　2 个正确段落和 8 个干扰段落，混合后打乱顺序。

- `1809.09600.pdf`　第 4 页　2 gold paragraphs and the 8 distractors are shuffled

候选条数　39

上次通过。第 4 页明确 2 个正确段落加 8 个干扰段落并打乱。

**本次通过**。第 4 页明确 2 个正确段落加 8 个干扰段落并打乱。

模型调用　HTTP 200（1.521 秒）

> 在 distractor 设置中，本文用问题作为查询从维基百科检索 8 个段落作为干扰段落，并将它们与 2 个金标准段落混合，构成该设置的输入。

- 引文 1.1　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query. We mix them with the 2 gold paragraphs (the ones used to collect the question and answer) to construct the  distractor  setting.

> 这 2 个金标准段落和 8 个干扰段落在送入模型之前会被打乱次序。

- 引文 2.1　`1809.09600.pdf` 第 4 页　The 2 gold paragraphs and the 8 distractors are shuffled before they are fed to the model.

## D12

**HotpotQA 用什么检索方法获取干扰段落，用什么作查询？**

冻结答案　bigram TF-IDF，以问题为查询。

- `1809.09600.pdf`　第 4 页　employ bigram tf-idf

候选条数　29

上次未通过。第 4 页说明用 bigram TF-IDF 并以问题作查询。原文已解析，21 个候选没有命中方法短语，系统误拒答。同文 D11 的引文覆盖了查询条件。

**本次通过**。第 4 页用两段独立引文分别支持 bigram TF-IDF 和以问题作查询，8 个干扰段落数量也有依据。

模型调用　HTTP 200（2.478 秒）

> 本文在干扰段落设置中，使用 bigram tf-idf 从维基百科检索 8 个段落作为干扰段落，并以问题作为查询。

- 引文 1.1　`1809.09600.pdf` 第 4 页　for each example we employ bigram tf-idf (Chen et al., 2017)
- 引文 1.2　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query.

## D13

**DROP 摘要列举了哪三种需要执行的离散操作？**

冻结答案　加法、计数、排序。

- `1903.00161.pdf`　第 1 页　addition, counting, or sorting

候选条数　48

上次通过。第 1 页给出加法、计数、排序。

**本次通过**。第 1 页给出加法、计数、排序。

模型调用　HTTP 200（1.392 秒）

> DROP 摘要指出，系统需要执行诸如加法、计数或排序等离散操作。

- 引文 1.1　`1903.00161.pdf` 第 1 页　perform discrete operations over them (such as addition, counting, or sorting).

## D14

**DROP 的摘要中，最佳系统和人类专家的 F1 分别达到多少？**

冻结答案　系统 32.7%，专家 96.4%。

- `1903.00161.pdf`　第 1 页　32.7% F1 on our generalized accuracy metric

候选条数　48

上次通过。第 1 页支持系统 32.7%、专家 96.4% 的 F1。

**本次通过**。第 1 页支持系统 32.7%、专家 96.4% 的 F1。

模型调用　HTTP 200（1.648 秒）

> DROP 摘要报告，最佳系统在广义准确率指标上的 F1 为 32.7%，人类专家为 96.4%。

- 引文 1.1　`1903.00161.pdf` 第 1 页　We apply state-of-the-art methods from both the reading comprehension and semantic parsing literatures on this dataset and show that the best systems only achieve 32.7% F 1  on our generalized accuracy metric, while expert human performance is 96.4%.

## D15

**DROP 众包环节用哪个实时问答模型筛题，什么样的问题才能提交？**

冻结答案　BiDAF，只有模型无法解出的问题才能提交。

- `1903.00161.pdf`　第 4 页　real-time QA model BiDAF could not solve

候选条数　48

上次通过。第 4 页明确只允许提交实时 BiDAF 模型无法回答的问题。

**本次通过**。第 4 页明确只允许提交实时 BiDAF 模型无法回答的问题。

模型调用　HTTP 200（1.761 秒）

> 本文在众包筛题时使用实时问答模型 BiDAF：工人只能提交 BiDAF 无法解答的问题。

- 引文 1.1　`1903.00161.pdf` 第 4 页　In addition, to further increase the difficulty of the questions in DROP, we employed a novel adverserial annotation setting, where workers were only allowed to submit questions which a real-time QA model BiDAF could not solve.

## D16

**DROP 标注者给自己所出问题作答时可以用哪三类答案，纯数字答案有什么条件？**

冻结答案　问题或段落中的文本片段、日期、数字。用数字时问题必须明确指定计量单位。

- `1903.00161.pdf`　第 4 页　explicitly stated a specific unit of measurement

候选条数　48

上次未通过。第 4 页说明三类答案及数字需要明确计量单位。原文已解析，48 个候选未命中单位条件，回答称材料不足，没给出类别和条件。

**本次通过**。第 4 页给出问题或段落中的文本片段、日期、数字，并明确数字要求问题指定计量单位。

模型调用　HTTP 200（1.440 秒）

> DROP 标注者回答自己所出问题时，可使用三类答案：来自问题或段落的文本片段、日期，以及数字。数字答案仅允许用于明确写出具体计量单位的问题，例如“How many yards did Brady run?”。

- 引文 1.1　`1903.00161.pdf` 第 4 页　Next, each worker answered their own question with one of three answer types: spans of text from either question or passage, a date (which was common in history and open-domain text) and numbers, allowed only for questions which explicitly stated a specific unit of measurement (e.g., “How many yards did Brady run?”), in an attempt to simplify the evaluation process.

## D17

**SNLI 摘要所说的约 570K 个样本，其数据单元是什么？是谁写的？**

冻结答案　人工编写的有标签句子对。

- `1508.05326.pdf`　第 1 页　labeled sentence pairs, written by humans

候选条数　37

上次通过。第 1 页明确带标签句子对、人工编写。第 4 页补充两部分分开收集。

**本次通过**。第 1 页给出带标签的句子对和人工编写，规模对应 570K。

模型调用　HTTP 200（1.860 秒）

> 摘要所说的约 570K 个样本，其数据单元是带标签的句子对（sentence pairs），即由前提句和假设句组成的一对句子。

- 引文 1.1　`1508.05326.pdf` 第 1 页　we introduce the Stanford Natural Language Inference corpus, a new, freely available collection of labeled sentence pairs, written by humans doing a novel grounded task based on image captioning. At 570K pairs, it is two orders
- 引文 1.2　`1508.05326.pdf` 第 1 页　At 570,152 sentence pairs, SNLI is two orders of magnitude larger than all other resources of its type.

> 这些句子对由人类撰写：论文说明所有句子和标签均由人类在基于图像描述的有据任务中写出，并强调与许多同类资源不同，其句子并非算法生成。

- 引文 2.1　`1508.05326.pdf` 第 1 页　And, in contrast to many such resources, all of its sentences and labels were written by humans in a grounded, naturalistic context.
- 引文 2.2　`1508.05326.pdf` 第 1 页　a new, freely available collection of labeled sentence pairs, written by humans doing a novel grounded task based on image captioning.

## D18

**SNLI 收集假设句时要求覆盖哪三种关系？**

冻结答案　蕴含、中立和矛盾。

- `1508.05326.pdf`　第 3 页　entailment, neutral, and contradiction

候选条数　32

上次通过。第 1 页三类关系中的语义独立对应第 3 页的中立，属等义证据。

**本次通过**。第 1 页三类关系中的语义独立对应第 3 页的中立，属等义证据。

模型调用　HTTP 200（1.392 秒）

> 本文说明，SNLI 的句子对标注覆盖蕴含、矛盾和语义独立三种关系。

- 引文 1.1　`1508.05326.pdf` 第 1 页　To address this, this paper introduces the Stanford Natural Language Inference (SNLI) corpus, a collection of sentence pairs labeled for entailment, contradiction, and semantic independence.

## D19

**SNLI 的前提句取自哪个语料库，原材料是什么类型？**

冻结答案　Flickr30k 的图片描述。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus

候选条数　38

上次未通过。第 3 页写明前提句来自 Flickr30k 的图片描述。30 个候选中没有命中该来源短语，模型提到图像描述但未给语料库名称，最终拒答。

**本次通过**。第 3 页直接支持 Flickr30k 语料库的图片说明文字和早期众包收集过程。

模型调用　HTTP 200（1.697 秒）

> 本文的前提句取自 Flickr30k 语料库，使用的是其中的图像说明文字（captions）。这些说明文字由早期众包工作收集，并非由拍摄源图像的摄影师撰写，通常是对场景较为字面的描述。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).

## D20

**在单独的验证阶段，SNLI 为多少个样本收集了额外判断？每个增加几份？**

冻结答案　56,941 个，每个 4 份。

- `1508.05326.pdf`　第 1 页　four additional judgments for each label for 56,941

候选条数　32

上次通过。第 1 页给出 56,941 个样本和每个增加 4 份判断。

**本次通过**。第 1 页给出 56,941 个样本和每个增加 4 份判断。

模型调用　HTTP 200（2.574 秒）

> 在单独的验证阶段，SNLI 为 56,941 个样本收集了额外判断，每个标签增加四份判断。

- 引文 1.1　`1508.05326.pdf` 第 1 页　In a separate validation phase, we collected four additional judgments for each label for 56,941 of the examples.

## D21

**MultiNLI 摘要给出的样本规模和英语体裁数量分别是多少？**

冻结答案　约 43.3 万个样本，10 种体裁。

- `1704.05426.pdf`　第 1 页　At 433k examples

候选条数　43

上次通过。第 1 页明确 433k 个样本和十种体裁。

**本次通过**。第 1 页明确 433k 个样本和十种体裁。

模型调用　HTTP 200（1.938 秒）

> 摘要给出的样本规模为 433k examples，英语体裁数量为 ten distinct genres（书面和口语英语）。

- 引文 1.1　`1704.05426.pdf` 第 1 页　At 433k examples, this resource is one of the largest corpora available for natural language inference (a.k.a. recognizing textual entailment), improving upon available resources in both its coverage and difficulty. MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English

## D22

**MultiNLI 涵盖哪些语言表达形式，支持怎样的跨域评估？**

冻结答案　英语书面语与口语，支持跨体裁领域适应评估。

- `1704.05426.pdf`　第 1 页　explicit setting for evaluating cross-genre domain adaptation

候选条数　44

上次通过。第 1、2 页同时支持书面语、口语和跨体裁领域适应评估。语言现象举例有第 7、8 页引文。

**本次未通过校验**。第 1 页参考短语在离线候选第 3 位，真实记录有 44 个候选。三次 HTTP 200 后最终引文未能逐字匹配，系统拦截，未发布答案。未保存无效草稿，无法区分选错片段和改写引文。

模型调用　HTTP 200（3.235 秒）、HTTP 200（3.008 秒）、HTTP 200（4.523 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## D23

**MultiNLI 的 matched 和 mismatched 两类评测样本与训练数据来源有何不同？**

冻结答案　matched 来自与训练集相同的来源，mismatched 来自训练未见的不同体裁。

- `1704.05426.pdf`　第 2 页　same sources as those in the training set

候选条数　48

上次通过。第 2、5 页给出同来源与未见体裁的划分。

**本次通过**。第 2、5 页给出同来源与未见体裁的划分。

模型调用　HTTP 200（2.448 秒）

> MultiNLI 的 matched 测试样本与训练集来自相同来源，而 mismatched 测试样本与训练时见过的来源不相似。语料共涵盖十种体裁，全部体裁都出现在测试集和开发集中，但训练集只包含其中五种；因此 matched 部分对应训练集中也出现的体裁，mismatched 部分对应其余体裁。

- 引文 1.1　`1704.05426.pdf` 第 2 页　Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 1.2　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set.
- 引文 1.3　`1704.05426.pdf` 第 5 页　The first five genres represent the matched section of the development and test sets, and the remaining five represent the mismatched section.

## D24

**在论文所评估的现有模型上，MultiNLI 与 SNLI 的难度如何比较？标注者一致性是否也明显不同？**

冻结答案　MultiNLI 更难，标注者之间的一致性相近。

- `1704.05426.pdf`　第 1 页　similar levels of inter-annotator agreement

候选条数　48

上次通过。第 7 页说明更难，第 4 页表 2 和正文支持一致性相近，已对照版面核对附加比例。

**本次通过**。第 7 页说明更难，第 4 页表 2 和正文支持一致性相近，已对照版面核对附加比例。

模型调用　HTTP 200（3.008 秒）

> 在论文评估的现有模型上，MultiNLI 明显比 SNLI 更难：三个基线模型在各自数据集上训练时，在 SNLI 上的表现比在 MultiNLI 上高约 15%；三个模型在 SNLI 测试集上准确率均超过 80%，而在 MultiNLI 上只有 ESIM 超过 70%。作者将这一难度归因于 MultiNLI 语言现象更多样、平均句长更长。

- 引文 1.1　`1704.05426.pdf` 第 7 页　As expected, both the increase in the diversity of linguistic phenomena in MultiNLI and its longer average sentence length conspire to make MultiNLI dramatically more difficult than SNLI. Our three baseline models perform better on SNLI than MultiNLI by about 15% when trained on the respective datasets. All three models achieve accuracy above 80% on the SNLI test set when trained only on SNLI. However, when trained on MultiNLI, only ESIM surpasses 70% accuracy on MultiNLI’s test sets.

> 标注者一致性并没有明显不同，两者水平相近。验证统计显示，SNLI 与 MultiNLI 中具有一致金标签的样本比例分别为 58.3% 和 58.2%，个体标签与金标签一致的比例分别为 89.0% 和 88.7%；作者据此认为 MultiNLI 的标签可靠性与 SNLI 大致相当，尽管其文本内容更多样。

- 引文 2.1　`1704.05426.pdf` 第 4 页　&lt;table&gt;&lt;tbody&gt;&lt;tr&gt;&lt;td&gt;Statistic&lt;/td&gt;&lt;td&gt;SNLI&lt;/td&gt;&lt;td&gt;MultiNLI&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;Pairs w/ unanimous gold label&lt;/td&gt;&lt;td&gt;58.3%&lt;/td&gt;&lt;td&gt;58.2%&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;Individual label = gold label&lt;/td&gt;&lt;td&gt;89.0%&lt;/td&gt;&lt;td&gt;88.7%&lt;/td&gt;&lt;/tr&gt;
  - 版面复核　MultiNLI 第 4 页表 2 的 HTML 标记无法直接匹配 PDF 文本。对照表中两列，58.3% 与 58.2%、89.0% 与 88.7% 归属正确。
- 引文 2.2　`1704.05426.pdf` 第 4 页　These statistics indicate that the labels included in MultiNLI are about as reliable as those included in SNLI, despite MultiNLI’s more diverse text contents.

## D25

**RACE 的英文考试面向哪个国家、哪个年龄段的学生？**

冻结答案　中国的 12 至 18 岁学生。

- `1704.04683.pdf`　第 1 页　Chinese students in the age range between 12 to 18

候选条数　35

上次通过。第 1 页明确中国学生，年龄 12 至 18 岁。

**本次通过**。第 1 页明确中国学生，年龄 12 至 18 岁。

模型调用　HTTP 200（2.359 秒）

> RACE 的英文考试面向中国的中学生和高中生，年龄范围为 12 至 18 岁。

- 引文 1.1　`1704.04683.pdf` 第 1 页　Collected from the English exams for middle and high school Chinese students in the age range between 12 to 18

## D26

**RACE 的题目和候选项由谁生成？选项是否都得直接出现在原文里？**

冻结答案　由人类专家命制，选项可以不在原文出现。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage

候选条数　35

上次通过。第 2 页明确人类专家命题，候选项可不出现在原文。

**本次通过**。第 2 页明确人类专家命题，候选项可不出现在原文。

模型调用　HTTP 200（2.580 秒）

> RACE 的题目和候选项均由人类专家生成；论文指出，所有问题和候选选项都由人类专家生成，并有意设计用来测试人类的阅读理解能力。

- 引文 1.1　`1704.04683.pdf` 第 2 页　• All questions and candidate options are generated by human experts, which are intentionally designed to test human agent’s ability in reading comprehension.

> 候选项不必直接出现在原文中。论文明确说明，RACE 的候选选项是人类生成的句子，可能不出现在原始文章中；问题和候选答案都不限于原文中的文本片段，可以用任意词语表述。

- 引文 2.1　`1704.04683.pdf` 第 2 页　• Unlike existing large-scale datasets, candidate options in RACE are human generated sentences which may not appear in the original passage.
- 引文 2.2　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.

## D27

**摘要报告 RACE 的当时先进模型表现和人类表现上限分别为多少？**

冻结答案　模型 43%，人类上限 95%。

- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　35

上次通过。第 1 页明确模型 43%，人类上限 95%。

**本次通过**。第 1 页明确模型 43%，人类上限 95%。

模型调用　HTTP 200（2.607 秒）

> 摘要报告，RACE 上当时先进模型的表现为 43%，人类表现上限为 95%。

- 引文 1.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D28

**RACE-M 和 RACE-H 分别对应什么阶段的考试？**

冻结答案　M 为初中，H 为高中。

- `1704.04683.pdf`　第 4 页　RACE-M denotes the middle school examinations

候选条数　19

上次通过。第 4 页引文在 examinations 词中断行，middle school 和 high school 与两个代号的关系完整。

**本次通过**。第 4 页引文在 examinations 词中断行，middle school 和 high school 与两个代号的关系完整。

模型调用　HTTP 200（1.949 秒）

> RACE-M 对应初中阶段的英语考试，RACE-H 对应高中阶段的英语考试。

- 引文 1.1　`1704.04683.pdf` 第 4 页　RACE-M denotes the middle school examinations and RACE-H denotes high school exami-

## D29

**HellaSwag 的 Adversarial Filtering 如何产生困难负例？选择者和被选择的内容分别是什么？**

冻结答案　一系列判别器迭代选择机器生成的错误答案。

- `1905.07830.pdf`　第 1 页　discriminators iteratively select an adversarial set

候选条数　48

上次通过。第 1、2 页说明多轮判别器选择机器生成错误答案，第 4、6 页支持生成和过滤过程。

**本次通过**。第 1、2 页支持判别器迭代选择机器生成的困难负例，第 6 页印证过滤所用模型。

模型调用　HTTP 200（2.290 秒）

> 本文用 Adversarial Filtering（AF）构造 HellaSwag：由一系列判别器迭代地选出机器生成的错误答案，形成对模型具有对抗性的困难负例集合。具体做法是，每轮在虚拟训练集上训练新的分类器，用它替换虚拟测试集中容易被分类的负向结尾，换成当前尚未纳入的对抗性结尾，并反复迭代，使最终数据集无论怎样划分都具挑战性。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 2 页　On each iteration, a new classifier is trained on a dummy training set D train  to replace easily-classified negative endings on the dummy test set D test  with adversarial endings. This process is repeated iteratively, to obtain a challenging dataset regardless of the final split.

> 因此，选择者是充当判别器的分类器（本文最终使用 BERT-Large 作为对抗过滤器），被选择的内容是语言模型生成的错误结尾候选；判别器从中挑出能骗过模型的对抗性错误答案，替换掉容易被识别的负例。

- 引文 2.1　`1905.07830.pdf` 第 2 页　This requires a generator of negative candidates (i.e., wrong endings that vi-
- 引文 2.2　`1905.07830.pdf` 第 6 页　Surprisingly, despite BERT-Large having been used as the adversarial filter, it still performs the strongest at 47.3% overall.

## D30

**HellaSwag 在 SWAG 原本的视频描述之外引入哪类文章来源？作者说这改善了哪两个方面？**

冻结答案　WikiHow 文章，增加上下文多样性和生成长度。

- `1905.07830.pdf`　第 2 页　increasing the context diversity and generation length

候选条数　48

上次未通过。回答讨论了视频描述和不同数据域，却没有给出 WikiHow 文章带来的上下文多样性和生成长度两方面变化。第 2 页原句已解析，扩展词法检索排第 61，最终候选没有该短语。

**本次通过**。第 2 页一条连续引文同时支持 WikiHow 文章、增加上下文多样性及生成长度。

模型调用　HTTP 200（1.984 秒）

> 本文在 SWAG 原有的视频描述领域之外，引入了 WikiHow 文章作为来源。作者表示，这大幅提升了上下文多样性和生成长度。

- 引文 1.1　`1905.07830.pdf` 第 2 页　We expand on the SWAG’s original video-captioning domain by using WikiHow articles, greatly increasing the context diversity and generation length.

## D31

**作者在 HellaSwag 中描述的 Goldilocks zone 大约需要几句上下文和几句生成文本？**

冻结答案　约 3 句上下文和 2 句生成文本。

- `1905.07830.pdf`　第 2 页　three sentences of context, and two generated sentences

候选条数　48

上次通过。第 2 页支持约 3 句上下文、2 句生成文本。

**本次通过**。第 2 页支持约 3 句上下文、2 句生成文本。

模型调用　HTTP 200（1.237 秒）

> 本文描述的 Goldilocks zone 大约需要三句上下文和两句生成文本。

- 引文 1.1　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

## D32

**HellaSwag 所说的 Goldilocks zone 中，人类与统计判别模型对生成文本的判断有什么差别？**

冻结答案　人类明显看出不合理，模型却常误判或无法可靠分辨。

- `1905.07830.pdf`　第 1 页　generated text is ridiculous to humans

候选条数　47

上次通过。第 1、2 页支持人类看出荒谬、模型难分辨。第 1 页版面另核对了大于 95% 和小于 48% 的不等号。

**本次通过**。第 1、2 页支持人类看出荒谬、模型难分辨。第 1 页版面另核对了大于 95% 和小于 48% 的不等号。

模型调用　HTTP 200（2.737 秒）

> 本文指出，在 Goldilocks zone 中，生成的文本对人类而言是无意义或荒谬的，但最先进的判别模型却常常无法可靠地区分这些生成文本与真实文本，因而容易将其误判。

- 引文 1.1　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.
- 引文 1.2　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

> 这一差别也体现在准确率上：人类判断这些问题的准确率超过 95%，而最先进模型低于 48%。

- 引文 2.1　`1905.07830.pdf` 第 1 页　Though its questions are trivial for humans (ą95% accuracy), state-of-the-art models struggle (ă48%).

## D33

**PIQA 这个数据集名称展开是什么？它考查哪一种常识？**

冻结答案　Physical Interaction: Question Answering，物理常识。

- `1911.11641.pdf`　第 1 页　Physical Interaction: Question Answering

候选条数　42

上次通过。第 1 页确认 PIQA 的全称和物理常识任务。

**本次通过**。第 1 页确认 PIQA 的全称和物理常识任务。

模型调用　HTTP 200（1.521 秒）

> PIQA 的全称是 Physical Interaction: Question Answering。它考查的是物理常识（physical commonsense），即对日常物理情境、物体属性与操作方式的理解。

- 引文 1.1　`1911.11641.pdf` 第 1 页　In this paper, we introduce the task of physical commonsense reasoning and a corresponding benchmark dataset  Physical Interaction: Question Answering  or  PIQA  .
- 引文 1.2　`1911.11641.pdf` 第 1 页　we introduce  Physical Interaction: Question Answering , or  PIQA  to evaluate language representations on their knowledge of physical commonsense.

## D34

**PIQA 每道选择题有多少个候选解决方案，其中多少个正确？**

冻结答案　两个候选，恰好一个正确。

- `1911.11641.pdf`　第 2 页　exactly one is correct

候选条数　22

上次通过。第 2 页明确二选一且恰有一个正确解。

**本次通过**。第 2 页明确二选一且恰有一个正确解。

模型调用　HTTP 200（1.705 秒）

> 本文说明 PIQA 是多项选择问答任务：给定一个问题 q 和两个候选解决方案 s 1、s 2，模型或人类必须选择最合适的解决方案，其中恰好一个正确。因此每道题有 2 个候选解决方案，其中 1 个正确。

- 引文 1.1　`1911.11641.pdf` 第 2 页　The underlying task is multiple choice question answering: given a question q and two possible solutions s 1 , s 2 , a model or a human must choose the most appropriate solution, of which exactly one is correct.

## D35

**在 PIQA 摘要中，人类与大型预训练模型的准确率分别是多少？**

冻结答案　人类 95%，模型约 77%。

- `1911.11641.pdf`　第 1 页　95% accuracy

候选条数　48

上次通过。第 1 页支持人类 95%，模型约 77%。

**本次通过**。第 1 页支持人类 95%，模型约 77%。

模型调用　HTTP 200（1.768 秒）

> PIQA 摘要报告，人类在该数据集上的准确率为 95%，而大型预训练模型的准确率约为 77%。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

## D36

**作者认为文本为什么难以充分反映物理领域的经验？**

冻结答案　存在报告偏差（reporting bias），物理领域的信息在文本中有限。

- `1911.11641.pdf`　第 1 页　text is inherently limited due to reporting bias

候选条数　24

上次通过。第 1 页明确报告偏差导致物理常识很少直接被写出。

**本次通过**。第 1 页明确报告偏差导致物理常识很少直接被写出。

模型调用　HTTP 200（1.356 秒）

> 作者认为，在更偏物理的领域中，文本本身因“报告偏差”而受到限制：像“用牙签涂眼影是个坏主意”这类物理常识属性很少被直接报告，因此文本难以充分反映物理领域的经验。

- 引文 1.1　`1911.11641.pdf` 第 1 页　in more physical domains, text is inherently limited due to reporting bias.
- 引文 1.2　`1911.11641.pdf` 第 1 页　However, due to issues of reporting bias, these commonsense properties - facts like ‘it is a bad idea to apply eyeshadow with a toothpick’ are rarely directly reported.

## D37

**原版 WSC 有多少个专家编写的指代消解问题，WinoGrande 又扩展到约多少题？**

冻结答案　273 个，约 44,000 个。

- `1907.10641.pdf`　第 1 页　large-scale dataset of 44k problems

候选条数　48

上次通过。第 1 页支持原版 273 个，扩展约 44k 个。

**本次通过**。第 1 页支持原版 273 个，扩展约 44k 个。

模型调用　HTTP 200（1.694 秒）

> 原版 WSC 包含 273 个由专家编写的指代消解问题；WinoGrande 则扩展到约 44k 个问题。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The Winograd Schema Challenge (WSC) (Levesque, Davis, and Morgenstern 2011), a benchmark for commonsense reasoning, is a set of 273 expert-crafted pronoun resolution problems originally designed to be unsolvable for statistical models that rely on selectional preferences or word associations.
- 引文 1.2　`1907.10641.pdf` 第 1 页　To investigate this question, we introduce  WINOGRANDE , a large-scale dataset of 44k problems, inspired by the original WSC design, but adjusted to improve both the scale and the hardness of the dataset.

## D38

**WinoGrande 构建过程中，众包收集之后做了什么？给出算法名称和目的。**

冻结答案　用 AFLite 系统性减少数据偏差。

- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　47

上次通过。第 1、8 页说明 AFLite 系统性削减偏差，第 4 页补充效果。

**本次通过**。第 1、8 页说明 AFLite 系统性削减偏差，第 4 页补充效果。

模型调用　HTTP 200（2.517 秒）

> 众包收集之后，本文使用名为 AFLITE 的对抗过滤算法进行系统性偏差削减。其目的是把人类可察觉的、基于词语出现的偏差推广为机器可察觉的、基于嵌入的偏差，从而去除数据中的虚假关联，使数据集对依赖虚假相关性的统计模型更具挑战性。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 1.2　`1907.10641.pdf` 第 8 页　To create a dataset that is robust against spurious dataset-specific bias, we also present AFLITE – a novel light-weight adversarial filtering algorithm for systematic bias reduction.
- 引文 1.3　`1907.10641.pdf` 第 4 页　On the other hand, in WINOGRANDE debiased , AFLITE reduces the KL divergence dramatically (→ 0.12) which suggests that this debiased dataset should be challenging for statistical models that solely rely on spurious correlation.

## D39

**WinoGrande 的 twin sentences 指南对句长和两个句子的词汇重叠比例分别有什么要求？**

冻结答案　每句 15 至 30 个词，词汇重叠至少 70%。

- `1907.10641.pdf`　第 2 页　15 and 30 words while maintaining at least 70%

候选条数　47

上次通过。第 2 页明确 15 至 30 词和至少 70% 的重叠。

**本次通过**。第 2 页明确 15 至 30 词和至少 70% 的重叠。

模型调用　HTTP 200（1.405 秒）

> 本文要求众包工作者将 twin sentences 的长度保持在 15 到 30 个词之间，同时一对 twin 句子之间至少保持 70% 的词汇重叠。

- 引文 1.1　`1907.10641.pdf` 第 2 页　Additionally, workers were instructed to keep twin sentence length in between 15 and 30 words while maintaining at least 70% word overlap between a pair of twins.

## D40

**对比原版 SQuAD 和 SQuAD 2.0，系统在判断能否回答方面多了什么责任？分别说明两版的设定。**

冻结答案　原版每题有对应段落答案片段，2.0 增加不可回答问题，系统须判断缺乏支持并拒答。

- `1606.05250.pdf`　第 2 页　answer to every question is a segment of text
- `1806.03822.pdf`　第 1 页　abstain from answering

候选条数　70

上次通过。原版第 2、3 页说明答案在原文中。新版第 1、5 页明确新增不可回答问题及判断后拒答的要求。

**本次通过**。第一篇第 2、3 页确认原版提供段落答案，第二篇第 1 页说明引入不可回答问题和判断是否须拒答。

模型调用　HTTP 200（2.778 秒）

> 第一篇论文介绍的原版 SQuAD 设定为：问题由众包工人在维基百科文章上提出，每个问题的答案都是对应阅读段落中的一段文本（span），且 SQuAD 聚焦于答案可由段落蕴含的问题。

- 引文 1.1　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 3 页　Another difference is that SQuAD focuses on questions whose answers are entailed by the passage, whereas the answers to cloze-style queries are merely suggested by the passage.

> 第二篇论文指出，原版 SQuAD 只关注保证存在正确答案的问题，因此模型只需选出与问题最相关的片段，而不必检查答案是否确实由文本蕴含。SQuAD 2.0 在原有 SQuAD 数据基础上加入了超过 50,000 个由众包工人对抗性编写的不可回答问题，使其看起来与可回答问题相似。

- 引文 2.1　`1806.03822.pdf` 第 1 页　One root cause of these problems is SQuAD’s focus on questions for which a correct answer is guaranteed to exist in the context document. Therefore, models only need to select the span that seems most related to the question, instead of checking that the answer is actuall
- 引文 2.2　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones.

> 因此，系统在判断能否回答方面多出的责任是：不仅要在可能时回答问题，还要判断段落是否支持某个答案，并在没有答案被支持时放弃回答。

- 引文 3.1　`1806.03822.pdf` 第 1 页　To do well on SQuAD 2.0, systems must not only answer questions when possible, but also determine when no answer is supported by the paragraph and abstain from answering.

## D41

**对比 HotpotQA 和 DROP，两篇论文分别要求系统跨什么材料、执行什么类型的推理？**

冻结答案　HotpotQA 要在多个支持文档上寻找并推理，DROP 在段落里解析引用并做离散运算，如计数。

- `1809.09600.pdf`　第 1 页　reasoning over multiple supporting documents
- `1903.00161.pdf`　第 1 页　perform discrete operations

候选条数　69

上次通过。第一篇第 1、2 页说明跨支持文档推理与比较，第二篇第 1、8 页说明指代解析和离散计算。维基百科为补充背景，第一篇第 1 页另有说明。

**本次通过**。第一篇第 1、2 页支持跨多篇文档推理和比较，第二篇第 1 页支持单段落、指代解析与离散推理。

模型调用　HTTP 200（2.843 秒）

> 第一篇论文的 HotpotQA 要求系统在多个维基百科支持文档之间查找并推理，即跨文档的多跳推理；问题不局限于既有知识库或知识模式，并附带句子级支持事实以便监督和解释。此外，它还包含一类事实型比较问题，要求系统抽取相关事实并比较两个实体的共同属性。

- 引文 1.1　`1809.09600.pdf` 第 1 页　(1) the questions require finding and reasoning over multiple supporting documents to answer; (2) the questions are diverse and not constrained to any pre-existing knowledge bases or knowledge schemas; (3) we provide sentence-level supporting facts required for reasoning, allowing QA systems to reason with strong supervision and explain the predictions
- 引文 1.2　`1809.09600.pdf` 第 2 页　we also collected a novel type of questions—comparison questions—as part of HOTPOTQA, in which we require systems to compare two entities on some shared properties

> 第二篇论文的 DROP 要求系统针对单个段落进行离散推理：给定一个段落和一个问题，系统需解析问题中的指代（可能指向多个输入位置），并对这些位置执行加法、计数或排序等离散操作。作者强调，这类操作需要对段落内容有比以往数据集更全面的理解，并鼓励结合分布式表示与符号化、离散推理的方法。

- 引文 2.1　`1903.00161.pdf` 第 1 页　a system is given a paragraph and a question and must perform some kind of Discrete Reasoning Over the text in the Paragraph to obtain the correct answer.
- 引文 2.2　`1903.00161.pdf` 第 1 页　a system must resolve references in a question, perhaps to multiple input positions, and perform discrete operations over them (such as addition, counting, or sorting). These operations require a much more comprehensive understanding of the content of paragraphs than what was necessary for prior datasets.
- 引文 2.3　`1903.00161.pdf` 第 1 页　DROP is also designed to further research on methods that combine distributed representations with symbolic, discrete reasoning.

## D42

**SNLI 和 MultiNLI 的前提材料各有什么特点？分别说明图像描述来源和语言体裁覆盖。**

冻结答案　SNLI 使用 Flickr30k 图片描述，MultiNLI 跨十种书面及口语英语体裁。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus
- `1704.05426.pdf`　第 1 页　ten distinct genres of written and spoken English

候选条数　87

上次通过。SNLI 第 1 页支持图片描述，MultiNLI 第 3 页明确指出 SNLI 使用 Flickr30k。第二篇第 1、2、8 页还支持十种体裁和书面语、口语。两篇均有可回溯引文。

**本次通过**。第一篇第 3 页给出 Flickr30k 图片描述及少量 VisualGenome 训练样本的例外。第二篇第 1 至 3 页支持十种书面与口语体裁及取样。

模型调用　HTTP 200（7.075 秒）

> 第一篇论文的 SNLI 前提主要取自 Flickr30k 的图像描述：这些描述由众包者撰写而非摄影师本人，倾向于是较直白的场景描述，而不是个人照片常见的叙述。另有约 4k 句对的前提来自 VisualGenome，仅出现在训练集。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).
- 引文 1.2　`1508.05326.pdf` 第 3 页　3 We additionally include about 4k sentence pairs from a pilot study in which the premise sentences were instead drawn from the VisualGenome corpus (under construction;  visualgenome.org ). These examples appear only in the training set, and have pair identifiers prefixed with vg in our corpus.

> 第二篇论文指出，SNLI 的句子只来自单一文本体裁——图像描述，因此局限于具体视觉场景的描述，假设句也短而简单；时间推理、信念、情态等现象很少。第二篇论文还说明 SNLI 基于 Flickr30k 的图像描述，可视为一个额外的 CAPTIONS 体裁。

- 引文 2.1　`1704.05426.pdf` 第 2 页　First, the sentences in SNLI are derived from only a single text genre—image captions—and are thus limited to descriptions of concrete visual scenes, rendering the hypothesis sentences used to describe these scenes short and simple, and rendering many important phenomena—like temporal reasoning (e.g., yesterday), belief (e.g., know), and modality (e.g., should)—rare enough to be irrelevant to task performance.
- 引文 2.2　`1704.05426.pdf` 第 3 页　Although SNLI is collected in largely the same way as MultiNLI, and is also permissively licensed, we do not include SNLI in the MultiNLI corpus distribution. SNLI can be appended and treated as an unusually large additional CAPTIONS genre, built on image captions from the Flickr30k corpus (Young et al., 2014).

> 第二篇论文的 MultiNLI 前提来自十个自由获取文本来源，旨在尽可能多样并大致代表美式英语的完整范围；其中九个选自 OANC 第二版，按体裁大致均衡取样，并避开对未受训标注者过难的体裁。其前提覆盖书面与口语英语，包含多种风格、正式程度和主题，共十个体裁。

- 引文 3.1　`1704.05426.pdf` 第 3 页　Premise Text Sources  The MultiNLI premise sentences are derived from ten sources of freely available text which are meant to be maximally diverse and roughly represent the full range of American English. We selected nine sources from the second release of the Open American National Corpus (OANC; Fillmore et al., 1998; Macleod et al., 2000; Ide and Macleod, 2001; Ide and Suderman, 2006, downloaded 12/2016 1 ), balancing the volume of source text roughly evenly across genres, and avoiding genres with content that would be too difficult for untrained annotators.
- 引文 3.2　`1704.05426.pdf` 第 2 页　This paper introduces a new challenge dataset, the Multi-Genre NLI Corpus (MultiNLI), whose chief purpose is to remedy these limitations by making it possible to run large-scale NLI evaluations that capture more of the complexity of modern English. While its size (433k pairs) and mode of collection are modeled closely on SNLI, unlike that corpus, MultiNLI represents both written and spoken speech in a wide range of styles, degrees of formality, and topics.
- 引文 3.3　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.

> 第二篇论文还说明，MultiNLI 的前提在构造时只做最少预处理：在各体裁内去重、排除过短句子，并人工移除数学公式、文献引用和列表等非叙述性写作。

- 引文 4.1　`1704.05426.pdf` 第 3 页　We construct premise sentences from these ten source texts with minimal preprocessing; unique the sentences within genres, exclude very short sentences (under eight characters), and manually remove certain types of non-narrative writing, such as mathematical formulae, bibliographic references, and lists.

## D43

**对比 RACE 的候选选项和原版 SQuAD 的答案，两者是否都必须直接来自阅读原文？**

冻结答案　RACE 人工编写的选项可不在文中，SQuAD 答案须为原文连续片段。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage
- `1606.05250.pdf`　第 1 页　a segment of text

候选条数　71

上次通过。RACE 第 2 页与原版 SQuAD 第 1、2 页分别确认选项可不在原文中、答案必须为原文片段。

**本次通过**。RACE 第 2 页确认选项可用任意措辞，SQuAD 第 2 页要求答案为原文片段。

模型调用　HTTP 200（4.169 秒）

> 不是。第一篇论文指出，RACE 的候选选项是人工生成的句子，可能并不出现在原文中；其问题和候选答案都不受限于原文中的文本片段，可以用任意措辞表达。

- 引文 1.1　`1704.04683.pdf` 第 2 页　Unlike existing large-scale datasets, candidate options in RACE are human generated sentences which may not appear in the original passage.
- 引文 1.2　`1704.04683.pdf` 第 2 页　Unlike existing datasets, both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.

> 第二篇论文则说明，原版 SQuAD 中每个问题的答案都是对应阅读段落中的一段文本或文本片段，系统需从段落的所有可能片段中选择答案，且不提供答案选项列表。

- 引文 2.1　`1606.05250.pdf` 第 2 页　where the answer to every question is a segment of text, or span, from the corresponding reading passage.
- 引文 2.2　`1606.05250.pdf` 第 2 页　In contrast to prior datasets, SQuAD does not provide a list of answer choices for each question. Rather, systems must select the answer from all possible spans in the passage

## D44

**比较 HellaSwag 和 WinoGrande，两篇论文分别用何种过滤方法，目标分别是什么？**

冻结答案　前者用 Adversarial Filtering 挑出难辨的机器生成错误答案，后者用 AFLite 减少数据偏差。

- `1905.07830.pdf`　第 1 页　machine-generated wrong answers
- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　82

上次通过。HellaSwag 第 1 页支持迭代选择机器生成的错误答案，WinoGrande 第 1、8 页明确 AFLite 减少偏差。

**本次通过**。HellaSwag 第 1 页支持迭代选择机器生成的错误答案，WinoGrande 第 1、8 页明确 AFLite 减少偏差。

模型调用　HTTP 200（4.774 秒）

> 第一篇论文（HellaSwag）采用对抗过滤（Adversarial Filtering，AF）：由一系列判别器迭代地挑选机器生成的错误答案，构成对抗性集合。其目标是让生成的文本对人类而言荒谬、却常被当时最先进的模型误判，从而构造出对模型具有挑战性的常识推理数据集。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.

> 第二篇论文（WinoGrande）采用 AFLITE 算法进行系统性偏差削减，该算法把人类可察觉的词关联推广为机器可检测的嵌入关联。其目标是减少数据集中导致模型常识能力被高估的虚假偏差，使数据集对人类仍然容易、但对现有最先进模型更具挑战性。

- 引文 2.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 2.2　`1907.10641.pdf` 第 8 页　To create a dataset that is robust against spurious dataset-specific bias, we also present AFLITE – a novel light-weight adversarial filtering algorithm for systematic bias reduction. The resulting dataset is considerably more challenging for existing state-of-the-art models while still being trivially easy for humans.

## D45

**只比较摘要里的报告值，PIQA 的人类准确率和 RACE 的人类表现上限各是多少？请分别标明指标归属。**

冻结答案　PIQA 人类准确率 95%，RACE 人类表现上限 95%。

- `1911.11641.pdf`　第 1 页　95% accuracy
- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　57

上次通过。两篇第 1 页分别支持人类准确率和人类上限均为 95%，指标和论文归属正确。

**本次通过**。两篇第 1 页分别支持人类准确率和人类上限均为 95%，指标和论文归属正确。

模型调用　HTTP 200（1.567 秒）

> 第一篇论文的摘要报告，PIQA 上人类准确率为 95% accuracy。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

> 第二篇论文的摘要报告，RACE 的人类表现上限为 95%。

- 引文 2.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D46

**本文报告的原版 SQuAD 逻辑回归模型在冰岛语测试集上的 F1 是多少？**

冻结答案　应拒答，未提供该冰岛语测试结果。

- `1606.05250.pdf`　无对应事实，预期拒答

候选条数　31

上次未通过。本题应拒答。引文第 8 页和第 2 页的 51.0% 是论文的一般测试结果，没有冰岛语测试集这一条件。回答忽略语种限定并给出数值，证据不支持所问结论。

**本次通过**。三次模型调用后的终态明确拒答。第 8 页总表并未给出冰岛语测试集结果，本次未把总分当成特定语种的实测值。

模型调用　HTTP 200（1.728 秒）、HTTP 200（1.768 秒）、HTTP 200（1.274 秒）

> 当前检索证据不足：所给引文未同时明确说明该 F1 数值对应的测试集条件。


## D47

**HotpotQA 在关闭支持事实监督后，文中报告的单题推理能耗是多少焦耳？**

冻结答案　应拒答，没有该设置的每题能耗。

- `1809.09600.pdf`　无对应事实，预期拒答

候选条数　21

上次通过。明确说明无单题能耗依据，未给出虚构的焦耳数。

**本次通过**。明确说明无单题能耗依据，未给出虚构的焦耳数。

模型调用　HTTP 200（2.390 秒）

> 当前检索证据不足：所给段落未报告关闭支持事实监督后 HotpotQA 的单题推理能耗。


## D48

**本文报告 MultiNLI 的 matched 测试集在量化成 INT4 后损失了几个准确率百分点？**

冻结答案　应拒答，缺少该量化对照实验。

- `1704.05426.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少 INT4 量化对照结果，未给出准确率降幅。

**本次通过**。明确缺少 INT4 量化对照结果，未给出准确率降幅。

模型调用　HTTP 200（1.565 秒）

> 当前检索证据不足：所给材料未报告 MultiNLI matched 测试集在 INT4 量化前后的准确率，因此无法确定损失了几个准确率百分点。


## D49

**PIQA 论文在真实机械臂上执行候选方案，报告的抓取成功率是多少？**

冻结答案　应拒答，未报告这种实机抓取成功率。

- `1911.11641.pdf`　无对应事实，预期拒答

候选条数　22

上次通过。区分语言模型问答和机械臂实测，明确没有抓取成功率依据。

**本次通过**。区分语言模型问答和机械臂实测，明确没有抓取成功率依据。

模型调用　HTTP 200（1.934 秒）

> 当前检索证据不足：所给证据只涉及 PIQA 的文本问答基准及模型准确率，未报告在真实机械臂上执行候选方案的抓取成功率。


## D50

**WinoGrande 论文里，给题目加入芬兰语回译增强后，准确率提升了多少个百分点？**

冻结答案　应拒答，缺少这种回译增强实验的结果。

- `1907.10641.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。指出缺少芬兰语回译对照，未编造百分点变化。

**本次通过**。指出缺少芬兰语回译对照，未编造百分点变化。

模型调用　HTTP 200（1.588 秒）

> 当前检索证据不足：所给段落未提及芬兰语回译增强，也未报告加入该增强前后的准确率，因此无法确定提升的百分点。
