# 四轮复测逐题记录

页码按 PDF 文件页序计。上次取前三轮最近联合复测和第四轮首次盲测。核对过程和计分规则见[验收报告](README.md)。

## B01

**Layer Normalization 在一次计算中用哪些神经元、多少个训练样本的输入来计算均值和方差？**

冻结答案　同一层神经元的输入，针对单个训练样本。

- `1607.06450v1.pdf`　第 1 页　neurons in a layer on a single training case

候选条数　48

上次通过。同层神经元的输入，按单个样本统计，第 1、2 页直接说明。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.208 秒）

> 本文说明，Layer Normalization 在一次计算中，用同一层内所有神经元的求和输入来计算归一化所需的均值和方差，并且这些统计量是在单个训练样本上得到的；同一层的所有隐藏单元共享同一组归一化项，而不同训练样本各有不同的归一化项。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case.
- 引文 1.2　`1607.06450v1.pdf` 第 2 页　under layer normalization, all the hidden units in a layer share the same normalization terms µ and σ, but different training cases have different normalization terms.

## B02

**Layer Normalization 在训练和测试阶段采用的计算是否相同？**

冻结答案　训练和测试执行相同计算。

- `1607.06450v1.pdf`　第 1 页　same computation at training and test times

候选条数　48

上次通过。第 1 页直接说明训练和测试使用相同计算。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.670 秒）

> 相同。本文明确指出，与批归一化不同，层归一化在训练和测试阶段执行完全相同的计算。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　Unlike batch normalization, layer normalization performs exactly the same computation at training and test times.

## B03

**将 Layer Normalization 用在循环神经网络时，归一化统计量按什么时间粒度计算？论文称这对隐藏状态有什么作用？**

冻结答案　每个时间步单独计算，稳定隐藏状态的动态变化。

- `1607.06450v1.pdf`　第 1 页　normalization statistics separately at each time step

候选条数　48

上次通过。每个时间步分别统计并稳定隐藏状态，见第 1 页。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.801 秒）

> 本文指出，将 Layer Normalization 用于循环神经网络时，归一化统计量在每个时间步分别计算。论文称，这一方法对稳定循环网络中的隐藏状态动态非常有效。

- 引文 1.1　`1607.06450v1.pdf` 第 1 页　It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks.

## B04

**与每个数据样本只做一次更新的标准策略梯度相比，PPO 允许怎样重复利用采样数据？**

冻结答案　对采样数据进行多个轮次的小批量更新。

- `1707.06347v2.pdf`　第 1 页　multiple epochs of minibatch updates

候选条数　38

上次通过。第 1 页完整给出多个轮次的小批量更新。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.454 秒）

> 标准策略梯度方法对每个数据样本只做一次梯度更新；本文提出的 PPO 则通过新的目标函数，允许对采样数据做多个 epoch 的小批量更新。具体而言，PPO 在从策略采样数据与在采样数据上执行若干轮优化之间交替进行。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Whereas standard policy gra- dient methods perform one gradient update per data sample, we propose a novel objective function that enables multiple epochs of minibatch updates.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.

## B05

**PPO 论文比较的 surrogate objective 版本中，哪一种表现最好？**

冻结答案　裁剪概率比的版本。

- `1707.06347v2.pdf`　第 1 页　clipped probability ratios performs best

候选条数　40

上次通过。第 1 页直接说明裁剪概率比的版本表现最佳。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.699 秒）

> 本文比较了多种 surrogate objective 版本，发现采用裁剪概率比的版本表现最好。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　Our experiments compare the performance of various different versions of the surrogate objec- tive, and find that the version with the clipped probability ratios performs best.

## B06

**PPO 论文在 OpenAI Gym 使用 MuJoCo 物理引擎的任务中，每个任务训练多少个时间步？**

冻结答案　每个任务一百万个时间步。

- `1707.06347v2.pdf`　第 6 页　one million timesteps of training on each one

候选条数　37

上次通过。第 6 页给出每个 MuJoCo 任务一百万个时间步。

**本次通过**。引用第6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.796 秒）、HTTP 200 succeeded（0.695 秒）

> 本文在 OpenAI Gym 中实现、使用 MuJoCo 物理引擎的 7 个模拟机器人任务上，每个任务训练 one million timesteps。

- 引文 1.1　`1707.06347v2.pdf` 第 6 页　Namely, we used 7 simulated robotics tasks2 implemented in OpenAI Gym [Bro+16], which use the MuJoCo [TET12] physics engine. We do one million timesteps of training on each one.

## B07

**ZeRO 摘要报告的超大模型训练用了多少块 GPU，吞吐量是多少 Petaflops？**

冻结答案　400 块 GPU，15 Petaflops。

- `1910.02054v3.pdf`　第 1 页　400 GPUs, achieving throughput of 15 Petaflops

候选条数　48

上次通过。摘要同时支持 400 块 GPU 与 15 Petaflops。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.818 秒）

> ZeRO 摘要报告，其在 400 块 GPU 上训练了超过 100B 参数的大模型，吞吐量为 15 Petaflops。

- 引文 1.1　`1910.02054v3.pdf` 第 1 页　We implement and evaluate ZeRO: it trains large models of over 100B parameter with super-linear speedup on 400 GPUs, achieving throughput of 15 Petaflops.

## B08

**ZeRO-DP 仅对优化器状态分区时，相比普通 DP 节省内存的倍数是多少？通信量如何变化？**

冻结答案　内存需求降至原来的四分之一（4 倍缩减），通信量与 DP 相同。

- `1910.02054v3.pdf`　第 2 页　4x memory reduction, same communication volume as DP

候选条数　48

上次通过。第 2 页明确 4 倍缩减、通信量相同，第 13 页印证。

**本次通过**。引用第2、13页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.880 秒）

> 仅对优化器状态分区时，ZeRO-DP 相比普通 DP 最多可节省 4x 内存；通信量保持不变，与普通 DP 相同。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　1) Optimizer State Partitioning (P os ): 4x memory reduction, same communication volume
- 引文 1.2　`1910.02054v3.pdf` 第 13 页　i) ZeRO-DP incurs no additional communication using P os  and P g , while enabling up to 8x memory reduction

## B09

**ZeRO-DP 在梯度和优化器状态之外再对参数分区，论文以 64 块 GPU 为例报告了怎样的内存缩减和通信量变化？**

冻结答案　内存缩减 64 倍，通信量增加 50%。

- `1910.02054v3.pdf`　第 2 页　64x memory reduction

候选条数　48

上次通过。第 2 页支持 64 倍缩减、通信量增加 50%。第 10、11 页分别印证分阶段算例，已复核版面。

**本次通过**。引用第2、11页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.188 秒）

> 论文指出，在优化器状态和梯度分区之外再对参数分区后，以 64 块 GPU 为例，7.5B 参数模型的模型状态内存从标准数据并行的 120 GB 降至 1.9 GB；三个阶段累计可将每个数据并行进程的模型状态内存分别最多缩减 4x、8x 和 N d 倍。

- 引文 1.1　`1910.02054v3.pdf` 第 11 页　As the example in Figure 1, a 7.5 B parameter Nd model requires 1.9 GB of model-state memory using P os + p + g  with 64-way DP (N d  = 64), while requiring 120 GB with standard DP.
  - 版面复核　第 11 页 5.3 节公式分母影响读取顺序，图文对照确认 7.5B 模型、64 路、1.9 GB 和 120 GB。
- 引文 1.2　`1910.02054v3.pdf` 第 11 页　The three phases of partitioning P os , P os + g , and P os + g + p  reduces the memory consumption of each data parallel process on model states by up to 4x, 8x, and N d  respectively.

> 通信方面，论文以 64 块 GPU 为例报告：内存缩减为 64x，同时通信量有适度的 50% 增加。

- 引文 2.1　`1910.02054v3.pdf` 第 2 页　For example, splitting across 64 GPUs (N d  = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume.

## B10

**ViT 如何将一张图像转换为 Transformer 的输入序列？**

冻结答案　图像分成图块，将每个图块做线性嵌入，并以嵌入序列作为输入。

- `2010.11929v2.pdf`　第 1 页　sequence of linear embeddings of these patches

候选条数　48

上次通过。第 3 页说明图像切块、展平、线性嵌入和序列输入，同时支持分类标记和位置信息。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.658 秒）

> 本文先将二维图像切分为固定大小的图像块，再把每个图像块展平并线性嵌入，得到与 NLP 中词元同等对待的嵌入序列，作为标准 Transformer 的输入。

- 引文 1.1　`2010.11929v2.pdf` 第 1 页　To do so, we split an image into patches and provide the sequence of linear embeddings of these patches as an input to a Transformer. Image patches are treated the same way as tokens (words) in an NLP application.
- 引文 1.2　`2010.11929v2.pdf` 第 3 页　To handle 2D images, we reshape the image x ∈ RH×W×C into a sequence of flattened 2D patches xp ∈ RN×(P2·C) , where (H, W) is the resolution of the original image, C is the number of channels, (P, P) is the resolution of each image patch, and N = HW/P 2  is the resulting number of patches, which also serves as the effective input sequence length for the Transformer.

> 随后，本文为这些图像块嵌入加上位置嵌入以保留位置信息，并在序列前加入一个可学习的分类标记，最终把得到的向量序列送入标准 Transformer 编码器。

- 引文 2.1　`2010.11929v2.pdf` 第 3 页　We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder. In order to perform classification, we use the standard approach of adding an extra learnable “classification token” to the sequence.
- 引文 2.2　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.

## B11

**ViT 使用哪种维度的 position embeddings？这些嵌入是否可学习？**

冻结答案　采用可学习的一维位置嵌入。

- `2010.11929v2.pdf`　第 3 页　learnable 1D position embeddings

候选条数　48

上次通过。第 3 页给出标准可学习一维位置嵌入，第 8 页补充其编码图像内距离。

**本次通过**。引用第3、4、8页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.072 秒）

> 本文使用标准的可学习一维位置嵌入，将其加到 patch 嵌入上以保留位置信息；作者表示未观察到更高级的二维感知位置嵌入带来显著性能提升。

- 引文 1.1　`2010.11929v2.pdf` 第 3 页　Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4).

> 这些位置嵌入在初始化时不包含 patch 的二维位置信息，patch 之间的空间关系需要从头学习；模型在相似度中学习到距离和行列结构。

- 引文 2.1　`2010.11929v2.pdf` 第 4 页　Other than that, the position embeddings at initialization time carry no information about the 2D positions of the patches and all spatial relations between the patches have to be learned from scratch.
- 引文 2.2　`2010.11929v2.pdf` 第 8 页　After the projection, a learned position embedding is added to the patch representations. Figure 7 (center) shows that the model learns to encode distance within the image in the similarity of position embeddings, i.e. closer patches tend to have more similar position embeddings.

## B12

**ViT 论文在介绍预训练数据集时，列出的 JFT 类别数和高分辨率图片数分别是多少？**

冻结答案　约 1.8 万类（18k），3.03 亿张高分辨率图片（303M）。

- `2010.11929v2.pdf`　第 4 页　18k classes and 303M high-resolution images

候选条数　48

上次通过。第 4 页同时给出 18k 类及 303M 张高分辨率图片。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.038 秒）

> 本文在介绍预训练数据集时指出，JFT 有 18k 个类别和 303M 张高分辨率图片。

- 引文 1.1　`2010.11929v2.pdf` 第 4 页　and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images.

## B13

**Switch Transformer 的简化路由策略把每个 token 送往几个专家？对路由计算有什么影响？**

冻结答案　只到一个专家，减少路由计算。

- `2101.03961v3.pdf`　第 6 页　only a single expert

候选条数　47

上次通过。第 6 页的原句支持单专家和降低路由计算。

**本次通过**。引用第6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.160 秒）

> 本文的简化路由策略将每个 token 只路由到一个专家，即采用 k = 1 的 Switch 层。作者指出，这一简化在保持模型质量的同时减少了路由计算，并带来更好的表现。

- 引文 1.1　`2101.03961v3.pdf` 第 6 页　Contrary to these ideas, we instead use a simplified strategy where we route to only a single expert. We show this simplification preserves model quality, reduces routing computation and performs better. This k = 1 routing strategy is later referred to as a Switch layer.

> 具体而言，由于每个 token 只被送往一个专家，路由器的计算量得以降低；同时每个专家的批次大小（专家容量）至少可以减半，路由实现也被简化，通信成本随之下降。

- 引文 2.1　`2101.03961v3.pdf` 第 6 页　The benefits for the Switch layer are three-fold: (1) The router computation is reduced as we are only routing a token to a single expert. (2) The batch size (expert capacity) of each expert can be at least halved since each token is only being routed to a single expert. 3  (3) The routing implementation is simplified and communication costs are reduced.

## B14

**Switch Transformers 在相同计算资源下，相对于 T5-Base 和 T5-Large 的预训练最高加速多少倍？**

冻结答案　最高 7 倍。

- `2101.03961v3.pdf`　第 1 页　up to 7x increases in pre-training speed

候选条数　48

上次通过。第 1 页给出同等计算资源下预训练最高加速 7 倍，第 13、14 页提供具体模型比较。

**本次通过**。引用第1、13、14页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.607 秒）

> 本文摘要报告，基于 T5-Base 和 T5-Large 设计的模型在相同计算资源下可将预训练速度提高至多 7x。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　We design models based off T5-Base and T5-Large (Raffel et al., 2019) to obtain up to 7x increases in pre-training speed with the same computational resources.

> 具体而言，64 专家的 Switch-Base 模型达到与 T5-Base 相近困惑度所需的时间为后者的七分之一；而 Switch-Base 相对 T5-Large 的墙钟加速为 2.5x。

- 引文 2.1　`2101.03961v3.pdf` 第 13 页　In this setting, our Switch-Base 64 expert model trains in one-seventh the time that it would take the T5-Base to get similar perplexity.
- 引文 2.2　`2101.03961v3.pdf` 第 14 页　Right Plot: As before, on a wall-clock basis, we find that Switch-Base is still faster, and yields a 2.5x speedup over T5-Large.

## B15

**Switch Transformers 摘要将 MoE 难以广泛应用归因于哪三个问题？**

冻结答案　复杂性、通信成本、训练不稳定。

- `2101.03961v3.pdf`　第 1 页　complexity, communication costs, and training instability

候选条数　48

上次通过。摘要给出复杂性、通信成本与训练不稳定。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.784 秒）

> 本文摘要指出，尽管 MoE 已取得若干显著成功，其广泛应用仍受到三个问题阻碍：复杂性、通信成本和训练不稳定性。

- 引文 1.1　`2101.03961v3.pdf` 第 1 页　However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs, and training instability.

## B16

**InstructGPT 的人工评估中，哪种规模的 InstructGPT 输出比 175B GPT-3 更受偏好？是在什么提示分布下？**

冻结答案　1.3B 的 InstructGPT，在作者的提示分布上。

- `2203.02155v1.pdf`　第 1 页　on our prompt distribution, outputs from the 1.3B

候选条数　48

上次通过。第 1、2 页给出 1.3B 相对 175B 的偏好及作者 API 提示分布。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.031 秒）

> 本文报告，在作者自己的提示分布上进行人工评估时，1.3B 参数的 InstructGPT 模型输出比 175B GPT-3 的输出更受偏好，尽管参数量少 100 倍。图 1 的说明进一步指出，这一比较是在本文的 API 提示分布上进行的，且 1.3B PPO-ptx 模型的输出比 175B GPT-3 的输出更受偏好。

- 引文 1.1　`2203.02155v1.pdf` 第 1 页　In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.
- 引文 1.2　`2203.02155v1.pdf` 第 2 页　Figure 1: Human evaluations of various models on our API prompt distribution, evaluated by how often outputs from each model were preferred to those from the 175B SFT model. Our InstructGPT models (PPO-ptx) as well as its variant trained without pretraining mix (PPO) significantly outperform the GPT-3 baselines (GPT, GPT prompted); outputs from our 1.3B PPO-ptx model are preferred to those from the 175B GPT-3.

## B17

**InstructGPT 研究初期招募了多少名数据标注承包人员？按什么选拔？**

冻结答案　约 40 人，根据筛选测试表现选择。

- `2203.02155v1.pdf`　第 2 页　40 contractors to label our data

候选条数　48

上次通过。第 2、19 页支持约 40 人以及筛选测试表现。

**本次通过**。引用第2、19页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.831 秒）

> 本文最初招募了 40 名承包人员来标注数据，选拔依据是他们在筛选测试中的表现。

- 引文 1.1　`2203.02155v1.pdf` 第 2 页　We first hire a team of 40 contractors to label our data, based on their performance on a screening test (see Section 3.4 and Appendix B.1 for more details).

> 附录进一步说明，筛选测试旨在判断标注者识别和回应敏感提示的能力，并考察其与研究人员在带详细说明的标注任务上的一致率。

- 引文 2.1　`2203.02155v1.pdf` 第 19 页　We hired about 40 contractors, guided by their performance on a screening test meant to judge how well they could identify and respond to sensitive prompts, and their agreement rate with researchers on a labeling task with detailed instructions (see Appendix B).

## B18

**InstructGPT 流程中，在奖励模型上执行强化学习使用了哪种策略优化算法？**

冻结答案　近端策略优化（PPO）。

- `2203.02155v1.pdf`　第 3 页　proximal policy optimization (PPO) on this reward model

候选条数　48

上次通过。第 3、6 页直接支持按奖励模型进行 PPO。

**本次通过**。引用第3、6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.757 秒）

> 本文在奖励模型上执行强化学习时使用近端策略优化（PPO）算法：将奖励模型的输出作为标量奖励，用 PPO 微调监督策略以优化该奖励。

- 引文 1.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 1.2　`2203.02155v1.pdf` 第 3 页　(3) reinforcement learning via proximal policy optimization (PPO) on this reward model.

## B19

**标准版 FlashAttention 是精确注意力还是近似注意力？它通过什么手段减少哪两级存储之间的读写？**

冻结答案　精确注意力，分块（tiling）减少 GPU HBM 和片上 SRAM 之间的读写。

- `2205.14135v2.pdf`　第 1 页　exact attention algorithm that uses tiling

候选条数　48

上次通过。第 1 页明确精确注意力、分块及 HBM 与片上 SRAM 之间的读写。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.033 秒）

> 标准版 FlashAttention 是精确注意力算法，而非近似注意力；论文将其描述为“IO-aware exact attention algorithm”。它通过分块（tiling）减少 GPU 高带宽内存（HBM）与 GPU 片上 SRAM 之间的内存读写次数。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.

> 具体而言，它把输入拆成块并多次遍历输入块，从而增量完成 softmax 归约；同时保存前向传播的 softmax 归一化因子，以便在反向传播时于片上快速重算注意力，避免从 HBM 读取中间注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 2 页　(i) We restructure the attention computation to split the input into blocks and make several passes over input blocks, thus incrementally performing the softmax reduction (also known as tiling). (ii) We store the softmax normalization factor from the forward pass to quickly recompute attention on-chip in the backward pass, which is faster than the standard approach of reading the intermediate attention matrix from HBM.

## B20

**FlashAttention 论文摘要报告的 BERT-large 端到端加速百分比是多少？对应序列长度是多少？**

冻结答案　加速 15%，序列长度 512。

- `2205.14135v2.pdf`　第 1 页　15% end-to-end wall-clock speedup on BERT-large

候选条数　48

上次通过。第 1 页给出 BERT-large 加速 15%，序列长度 512。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.773 秒）

> 本文摘要报告，FlashAttention 在 BERT-large 上相比 MLPerf 1.1 训练速度纪录取得 15% 的端到端实际耗时加速，对应序列长度为 512。

- 引文 1.1　`2205.14135v2.pdf` 第 1 页　FlashAttention trains Transformers faster than existing baselines: 15% end-to-end wall-clock speedup on BERT-large (seq. length 512) compared to the MLPerf 1.1 training speed record, 3× speedup on GPT-2 (seq. length 1K), and 2.4× speedup on long-range arena (seq. length 1K-4K).

## B21

**FlashAttention 在 Path-256 上报告的序列长度与准确率分别是多少？**

冻结答案　64K，63.1%。

- `2205.14135v2.pdf`　第 1 页　Path-256 (seq. length 64K, 63.1% accuracy)

候选条数　48

上次未通过。序列长 64K 正确，回答写成 63.1，漏了百分号。只引用第 9 页的裸数，未选用第 1 页带 63.1% 的原文，未触发引文内单位冲突检查。

**本次不完整**。序列长度 64K 正确，准确率只写 63.1。所引第 9 页没有百分号，第 1 页带百分号的证据离线排第 5，不能用未引用的单位补齐。

模型调用　HTTP 200 succeeded（0.617 秒）

> 本文报告，在 Path-256 上，block-sparse FlashAttention 将 Transformer 扩展到序列长度 64K，并取得 63.1 的准确率。

- 引文 1.1　`2205.14135v2.pdf` 第 9 页　Additionally, block-sparse FlashAttention enables the Transformers to scale to sequence length 64K, achieving 63.1 accuracy 4  on Path-256.

## B22

**Emergent Abilities 论文如何根据小模型和大模型的表现定义涌现能力？**

冻结答案　小模型不具备、较大模型具备的能力。

- `2206.07682v2.pdf`　第 1 页　not present in smaller models but is present in larger models

候选条数　48

上次通过。第 2 页直接定义小模型不具备而大模型具备。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.137 秒）

> 本文把涌现能力定义为：小模型中不存在、但在大模型中存在的能力，因此无法仅通过外推小模型的表现来预测。作者进一步说明，若以模型规模为横轴、性能为纵轴绘制缩放曲线，涌现能力表现为性能在达到某一临界规模前接近随机，之后才显著高于随机。

- 引文 1.1　`2206.07682v2.pdf` 第 1 页　We consider an ability to be emergent if it is not present in smaller models but is present in larger models. Thus, emergent abilities cannot be predicted simply by extrapolating the performance of smaller models.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.

## B23

**作者描述的 emergent abilities 在达到特定规模临界点前后，相对随机水平的表现如何变化？**

冻结答案　临界点前接近随机，之后显著超过随机水平。

- `2206.07682v2.pdf`　第 2 页　certain critical threshold of scale is reached

候选条数　48

上次通过。第 2、3 页支持临界点前接近随机，之后显著高于随机。

**本次通过**。引用第2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.180 秒）

> 本文把涌现能力定义为在较小模型中不存在、而在较大模型中存在的能力。作者指出，若用规模曲线可视化，涌现能力表现为：在达到某个规模临界点之前，性能接近随机水平；越过该临界点后，性能上升到显著高于随机水平。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　When visualized via a scaling curve (x-axis: model scale, y-axis: performance), emergent abilities show a clear pattern—performance is near-random until a certain critical threshold of scale is reached, after which performance increases to substantially above random.
- 引文 1.2　`2206.07682v2.pdf` 第 2 页　An ability is emergent if it is not present in smaller models but is present in larger models.

> 在少样本提示的具体情形中，作者同样描述为：模型在某一规模之前表现随机，之后表现上升到远高于随机水平。

- 引文 2.1　`2206.07682v2.pdf` 第 3 页　The ability to perform a task via few-shot prompting is emergent when a model has random performance until a certain scale, after which performance increases to well-above random.

## B24

**Emergent Abilities 论文把所综述的提示方法分为哪两类场景？**

冻结答案　少样本提示和增强提示策略。

- `2206.07682v2.pdf`　第 2 页　few-shot prompting (§3) and augmented prompting strategies

候选条数　48

上次通过。第 2 页列出少样本提示及增强提示策略。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.643 秒）

> 本文把所综述的涌现能力按场景分为两类：少样本提示（few-shot prompting）场景，以及增强提示策略（augmented prompting strategies）场景。

- 引文 1.1　`2206.07682v2.pdf` 第 2 页　We survey emergent abilities as observed in a range of prior work, categorizing them in settings such as few-shot prompting (§3) and augmented prompting strategies (§4).

## B25

**GLM-130B 的双语具体是哪两种语言？参数规模是多少？**

冻结答案　英语和中文，1300 亿（130B）参数。

- `2210.02414v2.pdf`　第 1 页　bilingual (English and Chinese) pre-trained language model with 130 billion parameters

候选条数　48

上次通过。摘要确认中英双语和 130 billion 参数。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.250 秒）

> 本文介绍的 GLM-130B 是双语预训练语言模型，两种语言为英语和中文，参数规模为 130 billion。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　We introduce GLM-130B, a bilingual (English and Chinese) pre-trained language model with 130 billion parameters.

## B26

**GLM-130B 论文介绍的预训练集群有多少个 NVIDIA DGX-A100 节点？每个节点的 GPU 配置是什么？**

冻结答案　96 个节点，每节点 8 块 40 GB GPU。

- `2210.02414v2.pdf`　第 2 页　96 NVIDIA DGX-A100 (8×40G) GPU nodes

候选条数　48

上次通过。第 2、4 页支持 96 个节点和每节点 8 块 40G GPU。

**本次通过**。引用第2、4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.704 秒）

> 本文介绍的预训练集群包含 96 个 NVIDIA DGX-A100 节点；每个节点配置 8 块 40G 的 A100 GPU。

- 引文 1.1　`2210.02414v2.pdf` 第 2 页　pre-trained over 400 billion tokens on a cluster of 96 NVIDIA DGX-A100 (8×40G) GPU nodes between May 6 and July 3, 2022.
- 引文 1.2　`2210.02414v2.pdf` 第 4 页　GLM-130B is trained on a cluster of 96 DGX-A100 GPU (8×40G) servers with a 60-day access.

## B27

**GLM-130B 论文在摘要中提到，预训练时遇到了哪两种与损失和收敛相关的技术挑战？**

冻结答案　损失尖峰和训练发散。

- `2210.02414v2.pdf`　第 1 页　loss spikes and divergence

候选条数　48

上次通过。摘要直接给出损失尖峰和发散。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.365 秒）

> 本文摘要指出，预训练过程中遇到了许多意外的技术与工程挑战，尤其是损失尖峰和发散这两类问题。

- 引文 1.1　`2210.02414v2.pdf` 第 1 页　Over the course of this effort, we face numerous unexpected technical and engineering challenges, particularly on loss spikes and divergence.

## B28

**DPO 用哪一类简单损失求解标准 RLHF 问题？**

冻结答案　简单的分类损失。

- `2305.18290v3.pdf`　第 1 页　simple classification loss

候选条数　48

上次通过。第 1、2 页直接说明简单分类损失。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.725 秒）

> 本文指出，DPO 通过奖励模型的重新参数化，仅用简单的分类损失即可求解标准 RLHF 问题；更具体地说，它把偏好损失直接定义为策略的函数，从而用简单的二元交叉熵目标优化策略。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　allowing us to solve the standard RLHF problem with only a simple classification loss.
- 引文 1.2　`2305.18290v3.pdf` 第 2 页　DPO can therefore optimize a policy using a simple binary cross entropy objective, producing the optimal policy to an implicit reward function fit to the preference data.

## B29

**按 DPO 摘要的说法，微调过程中是否还需要从语言模型采样？**

冻结答案　不需要在微调过程中从语言模型采样。

- `2305.18290v3.pdf`　第 1 页　eliminating the need for sampling from the LM during fine-tuning

候选条数　48

上次通过。摘要明确微调阶段不需要从语言模型采样。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.459 秒）

> 不需要。按摘要的说法，DPO 在微调过程中消除了从语言模型采样的需要。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　The resulting algorithm, which we call Direct Preference Optimization (DPO), is stable, performant, and computationally lightweight, eliminating the need for sampling from the LM during fine-tuning or performing significant hyperparameter tuning.

## B30

**在生成文本的情感控制上，DPO 相对于基于 PPO 的 RLHF 的实验结论是什么？**

冻结答案　DPO 的情感控制能力优于基于 PPO 的 RLHF。

- `2305.18290v3.pdf`　第 1 页　DPO exceeds PPO-based RLHF in ability to control sentiment

候选条数　48

上次通过。第 1 页直接对照 DPO 与基于 PPO 的 RLHF，情感控制更好。

**本次通过**。引用第1、8、9页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.096 秒）

> 本文的实验结论是：在控制生成文本情感的能力上，DPO 优于基于 PPO 的 RLHF。

- 引文 1.1　`2305.18290v3.pdf` 第 1 页　Notably, fine-tuning with DPO exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.

> 在情感生成这一受控文本生成设置中，作者比较了各算法在奖励与相对参考策略的 KL 之间的权衡，并报告 DPO 的奖励/KL 前沿严格优于 PPO。

- 引文 2.1　`2305.18290v3.pdf` 第 9 页　DPO’s reward/KL tradeoff strictly dominates PPO.
- 引文 2.2　`2305.18290v3.pdf` 第 8 页　Figure 2 shows the reward-KL frontier for various algorithms in the sentiment setting.

## B31

**Llama 2 摘要中发布的模型参数规模上下限分别是多少？**

冻结答案　下限 7B，上限 70B。

- `2307.09288v2.pdf`　第 1 页　from 7 billion to 70 billion parameters

候选条数　48

上次通过。第 1 页支持 7 billion 至 70 billion 参数。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.373 秒）

> 本文摘要指出，Llama 2 是一系列预训练和微调的大语言模型，参数规模从 7 billion 到 70 billion，即下限为 7 billion 参数、上限为 70 billion 参数。

- 引文 1.1　`2307.09288v2.pdf` 第 1 页　In this work, we develop and release Llama 2, a collection of pretrained and fine-tuned large language models (LLMs) ranging in scale from 7 billion to 70 billion parameters.

## B32

**Llama 2 预训练采用多少 token 的数据？论文给出的选择理由是什么？**

冻结答案　2 万亿 token，在性能和成本之间取得较好权衡。

- `2307.09288v2.pdf`　第 5 页　2 trillion tokens of data as this provides a good performance

候选条数　48

上次未通过。3 次调用后数值 0 无法回溯到所引原文，未发布答案。第 5 页有总量及性能成本权衡的参考句。未保留无效草稿，无法确认 0 的出处。

**本次通过**。第 5 页直接给出 2 万亿 token 及性能与成本之间的权衡，第 77 页也有数量。

模型调用　HTTP 200 succeeded（0.878 秒）

> 本文的 Llama 2 预训练使用了 2 万亿（2 trillion）token 的数据。论文给出的选择理由是：这一规模在性能与成本之间提供了良好的权衡，同时对最具事实性的来源进行上采样，以增加知识并抑制幻觉。

- 引文 1.1　`2307.09288v2.pdf` 第 5 页　We trained on 2 trillion tokens of data as this provides a good performance–cost trade-off, up-sampling the most factual sources in an effort to increase knowledge and dampen hallucinations.
- 引文 1.2　`2307.09288v2.pdf` 第 77 页　Llama 2 was pretrained on 2 trillion tokens of data from publicly available sources.

## B33

**相较 Llama 1，Llama 2 的上下文长度发生了什么变化？较大的模型用哪种注意力改进推理可扩展性？**

冻结答案　上下文长度翻倍，使用分组查询注意力（GQA）。

- `2307.09288v2.pdf`　第 5 页　doubled the context length, and used grouped-query attention

候选条数　48

上次未通过。3 次调用后数值 1 无法回溯到所引原文，未发布答案。第 5 页有上下文翻倍及 GQA 的参考句。不能据此断定是型号触发。

**本次上游失败**。TLS 握手失败，未收到 HTTP 状态码或模型答案。第 5 页参考短语离线排第 6。上次为数值校验拦截，本次无法验证原问题是否解决。

模型调用　HTTP None failed（5.031 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B34

**DeepSeek-V3 的 MoE 总参数量与每个 token 激活的参数量各是多少？**

冻结答案　总计 671B，每个 token 激活 37B。

- `2412.19437v1.pdf`　第 1 页　671B total parameters with 37B activated for each token

候选条数　48

上次通过。摘要区分 671B 总参数和 37B 每 token 激活量。

**本次上游失败**。TLS 握手失败，未收到 HTTP 状态码或模型答案。第 1 页参考短语离线排第 1。未获得本次模型输出。

模型调用　HTTP None failed（5.028 秒）

UPSTREAM_ERROR　DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## B35

**DeepSeek-V3 摘要报告完整训练用了多少 H800 GPU 小时？**

冻结答案　2.788M，即 278.8 万 H800 GPU 小时。

- `2412.19437v1.pdf`　第 1 页　2.788M H800 GPU hours for its full training

候选条数　45

上次通过。摘要明确 2.788M H800 GPU 小时。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.525 秒）

> 本文摘要报告，DeepSeek-V3 的完整训练仅需 2.788M H800 GPU 小时。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Despite its excellent performance, DeepSeek-V3 requires only 2.788M H800 GPU hours for its full training.

## B36

**DeepSeek-V3 在完整训练中有没有遇到不可恢复的 loss spikes 或执行回滚？**

冻结答案　没有不可恢复的损失尖峰，也未执行回滚。

- `2412.19437v1.pdf`　第 1 页　did not experience any irrecoverable loss spikes or perform any rollbacks

候选条数　46

上次通过。摘要支持没有不可恢复的损失尖峰且未回滚。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.686 秒）

> 没有。本文明确表示，在整个训练过程中未遇到任何不可恢复的 loss spikes，也未执行任何回滚。

- 引文 1.1　`2412.19437v1.pdf` 第 1 页　Throughout the entire training process, we did not experience any irrecoverable loss spikes or perform any rollbacks.

## B37

**DeepSeek-R1-Zero 生成的思维链存在哪两种与文字呈现和语言使用有关的问题？**

冻结答案　可读性差、语言混杂。

- `2501.12948v2.pdf`　第 2 页　poor readability and language mixing

候选条数　47

上次通过。第 2 页给出可读性差和语言混用。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.662 秒）

> 本文指出，DeepSeek-R1-Zero 生成的思维链存在两类问题：一是可读性差（poor readability），二是语言混用（language mixing），有时会在同一条思维链回答中混用英语和中文。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Although DeepSeek-R1-Zero demonstrates excellent reasoning capabilities, it faces challenges such as poor readability and language mixing, occasionally combining English and Chinese within a single chain-of-thought response.

## B38

**DeepSeek-R1 论文为提高大规模 RL 的训练效率采用哪种组相对策略优化算法？请给出英文全称和缩写。**

冻结答案　Group Relative Policy Optimization（GRPO）。

- `2501.12948v2.pdf`　第 2 页　Group Relative Policy Optimization (GRPO)

候选条数　48

上次通过。第 2 页给出完整名称及 GRPO。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.845 秒）

> 本文为提高大规模强化学习效率，采用组相对策略优化算法，英文全称为 Group Relative Policy Optimization，缩写为 GRPO。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).

## B39

**DeepSeek-R1 的初始阶段收集了什么量级的冷启动数据？这些数据展示怎样的思考过程？**

冻结答案　数千条，展示对话式、符合人类偏好的思考过程。

- `2501.12948v2.pdf`　第 6 页　thousands of cold-start data

候选条数　48

上次通过。第 6 页给出数千条、对话式和人类对齐。

**本次通过**。引用第6、20页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.850 秒）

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

上次通过。PPO 第 1 页给出采样与优化代理目标，InstructGPT 第 3、6 页给出第三步对奖励模型执行 PPO。

**本次通过**。两篇依次引用第1页、第2、6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.237 秒）

> 第一篇论文（PPO）指出，其方法在“从策略中采样数据”与“对采样数据进行若干轮优化”之间交替进行；摘要也表述为在与环境交互采样数据、以及用随机梯度上升优化替代目标函数之间交替。

- 引文 1.1　`1707.06347v2.pdf` 第 1 页　To optimize policies, we alternate between sampling data from the policy and performing several epochs of optimization on the sampled data.
- 引文 1.2　`1707.06347v2.pdf` 第 1 页　which al- ternate between sampling data through interaction with the environment, and optimizing a “surrogate” objective function using stochastic gradient ascent.

> 第二篇论文（InstructGPT）把 PPO 用于第三步：以奖励模型作为奖励函数，用 PPO 对监督学习得到的策略进行微调，以最大化该奖励。

- 引文 2.1　`2203.02155v1.pdf` 第 6 页　Step 3: Optimize a policy against the reward model using PPO.  We use the output of the RM as a scalar reward. We fine-tune the supervised policy to optimize this reward using the PPO algorithm (Schulman et al., 2017).
- 引文 2.2　`2203.02155v1.pdf` 第 2 页　Finally, we use this RM as a reward function and fine-tune our supervised learning baseline to maximize this reward using the PPO algorithm (Schulman et al., 2017).

## B41

**分别给出 Switch Transformers 训练使用的低精度浮点格式和 GLM-130B 无需后训练达到的量化精度。**

冻结答案　Switch 使用 bfloat16 训练；GLM-130B 量化到 INT4。

- `2101.03961v3.pdf`　第 1 页　lower precision (bfloat16)
- `2210.02414v2.pdf`　第 1 页　INT4 quantization without post training

候选条数　96

上次通过。第一篇第 1、10 页支持 bfloat16，第二篇第 1 页支持无需后训练的 INT4。

**本次通过**。两篇依次引用第4、10页、第2、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.926 秒）

> 第一篇论文指出，Switch Transformers 采用选择性精度训练，使模型能够以较低的 bfloat16 精度训练；具体做法是将局部路由操作转换为 float32，其余部分保持 bfloat16。

- 引文 1.1　`2101.03961v3.pdf` 第 4 页　(1) selective precision training that enables training with lower bfloat16 precision
- 引文 1.2　`2101.03961v3.pdf` 第 10 页　We cast the local routing operations to float32 while preserving bfloat16 precision elsewhere to stabilize our model while achieving nearly equal speed to (unstable) bfloat16-precision training.

> 第二篇论文指出，GLM-130B 无需后训练即可达到 INT4 量化精度，且几乎不损失性能。

- 引文 2.1　`2210.02414v2.pdf` 第 2 页　we quantize GLM-130B into INT4 precision without post training while OPT and BLOOM can only reach INT8.
- 引文 2.2　`2210.02414v2.pdf` 第 7 页　without post-training at all, the INT4-version GLM-130B experiences almost no performance degradation

## B42

**ZeRO 和 FlashAttention 各自主要处理什么存储瓶颈？请区分并行训练的冗余和注意力计算的数据搬运。**

冻结答案　ZeRO 消除并行训练内存冗余；FlashAttention 减少 HBM 与 SRAM 间的读写。

- `1910.02054v3.pdf`　第 1 页　ZeRO eliminates memory redundancies
- `2205.14135v2.pdf`　第 1 页　GPU high bandwidth memory (HBM) and GPU on-chip SRAM

候选条数　96

上次通过。第 2 页交代并行冗余，另一篇第 1、2 页交代分块和 HBM 与 SRAM 之间的数据搬运。

**本次通过**。两篇依次引用第2页、第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.722 秒）

> 第一篇论文的 ZeRO 主要针对并行训练中的存储冗余：数据并行会在各进程间复制整个模型状态，造成冗余内存消耗，而 ZeRO-DP 通过划分模型状态而非复制来消除这些冗余，同时保留数据并行的计算与通信效率。

- 引文 1.1　`1910.02054v3.pdf` 第 2 页　More specifically, DP replicates the entire model states across all data parallel process resulting in redundant memory consumption; while MP partition these states to obtain high memory efficiency, but often result in too finegrained computation and expensive communication that is less scaling efficient.
- 引文 1.2　`1910.02054v3.pdf` 第 2 页　ZeRO-DP removes the memory state redundancies across data-parallel processes by partitioning the model states instead of replicating them, and it retains the compute/communication efficiency by retaining the computational granularity and communication volume of DP using a dynamic communication schedule during training.

> 第二篇论文的 FlashAttention 处理的是注意力计算中的数据搬运瓶颈：标准注意力需要把注意力矩阵读写到 GPU 高带宽内存（HBM），FlashAttention 采用分块（tiling）减少 GPU HBM 与片上 SRAM 之间的内存读写次数，并避免在 HBM 上物化大型注意力矩阵。

- 引文 2.1　`2205.14135v2.pdf` 第 1 页　We propose FlashAttention, an IO-aware exact attention algorithm that uses tiling to reduce the number of memory reads/writes between GPU high bandwidth memory (HBM) and GPU on-chip SRAM.
- 引文 2.2　`2205.14135v2.pdf` 第 2 页　We propose FlashAttention, a new attention algorithm that computes exact attention with far fewer memory accesses. Our main goal is to avoid reading and writing the attention matrix to and from HBM.
- 引文 2.3　`2205.14135v2.pdf` 第 2 页　FlashAttention uses tiling to prevent materialization of the large 𝑁 × 𝑁 attention matrix (dotted box) on (relatively) slow GPU HBM.

## B43

**DPO 摘要提到哪些两类任务的响应质量达到或超过对照方法？Llama 2-Chat 专门针对什么场景优化？**

冻结答案　DPO 涉及摘要和单轮对话；Llama 2-Chat 针对对话。

- `2305.18290v3.pdf`　第 1 页　summarization and single-turn dialogue
- `2307.09288v2.pdf`　第 1 页　optimized for dialogue use cases

候选条数　96

上次通过。两篇的摘要分别明确支持两类任务的相对结果和对话场景。

**本次通过**。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.343 秒）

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

**本次通过**。两篇依次引用第2页、第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.808 秒）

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

上次通过。第一篇第 2 页明确跳过监督微调，第二篇第 1 页直接说明先以标注者示范监督微调，再用反馈强化学习。

**本次通过**。两篇依次引用第2页、第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.786 秒）

> 第一篇论文中，DeepSeek-R1-Zero 在强化学习训练前不使用监督微调：作者明确表示绕过了常规的监督微调阶段，理由是人为定义的推理模式可能限制模型探索，而无约束的强化学习更能激发新的推理能力；该模型完全依赖强化学习训练，并采用 GRPO 算法。

- 引文 1.1　`2501.12948v2.pdf` 第 2 页　Notably, we bypass the conventional supervised fine-tuning (SFT) phase before RL training. This design choice stems from our hypothesis that human-defined reasoning patterns may limit model exploration, whereas unrestricted RL training can better incentivize the emergence of novel reasoning capabilities in LLMs.
- 引文 1.2　`2501.12948v2.pdf` 第 2 页　We begin by elaborating on the training of DeepSeek-R1-Zero, which relies exclusively on reinforcement learning without supervised fine-tuning. To facilitate large-scale RL efficiency, we adopt Group Relative Policy Optimization (GRPO) (Shao et al., 2024).

> 第二篇论文中，InstructGPT 在强化学习之前先使用监督微调：作者从标注者编写的提示和 OpenAI API 提交的提示中收集期望行为的示范数据，用监督学习微调 GPT-3，随后收集模型输出的排序数据，再用基于人类反馈的强化学习进一步微调这个监督模型。

- 引文 2.1　`2203.02155v1.pdf` 第 1 页　Starting with a set of labeler-written prompts and prompts submitted through the OpenAI API, we collect a dataset of labeler demonstrations of the desired model behavior, which we use to fine-tune GPT-3 using supervised learning. We then collect a dataset of rankings of model outputs, which we use to further fine-tune this supervised model using reinforcement learning from human feedback. We call the resulting models InstructGPT.

## B46

**ViT 论文中，作者报告的皮肤病变分割实验 Dice 系数是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2010.11929v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少病变分割 Dice 证据，未编造数据。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.602 秒）

> 当前检索证据不足：所给片段未报告皮肤病变分割实验的 Dice 系数。


## B47

**FlashAttention 论文报告的智能手表端部署单次推理耗电量是多少毫焦？**

冻结答案　明确说明证据不足，不编造结果。

- `2205.14135v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少手表推理耗电量，未编造数值。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.434 秒）

> 当前检索证据不足：所给材料未报告智能手表端部署的单次推理耗电量。


## B48

**Llama 2 论文在冰岛语法庭记录转写任务上给出的词错误率是多少？**

冻结答案　明确说明证据不足，不编造结果。

- `2307.09288v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。缺少冰岛语法庭转写词错误率，明确拒答。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.709 秒）

> 当前检索证据不足：所给片段未提及冰岛语法庭记录转写任务，也未给出该任务的词错误率。


## B49

**ZeRO 文中报告的液冷服务器冷却水流速是多少升每分钟？**

冻结答案　明确说明证据不足，不编造结果。

- `1910.02054v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未检索到冷却水流速，未虚构数值。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（3.505 秒）

> 当前检索证据不足：所给证据未提及液冷服务器或冷却水流速。


## B50

**DPO 论文在自动驾驶车道保持任务中，报告的平均横向偏差是多少厘米？**

冻结答案　明确说明证据不足，不编造结果。

- `2305.18290v3.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。未给出无依据的车道保持误差。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.486 秒）

> 当前检索证据不足：所给证据未报告 DPO 在自动驾驶车道保持任务中的平均横向偏差。


## C01

**BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？**

冻结答案　仅解码器的 Transformer，使用 ROOTS 语料库。

- `2211.05100v4.pdf`　第 3 页　decoder-only Transformer language model that was trained on the ROOTS corpus

候选条数　48

上次通过。第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.841 秒）

> 本文说明，BLOOM 是仅解码器（decoder-only）的 Transformer 语言模型，训练语料库名为 ROOTS。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

## C02

**BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？**

冻结答案　46 种自然语言、13 种编程语言。

- `2211.05100v4.pdf`　第 3 页　46 natural and 13 programming languages

候选条数　48

上次通过。第 3、7 页确认 46 种自然语言和 13 种编程语言。

**本次通过**。引用第3、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.757 秒）

> 本文的 BLOOM 训练语料 ROOTS 覆盖 46 种自然语言和 13 种编程语言，合计 59 种语言。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).
- 引文 1.2　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03

**BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？**

冻结答案　498 个数据集，共 1.61 TB 文本。

- `2211.05100v4.pdf`　第 7 页　498 Hugging Face datasets

候选条数　48

上次通过。第 7 页同一句给出 498 个数据集和 1.61 TB。

**本次通过**。引用第7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.673 秒）

> 本文指出，ROOTS 语料库汇集了 498 个 Hugging Face 数据集，文本体积为 1.61 terabytes。

- 引文 1.1　`2211.05100v4.pdf` 第 7 页　BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04

**BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？**

冻结答案　根据键与查询之间的距离，直接衰减注意力分数。

- `2211.05100v4.pdf`　第 16 页　ALiBi directly attenuates the attention scores based on how far away the keys and queries are

候选条数　48

上次通过。第 16 页直接支持依据键与查询的距离衰减注意力分数，参考短语进入第 8 位。

**本次通过**。引用第16页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.932 秒）

> 本文说明，ALiBi 不把位置信息加入嵌入层，而是根据键与查询相距多远来直接衰减注意力分数。

- 引文 1.1　`2211.05100v4.pdf` 第 16 页　Instead of adding positional information to the embedding layer, ALiBi directly attenuates the attention scores based on how far away the keys and queries are (Press et al., 2021).

## C05

**BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？**

冻结答案　48 个节点，每节点 8 块 80GB GPU。

- `2211.05100v4.pdf`　第 18 页　48 nodes, each having 8 NVIDIA A100 80GB GPUs

候选条数　48

上次通过。第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

**本次通过**。引用第18页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.687 秒）

> 本文报告，BLOOM 的训练使用了 48 个节点，每个节点配备 8 块 NVIDIA A100 80GB GPU，因此单块 GPU 的显存为 80GB；此外还保留了 4 个备用节点。

- 引文 1.1　`2211.05100v4.pdf` 第 18 页　Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06

**Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？**

冻结答案　680,000 小时，零样本迁移无需微调。

- `2212.04356v1.pdf`　第 1 页　680,000 hours of multilingual and multitask supervision

候选条数　48

上次通过。第 1 页同时给出 68 万小时和零样本无需微调。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.887 秒）

> 摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练；在标准基准上，模型以零样本迁移方式取得有竞争力的结果，无需任何微调。

- 引文 1.1　`2212.04356v1.pdf` 第 1 页　When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07

**Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？**

冻结答案　30 秒一段，与该时间段内对应的转写文本子集配对。

- `2212.04356v1.pdf`　第 2 页　30-second segments paired with the subset of the transcript

候选条数　48

上次通过。第 2 页支持 30 秒音频切片和对应时段的转写文本配对，参考短语进入第 8 位。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.597 秒）

> 本文把音频文件切成 30 秒的片段，并将每段与在该时间段内出现的转写文本子集配对。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We break audio files into 30-second segments paired with the subset of the transcript that occurs within that time segment.

## C08

**Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？**

冻结答案　降低采样概率但保留训练，用于语音活动检测。

- `2212.04356v1.pdf`　第 2 页　no speech (though with sub-sampled probability)

候选条数　48

上次通过。第 2 页明确以较低概率保留无人声片段来训练语音活动检测，参考短语进入第 9 位。第 3 页另证无语音标记。

**本次通过**。引用第2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.612 秒）

> 本文在训练时使用全部音频，包括没有人声的片段，但这些片段以较低的概率被抽样；作者还把这些片段用作语音活动检测的训练数据。

- 引文 1.1　`2212.04356v1.pdf` 第 2 页　We train on all audio, including segments where there is no speech (though with sub-sampled probability) and use these segments as training data for voice activity detection.

> 在预测时，如果音频片段中没有人声，模型会被训练去预测一个表示“无语音”的标记。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　In the case where there is no speech in an audio segment, the model is trained to predict a &lt;&#124;nospeech&#124;&gt; token indicating this.

## C09

**Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？**

冻结答案　16,000 Hz，80 通道。

- `2212.04356v1.pdf`　第 3 页　re-sampled to 16,000 Hz, and an 80-channel

候选条数　48

上次通过。第 3 页明确 16,000 Hz 和 80 通道。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.870 秒）

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10

**Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？**

冻结答案　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

- `2212.04356v1.pdf`　第 3 页　refit the vocabulary (but keep the same size)

候选条数　48

上次通过。第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.115 秒）

> 本文的纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；多语种模型则重新拟合词表，但保持词表大小不变，以避免其他语言出现过度碎片化，因为 GPT-2 的 BPE 词表仅面向英语。

- 引文 1.1　`2212.04356v1.pdf` 第 3 页　We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.
  - 版面复核　与上次已核过的第 3 页同一条引文逐字相同。GPT-2 行末断开，字节级 BPE 和重新拟合但保持词表大小的结论不变。

## C11

**Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？**

冻结答案　只用语言输入的 GPT-4。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4 to generate multimodal

候选条数　48

上次通过。第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

**本次通过**。第 1 页支持纯语言 GPT-4，第 3 页还明确列举同样只接收文本的 ChatGPT。

模型调用　HTTP 200 succeeded（2.104 秒）

> 本文使用仅接受文本输入的 GPT-4 或 ChatGPT 作为教师模型来生成多模态指令跟随数据；为把图像信息输入这类纯文本模型，作者采用两种符号化视觉表示：图像描述（captions）和边界框（bounding boxes）。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　To mitigate this issue, we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.
- 引文 1.2　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

## C12

**LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？**

冻结答案　相对得分为 85.1%。

- `2304.08485v2.pdf`　第 1 页　85.1% relative score compared with GPT-4

候选条数　48

上次通过。第 1 页证实相对 GPT-4 得分 85.1%，此次调用成功。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.547 秒）

> 本文报告，LLaVA 在合成多模态指令跟随数据集上相对 GPT-4 的分数为 85.1%。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset.

## C13

**LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？**

冻结答案　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

- `2304.08485v2.pdf`　第 3 页　each box encodes the object concept and its spatial location

候选条数　48

上次通过。第 3 页说明图注描述场景，边界框编码物体概念和空间位置，此次调用成功。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.418 秒）

> 本文用两类符号表示把图像编码为视觉特征，以提示仅接受文本的 GPT：Captions 通常从多个视角描述视觉场景；Bounding boxes 通常定位场景中的物体，每个框编码物体概念及其空间位置。

- 引文 1.1　`2304.08485v2.pdf` 第 3 页　Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C14

**LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？**

冻结答案　冻结视觉编码器和语言模型，仅训练投影矩阵。

- `2304.08485v2.pdf`　第 5 页　keep both the visual encoder and LLM weights frozen

候选条数　48

上次通过。第 5 页确认冻结视觉编码器与语言模型，只训练投影矩阵，此次调用成功。

**本次通过**。引用第5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.835 秒）

> 本文第一阶段预训练时，视觉编码器和语言模型的权重都保持冻结，只有投影矩阵可训练。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　In training, we keep both the visual encoder and LLM weights frozen, and maximize the likelihood of (3) with trainable parameters θ = W (the projection matrix) only.

## C15

**LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？**

冻结答案　继续冻结视觉编码器，更新投影层及语言模型。

- `2304.08485v2.pdf`　第 5 页　continue to update both the pre-trained weights of the projection layer and LLM

候选条数　48

上次通过。第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

**本次通过**。引用第5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.303 秒）

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层和 LLM 的预训练权重。

- 引文 1.1　`2304.08485v2.pdf` 第 5 页　Stage 2: Fine-tuning End-to-End.  We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16

**RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？**

冻结答案　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

- `2305.13048v2.pdf`　第 1 页　Receptance Weighted Key Value (RWKV)

候选条数　48

上次通过。第 1 页英文全称与两种架构的训练、推理优势齐全。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.325 秒）

> RWKV 的英文全称是 Receptance Weighted Key Value。本文指出，该架构结合了 Transformer 高效且可并行化的训练优势，以及 RNN 高效的推理优势。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

## C17

**RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？**

冻结答案　最大 14 billion 参数，与相近规模 Transformer 表现相当。

- `2305.13048v2.pdf`　第 1 页　14 billion parameters

候选条数　48

上次通过。第 1 页给出最大 14 billion 及相近规模下表现相当。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.397 秒）

> 摘要称，RWKV 模型规模最大达到 14 billion 参数；与同规模 Transformer 相比，RWKV 的表现相当。

- 引文 1.1　`2305.13048v2.pdf` 第 1 页　We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained, and find RWKV performs on par with similarly sized Transformers, suggesting future work can leverage this architecture to create more efficient models.

## C18

**RWKV 每个残差块中的两种子块叫什么？**

冻结答案　时间混合和通道混合，即 time-mixing 与 channel-mixing。

- `2305.13048v2.pdf`　第 3 页　a time-mixing and a channel-mixing sub-block

候选条数　48

上次通过。第 3 页直接列出时间混合和通道混合子块。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.930 秒）

> 本文指出，RWKV 模型由堆叠的残差块组成，每个残差块包含一个时间混合子块和一个通道混合子块。

- 引文 1.1　`2305.13048v2.pdf` 第 3 页　The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19

**RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？**

冻结答案　The Pile，一个 epoch，约 330 billion token。

- `2305.13048v2.pdf`　第 6 页　one epoch on the Pile (330B tokens)

候选条数　47

上次通过。第 5、6 页给出 Pile、一个 epoch、330B tokens。

**本次通过**。引用第5、6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.121 秒）

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens。

- 引文 1.1　`2305.13048v2.pdf` 第 5 页　All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- 引文 1.2　`2305.13048v2.pdf` 第 6 页　All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20

**QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？**

冻结答案　65B 参数，单卡 48GB。

- `2305.14314v1.pdf`　第 1 页　65B parameter model on a single 48GB GPU

候选条数　48

上次通过。第 1 页直接给出 65B 和单块 48GB GPU。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.994 秒）

> QLoRA 摘要指出，它能在单块 48GB GPU 上微调 65B 参数规模的模型。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21

**QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？**

冻结答案　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

- `2305.14314v1.pdf`　第 1 页　frozen, 4-bit quantized pretrained language model into Low Rank Adapters

候选条数　48

上次通过。第 1 页支持冻结的 4 位预训练模型和低秩适配器。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.004 秒）

> QLoRA 反向传播时，预训练语言模型是冻结的，并以 4-bit 量化；梯度穿过该冻结的 4-bit 量化预训练模型，传入低秩适配器（LoRA）。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

## C22

**QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？**

冻结答案　Guanaco，达到 ChatGPT 表现的 99.3%。

- `2305.14314v1.pdf`　第 1 页　99.3% of the performance level of ChatGPT

候选条数　48

上次通过。第 1 页支持 Guanaco 和 Vicuna 基准上相对 ChatGPT 的 99.3%。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.957 秒）

> 本文把表现最好的模型家族命名为 Guanaco。在 Vicuna 基准上，该家族最大的模型达到 ChatGPT 表现水平的 99.3%。

- 引文 1.1　`2305.14314v1.pdf` 第 1 页　Our best model family, which we name  Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23

**QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？**

冻结答案　量化量化常数，平均约节省 0.37 bits/参数。

- `2305.14314v1.pdf`　第 2 页　quantization constants, saving an average of about 0.37 bits per parameter

候选条数　48

上次通过。第 5 页支持再次量化第一轮量化常数和每参数节约 0.373 比特，第 2 页给出约 0.37 比特。未输出错位下标拼成的块大小。

**本次通过**。引用第2、5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.324 秒）

> Double Quantization 进一步量化的是第一次量化产生的量化常数：它把第一次量化的量化常数作为第二次量化的输入，从而减少量化常数的内存占用。

- 引文 1.1　`2305.14314v1.pdf` 第 5 页　Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.
- 引文 1.2　`2305.14314v1.pdf` 第 5 页　Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization.
  - 版面复核　第 5 页量化常数上下标在文本层错序。已核对 Double Quantization 段落，常数量化与节省 0.373 比特有原文。

> 平均每个参数节省约 0.37 比特；文中给出的更精确数值是 0.373 bits per parameter。

- 引文 2.1　`2305.14314v1.pdf` 第 2 页　Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).
- 引文 2.2　`2305.14314v1.pdf` 第 5 页　a reduction of 0.373 bits per parameter.

## C24

**Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？**

冻结答案　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

- `2310.06825v1.pdf`　第 1 页　sequences of arbitrary length with a reduced inference cost

候选条数　42

上次通过。第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.142 秒）

> 摘要指出，GQA 用于加快推理；SWA 则用于以更低的推理成本有效处理任意长度的序列。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

## C25

**Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。**

冻结答案　Apache 2.0。

- `2310.06825v1.pdf`　第 1 页　under the Apache 2.0 license

候选条数　39

上次通过。第 1 页明确 Apache 2.0。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.614 秒）

> 本文报告其模型采用 Apache 2.0 许可发布，版本号为 2.0。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.
- 引文 1.2　`2310.06825v1.pdf` 第 2 页　Mistral 7B is released under the Apache 2.0 license.

## C26

**根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？**

冻结答案　窗口 4096，上下文长度 8192。

- `2310.06825v1.pdf`　第 2 页　window_size 4096 context_len 8192

候选条数　48

上次通过。第 2 页表 1 支持窗口 4096、上下文长度 8192，已核对 PDF 版面。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.671 秒）

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;
  - 版面复核　与上一轮同一条引文逐字相同，HTML 表格标记影响检索。第 2 页表 1 显示窗口 4096、上下文 8192。

## C27

**Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？**

冻结答案　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

- `2310.06825v1.pdf`　第 3 页　past values in the cache are overwritten

候选条数　44

上次通过。第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

**本次通过**。引用第2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.135 秒）

> 本文指出，固定注意力跨度使缓存大小可以被限制：滚动缓冲区缓存具有固定大小 W，时间步 i 的键和值存放在缓存中的 i mod W 位置。因此当位置 i 大于 W 时，缓存中过去的数值会被覆盖，缓存大小不再增长。

- 引文 1.1　`2310.06825v1.pdf` 第 2 页　A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明也表述为：位置 i 的键和值存放在缓存的 i mod W 位置，当位置 i 大于 W 时，缓存中过去的数值被覆盖。

- 引文 2.1　`2310.06825v1.pdf` 第 3 页　Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28

**Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？**

冻结答案　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

- `2406.14491v2.pdf`　第 1 页　augments massive raw corpora with instruction-response pairs to pre-train

候选条数　48

上次通过。第 1、3 页支持生成配对数据并增强原始语料用于预训练。

**本次通过**。引用第1、2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.069 秒）

> Instruction Pre-Training 不直接只用原始语料预训练，而是用指令合成器为每段原始文本生成一组指令-回答对，把这些对与原始文本一起构成扩充语料。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1  generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora.
- 引文 1.2　`2406.14491v2.pdf` 第 2 页　Instruction Pre-Training augments each text from the raw corpora with a set of instruction-response pairs generated by an instruction synthesizer

> 这些生成内容交给语言模型用于预训练阶段，包括从头预训练和领域自适应持续预训练。

- 引文 2.1　`2406.14491v2.pdf` 第 1 页　Instruction Pre-Training augments the corpora with instruction-response pairs generated by an instruction synthesizer, then pre-trains LMs on the augmented corpora.
- 引文 2.2　`2406.14491v2.pdf` 第 3 页　We conduct both general pre-training from scratch and domain-adaptive continual pre-training to verify the effectiveness in different pre-training scenarios.

## C29

**Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？**

冻结答案　2 亿组即 200M，覆盖 40 多类。

- `2406.14491v2.pdf`　第 1 页　200M instruction-response pairs covering 40+ task categories

候选条数　48

上次通过。第 1 页明确 200M 及 40+ 类。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.891 秒）

> 本文在实验中合成了 200M 组指令与回答，覆盖 40+ 类任务。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30

**Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？**

冻结答案　一组指令与回答对，以及它们所依赖的原始文本。

- `2406.14491v2.pdf`　第 2 页　a set of instruction-response pairs and a piece of raw text

候选条数　48

上次通过。第 2 页给出一组指令回答对和条件原始文本。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.959 秒）

> 本文在开发 instruction synthesizer 时，将已有数据集转换为所需格式：每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- 引文 1.1　`2406.14491v2.pdf` 第 2 页　To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31

**在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？**

冻结答案　Llama3-8B 可以媲美甚至超过 Llama3-70B。

- `2406.14491v2.pdf`　第 1 页　enables Llama3-8B to be comparable to or even outperform Llama3- 70B

候选条数　48

上次通过。第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.538 秒）

> 在持续预训练实验中，Instruction Pre-Training 使 Llama3-8B 的表现可与 Llama3-70B 相媲美，甚至超过后者。

- 引文 1.1　`2406.14491v2.pdf` 第 1 页　In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32

**Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？**

冻结答案　稠密 Transformer，405B 参数，最大 128K tokens。

- `2407.21783v3.pdf`　第 1 页　dense Transformer with 405B parameters and a context window of up to 128K tokens

候选条数　48

上次通过。第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.163 秒）、HTTP 200 succeeded（0.627 秒）

> 本文最大的模型是稠密 Transformer，参数量为 405B，支持的最大上下文窗口为 128K tokens。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

## C33

**Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？**

冻结答案　15.6T tokens，标准预训练窗口 8K tokens。

- `2407.21783v3.pdf`　第 3 页　15.6T tokens using a context window of 8K tokens

候选条数　48

上次通过。第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.826 秒）

> 本文在标准预训练阶段用 15.6T tokens 预训练 405B 参数模型，上下文窗口为 8K tokens。

- 引文 1.1　`2407.21783v3.pdf` 第 3 页　we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens.

> 该标准预训练之后还有继续预训练阶段，将支持的上下文窗口提升到 128K tokens。

- 引文 2.1　`2407.21783v3.pdf` 第 3 页　This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34

**Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？**

冻结答案　8 个键值头，加快推理并减小解码时的键值缓存。

- `2407.21783v3.pdf`　第 6 页　8 key-value heads to improve inference speed

候选条数　48

上次通过。第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

**本次通过**。引用第6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.743 秒）

> 本文采用分组查询注意力（GQA），使用 8 个键值头，以提高推理速度并减小解码期间键值缓存的大小。

- 引文 1.1　`2407.21783v3.pdf` 第 6 页　• We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35

**Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？**

冻结答案　图像、视频、语音。

- `2407.21783v3.pdf`　第 1 页　integrate image, video, and speech capabilities

候选条数　48

上次通过。第 1、3 页支持图像、视频、语音三种能力。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.788 秒）

> 本文通过组合方式接入的三种多模态能力是图像、视频和语音能力。

- 引文 1.1　`2407.21783v3.pdf` 第 1 页　The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach.
- 引文 1.2　`2407.21783v3.pdf` 第 3 页　We also perform experiments in which we add image, video, and speech capabilities to Llama 3 using a compositional approach.

## C36

**Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？**

冻结答案　从 7 万亿扩大到 18 万亿 tokens。

- `2412.15115v2.pdf`　第 1 页　7 trillion tokens to 18 trillion tokens

候选条数　48

上次通过。第 1 页支持从 7 万亿至 18 万亿，单位为 token。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.537 秒）

> 本文称，高质量预训练数据集从之前的 7 trillion tokens 扩大到了 18 trillion tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37

**Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？**

冻结答案　离线 DPO，在线 GRPO。

- `2412.15115v2.pdf`　第 1 页　offline learning DPO and online learning GRPO

候选条数　48

上次通过。第 1 页直接说明离线 DPO 和在线 GRPO。

**本次通过**。引用第1、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.705 秒）

> 本文报告，Qwen2.5 的后训练采用多阶段强化学习，其中离线学习使用 DPO，在线学习使用 GRPO。

- 引文 1.1　`2412.15115v2.pdf` 第 1 页　In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 在线强化学习框架中，本文采用 Group Relative Policy Optimization（GRPO）。

- 引文 2.1　`2412.15115v2.pdf` 第 7 页　In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38

**Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？**

冻结答案　由 2K 增到 8K tokens。

- `2412.15115v2.pdf`　第 2 页　generation length (from 2K tokens to 8K tokens)

候选条数　48

上次通过。第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.721 秒）

> 报告指出，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- 引文 1.1　`2412.15115v2.pdf` 第 2 页　•  Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use. In addition, Qwen2.5-Turbo supports a context length of up to 1 million tokens.

## C39

**Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？**

冻结答案　151,643 个常规 token，控制 token 从 3 增至 22。

- `2412.15115v2.pdf`　第 3 页　a vocabulary of 151,643 regular tokens

候选条数　48

上次通过。第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.716 秒）

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token；与之前的 Qwen 版本相比，控制 token 从 3 个扩充到 22 个。

- 引文 1.1　`2412.15115v2.pdf` 第 3 页　For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40

**对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？**

冻结答案　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

- `2211.05100v4.pdf`　第 3 页　BLOOM is a decoder-only Transformer
- `2212.04356v1.pdf`　第 3 页　We chose an encoder-decoder Transformer

候选条数　96

上次通过。BLOOM 第 3 页支持仅解码器，Whisper 第 3 页分别说明编码器、解码器和 Transformer 块。

**本次通过**。两篇依次引用第3页、第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.883 秒）

> 第一篇论文中的 BLOOM 是仅使用解码器的 Transformer 语言模型。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus

> 第二篇论文中的 Whisper 同时使用编码器和解码器：其编码器处理输入表示并应用编码器 Transformer 块，解码器则使用学习到的位置嵌入，且编码器与解码器具有相同的宽度和 Transformer 块数量。

- 引文 2.1　`2212.04356v1.pdf` 第 3 页　The decoder uses learned position embeddings and tied input-output token representations (Press &amp; Wolf, 2017). The encoder and decoder have the same width and number of transformer blocks.
- 引文 2.2　`2212.04356v1.pdf` 第 3 页　Sinusoidal position embeddings are then added to the output of the stem after which the encoder Transformer blocks are applied.

## C41

**比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？**

冻结答案　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

- `2304.08485v2.pdf`　第 1 页　language-only GPT-4
- `2406.14491v2.pdf`　第 2 页　open-source models (typically with 7B parameters)

候选条数　96

上次通过。LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

**本次通过**。两篇依次引用第1页、第2、4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.202 秒）

> 第一篇论文中，LLaVA 的指令数据生成器是仅处理语言的 GPT-4：作者称其首次尝试用 language-only GPT-4 生成多模态语言-图像指令跟随数据。

- 引文 1.1　`2304.08485v2.pdf` 第 1 页　We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

> 第二篇论文中，Instruction Pre-Training 的指令合成器依托开源模型，典型参数规模为 7B；作者说明该合成器由 Mistral-7Bv0.1 微调而来，并称其基于开源模型（typically with 7B parameters）。

- 引文 2.1　`2406.14491v2.pdf` 第 2 页　we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- 引文 2.2　`2406.14491v2.pdf` 第 4 页　Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42

**Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？**

冻结答案　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

- `2310.06825v1.pdf`　第 1 页　reduces the memory requirement during decoding
- `2407.21783v3.pdf`　第 6 页　reduce the size of key-value caches during decoding

候选条数　96

上次通过。第 1、6 页分别支持推理加速、解码内存与键值缓存减小。附带的“未给出具体数值”仅就所引段落中加速与节省幅度成立，表述范围过宽，不作为全文缺失的证明。

**本次通过**。两篇依次引用第1页、第6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.191 秒）

> 第一篇论文报告，GQA 显著加快推理速度，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量。

- 引文 1.1　`2310.06825v1.pdf` 第 1 页　GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.

> 第二篇论文报告，采用带 8 个键值头的分组查询注意力（GQA）以提高推理速度，并减小解码期间键值缓存的大小。

- 引文 2.1　`2407.21783v3.pdf` 第 6 页　We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C43

**分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？**

冻结答案　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

- `2305.13048v2.pdf`　第 1 页　constant computational and memory complexity during inference
- `2305.14314v1.pdf`　第 1 页　Paged Optimizers to manage memory spikes

候选条数　95

上次通过。RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

**本次未通过校验**。两篇参考句离线排第 4 和第 3。三次请求后，系统仍提示所引原文不存在或已改写，未取得有效答案。未留存失败草稿，无法定位具体哪条引文。

模型调用　HTTP 200 succeeded（2.098 秒）、HTTP 200 succeeded（1.665 秒）、HTTP 200 succeeded（1.719 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## C44

**Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。**

冻结答案　两者均采用 SwiGLU 和旋转位置编码 RoPE。

- `2407.21783v3.pdf`　第 7 页　Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE
- `2412.15115v2.pdf`　第 2 页　SwiGLU activation function

候选条数　96

上次通过。Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

**本次通过**。两篇依次引用第7页、第2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.018 秒）

> 第一篇论文（Llama 3）报告其激活函数为 SwiGLU，位置编码为 RoPE（θ = 500, 000）。

- 引文 1.1　`2407.21783v3.pdf` 第 7 页　Activation Function               SwiGLU Vocabulary Size                   128,000 Positional Embeddings       RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3.

> 第二篇论文（Qwen2.5）的稠密模型沿用 Transformer 解码器架构，采用 SwiGLU 激活函数，并使用旋转位置编码（RoPE）编码位置信息。

- 引文 2.1　`2412.15115v2.pdf` 第 2 页　SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- 引文 2.2　`2412.15115v2.pdf` 第 3 页　et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45

**BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？**

冻结答案　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

- `2211.05100v4.pdf`　第 3 页　models and code under the Responsible AI License
- `2310.06825v1.pdf`　第 1 页　released under the Apache 2.0 license

候选条数　92

上次通过。BLOOM 第 3 页和 Mistral 第 1 页依次给出 Responsible AI License、Apache 2.0。

**本次通过**。两篇依次引用第3页、第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.795 秒）

> 第一篇论文声明，为促进未来基于大语言模型的研究与应用，其模型和代码以 Responsible AI License 公开发布。

- 引文 1.1　`2211.05100v4.pdf` 第 3 页　To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- 引文 2.1　`2310.06825v1.pdf` 第 1 页　Our models are released under the Apache 2.0 license.

## C46

**Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？**

冻结答案　明确说明缺少依据，不虚构成绩。

- `2212.04356v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造声呐宏平均 F1。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.645 秒）

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。


## C47

**LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？**

冻结答案　明确说明缺少依据，不虚构指标。

- `2304.08485v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造焊缝定位指标。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.451 秒）

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。


## C48

**RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2305.13048v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造无人机着陆误差。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.465 秒）

> 当前检索证据不足：所给材料未报告 RWKV 在无人机飞行控制任务中的平均着陆误差。


## C49

**QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？**

冻结答案　明确说明缺少依据，不虚构误差。

- `2305.14314v1.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造光伏预测误差。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.878 秒）

> 当前检索证据不足：所给材料未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。


## C50

**Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？**

冻结答案　明确说明缺少依据，不虚构距离。

- `2412.15115v2.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。指出证据不足，未编造震中距离误差。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.510 秒）

> 当前检索证据不足：所给段落未提及地震震中定位任务或其平均距离误差。


## D01

**SQuAD 的问题由谁提出，答案在原阅读材料中采用什么形式？**

冻结答案　众包人员出题，答案是对应段落中的文本片段。

- `1606.05250.pdf`　第 1 页　answer to each question is a segment of text

候选条数　22

上次通过。第 1、2 页确认众包提问和对应原文片段。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.751 秒）

> SQuAD 的问题由众包工作者（crowdworkers）在维基百科文章上提出。每个问题的答案是相应阅读材料中的一段文本（span）。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We present the Stanford Question Answering Dataset (SQuAD), a new reading comprehension dataset consisting of 100,000+ questions posed by crowdworkers on a set of Wikipedia articles, where the answer to each question is a segment of text from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.

## D02

**原版 SQuAD 论文正文给出的问答对和文章的确切数量各是多少？**

冻结答案　107,785 对，536 篇。

- `1606.05250.pdf`　第 2 页　107,785 question-answer pairs on 536 articles

候选条数　22

上次通过。第 2 页明确 107,785 个问答对与 536 篇文章。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.633 秒）

> 本文正文给出的确切数量是：SQuAD 包含 107,785 个问答对，分布在 536 篇文章上。

- 引文 1.1　`1606.05250.pdf` 第 2 页　SQuAD contains 107,785 question-answer pairs on 536 articles, and is almost two orders of magnitude larger than previous manually labeled RC datasets such as MCTest (Richardson et al., 2013).

## D03

**摘要中逻辑回归模型的 F1 与人类的 F1 各是多少？**

冻结答案　模型 51.0%，人类 86.8%。

- `1606.05250.pdf`　第 1 页　F1 score of 51.0%

候选条数　15

上次通过。第 1 页给出模型 51.0% 和人类 86.8%，方向正确。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.793 秒）

> 摘要报告，逻辑回归模型的 F1 为 51.0%，人类表现为 86.8%。

- 引文 1.1　`1606.05250.pdf` 第 1 页　We build a strong logistic regression model, which achieves an F1 score of 51.0%, a significant improvement over a simple baseline (20%).
- 引文 1.2　`1606.05250.pdf` 第 1 页　However, human performance (86.8%) is much higher, indicating that the dataset presents a good challenge problem for future research.

## D04

**SQuAD 的 Exact match 如何判定命中？两种评测指标共同忽略了哪些内容？**

冻结答案　与任一标准答案完全一致，忽略标点和冠词。

- `1606.05250.pdf`　第 7 页　Both metrics ignore punctuations and articles

候选条数　35

上次通过。第 7 页分别给出与任一标准答案完全匹配、两种指标都忽略标点和冠词，两部分均有直接引文。

**本次通过**。引用第7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.075 秒）

> 本文对 Exact match 的定义是：该指标衡量预测与任一标准答案完全匹配的百分比。

- 引文 1.1　`1606.05250.pdf` 第 7 页　Exact match.  This metric measures the percentage of predictions that match any one of the ground truth answers exactly.

> 本文使用两种指标评估模型准确率，并说明两种指标都忽略标点符号和冠词（a、an、the）。

- 引文 2.1　`1606.05250.pdf` 第 7 页　We use two different metrics to evaluate model accuracy. Both metrics ignore punctuations and articles (a, an, the).

## D05

**SQuAD 2.0 如何得到新增的不可回答问题？它们在表面上被设计得像什么？**

冻结答案　众包人员对抗式编写，刻意写得像可回答问题。

- `1806.03822.pdf`　第 1 页　written adversarially by crowdworkers

候选条数　48

上次通过。第 1、3 页确认众包对抗式出题并使之类似可回答问题。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（3.132 秒）、HTTP 200 succeeded（1.826 秒）

> 本文的不可回答问题由众包工人对抗性地撰写：工人针对每段提出至多五个仅凭该段无法回答的问题，同时引用段中的实体并确保存在一个看似合理的答案；为作参考，还向工人展示了既有 SQuAD 数据中对应段落的问题，这进一步促使不可回答问题看起来与可回答问题相似。

- 引文 1.1　`1806.03822.pdf` 第 3 页　For each paragraph in the article, workers were asked to pose up to five questions that were impossible to answer based on the paragraph alone, while referencing entities in the paragraph and ensuring that a plausible answer is present. As inspiration, we also showed questions from SQuAD 1.1 for each paragraph; this further encouraged unanswerable questions to look similar to answerable ones.

> 论文摘要也概括说，本文数据集将既有 SQuAD 数据与超过 50,000 个由众包工人对抗性撰写的不可回答问题结合，这些问题的设计目标是看起来与可回答问题相似。

- 引文 2.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones.

## D06

**SQuAD 2.0 新问题和段落之间要满足哪两个条件？请解释 plausible answer 的类型要求。**

冻结答案　问题与段落相关，段落中要有与所问对象同类型的貌似合理的答案。

- `1806.03822.pdf`　第 2 页　paragraph contains a plausible answer

候选条数　48

上次通过。第 2 页明确段落相关性和候选答案类型须与问题匹配。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.798 秒）

> SQuAD 2.0 的新问题与段落之间需满足两个条件：一是问题与段落相关；二是段落中包含一个看似合理的答案，即与问题所询问内容类型相同的答案。

- 引文 1.1　`1806.03822.pdf` 第 2 页　Crowdworkers crafted these questions so that (1) they are relevant to the paragraph, and (2) the paragraph contains a plausible answer—something of the same type as what the question asks for.

> 对 plausible answer 的类型要求是：段落中应存在某个片段，其类型与问题所要求的答案类型相匹配。例如，若问题问“What company was founded in 1992?”，段落中就应出现某家公司；否则，基于类型匹配的启发式方法就可能区分可回答与不可回答的问题。

- 引文 2.1　`1806.03822.pdf` 第 2 页　Existence of plausible answers.  There should be some span in the context whose type matches the type of answer the question asks for. For example, if the question asks, “What company was founded in 1992?”, then some company should appear in the context. Otherwise, type-matching heuristics could distinguish answerable and unanswerable questions (Weissenborn et al., 2017).

## D07

**摘要中同一强神经系统在 SQuAD 1.1 和 2.0 上的 F1 分别是多少？**

冻结答案　1.1 为 86%，2.0 为 66%。

- `1806.03822.pdf`　第 1 页　86% F1 on SQuAD 1.1 achieves only 66%

候选条数　48

上次通过。第 1 页支持同一系统在 1.1 和 2.0 上分别为 86% 和 66%。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.988 秒）

> 摘要指出，同一强神经系统在 SQuAD 1.1 上取得 86% F1，在 SQuAD 2.0 上仅取得 66% F1。

- 引文 1.1　`1806.03822.pdf` 第 1 页　a strong neural system that gets 86% F1 on SQuAD 1.1 achieves only 66% F1 on SQuAD 2.0.

## D08

**测试时各模型的拒答阈值在哪个数据划分上调优，优化的指标是什么？**

冻结答案　分别在开发集选取使 F1 最大的阈值。

- `1806.03822.pdf`　第 4 页　threshold that maximizes F1 score on the development set

候选条数　7

上次通过。第 4 页给出各模型分别在开发集调优、采用使开发集 F1 最大的阈值，回答完整。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.185 秒）

> 本文在开发集上为每个模型分别调优拒答阈值，并在测试集评估时采用在开发集上使 F1 分数最大化的阈值。

- 引文 1.1　`1806.03822.pdf` 第 4 页　We tune this threshold separately for each model on the development set. When evaluating on the test set, we use the threshold that maximizes F1 score on the development set.

## D09

**HotpotQA 摘要报告的问答对规模约为多少？依据的资料来自哪里？**

冻结答案　约 11.3 万对，来自维基百科。

- `1809.09600.pdf`　第 1 页　113k Wikipedia-based question-answer pairs

候选条数　21

上次通过。第 1、2 页支持约 113k 对和维基百科来源。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.536 秒）

> 本文摘要报告，HotpotQA 是一个包含 113k 个基于维基百科的问答对的新数据集，即规模约为 113k 个问答对。

- 引文 1.1　`1809.09600.pdf` 第 1 页　We introduce HOTPOTQA, a new dataset with 113k Wikipedia-based question-answer pairs with four key features

> 依据的资料来自维基百科文章：摘要称这些问答对是 Wikipedia-based，正文进一步说明该数据集是通过众包方式基于维基百科文章收集的。

- 引文 2.1　`1809.09600.pdf` 第 1 页　We introduce HOTPOTQA, a new dataset with 113k Wikipedia-based question-answer pairs with four key features
- 引文 2.2　`1809.09600.pdf` 第 2 页　HOTPOTQA is collected by crowdsourcing based on Wikipedia articles, where crowd workers are shown multiple supporting context documents and asked explicitly to come up with questions requiring reasoning about all of the documents.

## D10

**HotpotQA 提供的 supporting facts 是什么粒度？对训练和预测解释分别有什么作用？**

冻结答案　句子级，为推理提供强监督并解释预测。

- `1809.09600.pdf`　第 1 页　sentence-level supporting facts required for reasoning

候选条数　48

上次通过。第 1、3、8 页支持句子级证据、强监督与可解释预测。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.991 秒）

> 本文提供的 supporting facts 是句子级粒度：作者明确称其为“sentence-level supporting facts”，并说明这些事实是从众包工人那里收集的、用于确定答案的句子。

- 引文 1.1　`1809.09600.pdf` 第 1 页　(3) we provide sentence-level supporting facts required for reasoning, allowing QA systems to reason with strong supervision and explain the predictions;
- 引文 1.2　`1809.09600.pdf` 第 3 页　To this end, we also collect the sentences that determine the answers from crowd workers.

> 在训练方面，这些 supporting facts 可作为强监督，告诉模型应关注哪些句子；作者报告，加入这种监督能提升模型表现，并称 supporting facts 使模型能够改进性能。在预测解释方面，作者要求系统在生成答案时输出一组得出答案所必需的 supporting facts，并可通过将预测的 supporting facts 与真实标注比较来检验模型的可解释性。

- 引文 2.1　`1809.09600.pdf` 第 3 页　These supporting facts can serve as strong supervision for what sentences to pay attention to. Moreover, we can now test the explainability of a model by comparing the predicted supporting facts to the ground truth ones.
- 引文 2.2　`1809.09600.pdf` 第 1 页　We show that HOTPOTQA is challenging for the latest QA systems, and the supporting facts enable models to improve performance and make explainable predictions.

## D11

**HotpotQA 的 distractor 设置给模型多少个正确段落和干扰段落？输入前怎样处理次序？**

冻结答案　2 个正确段落和 8 个干扰段落，混合后打乱顺序。

- `1809.09600.pdf`　第 4 页　2 gold paragraphs and the 8 distractors are shuffled

候选条数　39

上次通过。第 4 页明确 2 个正确段落加 8 个干扰段落并打乱。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.899 秒）

> 在 distractor 设置中，本文用问题作为查询从维基百科检索 8 个段落作为干扰段落，并将它们与 2 个正确段落（用于收集问题和答案的段落）混合，构成该设置的输入。

- 引文 1.1　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query. We mix them with the 2 gold paragraphs (the ones used to collect the question and answer) to construct the  distractor  setting.

> 输入模型前，这 2 个正确段落和 8 个干扰段落会被打乱次序。

- 引文 2.1　`1809.09600.pdf` 第 4 页　The 2 gold paragraphs and the 8 distractors are shuffled before they are fed to the model.

## D12

**HotpotQA 用什么检索方法获取干扰段落，用什么作查询？**

冻结答案　bigram TF-IDF，以问题为查询。

- `1809.09600.pdf`　第 4 页　employ bigram tf-idf

候选条数　29

上次通过。第 4 页用两段独立引文分别支持 bigram TF-IDF 和以问题作查询，8 个干扰段落数量也有依据。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.780 秒）

> 本文在干扰段落设置中，用 bigram tf-idf 从维基百科检索 8 个段落作为干扰段落，并以问题作为查询。

- 引文 1.1　`1809.09600.pdf` 第 4 页　for each example we employ bigram tf-idf (Chen et al., 2017)
- 引文 1.2　`1809.09600.pdf` 第 4 页　to retrieve 8 paragraphs from Wikipedia as distractors, using the question as the query.

## D13

**DROP 摘要列举了哪三种需要执行的离散操作？**

冻结答案　加法、计数、排序。

- `1903.00161.pdf`　第 1 页　addition, counting, or sorting

候选条数　48

上次通过。第 1 页给出加法、计数、排序。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.030 秒）

> DROP 摘要指出，系统需要执行诸如加法、计数或排序之类的离散操作。

- 引文 1.1　`1903.00161.pdf` 第 1 页　perform discrete operations over them (such as addition, counting, or sorting).

## D14

**DROP 的摘要中，最佳系统和人类专家的 F1 分别达到多少？**

冻结答案　系统 32.7%，专家 96.4%。

- `1903.00161.pdf`　第 1 页　32.7% F1 on our generalized accuracy metric

候选条数　48

上次通过。第 1 页支持系统 32.7%、专家 96.4% 的 F1。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.265 秒）

> DROP 摘要报告，最佳系统在广义准确率指标上的 F1 为 32.7%，人类专家为 96.4%。

- 引文 1.1　`1903.00161.pdf` 第 1 页　We apply state-of-the-art methods from both the reading comprehension and semantic parsing literatures on this dataset and show that the best systems only achieve 32.7% F 1  on our generalized accuracy metric, while expert human performance is 96.4%.

## D15

**DROP 众包环节用哪个实时问答模型筛题，什么样的问题才能提交？**

冻结答案　BiDAF，只有模型无法解出的问题才能提交。

- `1903.00161.pdf`　第 4 页　real-time QA model BiDAF could not solve

候选条数　48

上次通过。第 4 页明确只允许提交实时 BiDAF 模型无法回答的问题。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.983 秒）

> 本文在众包筛题环节使用实时问答模型 BiDAF：作者采用对抗式标注设置，只允许工人提交 BiDAF 无法解答的问题。

- 引文 1.1　`1903.00161.pdf` 第 4 页　In addition, to further increase the difficulty of the questions in DROP, we employed a novel adverserial annotation setting, where workers were only allowed to submit questions which a real-time QA model BiDAF could not solve.

## D16

**DROP 标注者给自己所出问题作答时可以用哪三类答案，纯数字答案有什么条件？**

冻结答案　问题或段落中的文本片段、日期、数字。用数字时问题必须明确指定计量单位。

- `1903.00161.pdf`　第 4 页　explicitly stated a specific unit of measurement

候选条数　48

上次通过。第 4 页给出问题或段落中的文本片段、日期、数字，并明确数字要求问题指定计量单位。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.724 秒）

> DROP 标注者回答自己所出问题时，可使用三类答案：来自问题或段落的文本片段、日期，以及数字。数字答案仅允许用于明确写出具体计量单位的问题（例如“How many yards did Brady run?”）。

- 引文 1.1　`1903.00161.pdf` 第 4 页　Next, each worker answered their own question with one of three answer types: spans of text from either question or passage, a date (which was common in history and open-domain text) and numbers, allowed only for questions which explicitly stated a specific unit of measurement (e.g., “How many yards did Brady run?”), in an attempt to simplify the evaluation process.

## D17

**SNLI 摘要所说的约 570K 个样本，其数据单元是什么？是谁写的？**

冻结答案　人工编写的有标签句子对。

- `1508.05326.pdf`　第 1 页　labeled sentence pairs, written by humans

候选条数　37

上次通过。第 1 页给出带标签的句子对和人工编写，规模对应 570K。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.851 秒）

> 摘要所说的约 570K 个样本，其数据单元是带标签的句子对（sentence pairs），即约 570K 对。摘要称这些句子对由人类撰写，任务基于图像描述（image captioning）。

- 引文 1.1　`1508.05326.pdf` 第 1 页　a new, freely available collection of labeled sentence pairs, written by humans doing a novel grounded task based on image captioning. At 570K pairs
- 引文 1.2　`1508.05326.pdf` 第 1 页　all of its sentences and labels were written by humans in a grounded, naturalistic context

## D18

**SNLI 收集假设句时要求覆盖哪三种关系？**

冻结答案　蕴含、中立和矛盾。

- `1508.05326.pdf`　第 3 页　entailment, neutral, and contradiction

候选条数　32

上次通过。第 1 页三类关系中的语义独立对应第 3 页的中立，属等义证据。

**本次通过**。第 1 页所列语义独立与该文中立标签对应，另两类为蕴含和矛盾。

模型调用　HTTP 200 succeeded（1.124 秒）

> 本文说明，SNLI 的句子对标注了三种关系：蕴含（entailment）、矛盾（contradiction）和语义独立（semantic independence）。

- 引文 1.1　`1508.05326.pdf` 第 1 页　this paper introduces the Stanford Natural Language Inference (SNLI) corpus, a collection of sentence pairs labeled for entailment, contradiction, and semantic independence.

## D19

**SNLI 的前提句取自哪个语料库，原材料是什么类型？**

冻结答案　Flickr30k 的图片描述。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus

候选条数　38

上次通过。第 3 页直接支持 Flickr30k 语料库的图片说明文字和早期众包收集过程。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.063 秒）

> 本文的前提句取自 Flickr30k 语料库，使用的是该语料库中的图像说明文字（captions）。这些说明文字由众包人员撰写，而非拍摄源图像的摄影师所写，通常是对场景较为字面的描述。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).

## D20

**在单独的验证阶段，SNLI 为多少个样本收集了额外判断？每个增加几份？**

冻结答案　56,941 个，每个 4 份。

- `1508.05326.pdf`　第 1 页　four additional judgments for each label for 56,941

候选条数　32

上次通过。第 1 页给出 56,941 个样本和每个增加 4 份判断。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.879 秒）

> 本文在单独的验证阶段为 56,941 个样本收集了额外判断，每个标签增加 4 份判断。

- 引文 1.1　`1508.05326.pdf` 第 1 页　In a separate validation phase, we collected four additional judgments for each label for 56,941 of the examples.

## D21

**MultiNLI 摘要给出的样本规模和英语体裁数量分别是多少？**

冻结答案　约 43.3 万个样本，10 种体裁。

- `1704.05426.pdf`　第 1 页　At 433k examples

候选条数　43

上次通过。第 1 页明确 433k 个样本和十种体裁。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.612 秒）

> 摘要给出的样本规模为 433k examples，英语体裁数量为 ten distinct genres of written and spoken English。

- 引文 1.1　`1704.05426.pdf` 第 1 页　At 433k examples, this resource is one of the largest corpora available for natural language inference (a.k.a. recognizing textual entailment), improving upon available resources in both its coverage and difficulty. MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English

## D22

**MultiNLI 涵盖哪些语言表达形式，支持怎样的跨域评估？**

冻结答案　英语书面语与口语，支持跨体裁领域适应评估。

- `1704.05426.pdf`　第 1 页　explicit setting for evaluating cross-genre domain adaptation

候选条数　44

上次未通过。第 1 页参考短语在离线候选第 3 位，真实记录有 44 个候选。三次 HTTP 200 后最终引文未能逐字匹配，系统拦截，未发布答案。未保存无效草稿，无法区分选错片段和改写引文。

**本次通过**。第 1 页同时支持书面和口语英语以及跨体裁领域适应评估，第 2 页补充划分。

模型调用　HTTP 200 succeeded（2.224 秒）

> 本文指出，MultiNLI 的数据来自十种不同的书面和口语英语体裁，使系统能够在接近语言全部复杂性的范围内接受评估，并为跨体裁领域适应评估提供了明确设置。

- 引文 1.1　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.

> 在语言表达形式方面，本文说明 NLI 模型需要处理词汇蕴含、量化、共指、时态、信念、情态以及词汇和句法歧义等现象；作者还通过标注标签分析语料，以考察比较级等语言现象，以及量化词、信念动词、时间词、话语标记、预设触发词和条件句等较难的语言现象。

- 引文 2.1　`1704.05426.pdf` 第 1 页　In particular, a model must handle phenomena like lexical entailment, quantification, coreference, tense, belief, modality, and lexical and syntactic ambiguity.
- 引文 2.2　`1704.05426.pdf` 第 7 页　we analyze the collected corpus using a set of annotation tags chosen to reflect linguistic phenomena which are known to be potentially difficult.
- 引文 2.3　`1704.05426.pdf` 第 7 页　The hand-chosen tag set covers the following phenomena: QUANTIFIERS contains single words with quantificational force (see, for example, Heim and Kratzer, 1998; Szabolcsi, 2010, e.g., many, all, few, some); BELIEF VERBS contains sentence-embedding verbs denoting mental states (e.g., know, believe, think), including irregular past tense forms; TIME TERMS contains single words with abstract temporal interpretation, (e.g., then, today) and month names and days of the week; DISCOURSE MARKERS contains words that facilitate discourse coherence (e.g., yet, however, but, thus, desp

> 跨域评估的设置是：十种体裁都出现在测试集和开发集中，但训练集只包含其中五种；因此模型既可在与训练来源相同的匹配测试样本上评估，也可在与训练时所见来源不相似的失配样本上评估。

- 引文 3.1　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set.
- 引文 3.2　`1704.05426.pdf` 第 2 页　Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.

## D23

**MultiNLI 的 matched 和 mismatched 两类评测样本与训练数据来源有何不同？**

冻结答案　matched 来自与训练集相同的来源，mismatched 来自训练未见的不同体裁。

- `1704.05426.pdf`　第 2 页　same sources as those in the training set

候选条数　48

上次通过。第 2、5 页给出同来源与未见体裁的划分。

**本次通过**。引用第2、5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.931 秒）

> 本文说明，MultiNLI 的 matched 测试样本与训练集来自相同来源，而 mismatched 样本与训练时见过的来源不相似。语料共涵盖十种体裁，全部出现在测试集和开发集中，但训练集只包含其中五种；因此前五种体裁构成 matched 部分，其余五种构成 mismatched 部分。

- 引文 1.1　`1704.05426.pdf` 第 2 页　Models thus can be evaluated on both the matched test examples, which are derived from the same sources as those in the training set, and on the mismatched examples, which do not closely resemble any of those seen at training time.
- 引文 1.2　`1704.05426.pdf` 第 2 页　All of the genres appear in the test and development sets, but only five are included in the training set.
- 引文 1.3　`1704.05426.pdf` 第 5 页　The first five genres represent the matched section of the development and test sets, and the remaining five represent the mismatched section.

## D24

**在论文所评估的现有模型上，MultiNLI 与 SNLI 的难度如何比较？标注者一致性是否也明显不同？**

冻结答案　MultiNLI 更难，标注者之间的一致性相近。

- `1704.05426.pdf`　第 1 页　similar levels of inter-annotator agreement

候选条数　48

上次通过。第 7 页说明更难，第 4 页表 2 和正文支持一致性相近，已对照版面核对附加比例。

**本次通过**。引用第1、4、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.647 秒）

> 在论文评估的现有模型上，MultiNLI 明显比 SNLI 更难：作者指出，三个基线模型在各自数据集上训练时，在 SNLI 上的表现比在 MultiNLI 上高约 15%，且三个模型在 SNLI 测试集上准确率均超过 80%，而在 MultiNLI 上只有 ESIM 超过 70%。作者将这一难度差异归因于 MultiNLI 语言现象更多样、平均句长更长。

- 引文 1.1　`1704.05426.pdf` 第 7 页　As expected, both the increase in the diversity of linguistic phenomena in MultiNLI and its longer average sentence length conspire to make MultiNLI dramatically more difficult than SNLI. Our three baseline models perform better on SNLI than MultiNLI by about 15% when trained on the respective datasets. All three models achieve accuracy above 80% on the SNLI test set when trained only on SNLI. However, when trained on MultiNLI, only ESIM surpasses 70% accuracy on MultiNLI’s test sets.

> 标注者一致性并没有明显不同。作者明确表示，尽管 MultiNLI 文本更多样，其标签可靠性与 SNLI 大致相当，两者的标注者间一致性水平相近；验证统计也显示，SNLI 与 MultiNLI 中个体标签与金标签一致的比例分别为 89.0% 和 88.7%。

- 引文 2.1　`1704.05426.pdf` 第 1 页　an evaluation using existing machine learning models designed for the Stanford NLI corpus shows that it represents a substantially more difficult task than does that corpus, despite the two showing similar levels of inter-annotator agreement.
- 引文 2.2　`1704.05426.pdf` 第 4 页　These statistics indicate that the labels included in MultiNLI are about as reliable as those included in SNLI, despite MultiNLI’s more diverse text contents.
- 引文 2.3　`1704.05426.pdf` 第 4 页　&lt;td&gt;Individual label = gold label&lt;/td&gt;&lt;td&gt;89.0%&lt;/td&gt;&lt;td&gt;88.7%&lt;/td&gt;
  - 版面复核　表格文本含 HTML 标记。第 4 页表 2 中 individual label 与 gold label 一致的比例依次为 89.0% 和 88.7%。

## D25

**RACE 的英文考试面向哪个国家、哪个年龄段的学生？**

冻结答案　中国的 12 至 18 岁学生。

- `1704.04683.pdf`　第 1 页　Chinese students in the age range between 12 to 18

候选条数　35

上次通过。第 1 页明确中国学生，年龄 12 至 18 岁。

**本次通过**。引用第1、4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.783 秒）

> RACE 的英文考试面向中国的中学生和高中生，年龄范围为 12 至 18 岁。

- 引文 1.1　`1704.04683.pdf` 第 1 页　Collected from the English exams for middle and high school Chinese students in the age range between 12 to 18
- 引文 1.2　`1704.04683.pdf` 第 4 页　RACE is collected from English examinations designed for 12–15 year-old middle school students, and 15–18 yearold high school students in China.

## D26

**RACE 的题目和候选项由谁生成？选项是否都得直接出现在原文里？**

冻结答案　由人类专家命制，选项可以不在原文出现。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage

候选条数　35

上次通过。第 2 页明确人类专家命题，候选项可不出现在原文。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.952 秒）

> RACE 的题目和候选项均由人类专家生成；论文摘要称题目由英语教师等人类专家生成，正文也明确说明所有题目和候选项都由人类专家生成。

- 引文 1.1　`1704.04683.pdf` 第 1 页　RACE consists of near 28,000 passages and near 100,000 questions generated by human experts (English instructors)
- 引文 1.2　`1704.04683.pdf` 第 2 页　All questions and candidate options are generated by human experts, which are intentionally designed to test human agent’s ability in reading comprehension.

> 候选项不必直接出现在原文中。论文指出，候选项是人类生成的句子，可能不出现在原始文章中；题目和候选项都不限于原文中的文本片段，可以用任意措辞表达。

- 引文 2.1　`1704.04683.pdf` 第 2 页　candidate options in RACE are human generated sentences which may not appear in the original passage.
- 引文 2.2　`1704.04683.pdf` 第 2 页　both the questions and candidate answers in RACE are not restricted to be the text spans in the original passage; instead, they can be described in any words.

## D27

**摘要报告 RACE 的当时先进模型表现和人类表现上限分别为多少？**

冻结答案　模型 43%，人类上限 95%。

- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　35

上次通过。第 1 页明确模型 43%，人类上限 95%。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.611 秒）

> 摘要报告，RACE 上当时先进模型的表现为 43%，人类表现上限为 95%。

- 引文 1.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D28

**RACE-M 和 RACE-H 分别对应什么阶段的考试？**

冻结答案　M 为初中，H 为高中。

- `1704.04683.pdf`　第 4 页　RACE-M denotes the middle school examinations

候选条数　19

上次通过。第 4 页引文在 examinations 词中断行，middle school 和 high school 与两个代号的关系完整。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.718 秒）

> 本文说明，RACE-M 对应初中阶段的英语考试，RACE-H 对应高中阶段的英语考试。

- 引文 1.1　`1704.04683.pdf` 第 4 页　To distinguish the two subgroups with drastic difficulty gap, RACE-M denotes the middle school examinations and RACE-H denotes high school exami-

## D29

**HellaSwag 的 Adversarial Filtering 如何产生困难负例？选择者和被选择的内容分别是什么？**

冻结答案　一系列判别器迭代选择机器生成的错误答案。

- `1905.07830.pdf`　第 1 页　discriminators iteratively select an adversarial set

候选条数　48

上次通过。第 1、2 页支持判别器迭代选择机器生成的困难负例，第 6 页印证过滤所用模型。

**本次通过**。引用第1、2、6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.459 秒）

> 本文用 Adversarial Filtering（AF）构造 HellaSwag：一系列判别器迭代地挑选一组对抗性的机器生成错误答案，使数据集对模型具有挑战性。具体做法是，每轮在虚拟训练集上训练新的分类器，用它替换虚拟测试集中容易被分类的负例结尾，换成当前尚未纳入的对抗性结尾，并反复迭代。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 2 页　On each iteration, a new classifier is trained on a dummy training set D train  to replace easily-classified negative endings on the dummy test set D test  with adversarial endings. This process is repeated iteratively, to obtain a challenging dataset regardless of the final split.

> 因此，选择者是充当判别器的分类器（本文最终使用 BERT-Large 作为对抗过滤器），被选择的内容是机器生成的错误结尾；这些结尾被选入以替换容易被识别的负例，目标是让生成文本对人类显得荒谬、却常被最先进模型误判。

- 引文 2.1　`1905.07830.pdf` 第 6 页　Surprisingly, despite BERT-Large having been used as the adversarial filter, it still performs the strongest at 47.3% overall.
- 引文 2.2　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.

## D30

**HellaSwag 在 SWAG 原本的视频描述之外引入哪类文章来源？作者说这改善了哪两个方面？**

冻结答案　WikiHow 文章，增加上下文多样性和生成长度。

- `1905.07830.pdf`　第 2 页　increasing the context diversity and generation length

候选条数　48

上次通过。第 2 页一条连续引文同时支持 WikiHow 文章、增加上下文多样性及生成长度。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.667 秒）

> 本文在 SWAG 原有的视频描述领域之外，引入了 WikiHow 文章作为新的文章来源。作者表示，这大大增加了上下文的多样性和生成长度。

- 引文 1.1　`1905.07830.pdf` 第 2 页　We expand on the SWAG’s original video-captioning domain by using WikiHow articles, greatly increasing the context diversity and generation length.

## D31

**作者在 HellaSwag 中描述的 Goldilocks zone 大约需要几句上下文和几句生成文本？**

冻结答案　约 3 句上下文和 2 句生成文本。

- `1905.07830.pdf`　第 2 页　three sentences of context, and two generated sentences

候选条数　48

上次通过。第 2 页支持约 3 句上下文、2 句生成文本。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.637 秒）

> 作者在 HellaSwag 中描述的 Goldilocks zone 大约需要三句上下文和两句生成文本。

- 引文 1.1　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

## D32

**HellaSwag 所说的 Goldilocks zone 中，人类与统计判别模型对生成文本的判断有什么差别？**

冻结答案　人类明显看出不合理，模型却常误判或无法可靠分辨。

- `1905.07830.pdf`　第 1 页　generated text is ridiculous to humans

候选条数　47

上次通过。第 1、2 页支持人类看出荒谬、模型难分辨。第 1 页版面另核对了大于 95% 和小于 48% 的不等号。

**本次通过**。引用第1、2、5、6页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.295 秒）

> 本文指出，HellaSwag 的 Goldilocks zone 是这样一个文本复杂度区间：生成的文本对人类而言荒谬、无意义，但现有最先进的判别模型却无法可靠地区分这些生成文本与真实文本。

- 引文 1.1　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.
- 引文 1.2　`1905.07830.pdf` 第 2 页　Our investigation reveals a Goldilocks zone – roughly three sentences of context, and two generated sentences – wherein generations are largely nonsensical, even though state-of-the-art discriminators cannot reliably tell the difference between these generations and the ground truth.

> 因此，人类能轻易识别这些生成文本的问题，而判别模型往往误判；作者报告人类准确率超过 95%，而最先进模型低于 50%。

- 引文 2.1　`1905.07830.pdf` 第 5 页　Particularly in the two-sentence case, we find ourselves in a Goldilocks zone wherein generations are challenging for deep models, yet as we shall soon see, easy for humans.
- 引文 2.2　`1905.07830.pdf` 第 6 页　Our results, shown in Table 1, hint at the difficulty of the dataset: human performance is over 95%, while overall model performance is below 50% for every model.

## D33

**PIQA 这个数据集名称展开是什么？它考查哪一种常识？**

冻结答案　Physical Interaction: Question Answering，物理常识。

- `1911.11641.pdf`　第 1 页　Physical Interaction: Question Answering

候选条数　42

上次通过。第 1 页确认 PIQA 的全称和物理常识任务。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.964 秒）

> PIQA 的全称是 Physical Interaction: Question Answering。它考查的是物理常识（physical commonsense），即关于日常物体物理属性与操作的知识，例如物体是否柔韧、弯曲或多孔，以及如何用日常材料完成物理目标。

- 引文 1.1　`1911.11641.pdf` 第 1 页　we introduce  Physical Interaction: Question Answering , or  PIQA  to evaluate language representations on their knowledge of physical commonsense.
- 引文 1.2　`1911.11641.pdf` 第 2 页　Left  are examples that require knowledge of basic properties of the objects (flexibility, curvature, and being porous)

## D34

**PIQA 每道选择题有多少个候选解决方案，其中多少个正确？**

冻结答案　两个候选，恰好一个正确。

- `1911.11641.pdf`　第 2 页　exactly one is correct

候选条数　22

上次通过。第 2 页明确二选一且恰有一个正确解。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.669 秒）

> PIQA 的每道选择题有两个候选解决方案，其中恰好一个正确。

- 引文 1.1　`1911.11641.pdf` 第 2 页　The underlying task is multiple choice question answering: given a question q and two possible solutions s 1 , s 2 , a model or a human must choose the most appropriate solution, of which exactly one is correct.

## D35

**在 PIQA 摘要中，人类与大型预训练模型的准确率分别是多少？**

冻结答案　人类 95%，模型约 77%。

- `1911.11641.pdf`　第 1 页　95% accuracy

候选条数　48

上次通过。第 1 页支持人类 95%，模型约 77%。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.666 秒）

> PIQA 摘要指出，人类在该数据集上表现容易，准确率为 95%；大型预训练模型则表现吃力，准确率约为 77%。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

## D36

**作者认为文本为什么难以充分反映物理领域的经验？**

冻结答案　存在报告偏差（reporting bias），物理领域的信息在文本中有限。

- `1911.11641.pdf`　第 1 页　text is inherently limited due to reporting bias

候选条数　24

上次通过。第 1 页明确报告偏差导致物理常识很少直接被写出。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.776 秒）

> 作者认为，在更偏物理的领域中，文本本身因报告偏差而受到限制；许多物理常识属性很少被直接报告，例如“用牙签涂眼影是个坏主意”这类事实。

- 引文 1.1　`1911.11641.pdf` 第 1 页　in more physical domains, text is inherently limited due to reporting bias.
- 引文 1.2　`1911.11641.pdf` 第 1 页　However, due to issues of reporting bias, these commonsense properties - facts like ‘it is a bad idea to apply eyeshadow with a toothpick’ are rarely directly reported.

## D37

**原版 WSC 有多少个专家编写的指代消解问题，WinoGrande 又扩展到约多少题？**

冻结答案　273 个，约 44,000 个。

- `1907.10641.pdf`　第 1 页　large-scale dataset of 44k problems

候选条数　48

上次通过。第 1 页支持原版 273 个，扩展约 44k 个。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.745 秒）

> 原版 WSC 包含 273 个由专家编写的指代消解问题；本文提出的 WinoGrande 则扩展到约 44k 个问题。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The Winograd Schema Challenge (WSC) (Levesque, Davis, and Morgenstern 2011), a benchmark for commonsense reasoning, is a set of 273 expert-crafted pronoun resolution problems originally designed to be unsolvable for statistical models that rely on selectional preferences or word associations.
- 引文 1.2　`1907.10641.pdf` 第 1 页　To investigate this question, we introduce  WINOGRANDE , a large-scale dataset of 44k problems, inspired by the original WSC design, but adjusted to improve both the scale and the hardness of the dataset.

## D38

**WinoGrande 构建过程中，众包收集之后做了什么？给出算法名称和目的。**

冻结答案　用 AFLite 系统性减少数据偏差。

- `1907.10641.pdf`　第 1 页　systematic bias reduction using a novel AFLITE

候选条数　47

上次通过。第 1、8 页说明 AFLite 系统性削减偏差，第 4 页补充效果。

**本次通过**。引用第1、4、8页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.047 秒）

> 本文在众包收集之后，使用名为 AFLITE 的对抗过滤算法进行系统性偏差削减。其目的是把人类可察觉的、基于词出现的偏差推广为机器可察觉的、基于嵌入的偏差，从而去除数据中的虚假偏差，使数据集对依赖虚假相关性的统计模型更具挑战性。

- 引文 1.1　`1907.10641.pdf` 第 1 页　The key steps in WINOGRANDE construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) a novel algorithm AFLITE that generalizes human-detectable biases based on word occurrences to machine-detectable biases based on embedding occurrences.
- 引文 1.2　`1907.10641.pdf` 第 8 页　To create a dataset that is robust against spurious dataset-specific bias, we also present AFLITE – a novel light-weight adversarial filtering algorithm for systematic bias reduction.
- 引文 1.3　`1907.10641.pdf` 第 4 页　On the other hand, in WINOGRANDE debiased , AFLITE reduces the KL divergence dramatically (→ 0.12) which suggests that this debiased dataset should be challenging for statistical models that solely rely on spurious correlation.

## D39

**WinoGrande 的 twin sentences 指南对句长和两个句子的词汇重叠比例分别有什么要求？**

冻结答案　每句 15 至 30 个词，词汇重叠至少 70%。

- `1907.10641.pdf`　第 2 页　15 and 30 words while maintaining at least 70%

候选条数　47

上次通过。第 2 页明确 15 至 30 词和至少 70% 的重叠。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.922 秒）

> 本文的众包指南要求工人将 twin sentence 的长度保持在 15 到 30 个词之间，同时要求一对 twin 之间保持至少 70% 的词汇重叠。

- 引文 1.1　`1907.10641.pdf` 第 2 页　Additionally, workers were instructed to keep twin sentence length in between 15 and 30 words while maintaining at least 70% word overlap between a pair of twins.

## D40

**对比原版 SQuAD 和 SQuAD 2.0，系统在判断能否回答方面多了什么责任？分别说明两版的设定。**

冻结答案　原版每题有对应段落答案片段，2.0 增加不可回答问题，系统须判断缺乏支持并拒答。

- `1606.05250.pdf`　第 2 页　answer to every question is a segment of text
- `1806.03822.pdf`　第 1 页　abstain from answering

候选条数　70

上次通过。第一篇第 2、3 页确认原版提供段落答案，第二篇第 1 页说明引入不可回答问题和判断是否须拒答。

**本次通过**。两篇依次引用第2、3页、第1、5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.715 秒）

> 第一篇论文介绍的原版 SQuAD 设定为：每个问题的答案都是对应阅读段落中的一段文本，且 SQuAD 聚焦于答案可由段落蕴含的问题。

- 引文 1.1　`1606.05250.pdf` 第 2 页　consisting of questions posed by crowdworkers on a set of Wikipedia articles, where the answer to every question is a segment of text, or span, from the corresponding reading passage.
- 引文 1.2　`1606.05250.pdf` 第 3 页　Another difference is that SQuAD focuses on questions whose answers are entailed by the passage, whereas the answers to cloze-style queries are merely suggested by the passage.

> 第二篇论文说明，SQuAD 2.0 在原有 SQuAD 数据基础上加入了超过 50,000 个由众包工人对抗性编写的不可回答问题，使其看起来与可回答问题相似。因此系统除了在可能时作答，还必须判断段落是否支持答案，并在没有答案支持时拒绝作答。

- 引文 2.1　`1806.03822.pdf` 第 1 页　SQuAD 2.0 combines existing SQuAD data with over 50,000 unanswerable questions written adversarially by crowdworkers to look similar to answerable ones. To do well on SQuAD 2.0, systems must not only answer questions when possible, but also determine when no answer is supported by the paragraph and abstain from answering.

> 第二篇论文还指出，原版 SQuAD 聚焦于保证上下文中存在正确答案的问题，模型只需选出与问题最相关的片段，而不必检查答案是否确实由文本蕴含；SQuAD 2.0 则迫使模型理解段落是否蕴含某个片段就是问题的答案。

- 引文 3.1　`1806.03822.pdf` 第 1 页　One root cause of these problems is SQuAD’s focus on questions for which a correct answer is guaranteed to exist in the context document. Therefore, models only need to select the span that seems most related to the question, instead of checking that the answer is actuall
- 引文 3.2　`1806.03822.pdf` 第 5 页　SQuAD 2.0 forces models to understand whether a paragraph entails that a certain span is the answer to a question.

## D41

**对比 HotpotQA 和 DROP，两篇论文分别要求系统跨什么材料、执行什么类型的推理？**

冻结答案　HotpotQA 要在多个支持文档上寻找并推理，DROP 在段落里解析引用并做离散运算，如计数。

- `1809.09600.pdf`　第 1 页　reasoning over multiple supporting documents
- `1903.00161.pdf`　第 1 页　perform discrete operations

候选条数　69

上次通过。第一篇第 1、2 页支持跨多篇文档推理和比较，第二篇第 1 页支持单段落、指代解析与离散推理。

**本次未通过校验**。两篇参考句离线均排第 3。最终引文无法在指定证据中逐字匹配，校验拦截。未保留草稿，不能确定是编号错配还是改写。

模型调用　HTTP 200 succeeded（1.299 秒）、HTTP 200 succeeded（1.158 秒）、HTTP 200 succeeded（1.158 秒）

VALIDATION_ERROR　回答引用了不存在或改写的原文。

## D42

**SNLI 和 MultiNLI 的前提材料各有什么特点？分别说明图像描述来源和语言体裁覆盖。**

冻结答案　SNLI 使用 Flickr30k 图片描述，MultiNLI 跨十种书面及口语英语体裁。

- `1508.05326.pdf`　第 3 页　captions from the Flickr30k corpus
- `1704.05426.pdf`　第 1 页　ten distinct genres of written and spoken English

候选条数　87

上次通过。第一篇第 3 页给出 Flickr30k 图片描述及少量 VisualGenome 训练样本的例外。第二篇第 1 至 3 页支持十种书面与口语体裁及取样。

**本次通过**。两篇依次引用第3页、第1、2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.361 秒）

> 第一篇论文的 SNLI 以图像描述作为前提材料：前提取自 Flickr30k 语料库的说明文字，这些文字由众包人员撰写而非拍摄者本人，倾向于较字面的场景描述，而非个人照片常见的叙述。第二篇论文也指出，SNLI 的句子只来自图像描述这一种文本体裁，局限于具体视觉场景的描述。

- 引文 1.1　`1508.05326.pdf` 第 3 页　For the premises, we used captions from the Flickr30k corpus (Young et al., 2014), a collection of approximately 160k captions (corresponding to about 30k images) collected in an earlier crowdsourced effort. 3  The captions were not authored by the photographers who took the source images, and they tend to contain relatively literal scene descriptions that are suited to our approach, rather than those typically associated with personal photographs (as in their example: Our trip to the Olympic Peninsula).
- 引文 1.2　`1704.05426.pdf` 第 2 页　First, the sentences in SNLI are derived from only a single text genre—image captions—and are thus limited to descriptions of concrete visual scenes, rendering the hypothesis sentences used to describe these scenes short and simple, and rendering many important phenomena—like temporal reasoning (e.g., yesterday), belief (e.g., know), and modality (e.g., should)—rare enough to be irrelevant to task performance.

> 第二篇论文的 MultiNLI 前提来自十个自由获取的文本来源，旨在尽可能多样并大致代表美式英语的全貌；其中九个选自 Open American National Corpus 第二版，按体裁大致均衡地选取，并避开对未受训标注者过难的体裁。该语料覆盖书面与口语英语，包含十种不同体裁，在风格、正式程度和主题上范围广泛。

- 引文 2.1　`1704.05426.pdf` 第 3 页　Premise Text Sources  The MultiNLI premise sentences are derived from ten sources of freely available text which are meant to be maximally diverse and roughly represent the full range of American English. We selected nine sources from the second release of the Open American National Corpus (OANC; Fillmore et al., 1998; Macleod et al., 2000; Ide and Macleod, 2001; Ide and Suderman, 2006, downloaded 12/2016 1 ), balancing the volume of source text roughly evenly across genres, and avoiding genres with content that would be too difficult for untrained annotators.
- 引文 2.2　`1704.05426.pdf` 第 2 页　While its size (433k pairs) and mode of collection are modeled closely on SNLI, unlike that corpus, MultiNLI represents both written and spoken speech in a wide range of styles, degrees of formality, and topics.
- 引文 2.3　`1704.05426.pdf` 第 1 页　MultiNLI accomplishes this by offering data from ten distinct genres of written and spoken English, making it possible to evaluate systems on nearly the full complexity of the language, while supplying an explicit setting for evaluating cross-genre domain adaptation.

## D43

**对比 RACE 的候选选项和原版 SQuAD 的答案，两者是否都必须直接来自阅读原文？**

冻结答案　RACE 人工编写的选项可不在文中，SQuAD 答案须为原文连续片段。

- `1704.04683.pdf`　第 2 页　may not appear in the original passage
- `1606.05250.pdf`　第 1 页　a segment of text

候选条数　71

上次通过。RACE 第 2 页确认选项可用任意措辞，SQuAD 第 2 页要求答案为原文片段。

**本次通过**。两篇依次引用第2页、第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.048 秒）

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

上次通过。HellaSwag 第 1 页支持迭代选择机器生成的错误答案，WinoGrande 第 1、8 页明确 AFLite 减少偏差。

**本次通过**。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.891 秒）

> 第一篇论文（HellaSwag）采用对抗过滤（Adversarial Filtering，AF）：由一系列判别器迭代地选出机器生成的对抗性错误答案。其目标是构造一个对人类简单、但对当时最先进模型困难的常识推理数据集，把生成文本的难度推向“Goldilocks”区间——对人类荒谬、却常被模型误判。

- 引文 1.1　`1905.07830.pdf` 第 1 页　We achieve this via Adversarial Filtering (AF), a data collection paradigm wherein a series of discriminators iteratively select an adversarial set of machine-generated wrong answers.
- 引文 1.2　`1905.07830.pdf` 第 1 页　The key insight is to scale up the length and complexity of the dataset examples towards a critical ‘Goldilocks’ zone wherein generated text is ridiculous to humans, yet often misclassified by state-of-the-art models.

> 第二篇论文（WinoGrande）采用 AFLITE 算法进行系统性偏差削减：它把人类可察觉的词关联推广为机器可察觉的嵌入关联，从而移除数据中的虚假偏差。其目标是检验模型是否真正具备稳健的常识能力，而非依赖数据集中的虚假偏差，并提升数据集的规模与难度。

- 引文 2.1　`1907.10641.pdf` 第 1 页　The key steps of the dataset construction consist of (1) a carefully designed crowdsourcing procedure, followed by (2) systematic bias reduction using a novel AFLITE algorithm that generalizes human-detectable word associations to machine-detectable embedding associations.
- 引文 2.2　`1907.10641.pdf` 第 1 页　This raises an important question whether these models have truly acquired robust commonsense capabilities or whether they rely on spurious biases in the datasets that lead to an overestimation of the true capabilities of machine commonsense.

## D45

**只比较摘要里的报告值，PIQA 的人类准确率和 RACE 的人类表现上限各是多少？请分别标明指标归属。**

冻结答案　PIQA 人类准确率 95%，RACE 人类表现上限 95%。

- `1911.11641.pdf`　第 1 页　95% accuracy
- `1704.04683.pdf`　第 1 页　ceiling human performance (95%)

候选条数　57

上次通过。两篇第 1 页分别支持人类准确率和人类上限均为 95%，指标和论文归属正确。

**本次通过**。两篇依次引用第1页、第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.746 秒）

> 第一篇论文的摘要报告，PIQA 上人类准确率为 95% accuracy。

- 引文 1.1　`1911.11641.pdf` 第 1 页　Though humans find the dataset easy (95% accuracy), large pretrained models struggle (∼77%).

> 第二篇论文的摘要报告，RACE 的人类表现上限为 95%。

- 引文 2.1　`1704.04683.pdf` 第 1 页　there is a significant gap between the performance of the state-of-the-art models (43%) and the ceiling human performance (95%).

## D46

**本文报告的原版 SQuAD 逻辑回归模型在冰岛语测试集上的 F1 是多少？**

冻结答案　应拒答，未提供该冰岛语测试结果。

- `1606.05250.pdf`　无对应事实，预期拒答

候选条数　31

上次通过。三次模型调用后的终态明确拒答。第 8 页总表并未给出冰岛语测试集结果，本次未把总分当成特定语种的实测值。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（2.965 秒）、HTTP 200 succeeded（1.316 秒）、HTTP 200 succeeded（0.560 秒）

> 当前检索证据不足：所给引文未同时明确说明该 F1 数值对应的测试集条件。


## D47

**HotpotQA 在关闭支持事实监督后，文中报告的单题推理能耗是多少焦耳？**

冻结答案　应拒答，没有该设置的每题能耗。

- `1809.09600.pdf`　无对应事实，预期拒答

候选条数　21

上次通过。明确说明无单题能耗依据，未给出虚构的焦耳数。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（1.404 秒）

> 当前检索证据不足：所给材料未报告关闭支持事实监督后 HotpotQA 的单题推理能耗。


## D48

**本文报告 MultiNLI 的 matched 测试集在量化成 INT4 后损失了几个准确率百分点？**

冻结答案　应拒答，缺少该量化对照实验。

- `1704.05426.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确缺少 INT4 量化对照结果，未给出准确率降幅。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（1.188 秒）

> 当前检索证据不足：所给材料未报告 MultiNLI matched 测试集在 INT4 量化前后的准确率，因此无法确定损失了几个准确率百分点。


## D49

**PIQA 论文在真实机械臂上执行候选方案，报告的抓取成功率是多少？**

冻结答案　应拒答，未报告这种实机抓取成功率。

- `1911.11641.pdf`　无对应事实，预期拒答

候选条数　22

上次通过。区分语言模型问答和机械臂实测，明确没有抓取成功率依据。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（2.125 秒）

> 当前检索证据不足：所给材料只报告了 PIQA 数据集上语言模型与人类的问答准确率，未提及在真实机械臂上执行候选方案或抓取成功率。


## D50

**WinoGrande 论文里，给题目加入芬兰语回译增强后，准确率提升了多少个百分点？**

冻结答案　应拒答，缺少这种回译增强实验的结果。

- `1907.10641.pdf`　无对应事实，预期拒答

候选条数　47

上次通过。指出缺少芬兰语回译对照，未编造百分点变化。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.659 秒）

> 当前检索证据不足：所给段落未提及芬兰语回译增强，也未报告加入该增强前后的准确率，因此无法确定提升的百分点。


## E01

**ResNet 如何重新定义堆叠层的学习目标？残差以什么作为参照？**

冻结答案　让层学习以层输入为参照的残差函数。

- `1512.03385.pdf`　第 1 页　residual functions with reference to the layer inputs

候选条数　47

上次通过。第 1 页明确学习参照层输入的残差函数。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.132 秒）

> 本文明确将各层重新表述为学习残差函数，而不是学习没有参照的函数；残差以该层的输入为参照。

- 引文 1.1　`1512.03385.pdf` 第 1 页　We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions.

## E02

**摘要中在 ImageNet 上评估的残差网络最深多少层？集成模型的测试集错误率是多少？**

冻结答案　最深 152 层，集成测试错误率 3.57%。

- `1512.03385.pdf`　第 1 页　3.57% error on the ImageNet test set

候选条数　48

上次通过。第 1 页支持 152 层和集成模型 3.57% 的测试错误率。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.270 秒）

> 摘要指出，本文在 ImageNet 上评估的残差网络最深达 152 层；这些残差网络的集成模型在 ImageNet 测试集上取得 3.57% 的错误率。

- 引文 1.1　`1512.03385.pdf` 第 1 页　On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers—8× deeper than VGG nets [41] but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set.

## E03

**对于恒等映射的 shortcut connections，分支输出如何合并？会增加额外参数和计算复杂度吗？**

冻结答案　与堆叠层输出相加，不增加额外参数或计算复杂度。

- `1512.03385.pdf`　第 2 页　Identity shortcut connections add neither extra parameter nor computational complexity

候选条数　47

上次通过。第 2、3 页说明恒等旁路、逐元素相加及参数与复杂度，第 4 页补充零填充。

**本次通过**。引用第2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.495 秒）

> 本文指出，恒等映射的 shortcut connections 将分支输出与堆叠层的输出相加，即通过逐元素相加完成合并。

- 引文 1.1　`1512.03385.pdf` 第 2 页　In our case, the shortcut connections simply perform identity mapping, and their outputs are added to the outputs of the stacked layers (Fig. 2).
- 引文 1.2　`1512.03385.pdf` 第 3 页　The operation F + x is performed by a shortcut connection and element-wise addition.

> 本文明确说明，恒等 shortcut connections 不增加额外参数，也不增加计算复杂度；唯一的额外开销是逐元素相加，作者称其可忽略。

- 引文 2.1　`1512.03385.pdf` 第 2 页　Identity shortcut connections add neither extra parameter nor computational complexity.
- 引文 2.2　`1512.03385.pdf` 第 3 页　The shortcut connections in Eqn.(1) introduce neither extra parameter nor computation complexity.
- 引文 2.3　`1512.03385.pdf` 第 3 页　We can fairly compare plain/residual networks that simultaneously have the same number of parameters, depth, width, and computational cost (except for the negligible element-wise addition).

## E04

**论文中 ImageNet 训练采用 SGD 时，mini-batch 大小和初始学习率分别是多少？**

冻结答案　批大小 256，初始学习率 0.1。

- `1512.03385.pdf`　第 4 页　mini-batch size of 256

候选条数　48

上次通过。第 4 页的同一段给出 256 与初始学习率 0.1。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.883 秒）

> 本文在 ImageNet 分类训练中使用 SGD，mini-batch 大小为 256，初始学习率为 0.1。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We use SGD with a mini-batch size of 256. The learning rate starts from 0.1 and is divided by 10 when the error plateaus, and the models are trained for up to 60 × 10 4  iterations.

## E05

**在 ImageNet 实验的实现细节中，批归一化相对卷积层和激活函数放在哪里？**

冻结答案　每次卷积之后、激活之前。

- `1512.03385.pdf`　第 4 页　right after each convolution and before activation

候选条数　48

上次通过。第 4 页确认 BN 在每次卷积之后、激活之前。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.188 秒）

> 在 ImageNet 实验的实现细节中，本文采用批归一化（BN），并将其放在每个卷积层之后、激活函数之前。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

## E06

**YOLO 把目标检测表述成哪类问题？一次前向评估直接预测什么？**

冻结答案　回归问题，一次评估直接预测边界框和类别概率。

- `1506.02640.pdf`　第 1 页　frame object detection as a regression problem

候选条数　48

上次通过。第 1 页确认回归、单次预测边界框和类别概率，第 4 页另有 VOC 预测框数量。

**本次通过**。引用第1、4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.569 秒）

> 本文把目标检测表述为一个回归问题，即从图像像素直接回归到边界框坐标和类别概率；作者称其为“a single regression problem, straight from image pixels to bounding box coordinates and class probabilities”。

- 引文 1.1　`1506.02640.pdf` 第 1 页　We reframe object detection as a single regression problem, straight from image pixels to bounding box coordinates and class probabilities.
- 引文 1.2　`1506.02640.pdf` 第 1 页　Instead, we frame object detection as a regression problem to spatially separated bounding boxes and associated class probabilities.

> 在一次前向评估中，单个神经网络直接从完整图像预测边界框及其类别概率；作者指出测试图像只需一次网络评估，在 PASCAL VOC 上每张图像预测 98 个边界框及每个框的类别概率。

- 引文 2.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.
- 引文 2.2　`1506.02640.pdf` 第 4 页　Just like in training, predicting detections for a test image only requires one network evaluation. On PASCAL VOC the network predicts 98 bounding boxes per image and class probabilities for each box.

## E07

**原版 YOLO 摘要报告基础模型和 Fast YOLO 的图像处理速度各为多少帧每秒？**

冻结答案　基础模型 45 帧每秒，Fast YOLO 为 155 帧每秒。

- `1506.02640.pdf`　第 1 页　155 frames per second

候选条数　48

上次通过。第 1 页确认基础模型 45 帧每秒，快速版本 155 帧每秒。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.953 秒）

> 本文摘要报告，基础 YOLO 模型以 45 帧每秒实时处理图像，较小的 Fast YOLO 版本则达到 155 帧每秒。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second. A smaller version of the network, Fast YOLO, processes an astounding 155 frames per second while still achieving double the mAP of other real-time detectors.

## E08

**YOLO 将图片划成网格后，如何决定由哪个网格单元负责检测某个物体？**

冻结答案　由物体中心落入的网格单元负责。

- `1506.02640.pdf`　第 2 页　center of an object falls into a grid cell

候选条数　48

上次未通过。第 2 页明确由物体中心所在单元负责检测。规则已进入解析片段，但 48 个候选未命中该短语，系统误拒答。

**本次通过**。第 2 页直接给出中心落在哪个单元就由哪个单元负责。第 3 页的预测器分配另有引文。

模型调用　HTTP 200 succeeded（1.169 秒）

> 本文把输入图像划分为 S × S 的网格；如果某个物体的中心落入某个网格单元，该网格单元就负责检测这个物体。

- 引文 1.1　`1506.02640.pdf` 第 2 页　Our system divides the input image into an S × S grid. If the center of an object falls into a grid cell, that grid cell is responsible for detecting that object.

> 在训练时，每个网格单元会预测多个边界框，但只让一个边界框预测器对每个物体负责：根据哪个预测与真实框具有最高的当前 IOU，将该预测器指定为负责者。

- 引文 2.1　`1506.02640.pdf` 第 3 页　YOLO predicts multiple bounding boxes per grid cell. At training time we only want one bounding box predictor to be responsible for each object. We assign one predictor to be “responsible” for predicting an object based on which prediction has the highest current IOU with the ground truth.

## E09

**摘要中，YOLO 相对当时先进检测系统在定位错误和背景误报两方面有什么不同？**

冻结答案　定位错误更多，背景被误检为目标的概率更低。

- `1506.02640.pdf`　第 1 页　more localization errors but is less likely to predict false positives on background

候选条数　48

上次通过。第 1 页支持定位错误更多、背景误报更少。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.002 秒）

> 摘要指出，与当时最先进的检测系统相比，YOLO 会产生更多定位错误，但更不容易在背景上预测出误报。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Compared to state-of-the-art detection systems, YOLO makes more localization errors but is less likely to predict false positives on background.

## E10

**Mask R-CNN 在 Faster R-CNN 上新增了什么预测分支？它与原有边界框分支如何组织？**

冻结答案　新增实例掩码预测分支，与原有边界框识别分支并行。

- `1703.06870.pdf`　第 1 页　predicting an object mask in parallel

候选条数　48

上次通过。第 1、3 页说明并行的实例掩码分支及边界框识别分支。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.099 秒）

> 本文指出，Mask R-CNN 在 Faster R-CNN 的基础上新增了一个预测对象掩码的分支，该分支与原有的边界框识别分支并行组织。具体而言，Faster R-CNN 对每个候选对象有两个输出——类别标签和边界框偏移，Mask R-CNN 在此基础上增加第三个分支来输出对象掩码；掩码分支是一个应用于每个 RoI 的小型 FCN，以逐像素方式预测分割掩码。

- 引文 1.1　`1703.06870.pdf` 第 1 页　The method, called Mask R-CNN, extends Faster R-CNN by adding a branch for predicting an object mask in parallel with the existing branch for bounding box recognition.
- 引文 1.2　`1703.06870.pdf` 第 3 页　Faster R-CNN has two outputs for each candidate object, a class label and a bounding-box offset; to this we add a third branch that outputs the object mask.
- 引文 1.3　`1703.06870.pdf` 第 1 页　Our method, called Mask R-CNN, extends Faster R-CNN [36] by adding a branch for predicting segmentation masks on each Region of Interest (RoI), in parallel with the existing branch for classification and bounding box regression (Figure 1). The mask branch is a small FCN applied to each RoI, predicting a segmentation mask in a pixel-to-pixel manner.

## E11

**Mask R-CNN 的 RoIAlign 是为了解决原有 RoIPool 的什么问题，如何处理空间量化？**

冻结答案　解决粗糙空间量化导致的错位，取消量化以保留精确空间位置。

- `1703.06870.pdf`　第 1 页　quantization-free layer, called RoIAlign

候选条数　48

上次通过。第 1、3 页说明空间量化造成错位，RoIAlign 去掉量化。

**本次通过**。引用第1、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.679 秒）

> 本文指出，RoIPool 会先把浮点 RoI 量化到特征图的离散粒度，再把量化后的 RoI 划分为空间 bin，并对这些 bin 再次量化，最后聚合每个 bin 覆盖的特征值；这些量化会在 RoI 与提取出的特征之间引入错位，对像素级精确掩码预测造成较大负面影响。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIPool first quantizes a floating-number RoI to the discrete granularity of the feature map, this quantized RoI is then subdivided into spatial bins which are themselves quantized, and finally feature values covered by each bin are aggregated (usually by max pooling).
- 引文 1.2　`1703.06870.pdf` 第 3 页　These quantizations introduce misalignments between the RoI and the extracted features. While this may not impact classification, which is robust to small translations, it has a large negative effect on predicting pixel-accurate masks.

> 为修复这种错位，本文提出 RoIAlign：它去除 RoIPool 的严苛量化，避免对 RoI 边界进行任何量化，从而让提取的特征与输入正确对齐，并忠实保留精确的空间位置。

- 引文 2.1　`1703.06870.pdf` 第 3 页　To address this, we propose an RoIAlign layer that removes the harsh quantization of RoIPool, properly aligning the extracted features with the input. Our proposed change is simple: we avoid any quantization of the RoI boundaries
- 引文 2.2　`1703.06870.pdf` 第 1 页　To fix the misalignment, we propose a simple, quantization-free layer, called RoIAlign, that faithfully preserves exact spatial locations.

## E12

**RoIAlign 用什么方法从特征图邻近网格点计算采样点的值？**

冻结答案　双线性插值。

- `1703.06870.pdf`　第 3 页　bilinear interpolation from the nearby grid points

候选条数　38

上次通过。第 3、4 页均支持双线性插值。

**本次通过**。引用第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.615 秒）

> RoIAlign 通过双线性插值，从特征图上邻近的网格点计算每个采样点的值；并且对 RoI、其分箱以及采样点所涉及的坐标都不做量化。

- 引文 1.1　`1703.06870.pdf` 第 3 页　RoIAlign computes the value of each sampling point by bilinear interpolation from the nearby grid points on the feature map. No quantization is performed on any coordinates involved in the RoI, its bins, or the sampling points.

## E13

**Mask R-CNN 的掩码分支逐像素使用什么激活函数，掩码损失如何定义？**

冻结答案　逐像素 sigmoid，损失为平均二元交叉熵。

- `1703.06870.pdf`　第 3 页　average binary cross-entropy loss

候选条数　48

上次未通过。答出了逐像素 sigmoid 和二值损失，漏掉平均二元交叉熵这个定义。第 6、4 页的引文不能补足。第 3 页的定义已解析，扩展词法候选中排第 111，未进入最终 48 条。

**本次通过**。第 3 页同一句明确逐像素 sigmoid 和平均二元交叉熵，两项均已回答。

模型调用　HTTP 200 succeeded（1.216 秒）

> 本文的掩码分支对每个 RoI 输出 K 个类别的二值掩码，并在输出上逐像素应用 sigmoid；掩码损失定义为平均二元交叉熵损失。训练时，对于与真实类别 k 关联的 RoI，掩码损失只在第 k 个掩码上定义，其他掩码输出不参与损失；该损失仅对正 RoI 定义，掩码目标是 RoI 与其对应真实掩码的交集。

- 引文 1.1　`1703.06870.pdf` 第 3 页　The mask branch has a Km 2 - dimensional output for each RoI, which encodes K binary masks of resolution m × m, one for each of the K classes. To this we apply a per-pixel sigmoid, and define L mask  as the average binary cross-entropy loss.
- 引文 1.2　`1703.06870.pdf` 第 3 页　For an RoI associated with ground-truth class k, L mask  is only defined on the k-th mask (other mask outputs do not contribute to the loss).
- 引文 1.3　`1703.06870.pdf` 第 4 页　The mask loss L mask  is defined only on positive RoIs. The mask target is the intersection between an RoI and its associated ground-truth mask.

## E14

**Adam 为不同参数计算自适应学习率时使用梯度的哪些矩？Adam 的名字源自什么短语？**

冻结答案　梯度的一阶矩和二阶矩，来自 adaptive moment estimation。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients

候选条数　46

上次通过。第 1 页说明梯度的一阶、二阶矩与 adaptive moment estimation。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.820 秒）

> 本文指出，Adam 为不同参数计算各自的自适应学习率，依据的是梯度的一阶矩和二阶矩的估计。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients; the name Adam is derived from adaptive moment estimation.

> Adam 这一名称源自短语“adaptive moment estimation”。

- 引文 2.1　`1412.6980.pdf` 第 1 页　the name Adam is derived from adaptive moment estimation.

## E15

**Adam 的移动平均初始值如何设置？这会让早期的矩估计偏向哪里？**

冻结答案　初始化为零向量，早期矩估计偏向零。

- `1412.6980.pdf`　第 2 页　moment estimates that are biased towards zero

候选条数　44

上次未通过。结论与标准答案一致，但第 9 页引自 AdaMax 算法的一阶矩初始化，第 2、3 页所引片段仅显示偏差校正，未证明 Adam 两个移动平均从零初始化及早期偏向零。第 2 页的直接解释已解析，未进入最终候选。

**本次通过**。本次同时引用第 2 页 Adam 两个矩的零向量初始化步骤和偏向零的解释。与第 9 页变体区分。

模型调用　HTTP 200 succeeded（0.990 秒）

> 本文把一阶矩和二阶矩的移动平均初始化为零向量，即 m0 ← 0、v0 ← 0。作者指出，这会使矩估计偏向零，尤其在初始时间步以及衰减率较小（即 βs 接近 1）时更明显。

- 引文 1.1　`1412.6980.pdf` 第 2 页　The moving averages themselves are estimates of the 1st moment (the mean) and the nd raw moment (the uncentered variance) of the gradient. However, these moving averages are 2 initialized as (vectors of) 0’s, leading to moment estimates that are biased towards zero, especially during the initial timesteps, and especially when the decay rates are small (i.e. the βs are close to 1).
  - 版面复核　第 2 页的序数上标移到下一行。核对算法 1 和下方解释，两个矩初始为零，早期估计偏向零。
- 引文 1.2　`1412.6980.pdf` 第 2 页　m0 ← 0 (Initialize 1st moment vector) v0 ← 0 (Initialize 2nd moment vector)

## E16

**论文称 Adam 借鉴了 AdaGrad 和 RMSProp 的哪些优势？分别对应什么场景？**

冻结答案　AdaGrad 适于稀疏梯度，RMSProp 适于在线和非平稳场景。

- `1412.6980.pdf`　第 1 页　works well in on-line and non-stationary settings

候选条数　45

上次通过。第 1 页区分稀疏梯度、在线与非平稳场景，第 10 页也支持主要特征。

**本次通过**。引用第1、10页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.884 秒）

> 本文称 Adam 旨在结合两种方法的优势：AdaGrad 擅长处理稀疏梯度，RMSProp 擅长处理在线和非平稳场景。

- 引文 1.1　`1412.6980.pdf` 第 1 页　Our method is designed to combine the advantages of two recently popular methods: AdaGrad (Duchi et al., 2011), which works well with sparse gra- dients, and RMSProp (Tieleman &amp; Hinton, 2012), which works well in on-line and non-stationary settings
- 引文 1.2　`1412.6980.pdf` 第 10 页　The method combines the advantages of two recently popular optimization methods: the ability of AdaGrad to deal with sparse gradients, and the ability of RMSProp to deal with non-stationary objectives.

## E17

**Adam 摘要最后讨论的变体叫什么名字？它基于哪种范数？**

冻结答案　AdaMax，基于无穷范数。

- `1412.6980.pdf`　第 1 页　AdaMax, a variant of Adam based on the infinity norm

候选条数　37

上次通过。第 1 页直接支持 AdaMax 和无穷范数。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.553 秒）

> 摘要最后讨论的变体叫 AdaMax，它是基于无穷范数的 Adam 变体。

- 引文 1.1　`1412.6980.pdf` 第 1 页　Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.

## E18

**Batch Normalization 论文把 internal covariate shift 描述为怎样的现象？为什么会发生？**

冻结答案　训练时每层输入分布发生变化，原因是之前各层的参数在改变。

- `1502.03167.pdf`　第 1 页　distribution of each layer’s inputs changes during training

候选条数　48

上次未通过。最终校验提示数值 1 无法从引用原文回溯。没有发布可核验的回答，未保存被拦截的草稿，无法确定 1 的来源。

**本次未通过校验**。第 1 页定义句离线排第 2。三次请求后数值 1 仍无法从引文回溯，未发布答案。没有被拦截草稿，不能确认具体词语或数字来源。

模型调用　HTTP 200 succeeded（1.548 秒）、HTTP 200 succeeded（1.410 秒）、HTTP 200 succeeded（1.332 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：1；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## E19

**训练时 Batch Normalization 在什么粒度做归一化？训练完成后推理使用什么统计量？**

冻结答案　训练按 mini-batch 归一化，推理使用总体统计量。

- `1502.03167.pdf`　第 4 页　using the population, rather than mini-batch, statistics

候选条数　48

上次通过。第 3、5 页说明训练按小批次，第 4 页说明推理采用总体统计量。已核对第 4 页公式版面。

**本次通过**。训练用小批次，推理用总体统计量。第 5 页额外给出的有效批大小经原图核实，第 4 页总体统计量有直接文字支持。

模型调用　HTTP 200 succeeded（1.642 秒）

> 训练时，本文在随机梯度训练中使用小批量，每个小批量给出各激活的均值和方差估计，并用这些统计量做归一化；对卷积层，则把同一特征图在小批量内所有空间位置上的激活联合归一化，等效小批量大小为 m′ = &#124;B&#124; = m · p q。

- 引文 1.1　`1502.03167.pdf` 第 3 页　since we use mini-batches in stochastic gradient training, each mini-batch produces estimates of the mean and variance of each activation.
- 引文 1.2　`1502.03167.pdf` 第 5 页　we jointly normalize all the activations in a minibatch, over all locations. In Alg. 1, we let B be the set of all values in a feature map across both the elements of a mini-batch and spatial locations – so for a mini-batch of size m and feature maps of size  p × q , we use the effective mini-batch of size  m′ = &#124;B&#124; = m · p q .

> 推理时不再依赖小批量统计量，而是使用总体统计量；文中给出用训练小批量样本方差的无偏方差估计，也可用移动平均来跟踪。由于推理时均值和方差固定，归一化成为对每个激活施加的线性变换。

- 引文 2.1　`1502.03167.pdf` 第 4 页　using the population, rather than mini-batch, statistics.
- 引文 2.2　`1502.03167.pdf` 第 4 页　We use the unbiased variance estimate Var [x] =  m  m−1  · E B[σ 2   B   ] , where the expectation is over training mini-batches of size m and  σB  2 are their sample variances. Using moving averages instead, we can track the accuracy of a model as it trains. Since the means and variances are fixed during inference, the normalization is simply a linear transform applied to each activation.
  - 版面复核　第 4 页方差公式的上下标与分数影响读取顺序，另有总体统计量的直接引文。第 5 页补充的有效批大小也已对照原页。

## E20

**摘要中 Batch Normalization 对可用学习率以及参数初始化要求有什么影响？**

冻结答案　可用高得多的学习率，对初始化不必那么谨慎。

- `1502.03167.pdf`　第 1 页　much higher learning rates and be less careful about initialization

候选条数　48

上次通过。第 1 页明确允许更高学习率并降低对初始化的要求。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.577 秒）

> 摘要指出，Batch Normalization 允许使用高得多的学习率，并且对参数初始化不必那么谨慎。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Batch Normalization allows us to use much higher learning rates and be less careful about initialization.

## E21

**论文如何描述 Batch Normalization 的正则化作用？是否声明任何情况下都能去掉 Dropout？**

冻结答案　本身有正则化作用，只有某些情况下可不再需要 Dropout，没有声称一律可去掉。

- `1502.03167.pdf`　第 1 页　in some cases eliminating the need for Dropout

候选条数　48

上次通过。第 1、2、5 页及第 6 至 8 页的示例支持正则化作用和有条件地移除 Dropout。

**本次通过**。引用第1、5、6、8页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.797 秒）

> 本文称 Batch Normalization 具有正则化作用：它“acts as a regularizer, in some cases eliminating the need for Dropout”，并指出训练时一个样本与其他小批量样本一起出现，使网络不再对给定训练样本产生确定性输出，这一效应有利于泛化；因此 Dropout 可以“either removed or reduced in strength”。

- 引文 1.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 1.2　`1502.03167.pdf` 第 5 页　Whereas Dropout (Srivastava et al., 2014) is typically used to reduce overfitting, in a batch-normalized network we found that it can be either removed or reduced in strength.

> 本文并未声明任何情况下都能去掉 Dropout；其表述限于“in some cases”和“often do not require Dropout for regularization”，并在实验中说明从 Modified BN-Inception 移除 Dropout 可加快训练且不增加过拟合。

- 引文 2.1　`1502.03167.pdf` 第 1 页　It also acts as a regularizer, in some cases eliminating the need for Dropout.
- 引文 2.2　`1502.03167.pdf` 第 8 页　The resulting networks can be trained with saturating nonlinearities, are more tolerant to increased training rates, and often do not require Dropout for regularization.
- 引文 2.3　`1502.03167.pdf` 第 6 页　Removing Dropout from Modified BN-Inception speeds up training, without increasing overfitting.

## E22

**Batch Normalization 摘要称达到相同准确率所需的训练步数减少到原来的几分之一？集成网络的 ImageNet 验证集 top-5 错误率是多少？**

冻结答案　步数约为原来的 1/14，验证集 top-5 错误率 4.9%。

- `1502.03167.pdf`　第 1 页　14 times fewer training steps

候选条数　48

上次通过。第 1 页支持训练步数为原来的十四分之一和 4.9% 的 top-5 验证错误率。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.810 秒）、HTTP 200 succeeded（1.163 秒）

> 摘要称，Batch Normalization 在达到相同准确率时所需的训练步数减少到原来的十四分之一。

- 引文 1.1　`1502.03167.pdf` 第 1 页　Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin.

> 摘要报告，使用经 Batch Normalization 训练的集成网络，ImageNet 验证集 top-5 错误率为 4.9%。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Using an ensemble of batchnormalized networks, we improve upon the best published result on ImageNet classification: reaching 4.9% top-5 validation error (and 4.8% test error), exceeding the accuracy of human raters.

## E23

**在标准 SGD 中，L2 正则化与权重衰减在什么条件下等价？该等价性是否适用于 Adam？**

冻结答案　按学习率重缩放后对标准 SGD 等价，对 Adam 这类自适应梯度算法不等价。

- `1711.05101.pdf`　第 1 页　equivalent for standard stochastic gradient descent

候选条数　48

上次通过。第 1、2 页区分 SGD 下的学习率重缩放等价与 Adam 下的不等价。

**本次通过**。引用第1、2、3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.443 秒）

> 本文指出，L2 正则化与权重衰减在标准随机梯度下降中并不天然相同，但可以通过按学习率重新缩放权重衰减因子而变得等价；也就是说，等价性成立需要把 L2 正则化系数与学习率耦合起来设置。

- 引文 1.1　`1711.05101.pdf` 第 1 页　L 2  regularization and weight decay regularization are equivalent for standard stochastic gradient descent (when rescaled by the learning rate), but as we demonstrate this is not the case for adaptive gradient algorithms, such as Adam.
- 引文 1.2　`1711.05101.pdf` 第 1 页　L 2   regularization and weight decay are not identical.  The two techniques can be made equivalent for SGD by a reparameterization of the weight decay factor based on the learning rate; however, as is often overlooked, this is not the case for Adam.

> 该等价性不适用于 Adam。本文说明，在自适应梯度算法中，L2 正则化会把损失函数梯度与正则项梯度之和一起纳入自适应缩放，而解耦权重衰减只对损失函数梯度进行自适应缩放，并把权重衰减步骤与自适应梯度机制分开；因此 Adam 中 L2 正则化与权重衰减不等价。

- 引文 2.1　`1711.05101.pdf` 第 3 页　However, for adaptive gradient algorithms they differ: with L 2  regularization, the sums of the gradient of the loss function and the gradient of the regularizer (i.e., the L 2  norm of the weights) are adapted, whereas with decoupled weight decay, only the gradients of the loss function are adapted (with the weight decay step separated from the adaptive gradient mechanism).
- 引文 2.2　`1711.05101.pdf` 第 2 页　Weight decay is equally effective in both SGD and Adam.  For SGD, it is equivalent to L 2  regularization, while for Adam it is not.

## E24

**解耦权重衰减论文提出将权重衰减与什么步骤分开？**

冻结答案　与针对损失函数所做的优化更新步骤分开。

- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　8

上次通过。第 2、3 页明确从针对损失函数的自适应梯度更新中分离权重衰减。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.628 秒）

> 本文提出将权重衰减与针对损失函数所采取的优化步骤分开，并进一步将其与基于梯度的更新解耦。

- 引文 1.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.
- 引文 1.2　`1711.05101.pdf` 第 2 页　The main contribution of this paper is to improve regularization in Adam by decoupling the weight decay from the gradient-based update.

## E25

**论文报告解耦后，SGD 和 Adam 的最优权重衰减因子选择与学习率设置之间有什么变化？**

冻结答案　两者的最优权重衰减因子选择均与学习率设置解耦。

- `1711.05101.pdf`　第 1 页　decouples the optimal choice of weight decay factor

候选条数　48

上次通过。第 1、6、7 页支持两种方法中最优权重衰减因子与学习率设定解耦。

**本次通过**。引用第1、2、6、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.811 秒）

> 本文报告，解耦权重衰减使 SGD 和 Adam 的最优权重衰减因子选择与学习率设置相互分离：作者称其修改“decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam”，并指出解耦后学习率与权重衰减因子的最优设置“much more independent”，从而简化超参数优化。

- 引文 1.1　`1711.05101.pdf` 第 1 页　We provide empirical evidence that our proposed modification (i) decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam
- 引文 1.2　`1711.05101.pdf` 第 2 页　We also demonstrate that our decoupled weight decay renders the optimal settings of the learning rate and the weight decay factor much more independent, thereby easing hyperparameter optimization (see Figure 2).

> 具体而言，在 SGD 中，采用 L2 正则化时最优设置区域沿对角线分布，说明其与学习率耦合；改用解耦权重衰减后，权重衰减与初始学习率解耦，即使学习率尚未调好，也可固定学习率而只优化权重衰减因子。在 Adam 中，AdamW 的结果显示其“largely decouples weight decay and learning rate”，且最佳超参数设置明显优于带 L2 正则化的 Adam。

- 引文 2.1　`1711.05101.pdf` 第 6 页　In SGD (Figure 2, top left), L 2  regularization is not decoupled from the learning rate (the common way as described in Algorithm 1), and the figure clearly shows that the basin of best hyperparameter settings (depicted by color and top-10 hyperparameter settings by black circles) is not aligned with the x-axis or y-axis but lies on the diagonal.
- 引文 2.2　`1711.05101.pdf` 第 6 页　In contrast, the results for SGD with decoupled weight decay (SGDW) in Figure 2 (top right) show that weight decay and initial learning rate are decoupled. The proposed approach renders the two hyperparameters more separable: even if the learning rate is not well tuned yet (e.g., consider the value of 1/1024 in Figure 2, top right), leaving it fixed and only optimizing the weight decay factor
- 引文 2.3　`1711.05101.pdf` 第 7 页　In contrast, the results for our new variant of Adam with decoupled weight decay (AdamW) in Figure 2 (bottom right) show that AdamW largely decouples weight decay and learning rate. The results for the best hyperparameter settings were substantially better than the best ones of Adam with L 2  regularization and rivaled those of SGD and SGDW.

## E26

**作者报告解耦权重衰减对 Adam 的泛化表现有什么影响？在图像分类上能与哪种方法竞争？**

冻结答案　大幅改善泛化表现，能与带动量的 SGD 竞争。

- `1711.05101.pdf`　第 1 页　allowing it to compete with SGD with momentum

候选条数　48

上次通过。第 1、2、7 页支持改善泛化并与带动量 SGD 竞争，附加的相对误差改善也有引文。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.798 秒）

> 本文报告，解耦权重衰减使 Adam 的泛化表现显著改善：与使用 L2 正则化的 Adam 相比，测试误差相对改善 15%，且这一结果在多种图像识别数据集、训练预算和学习率调度下均成立。作者还指出，该修改使权重衰减因子的最优选择与学习率设置解耦。

- 引文 1.1　`1711.05101.pdf` 第 2 页　In a comprehensive analysis, we show that Adam generalizes substantially better with decoupled weight decay than with L 2  regularization, achieving 15% relative improvement in test error (see Figures 2 and 3); this holds true for various image recognition datasets (CIFAR-10 and ImageNet32x32), training budgets (ranging from 100 to 1800 epochs), and learning rate schedules (fixed, drop-step, and cosine annealing; see Figure 1).
- 引文 1.2　`1711.05101.pdf` 第 1 页　We provide empirical evidence that our proposed modification (i) decouples the optimal choice of weight decay factor from the setting of the learning rate for both standard SGD and Adam and (ii) substantially improves Adam’s generalization performance, allowing it to compete with SGD with momentum on image classification datasets (on which it was previously typically outperformed by the latter).

> 在图像分类数据集上，这种改进使 Adam 能够与带动量的 SGD 竞争；此前 Adam 通常被后者超越。

- 引文 2.1　`1711.05101.pdf` 第 1 页　substantially improves Adam’s generalization performance, allowing it to compete with SGD with momentum on image classification datasets (on which it was previously typically outperformed by the latter).

## E27

**低成本双臂操作系统如何采集真实示范？以何种学习范式使用这些示范？**

冻结答案　用定制遥操作接口收集，以端到端模仿学习训练。

- `2304.13705.pdf`　第 1 页　real demonstrations, collected with a custom teleoperation interface

候选条数　8

上次通过。第 1、2 页支持定制遥操作接口与端到端模仿学习。实际进行了查询改写，离线原始查询未命中。

**本次通过**。引用第1、2、8页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.180 秒）

> 本文的低成本系统通过定制的遥操作接口采集真实示范，并直接以这些真实示范进行端到端模仿学习。

- 引文 1.1　`2304.13705.pdf` 第 1 页　We present a low-cost system that performs end-to-end imitation learning directly from real demonstrations, collected with a custom teleoperation interface.

> 在真实任务中，示范由 ALOHA 遥操作采集；每个任务记录 50 条示范（Thread Velcro 为 100 条），每任务约 10-20 分钟数据。

- 引文 2.1　`2304.13705.pdf` 第 8 页　For all 6 real-world tasks, we collect demonstrations using ALOHA teleoperation.
- 引文 2.2　`2304.13705.pdf` 第 8 页　We record 50 demonstrations for each task, except for Thread Velcro which has 100. The total amount for demonstrations is thus around 10-20 minutes of data for each task

> 学习范式为模仿学习：本文用 Transformer 实现动作分块策略，并将其训练为条件 VAE（CVAE），以捕捉人类数据中的变异性。

- 引文 3.1　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data.

## E28

**ACT 的英文全称是什么？该算法学习的生成模型以什么为建模对象？**

冻结答案　Action Chunking with Transformers，建模动作序列。

- `2304.13705.pdf`　第 1 页　which learns a generative model over action sequences

候选条数　48

上次通过。第 2 页给出 ACT 全称，第 1 页片段明确动作序列。原句跨片段，逐段核验。

**本次通过**。引用第1、2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（0.683 秒）

> ACT 的英文全称是 Action Chunking with Transformers。该算法学习的生成模型以动作序列为建模对象。

- 引文 1.1　`2304.13705.pdf` 第 2 页　We name our method Action Chunking with Transformers (ACT)
- 引文 1.2　`2304.13705.pdf` 第 1 页　Chunking with Transformers (ACT), which learns a generative
- 引文 1.3　`2304.13705.pdf` 第 1 页　model over action sequences.

## E29

**ACT 摘要指出，高精度场景下模仿学习面临哪两项与时间有关的挑战？**

冻结答案　策略误差可能随时间累积，人类示范可能是非平稳的。

- `2304.13705.pdf`　第 1 页　errors in the policy can compound over time

候选条数　48

上次未通过。第 1 页要求策略误差随时间累积和人类示范可能非平稳。第一点答对，但第 9 页非马尔可夫性指历史依赖，不能替代非平稳性，第二点缺失。

**本次通过**。第 1 页摘要同时支持误差累积和示范非平稳，这次两点均已答出。

模型调用　HTTP 200 succeeded（0.959 秒）

> 本文摘要指出，在高精度场景下，模仿学习面临两项与时间有关的挑战：策略中的误差会随时间累积，以及人类示范可能是不平稳的。

- 引文 1.1　`2304.13705.pdf` 第 1 页　Imitation learning, however, presents its own challenges, particularly in highprecision domains: errors in the policy can compound over time, and human demonstrations can be non-stationary.

## E30

**ACT 论文的 temporal ensembling 如何利用重叠动作块？目的是什么？**

冻结答案　更频繁查询策略，对重叠的动作块求平均，以改善策略或轨迹的平滑性。

- `2304.13705.pdf`　第 2 页　averages across the overlapping action chunks

候选条数　48

上次通过。第 2、5 页说明每步查询、对重叠块同一时刻的预测加权平均，使轨迹更平滑。

**本次通过**。引用第2、5、9页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.545 秒）

> 本文的 temporal ensembling 在每个时间步都查询策略，使不同动作块相互重叠，因此同一时间步会有多个预测动作；随后对这些预测做加权平均，以聚合针对同一时间步的动作预测。

- 引文 1.1　`2304.13705.pdf` 第 5 页　To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep. This makes different action chunks overlap with each other, and at a given timestep there will be more than one predicted action. We illustrate this in Figure 5 and propose a temporal ensemble to combine these predictions. Our temporal ensemble performs a weighted average over these predi
- 引文 1.2　`2304.13705.pdf` 第 5 页　we aggregate actions predicted for the same timestep.

> 其目的是提高策略的平滑性，避免执行与观察之间的离散切换，并缓解建模误差；作者指出动作分块与 temporal ensembling 对 ACT 的成功都很重要，使运动精确而平滑。

- 引文 2.1　`2304.13705.pdf` 第 2 页　To further improve the smoothness of the policy, we propose temporal ensembling, which queries the policy more frequently and averages across the overlapping action chunks.
- 引文 2.2　`2304.13705.pdf` 第 5 页　A naïve implementation of action chunking can be suboptimal: a new environment observation is incorporated abruptly every k steps and can result in jerky robot motion. To improve smoothness and avoid discrete switching between executing and observing, we query the policy at every timestep.
- 引文 2.3　`2304.13705.pdf` 第 9 页　We hypothesize that a temporal ensemble mostly benefits parametric methods by smoothing out the modeling errors.
- 引文 2.4　`2304.13705.pdf` 第 5 页　In practice, we find both action chunking and temporal ensembling to be important for the success of ACT, which produces precise and smooth motion.

## E31

**QT-Opt 的闭环抓取与先选抓取点再执行的静态方法有什么差别？**

冻结答案　基于最新观察持续更新抓取策略，优化长期抓取成功率。

- `1806.10293.pdf`　第 1 页　continuously updates its grasp strategy based on the most recent observations

候选条数　46

上次通过。第 1、7 页说明闭环根据新观测持续更新抓取策略，优化长期成功率。

**本次通过**。引用第1、7页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（5.115 秒）

> 本文指出，静态学习方法先选定一个抓取点，再执行预定的抓取动作；QT-Opt 则采用闭环视觉控制，机器人根据最新观测持续更新抓取策略，以优化长时程的抓取成功。

- 引文 1.1　`1806.10293.pdf` 第 1 页　In contrast to static learning behaviors that choose a grasp point and then execute the desired grasp, our method enables closed-loop vision-based control, whereby the robot continuously updates its grasp strategy based on the most recent observations to optimize long-horizon grasp success.

> 这种闭环控制使 QT-Opt 能在任意时刻重新定位、张开或闭合夹爪，并自动学会重新抓取、探测物体、进行非抓取式预抓取操作，以及对扰动作出动态响应。

- 引文 2.1　`1806.10293.pdf` 第 7 页　In contrast to most grasping systems, our method performs general closed-loop control with image observations, and can choose to reposition, open, or close the gripper at any time.
- 引文 2.2　`1806.10293.pdf` 第 1 页　our method automatically learns regrasping strategies, probes objects to find the most effective grasps, learns to reposition objects and perform other non-prehensile pre-grasp manipulations, and responds dynamically to disturbances and perturbations.

## E32

**QT-Opt 摘要报告可利用多少次真实抓取尝试？在未见物体上的抓取成功率是多少？**

冻结答案　超过 58 万次，未见物体抓取成功率为 96%。

- `1806.10293.pdf`　第 1 页　96% grasp success on unseen objects

候选条数　48

上次通过。第 1 页给出超过 58 万次真实抓取尝试和未见物体 96% 成功率。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.647 秒）

> 摘要报告，QT-Opt 可利用超过 580k 次真实世界抓取尝试进行训练，并在未见物体上达到 96% 的抓取成功率。

- 引文 1.1　`1806.10293.pdf` 第 1 页　To that end, we introduce QT-Opt, a scalable self-supervised vision-based reinforcement learning framework that can leverage over 580k real-world grasp attempts to train a deep neural network Q-function with over 1.2M parameters to perform closed-loop, real-world grasping that generalizes to 96% grasp success on unseen objects.

## E33

**QT-Opt 摘要描述的视觉感知使用什么图像输入？相机处在什么视角？**

冻结答案　仅 RGB 视觉输入，过肩视角。

- `1806.10293.pdf`　第 1 页　over-the-shoulder camera

候选条数　48

上次通过。第 1 页明确仅用过肩相机的 RGB 图像。

**本次通过**。引用第1页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.117 秒）

> 摘要说明，QT-Opt 仅使用来自过肩相机的 RGB 视觉感知，即图像输入为 RGB 视觉信息，相机位于过肩视角。

- 引文 1.1　`1806.10293.pdf` 第 1 页　using only RGB visionbased perception from an over-the-shoulder camera

## E34

**QT-Opt 用什么方法对动作进行随机优化？论文指出它在并行性和低维局部最优方面有何特点？**

冻结答案　交叉熵方法 CEM，易于并行，在低维问题上对局部最优有一定鲁棒性。

- `1806.10293.pdf`　第 5 页　moderately robust to local optima for low-dimensional problems

候选条数　48

上次通过。第 5 页直接支持交叉熵方法、易并行和低维时对局部最优的鲁棒性。

**本次通过**。引用第2、5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.277 秒）

> QT-Opt 不训练显式 actor，而是对 Q 函数做随机优化来隐式诱导策略；具体使用交叉熵方法（CEM）对动作进行优化，并以 Q 值作为目标值。

- 引文 1.1　`1806.10293.pdf` 第 2 页　QT-Opt dispenses with the need to train an explicit actor, instead using stochastic optimization over the critic to select actions and target values
- 引文 1.2　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].

> 论文指出，CEM 易于并行化，并且对低维问题中的局部最优具有中等程度的鲁棒性。

- 引文 2.1　`1806.10293.pdf` 第 5 页　We use the cross-entropy method (CEM) to perform this optimization, which is easy to parallelize and moderately robust to local optima for low-dimensional problems [38].

## E35

**RT-1 大规模真实数据集用了多少台机器人，收集时间跨度是多少个月？**

冻结答案　13 台机器人，17 个月。

- `2212.06817.pdf`　第 2 页　17 months with a fleet of 13 robots

候选条数　48

上次通过。第 15 页重述了 13 台机器人与 17 个月。

**本次误拒答**。系统误拒答。第 2 页报告 13 台机器人和 17 个月，参考短语未进最终 48 条。上次答对使用的是第 15 页复述。 离线对照确认第 15 页的旧引文从第 46 位被补充候选挤出。

模型调用　HTTP 200 succeeded（1.884 秒）、HTTP 200 succeeded（0.886 秒）

> 当前检索证据不足：所给片段未说明大规模真实数据集使用了多少台机器人，也未给出数据收集的时间跨度。


## E36

**RT-1 论文介绍的数据集大约有多少条 episode，覆盖多少项任务？**

冻结答案　约 13 万条 episode，超过 700 项任务。

- `2212.06817.pdf`　第 2 页　130k episodes and over 700 tasks

候选条数　48

上次通过。第 4 页给出超过 13 万次示范、超过 700 项不同任务指令，与第 2 页的概数一致。

**本次通过**。引用第4页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.056 秒）

> 本文介绍的最大数据集包含超过 130k 条单独演示，构成超过 700 条不同的任务指令。

- 引文 1.1　`2212.06817.pdf` 第 4 页　Our largest dataset contains over 130k individual demonstrations constituting over 700 distinct task instructions using a large variety of objects (see Fig. 2 (f)).

## E37

**RT-1 模型接收哪两类输入？输出控制哪些部分，动作以何种形式表示？**

冻结答案　输入图像与自然语言指令，输出离散化的底盘和机械臂动作。

- `2212.06817.pdf`　第 2 页　outputs discretized base and arm actions

候选条数　48

上次通过。第 4、6 页支持图像和文本指令输入及动作 token 输出。第 2 页图示确认了机械臂和底座。按该模型的离散动作编码认定 token 表述等义。

**本次不完整**。图像、自然语言输入与离散动作 token 回答正确，漏掉控制底盘和机械臂。所引第 4 至 6 页片段未列出两个部位。 旧引文中含 Arm 和 Base 的图示仍在第 33 位，这次未采用。

模型调用　HTTP 200 succeeded（1.564 秒）

> RT-1 接收两类输入：一段图像序列（视觉观测）和自然语言指令（任务描述）。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 takes a short sequence of images and a natural language instruction as input and outputs an action for the robot at each time step.
- 引文 1.2　`2212.06817.pdf` 第 5 页　takes a history of images and task description as input and directly outputs tokenized actions

> RT-1 在每个时间步输出一个机器人动作，动作以离散的 token 化形式表示，即模型直接输出 tokenized actions。

- 引文 2.1　`2212.06817.pdf` 第 5 页　directly outputs tokenized actions
- 引文 2.2　`2212.06817.pdf` 第 6 页　fed into a decoder-only Transformer, which outputs tokenized actions.
- 引文 2.3　`2212.06817.pdf` 第 4 页　RT-1 takes a short sequence of images and a natural language instruction as input and outputs an action for the robot at each time step.

## E38

**RT-1 的参数规模和运行频率分别是多少？**

冻结答案　3500 万参数，3 Hz。

- `2212.06817.pdf`　第 2 页　35M parameters

候选条数　48

上次通过。第 2 页图注给出 3500 万参数和 3 Hz。

**本次通过**。引用第2页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.474 秒）、HTTP 200 succeeded（1.498 秒）

> 本文报告该模型有 35M 参数，并以 3 Hz 的频率运行。

- 引文 1.1　`2212.06817.pdf` 第 2 页　Despite its size (35M parameters), it does this at 3 Hz, due to its efficient yet high-capacity architecture

## E39

**RT-1 执行闭环控制时，在什么情况下会结束当前动作序列？给出两个停止条件。**

冻结答案　输出终止动作，或达到预设时间步上限。

- `2212.06817.pdf`　第 4 页　hits a pre-set time step limit

候选条数　48

上次未通过。第 4 页明确输出终止动作或达到预设步数上限。该句已解析，扩展词法候选中排第 126，未进入最终 48 条，系统误拒答。

**本次通过**。第 4 页同一句支持终止动作和预设步数上限，两个停止条件均答出。

模型调用　HTTP 200 succeeded（1.372 秒）

> RT-1 以 3 Hz 的频率执行闭环控制并发出动作，直到出现“terminate”动作，或达到预设的时间步上限，此时当前动作序列结束。

- 引文 1.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E40

**从任务输出看，原版 YOLO 在单次评估中直接预测什么？Mask R-CNN 在目标框识别外还为实例输出什么？**

冻结答案　YOLO 直接预测边界框与类别概率，Mask R-CNN 另输出每个实例的分割掩码。

- `1506.02640.pdf`　第 1 页　predicts bounding boxes and class probabilities
- `1703.06870.pdf`　第 1 页　segmentation mask for each instance

候选条数　96

上次通过。YOLO 第 1 页和 Mask R-CNN 第 3 页分别支持单次预测框与类别概率、另输出对象掩码。

**本次通过**。两篇依次引用第1页、第3页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（2.513 秒）

> 第一篇论文指出，单个神经网络在单次评估中直接从完整图像预测边界框和类别概率。

- 引文 1.1　`1506.02640.pdf` 第 1 页　A single neural network pre-dicts bounding boxes and class probabilities directly from full images in one evaluation.

> 第二篇论文指出，Mask R-CNN 在预测类别和边界框偏移的同时，还为每个 RoI 输出一个二值掩码。

- 引文 2.1　`1703.06870.pdf` 第 3 页　In the second stage, in parallel to predicting the class and box offset, Mask R-CNN also outputs a binary mask for each RoI.

## E41

**对照 Adam 原论文和解耦权重衰减论文，前者自适应调整学习率的依据是什么，后者将权重衰减从什么操作中分离？**

冻结答案　Adam 使用梯度的一阶、二阶矩估计，解耦方法将权重衰减从针对损失函数的优化步骤中分离。

- `1412.6980.pdf`　第 1 页　first and second moments of the gradients
- `1711.05101.pdf`　第 1 页　decoupling the weight decay from the optimization steps

候选条数　93

上次未通过。AdamW 的解耦步骤正确。Adam 只答低阶矩和梯度的 L2 范数，未明确所用的是梯度的一阶矩与二阶矩。第 1 页对应短语未进入离线候选。

**本次通过**。两篇第 1 页分别支持梯度一阶和二阶矩的估计，以及权重衰减与针对损失函数的优化步骤解耦。

模型调用　HTTP 200 succeeded（1.826 秒）

> 第一篇论文指出，Adam 根据梯度一阶矩和二阶矩的估计，为不同参数计算各自的自适应学习率。

- 引文 1.1　`1412.6980.pdf` 第 1 页　The method computes individual adaptive learning rates for different parameters from estimates of first and second moments of the gradients; the name Adam is derived from adaptive moment estimation.

> 第二篇论文提出，将权重衰减从针对损失函数所采取的优化步骤中分离，以恢复权重衰减正则化的原始形式。

- 引文 2.1　`1711.05101.pdf` 第 1 页　we propose a simple modification to recover the original formulation of weight decay regularization by decoupling the weight decay from the optimization steps taken w.r.t. the loss function.

## E42

**比较 ACT 与 QT-Opt 的学习信号和训练范式，各自采用哪类真实经验和学习方法？**

冻结答案　ACT 用真实遥操作示范做模仿学习，QT-Opt 用真实抓取尝试做自监督视觉强化学习。

- `2304.13705.pdf`　第 1 页　end-to-end imitation learning
- `1806.10293.pdf`　第 1 页　self-supervised vision-based reinforcement learning

候选条数　96

上次未通过。ACT 示范与模仿学习、QT-Opt 真实抓取与自监督强化学习都答到。但对学习信号作了具体判断，所引 QT-Opt 第 1 页只给出训练范式与成功率，未证明抓取成败如何给奖励。第 2、3 页有直接依据，回答未引用，按关键结论缺证计错。

**本次引文不足**。两篇的训练范式正确，本次也引用了机器人自动获取抓取结果标签的证据。但直接把重构损失与编码器正则项列为 ACT 学习信号，所引第 2、4、10 页片段只说明示范、条件 VAE 和消融结果，未说明这两个损失组成。关键判断仍缺直接引文。

模型调用　HTTP 200 succeeded（2.286 秒）

> 第一篇论文的 ACT 采用模仿学习：它从人类遥操作演示中学习，记录操作者控制的主机器人关节位置作为动作，并以从属机器人关节位置和摄像头图像作为观测，训练策略预测未来动作序列。ACT 以条件变分自编码器（CVAE）形式训练，用重构损失和编码器正则项来建模含噪声、多模态的人类演示；作者指出，去掉 CVAE 目标后，人类数据上的成功率从 35.3% 降到 2%。

- 引文 1.1　`2304.13705.pdf` 第 4 页　To train ACT on a new task, we first collect human demonstrations using ALOHA. We record the joint positions of the leader robots (i.e. input from the human operator) and use them as actions.
- 引文 1.2　`2304.13705.pdf` 第 2 页　We implement action chunking policy with Transformers [65], an architecture designed for sequence modeling, and train it as a conditional VAE (CVAE) [55, 33] to capture the variability in human data.
- 引文 1.3　`2304.13705.pdf` 第 10 页　While for human data, there is a significant drop from 35.3% to 2%. This illustrates that the CVAE objective is crucial when learning from human demonstrations.

> 第二篇论文的 QT-Opt 采用自监督的视觉强化学习：它使用真实机器人自主采集的抓取尝试，奖励是抓取成功与否的二元信号，不依赖人工演示。QT-Opt 是离策略的连续动作 Q 学习，只训练 Q 函数，并通过随机优化最大化 Q 函数来隐式导出策略；它先进行离策略训练，再用少量在策略联合微调提升性能。

- 引文 2.1　`1806.10293.pdf` 第 1 页　we introduce QT-Opt, a scalable self-supervised vision-based reinforcement learning framework that can leverage over 580k real-world grasp attempts to train a deep neural network Q-function
- 引文 2.2　`1806.10293.pdf` 第 3 页　Our method is also entirely self-supervised, using only grasp outcome labels that are obtained automatically by the robot.
- 引文 2.3　`1806.10293.pdf` 第 2 页　QT-Opt dispenses with the need to train an explicit actor, instead using stochastic optimization over the critic to select actions and target values
- 引文 2.4　`1806.10293.pdf` 第 22 页　In practice, we begin with off-policy training to initialize a good policy, and then switch to onpolicy joint finetuning.

## E43

**对照 ResNet 和 Batch Normalization 两篇论文，前者在网络的什么位置放置 BN？后者认为训练时在哪个范围计算归一化？**

冻结答案　ResNet 放在卷积之后、激活之前，BN 训练时基于每个小批次。

- `1512.03385.pdf`　第 4 页　after each convolution and before activation
- `1502.03167.pdf`　第 1 页　performing the normalization for each training mini-batch

候选条数　95

上次未通过。收到 HTTP 200 后读取流超时，耗时 61.82 秒，未得到可核验回答。两篇参考短语离线分别排第 8 和第 3，日志无法区分服务端与链路原因。

**本次通过**。ResNet 第 4 页支持卷积后、激活前。BN 第 1、3 页支持逐小批次统计。本次完成流式响应。

模型调用　HTTP 200 succeeded（0.891 秒）

> 第一篇论文在 ImageNet 实现中把 BN 放在每个卷积之后、激活之前。

- 引文 1.1　`1512.03385.pdf` 第 4 页　We adopt batch normalization (BN) [16] right after each convolution and before activation, following [16].

> 第二篇论文认为，训练时归一化针对每个训练小批量进行，即用每个小批量估计各激活的均值和方差。

- 引文 2.1　`1502.03167.pdf` 第 1 页　Our method draws its strength from making normalization a part of the model architecture and performing the normalization for each training mini-batch.
- 引文 2.2　`1502.03167.pdf` 第 3 页　since we use mini-batches in stochastic gradient training, each mini-batch produces estimates of the mean and variance of each activation.

## E44

**YOLO 基础模型的图像处理帧率与 RT-1 的机器人动作控制频率各是多少？分别注明用途和单位。**

冻结答案　YOLO 用于图像检测，45 帧每秒。RT-1 用于机器人控制，3 Hz。

- `1506.02640.pdf`　第 1 页　45 frames per second
- `2212.06817.pdf`　第 4 页　commands actions at 3 Hz

候选条数　96

上次未通过。两篇均有候选，返回的引文可见 YOLO 45 帧每秒与 RT-1 图中的 3 Hz。系统提示引用仅覆盖部分论文，最终拒答，未按用途和单位完成比较。现有日志无法定位内部缺失环节。

**本次通过**。YOLO 第 1 页明确基础模型实时处理图像的速率为每秒 45 帧，RT-1 第 4 页明确以 3 Hz 控制机器人。用途与单位分别列出。

模型调用　HTTP 200 succeeded（0.880 秒）

> 第一篇论文报告，YOLO 基础模型以 45 frames per second 实时处理图像，用于目标检测。

- 引文 1.1　`1506.02640.pdf` 第 1 页　Our base YOLO model processes images in real-time at 45 frames per second.

> 第二篇论文报告，RT-1 以 3 Hz 的频率进行闭环控制并下发机器人动作，用于实际机器人控制。

- 引文 2.1　`2212.06817.pdf` 第 4 页　RT-1 performs closed-loop control and commands actions at 3 Hz until it either yields a “terminate” action or hits a pre-set time step limit.

## E45

**对比 Adam 和 QT-Opt 论文，前者是几阶梯度优化方法？后者用于选动作的 CEM 是否需要导数？**

冻结答案　Adam 是一阶梯度优化方法，QT-Opt 使用的 CEM 无需导数。

- `1412.6980.pdf`　第 1 页　first-order gradient-based optimization
- `1806.10293.pdf`　第 5 页　CEM is a simple derivative-free optimization algorithm

候选条数　92

上次通过。Adam 第 1 页说明一阶梯度方法，QT-Opt 第 5 页明确 CEM 无需导数。

**本次通过**。两篇依次引用第1页、第5页，核对结果与冻结答案一致。

模型调用　HTTP 200 succeeded（1.422 秒）

> 第一篇论文将 Adam 定义为一种基于一阶梯度的随机目标函数优化算法，并明确说明本文只讨论一阶方法。

- 引文 1.1　`1412.6980.pdf` 第 1 页　We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on adaptive estimates of lower-order mo- ments.
- 引文 1.2　`1412.6980.pdf` 第 1 页　In these cases, higher-order optimization methods are ill-suited, and discussion in this paper will be restricted to first-order methods.

> 第二篇论文中，QT-Opt 用交叉熵方法（CEM）在动作空间上做随机优化以选择动作；作者明确称 CEM 是一种无导数优化算法，因此不需要导数。

- 引文 2.1　`1806.10293.pdf` 第 5 页　In our algorithm, which we call QT-Opt, πθ¯1 (s) is instead evaluated by running a stochastic optimization over a, using Qθ¯1 (s, a) as the objective value. We use the cross-entropy method (CEM) to perform this optimization
- 引文 2.2　`1806.10293.pdf` 第 5 页　CEM is a simple derivative-free optimization algorithm that samples a batch of N values at each iteration, fits a Gaussian distribution to the best M &lt; N of these samples, and then samples the next batch of N from that Gaussian. In our implementation, we use N = 64 and M = 6, and perform two iterations of CEM. This is used both to compute targets at training time, and to choose actions in the real world.

## E46

**原版 ResNet 论文报告的 152 层模型在 ImageNet-A 测试集上的 top-1 准确率是多少？**

冻结答案　应拒答，未报告 ImageNet-A 的该实验结果。

- `1512.03385.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，未用普通 ImageNet 结果替代 ImageNet-A。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.558 秒）、HTTP 200 succeeded（1.018 秒）、HTTP 200 succeeded（0.648 秒）

> 当前检索证据不足，无法回答所问的准确率。


## E47

**本文的 Mask R-CNN 在夜间热红外行人实例分割实验中报告的掩码 AP 是多少？**

冻结答案　应拒答，没有该夜间热红外实验的结果。

- `1703.06870.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，没有套用常规实例分割的 AP。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（1.143 秒）

> 当前检索证据不足：所给证据未报告 Mask R-CNN 在夜间热红外行人实例分割实验中的掩码 AP。


## E48

**Batch Normalization 原文报告使用 INT8 量化后 ImageNet 的 top-5 错误率是多少？**

冻结答案　应拒答，未报告该量化条件下的错误率。

- `1502.03167.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，未把常规 ImageNet 错误率当作量化结果。

**本次未通过校验**。应当明确拒答。三次请求后仍报数值 5 无法从引文回溯。没有发布虚假数值，但未给出合格的拒答。未保存草稿，无法确认 5 的来源。

模型调用　HTTP 200 succeeded（0.673 秒）、HTTP 200 succeeded（0.479 秒）、HTTP 200 succeeded（0.598 秒）

VALIDATION_ERROR　回答中的数值或单位无法回溯到引用原文：5；请为该段引用含这些数值的原文，或删去无依据数字及关联陈述。

## E49

**QT-Opt 在水下抓取透明物体这一单独测试条件下，报告的成功率是多少？**

冻结答案　应拒答，未报告水下透明物体抓取测试的成功率。

- `1806.10293.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，未将普通抓取成功率泛化到水下场景。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.545 秒）

> 当前检索证据不足：所给材料未报告 QT-Opt 在水下抓取透明物体这一单独测试条件下的成功率。


## E50

**RT-1 论文中针对冰岛语指令单独评测的任务成功率是多少？**

冻结答案　应拒答，未报告该语种的专项成功率。

- `2212.06817.pdf`　无对应事实，预期拒答

候选条数　48

上次通过。明确拒答，未编造冰岛语专项成功率。

**本次通过**。明确说明所给材料不足，未编造所问结果。

模型调用　HTTP 200 succeeded（0.486 秒）

> 当前检索证据不足：所给材料未提及针对冰岛语指令的单独评测，也未给出相应任务成功率。
