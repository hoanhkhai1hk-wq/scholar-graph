# 第二轮 50 题逐题核对

[验收报告](README.md) · [题集](frozen.json) · [复核判定](review.json) · [C01 至 C14](live.json) · [C15 至 C50](part-15.json)

按 PDF 物理页编号。下列原文引文仅为阅读合并空白，原始字串和片段编号保存在请求结果中。名次来自单独的词法检索回放。等义证据也可计分。

## C01 通过

**题目**　BLOOM 采用什么类型的 Transformer 架构？训练语料库叫什么？

**冻结答案**　仅解码器的 Transformer，使用 ROOTS 语料库。

**核对**　第 3 页同时说明仅解码器 Transformer 和 ROOTS 语料。

- `2211.05100v4.pdf` 第 3 页 · decoder-only Transformer language model that was trained on the ROOTS corpus · 候选第 3 位

**系统结果**　1 次调用

> 本文说明 BLOOM 是仅解码器的 Transformer 语言模型，训练语料库为 ROOTS。

- `2211.05100v4.pdf` 第 3 页 · BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).

## C02 通过

**题目**　BLOOM 的训练数据覆盖多少种自然语言、多少种编程语言？

**冻结答案**　46 种自然语言、13 种编程语言。

**核对**　第 3、7 页确认 46 种自然语言和 13 种编程语言。

- `2211.05100v4.pdf` 第 3 页 · 46 natural and 13 programming languages · 候选第 3 位

**系统结果**　1 次调用

> 本文报告，BLOOM 的训练语料 ROOTS 覆盖 46 种自然语言和 13 种编程语言。

- `2211.05100v4.pdf` 第 3 页 · BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus, a dataset comprising hundreds of sources in 46 natural and 13 programming languages (59 in total).
- `2211.05100v4.pdf` 第 7 页 · BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C03 通过

**题目**　BLOOM 论文中 ROOTS corpus 汇集了多少个 Hugging Face 数据集？文本体积多大？

**冻结答案**　498 个数据集，共 1.61 TB 文本。

**核对**　第 7 页同一句给出 498 个数据集和 1.61 TB。

- `2211.05100v4.pdf` 第 7 页 · 498 Hugging Face datasets · 候选第 8 位

**系统结果**　1 次调用

> 本文指出，ROOTS 语料库汇集了 498 个 Hugging Face 数据集，文本体积为 1.61 terabytes。

- `2211.05100v4.pdf` 第 7 页 · BLOOM was trained on the ROOTS corpus (Lauren¸con et al., 2022), a composite collection of 498 Hugging Face datasets (Lhoest et al., 2021) amounting to 1.61 terabytes of text that span 46 natural languages and 13 programming languages.

## C04 误拒答

**题目**　BLOOM 的 ALiBi 根据什么调整注意力分数？对分数做什么处理？

**冻结答案**　根据键与查询之间的距离，直接衰减注意力分数。

**核对**　误拒答。BLOOM 第 16 页说明按键与查询的距离衰减注意力分数。离线词法候选原排第 42，加入其他补充片段后被挤出 48 条预算，模型只提到架构图和斜率。

- `2211.05100v4.pdf` 第 16 页 · ALiBi directly attenuates the attention scores based on how far away the keys and queries are · 候选未命中完整短语

**系统结果**　1 次调用

> 当前检索证据不足：所给材料仅显示 BLOOM 架构图中出现“ALIBI mask”及斜率参数说明，未明确说明 ALiBi 依据什么调整注意力分数，也未说明对分数具体做什么处理。

## C05 通过

**题目**　BLOOM 正式训练用了多少个节点？每节点安装多少块 GPU，单块显存是多少？

**冻结答案**　48 个节点，每节点 8 块 80GB GPU。

**核对**　第 18 页支持 48 个节点，每节点 8 块 80GB GPU，备用节点未混入正式配置。

- `2211.05100v4.pdf` 第 18 页 · 48 nodes, each having 8 NVIDIA A100 80GB GPUs · 候选第 9 位

**系统结果**　1 次调用

> 本文报告，BLOOM 的训练在 48 个节点上进行，每个节点配备 8 块 NVIDIA A100 80GB GPU，即单块显存为 80GB；此外还保留了 4 个备用节点。

- `2211.05100v4.pdf` 第 18 页 · Training was conducted on 48 nodes, each having 8 NVIDIA A100 80GB GPUs (a total of 384 GPUs); due to possible hardware failures during training, we also maintained a reserve of 4 spare nodes.

## C06 通过

**题目**　Whisper 论文摘要给出的多语种、多任务监督音频有多少小时？基准上的零样本迁移需要微调吗？

**冻结答案**　680,000 小时，零样本迁移无需微调。

**核对**　第 1 页同时给出 68 万小时和零样本无需微调。

- `2212.04356v1.pdf` 第 1 页 · 680,000 hours of multilingual and multitask supervision · 候选第 2 位

**系统结果**　1 次调用

> 本文摘要指出，模型在 680,000 小时的多语种、多任务监督数据上训练；在标准基准上，模型以零样本迁移方式取得有竞争力的结果，无需任何微调。

- `2212.04356v1.pdf` 第 1 页 · When scaled to 680,000 hours of multilingual and multitask supervision, the resulting models generalize well to standard benchmarks and are often competitive with prior fully supervised results but in a zeroshot transfer setting without the need for any finetuning.

## C07 误拒答

**题目**　Whisper 的训练音频按多少秒分段？每段怎样与转写文本配对？

**冻结答案**　30 秒一段，与该时间段内对应的转写文本子集配对。

**核对**　误拒答。Whisper 第 2 页写明 30 秒切分并配对相应时段转写文本。扩展词法检索中目标短语排第 98，未进入 48 条候选。

- `2212.04356v1.pdf` 第 2 页 · 30-second segments paired with the subset of the transcript · 候选未命中完整短语

**系统结果**　1 次调用

> 当前检索证据不足：所给片段未说明训练音频按多少秒分段，也未说明每段音频如何与转写文本配对。

## C08 误拒答

**题目**　Whisper 如何处理没有人声的音频片段？这些片段有什么训练用途？

**冻结答案**　降低采样概率但保留训练，用于语音活动检测。

**核对**　误拒答。Whisper 第 2 页说明较低概率抽取无人声片段用于语音活动检测。该句与 C07 在同一低排名段落，扩展检索排第 98。

- `2212.04356v1.pdf` 第 2 页 · no speech (though with sub-sampled probability) · 候选未命中完整短语

**系统结果**　1 次调用

> 当前检索证据不足：所给片段未说明 Whisper 如何处理没有人声的音频片段，也未说明这些片段在训练中的用途。

## C09 通过

**题目**　Whisper 将音频重采样到多少 Hz？Mel 频谱使用多少个通道？

**冻结答案**　16,000 Hz，80 通道。

**核对**　第 3 页明确 16,000 Hz 和 80 通道。

- `2212.04356v1.pdf` 第 3 页 · re-sampled to 16,000 Hz, and an 80-channel · 候选第 1 位

**系统结果**　1 次调用

> 本文将所有音频重采样到 16,000 Hz，并计算 80 通道的对数幅度 Mel 频谱图。

- `2212.04356v1.pdf` 第 3 页 · All audio is re-sampled to 16,000 Hz, and an 80-channel logmagnitude Mel spectrogram representation is computed on 25-millisecond windows with a stride of 10 milliseconds.

## C10 通过

**题目**　Whisper 纯英语模型用的文本 tokenizer 来自哪个模型？多语种版本对词表作了什么调整？

**冻结答案**　沿用 GPT-2 的字节级 BPE，多语种重新拟合词表但保持大小不变。

**核对**　第 3 页左栏第 2.2 节支持沿用 GPT-2 字节级 BPE，重拟合多语种词表并保留大小。PDF 行末断词与片段字符不同，版面已核。

- `2212.04356v1.pdf` 第 3 页 · refit the vocabulary (but keep the same size) · 候选第 1 位

**系统结果**　1 次调用

> 本文的纯英语模型使用与 GPT-2 相同的字节级 BPE 文本 tokenizer；多语种模型则重新拟合词表，但保持词表大小不变，以避免其他语言出现过度碎片化，因为 GPT-2 的 BPE 词表仅面向英语。

- `2212.04356v1.pdf` 第 3 页 · We use the same byte-level BPE text tokenizer used in GPT-2 (Sennrich et al., 2015; Radford et al., 2019) for the Englishonly models and refit the vocabulary (but keep the same size) for the multilingual models to avoid excessive fragmentation on other languages since the GPT-2 BPE vocabulary is English only.

## C11 通过

**题目**　Visual Instruction Tuning 用哪个模型的哪种输入版本生成多模态指令跟随数据？

**冻结答案**　只用语言输入的 GPT-4。

**核对**　第 3 页明确语言版 GPT-4，另列出的 ChatGPT 与文本输入限定有同句支撑。

- `2304.08485v2.pdf` 第 1 页 · language-only GPT-4 to generate multimodal · 候选第 2 位

**系统结果**　1 次调用

> 本文使用仅接受文本输入的 GPT-4 或 ChatGPT 作为教师模型来生成多模态指令跟随数据；为把图像信息输入这类纯文本模型，本文采用两种符号化表示：图像描述（captions）和边界框（bounding boxes）。

- `2304.08485v2.pdf` 第 3 页 · To mitigate this issue, we leverage language-only GPT-4 or ChatGPT as the strong teacher (both accept only text as input), to create instruction-following data involving visual content. Specifically, in order to encode an image into its visual features to prompt a text-only GPT, we use two types of symbolic representations: (i) Captions typically describe the visual scene from various perspectives; (ii) Bounding boxes usually localize the objects in the scene, and each box encodes the object concept and its spatial location.

## C12 请求超时

**题目**　LLaVA 在合成多模态指令跟随数据集上，相对 GPT-4 的分数是多少？

**冻结答案**　相对得分为 85.1%。

**核对**　上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 1 页相对得分 85.1% 的短语在离线候选第 4 位，不能判断模型能否答对。

- `2304.08485v2.pdf` 第 1 页 · 85.1% relative score compared with GPT-4 · 候选第 4 位

**系统结果**　1 次调用

> UPSTREAM_ERROR · TIMEOUT · 10.029 秒 · DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## C13 请求超时

**题目**　LLaVA 论文描述图像的两类符号信息 Captions 与 Bounding boxes 各提供什么？

**冻结答案**　描述文本从不同视角描述场景，边界框标明对象概念和空间位置。

**核对**　上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 3 页描述文本和边界框分工，参考短语离线排第 6，无法评价模型回答。

- `2304.08485v2.pdf` 第 3 页 · each box encodes the object concept and its spatial location · 候选第 6 位

**系统结果**　1 次调用

> UPSTREAM_ERROR · TIMEOUT · 10.028 秒 · DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## C14 请求超时

**题目**　LLaVA 第一阶段预训练时，视觉编码器、投影矩阵和语言模型中，哪些冻结、哪些训练？

**冻结答案**　冻结视觉编码器和语言模型，仅训练投影矩阵。

**核对**　上游 TIMEOUT，未拿到 HTTP 状态和答案。LLaVA 第 5 页明确首阶段冻结视觉编码器及语言模型，参考短语离线排第 26，无法评价模型回答。

- `2304.08485v2.pdf` 第 5 页 · keep both the visual encoder and LLM weights frozen · 候选第 26 位

**系统结果**　1 次调用

> UPSTREAM_ERROR · TIMEOUT · 10.045 秒 · DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。

## C15 通过

**题目**　LLaVA 在第二阶段端到端微调中，继续冻结哪个模块？同时更新哪两个部分？

**冻结答案**　继续冻结视觉编码器，更新投影层及语言模型。

**核对**　第 5 页同时说明第二阶段冻结视觉编码器、更新投影层和语言模型。

- `2304.08485v2.pdf` 第 5 页 · continue to update both the pre-trained weights of the projection layer and LLM · 候选第 1 位

**系统结果**　1 次调用

> 在第二阶段端到端微调中，本文始终冻结视觉编码器的权重，并继续更新投影层的预训练权重和 LLM。

- `2304.08485v2.pdf` 第 5 页 · Stage 2: Fine-tuning End-to-End. We always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM in LLaVA; i.e., the trainable parameters are θ = {W, ϕ} in (3).

## C16 通过

**题目**　RWKV 英文全称是什么？它结合了 Transformer 和 RNN 各自哪一阶段的优势？

**冻结答案**　Receptance Weighted Key Value。结合 Transformer 可并行训练和 RNN 高效推理。

**核对**　第 1 页英文全称与两种架构的训练、推理优势齐全。

- `2305.13048v2.pdf` 第 1 页 · Receptance Weighted Key Value (RWKV) · 候选第 3 位

**系统结果**　1 次调用

> RWKV 的英文全称是 Receptance Weighted Key Value。本文指出，该架构结合了 Transformer 的高效可并行训练能力与 RNN 的高效推理能力。

- `2305.13048v2.pdf` 第 1 页 · We propose a novel model architecture, Receptance Weighted Key Value (RWKV), that combines the efficient parallelizable training of transformers with the efficient inference of RNNs.

## C17 通过

**题目**　RWKV 摘要中最大的模型有多少参数？与同规模 Transformer 相比表现怎样？

**冻结答案**　最大 14 billion 参数，与相近规模 Transformer 表现相当。

**核对**　第 1 页给出最大 14 billion 及相近规模下表现相当。

- `2305.13048v2.pdf` 第 1 页 · 14 billion parameters · 候选第 4 位

**系统结果**　1 次调用

> 本文摘要称，RWKV 模型规模最大达到 14 billion 参数，并称其为迄今训练过的最大稠密 RNN。

- `2305.13048v2.pdf` 第 1 页 · We scale our models as large as 14 billion parameters, by far the largest dense RNN ever trained

> 摘要同时报告，RWKV 的表现与规模相近的 Transformer 相当（on par）。

- `2305.13048v2.pdf` 第 1 页 · find RWKV performs on par with similarly sized Transformers

## C18 通过

**题目**　RWKV 每个残差块中的两种子块叫什么？

**冻结答案**　时间混合和通道混合，即 time-mixing 与 channel-mixing。

**核对**　第 3 页直接列出时间混合和通道混合子块。

- `2305.13048v2.pdf` 第 3 页 · a time-mixing and a channel-mixing sub-block · 候选第 1 位

**系统结果**　1 次调用

> 本文指出，RWKV 由堆叠的残差块组成，每个残差块包含两个子块：时间混合（time-mixing）子块和通道混合（channel-mixing）子块。

- `2305.13048v2.pdf` 第 3 页 · The RWKV model is composed of stacked residual blocks. Each block consists of a time-mixing and a channel-mixing sub-block, embodying recurrent structures to leverage past information.

## C19 通过

**题目**　RWKV 的训练语料是哪个数据集？训练几个 epoch，约多少 token？

**冻结答案**　The Pile，一个 epoch，约 330 billion token。

**核对**　第 5、6 页给出 Pile、一个 epoch、330B tokens。

- `2305.13048v2.pdf` 第 6 页 · one epoch on the Pile (330B tokens) · 候选第 7 位

**系统结果**　1 次调用

> 本文的 RWKV 模型在 Pile 数据集上训练，训练 1 个 epoch，约 330 billion tokens（330B tokens）。

- `2305.13048v2.pdf` 第 5 页 · All models are trained for one epoch (330 billion tokens) on the Pile (Gao et al., 2020; Biderman et al., 2022).
- `2305.13048v2.pdf` 第 6 页 · All RWKV models were trained for one epoch on the Pile (330B tokens)

## C20 通过

**题目**　QLoRA 摘要里，单块 GPU 可微调多大参数规模的模型？这块卡有多大显存？

**冻结答案**　65B 参数，单卡 48GB。

**核对**　第 1 页直接给出 65B 和单块 48GB GPU。

- `2305.14314v1.pdf` 第 1 页 · 65B parameter model on a single 48GB GPU · 候选第 1 位

**系统结果**　1 次调用

> 本文摘要指出，QLoRA 可将显存占用降低到足以在单块 48GB GPU 上微调 65B 参数模型，同时保持完整的 16-bit 微调任务性能。

- `2305.14314v1.pdf` 第 1 页 · We present QLORA, an efficient finetuning approach that reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.

## C21 通过

**题目**　QLoRA 反向传播时，预训练模型的量化位宽和冻结状态如何？梯度传到哪一类适配器？

**冻结答案**　预训练模型为冻结的 4 位量化模型，梯度传入低秩适配器 LoRA。

**核对**　第 1 页支持冻结的 4 位预训练模型和低秩适配器。

- `2305.14314v1.pdf` 第 1 页 · frozen, 4-bit quantized pretrained language model into Low Rank Adapters · 候选第 2 位

**系统结果**　1 次调用

> QLoRA 反向传播时，预训练语言模型是冻结的，并以 4 位量化形式存在；梯度穿过该冻结的 4 位量化预训练模型，传入低秩适配器（LoRA）。

- `2305.14314v1.pdf` 第 1 页 · QLORA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters (LoRA).

## C22 通过

**题目**　QLoRA 作者把表现最好的模型家族命名为什么？在 Vicuna 基准上达到 ChatGPT 表现的百分之多少？

**冻结答案**　Guanaco，达到 ChatGPT 表现的 99.3%。

**核对**　第 1 页支持 Guanaco 和 99.3%。补充的最大模型限定见第 2 页，所引摘要没有单列其规模。

- `2305.14314v1.pdf` 第 1 页 · 99.3% of the performance level of ChatGPT · 候选第 2 位

**系统结果**　1 次调用

> 本文把表现最好的模型家族命名为 Guanaco。在 Vicuna 基准上，该家族最大的模型达到 ChatGPT 表现水平的 99.3%。

- `2305.14314v1.pdf` 第 1 页 · Our best model family, which we name Guanaco , outperforms all previous openly released models on the Vicuna benchmark, reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU.

## C23 数值错误

**题目**　QLoRA 的 Double Quantization 进一步量化的是什么？平均每个参数节省多少比特？

**冻结答案**　量化量化常数，平均约节省 0.37 bits/参数。

**核对**　数值错误。量化常数和约 0.37 bits/参数答对，但另称第二次量化的块大小为“1 256”。第 5 页原文是 256，前一行的下标 1 混入解析文本并被复述，附加数值与原文冲突。

- `2305.14314v1.pdf` 第 2 页 · quantization constants, saving an average of about 0.37 bits per parameter · 候选第 6 位

**系统结果**　1 次调用

> Double Quantization 进一步量化的是第一次量化产生的量化常数：它把这些常数作为第二次量化的输入，用 8 位浮点、块大小 1 256 进行第二次量化，从而减少量化常数的内存占用。

- `2305.14314v1.pdf` 第 5 页 · We introduce Double Quantization (DQ), the process of quantizing the quantization constants for additional memory savings.
- `2305.14314v1.pdf` 第 5 页 · More specifically, Double Quantization treats quantization constants cFP32 of the first quantization 2 as inputs to a second quantization. This second step yields the quantized quantization constants cFP8 2 and the second level of quantization constants cFP32. We use 8-bit Floats with a blocksize of 1 256 for the second quantization as no performance degradation is observed for 8-bit quantization, in line with results from Dettmers and Zettlemoyer [13].

> 在块大小为 64 时，该量化把每个参数的内存占用从 0.5 bits 降到 0.127 bits，平均每个参数节省 0.373 bits；论文摘要中给出的近似说法是平均约 0.37 bits。

- `2305.14314v1.pdf` 第 5 页 · On average, for a blocksize of 64, this quantization reduces the memory footprint per parameter from 32/64 = 0.5 bits, to 8/64 + 32/(64 · 256) = 0.127 bits, a reduction of 0.373 bits per parameter.
- `2305.14314v1.pdf` 第 2 页 · (2) Double Quantization , a method that quantizes the quantization constants, saving an average of about 0.37 bits per parameter (approximately 3 GB for a 65B model).

## C24 通过

**题目**　Mistral 7B 摘要中，GQA 和 SWA 分别带来什么推理收益？

**冻结答案**　GQA 加快推理，SWA 降低推理成本并能处理任意长度序列。

**核对**　第 1 页支持 GQA 加速和 SWA 降低任意长度序列的推理开销。

- `2310.06825v1.pdf` 第 1 页 · sequences of arbitrary length with a reduced inference cost · 候选第 2 位

**系统结果**　1 次调用

> 本文摘要指出，分组查询注意力（GQA）用于加快推理速度；滑动窗口注意力（SWA）则用于以更低的推理成本有效处理任意长度的序列。

- `2310.06825v1.pdf` 第 1 页 · Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

> 正文进一步说明，GQA 显著加速推理，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；SWA 则以更低的计算成本更有效地处理更长序列。

- `2310.06825v1.pdf` 第 1 页 · GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications. In addition, SWA is designed to handle longer sequences more effectively at a reduced computational cost, thereby alleviating a common limitation in LLMs.

## C25 通过

**题目**　Mistral 7B 论文报告模型采用哪种发布许可？写出版本号。

**冻结答案**　Apache 2.0。

**核对**　第 1 页明确 Apache 2.0。

- `2310.06825v1.pdf` 第 1 页 · under the Apache 2.0 license · 候选第 3 位

**系统结果**　1 次调用

> 本文报告其模型采用 Apache 2.0 许可发布。

- `2310.06825v1.pdf` 第 1 页 · Our models are released under the Apache 2.0 license.

## C26 通过

**题目**　根据 Mistral 7B 论文的模型架构表，window_size 和 context_len 分别是多少？

**冻结答案**　窗口 4096，上下文长度 8192。

**核对**　第 2 页表 1 对应行直接支持 4096、8192。原引文为 HTML 表格，已查看 PDF 表格核对。

- `2310.06825v1.pdf` 第 2 页 · window_size 4096 context_len 8192 · 候选未命中完整短语

**系统结果**　1 次调用

> 根据本文的模型架构表，window_size 为 4096，context_len 为 8192。

- `2310.06825v1.pdf` 第 2 页 · &lt;table&gt;&lt;tbody&gt;&lt;tr&gt;&lt;td&gt;Parameter&lt;/td&gt;&lt;td&gt;Value&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;dim&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;n_layers&lt;/td&gt;&lt;td&gt;32&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;head_dim&lt;/td&gt;&lt;td&gt;128&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;hidden_dim&lt;/td&gt;&lt;td&gt;14336&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;n_heads&lt;/td&gt;&lt;td&gt;32&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;n_kv_heads&lt;/td&gt;&lt;td&gt;8&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;window_size&lt;/td&gt;&lt;td&gt;4096&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;context_len&lt;/td&gt;&lt;td&gt;8192&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;vocab_size&lt;/td&gt;&lt;td&gt;32000&lt;/td&gt;&lt;/tr&gt;&lt;/tbody&gt;&lt;/table&gt; Table 1: Model architecture.

## C27 通过

**题目**　Mistral 的 Rolling Buffer Cache 怎样利用固定注意力跨度限制缓存大小？写满后旧键值如何处理？

**冻结答案**　使用与窗口等长的固定大小环形缓存，循环覆盖旧的键值。

**核对**　第 2、3 页说明固定窗口大小、循环定位和对旧值的覆盖。

- `2310.06825v1.pdf` 第 3 页 · past values in the cache are overwritten · 候选第 1 位

**系统结果**　1 次调用

> 本文指出，固定注意力跨度使缓存大小可以受限：滚动缓冲区缓存具有固定大小 W，时间步 i 的键和值存放在缓存的 i mod W 位置。因此当位置 i 大于 W 时，缓存中的旧值会被覆盖，缓存大小不再增长。

- `2310.06825v1.pdf` 第 2 页 · A fixed attention span means that we can limit our cache size using a rolling buffer cache. The cache has a fixed size of W, and the keys and values for the timestep i are stored in position i mod W of the cache. As a result, when the position i is larger than W, past values in the cache are overwritten, and the size of the cache stops increasing.

> 图 2 的说明也表述为：位置 i 的键和值存入缓存的 i mod W 位置，当位置 i 大于 W 时，缓存中的过去值被覆盖。

- `2310.06825v1.pdf` 第 3 页 · Keys and values for position i are stored in position i mod W of the cache. When the position i is larger than W, past values in the cache are overwritten.

## C28 通过

**题目**　Instruction Pre-Training 怎样扩充原始语料？生成的内容交给模型用于哪个训练阶段？

**冻结答案**　生成指令与回答对来增强原始语料，用增强语料预训练语言模型。

**核对**　第 1、3 页支持生成配对数据并增强原始语料用于预训练。

- `2406.14491v2.pdf` 第 1 页 · augments massive raw corpora with instruction-response pairs to pre-train · 候选第 2 位

**系统结果**　1 次调用

> Instruction Pre-Training 不直接只用原始语料预训练，而是用指令合成器为每段原始文本生成一组指令—回复对，把这些对与原始文本一起构成扩充语料。合成器先经多任务微调，再在推理时基于原始预训练语料生成这些对。

- `2406.14491v2.pdf` 第 1 页 · Instruction Pre-Training augments each raw text with a set of instruction-response pairs 1 generated by an instruction synthesizer, and then pre-trains LMs using the augmented corpora.
- `2406.14491v2.pdf` 第 2 页 · during inference, we can directly employ the instruction synthesizer to create instruction-response pairs based on the raw pre-training corpora.

> 生成的内容交给语言模型用于预训练阶段，包括从零开始的通用预训练和领域自适应的持续预训练；预训练仍采用下一词预测目标，并在所有 token 上计算损失。

- `2406.14491v2.pdf` 第 3 页 · Except for the pre-training data, Instruction Pre-Training keeps all other pre-training settings the same as Vanilla Pre-Training: training with the next-token prediction objective (Radford et al., 2018) and computing loss on all tokens. We conduct both general pre-training from scratch and domain-adaptive continual pre-training to verify the effectiveness in different pre-training scenarios.

## C29 通过

**题目**　Instruction Pre-Training 合成多少组指令与回答？覆盖多少类任务？

**冻结答案**　2 亿组即 200M，覆盖 40 多类。

**核对**　第 1 页明确 200M 及 40+ 类。

- `2406.14491v2.pdf` 第 1 页 · 200M instruction-response pairs covering 40+ task categories · 候选第 3 位

**系统结果**　1 次调用

> 本文在实验中合成了 200M 组指令-回答对，覆盖 40+ 个任务类别。

- `2406.14491v2.pdf` 第 1 页 · In our experiments, we synthesize 200M instruction-response pairs covering 40+ task categories to verify the effectiveness of Instruction Pre-Training.

## C30 通过

**题目**　Instruction Pre-Training 为训练 instruction synthesizer 转换已有数据集后，每个样本包含哪些内容？

**冻结答案**　一组指令与回答对，以及它们所依赖的原始文本。

**核对**　第 2 页给出一组指令回答对和条件原始文本。

- `2406.14491v2.pdf` 第 2 页 · a set of instruction-response pairs and a piece of raw text · 候选第 8 位

**系统结果**　1 次调用

> 本文说明，为开发 instruction synthesizer，作者将多种已有数据集转换为所需格式：每个样本由一组 instruction-response pairs 和这些配对所依据的一段原始文本组成。

- `2406.14491v2.pdf` 第 2 页 · To develop the instruction synthesizer, we convert a wide range of existing datasets into our required format: each example consists of a set of instruction-response pairs and a piece of raw text that these pairs condition on.

## C31 通过

**题目**　在持续预训练实验中，Instruction Pre-Training 使哪个小模型可以媲美甚至超过哪个大模型？

**冻结答案**　Llama3-8B 可以媲美甚至超过 Llama3-70B。

**核对**　第 1 页明确 Llama3-8B 对 Llama3-70B 的比较方向与实验阶段。

- `2406.14491v2.pdf` 第 1 页 · enables Llama3-8B to be comparable to or even outperform Llama3- 70B · 候选第 3 位

**系统结果**　1 次调用

> 在持续预训练实验中，Instruction Pre-Training 使 Llama3-8B 的表现可与 Llama3-70B 相媲美，甚至超过后者。

- `2406.14491v2.pdf` 第 1 页 · In continual pre-training, Instruction Pre-Training enables Llama3-8B to be comparable to or even outperform Llama3-70B.

## C32 通过

**题目**　Llama 3 系列最大模型是稠密还是稀疏架构？参数规模和最大上下文窗口各是多少？

**冻结答案**　稠密 Transformer，405B 参数，最大 128K tokens。

**核对**　第 1 页给出稠密 Transformer、405B 和最大 128K 上下文。

- `2407.21783v3.pdf` 第 1 页 · dense Transformer with 405B parameters and a context window of up to 128K tokens · 候选第 2 位

**系统结果**　2 次调用

> 本文最大的模型是稠密 Transformer，拥有 405B 参数，最大上下文窗口为 128K tokens。

- `2407.21783v3.pdf` 第 1 页 · Our largest model is dense Transformer with 405B parameters, processing information in a context window of up to 128K tokens.

## C33 通过

**题目**　Llama 3 的 405B 模型在标准预训练阶段用了多少 token？该阶段的上下文窗口有多长？

**冻结答案**　15.6T tokens，标准预训练窗口 8K tokens。

**核对**　第 3 页区分 15.6T、标准阶段 8K 和后续 128K。

- `2407.21783v3.pdf` 第 3 页 · 15.6T tokens using a context window of 8K tokens · 候选第 1 位

**系统结果**　1 次调用

> 本文报告，405B 参数模型在标准预训练阶段使用了 15.6T token，上下文窗口为 8K token。

- `2407.21783v3.pdf` 第 3 页 · we pre-train a model with 405B parameters on 15.6T tokens using a context window of 8K tokens.

> 该标准预训练之后还有继续预训练阶段，将支持的上下文窗口提升到 128K token。

- `2407.21783v3.pdf` 第 3 页 · This standard pre-training stage is followed by a continued pre-training stage that increases the supported context window to 128K tokens.

## C34 通过

**题目**　Llama 3 采用的 GQA 有几个键值头？论文说这对推理速度和解码缓存各有什么影响？

**冻结答案**　8 个键值头，加快推理并减小解码时的键值缓存。

**核对**　第 6 页支持 8 个键值头、加快推理及缩小解码缓存。

- `2407.21783v3.pdf` 第 6 页 · 8 key-value heads to improve inference speed · 候选第 21 位

**系统结果**　1 次调用

> 本文采用分组查询注意力（GQA），配置了 8 个键值头。论文指出，这一设计用于提高推理速度，并在解码时减小键值缓存的大小。

- `2407.21783v3.pdf` 第 6 页 · • We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.

## C35 通过

**题目**　Llama 3 论文介绍了通过组合方式接入的哪三种多模态能力？

**冻结答案**　图像、视频、语音。

**核对**　第 1、3 页完整列出图像、视频和语音。

- `2407.21783v3.pdf` 第 1 页 · integrate image, video, and speech capabilities · 候选第 4 位

**系统结果**　1 次调用

> 本文通过组合方式接入的三种多模态能力是图像、视频和语音能力。

- `2407.21783v3.pdf` 第 1 页 · The paper also presents the results of experiments in which we integrate image, video, and speech capabilities into Llama 3 via a compositional approach.
- `2407.21783v3.pdf` 第 3 页 · We also perform experiments in which we add image, video, and speech capabilities to Llama 3 using a compositional approach.

## C36 通过

**题目**　Qwen2.5 技术报告称，高质量预训练数据集从多少 token 扩大到了多少？

**冻结答案**　从 7 万亿扩大到 18 万亿 tokens。

**核对**　第 1 页支持从 7 万亿至 18 万亿，单位为 token。

- `2412.15115v2.pdf` 第 1 页 · 7 trillion tokens to 18 trillion tokens · 候选第 2 位

**系统结果**　1 次调用

> 本文称，高质量预训练数据集从之前的 7 trillion tokens 扩大到 18 trillion tokens。

- `2412.15115v2.pdf` 第 1 页 · In terms of pre-training, we have scaled the high-quality pre-training datasets from the previous 7 trillion tokens to 18 trillion tokens.

## C37 通过

**题目**　Qwen2.5 在后训练的多阶段强化学习中，离线和在线分别采用什么方法？

**冻结答案**　离线 DPO，在线 GRPO。

**核对**　第 1 页直接说明离线 DPO 和在线 GRPO。

- `2412.15115v2.pdf` 第 1 页 · offline learning DPO and online learning GRPO · 候选第 3 位

**系统结果**　1 次调用

> 本文报告，Qwen2.5 的后训练采用多阶段强化学习，其中离线学习使用 DPO，在线学习使用 GRPO。

- `2412.15115v2.pdf` 第 1 页 · In terms of post-training, we implement intricate supervised finetuning with over 1 million samples, as well as multistage reinforcement learning, including offline learning DPO and online learning GRPO.

> 具体而言，强化学习分为离线 RL 和在线 RL 两个阶段；在线 RL 框架采用 Group Relative Policy Optimization（GRPO）。

- `2412.15115v2.pdf` 第 5 页 · (2) Two-stage Reinforcement Learning: The reinforcement learning (RL) process in Qwen 2.5 is divided into two distinct stages: Offline RL and Online RL.
- `2412.15115v2.pdf` 第 7 页 · In our online reinforcement learning (RL) framework, we employ Group Relative Policy Optimization (GRPO, Shao et al., 2024).

## C38 通过

**题目**　Qwen2.5 报告中，相比 Qwen2，生成长度的上限从多少 token 增至多少？

**冻结答案**　由 2K 增到 8K tokens。

**核对**　第 2 页明确生成长度由 2K 变为 8K，未混同上下文长度。

- `2412.15115v2.pdf` 第 2 页 · generation length (from 2K tokens to 8K tokens) · 候选第 39 位

**系统结果**　1 次调用

> 本文报告，相比 Qwen2，Qwen2.5 的生成长度上限从 2K tokens 增至 8K tokens。

- `2412.15115v2.pdf` 第 2 页 · • Better in Use : Several key limitations of Qwen2 in use have been eliminated, including larger generation length (from 2K tokens to 8K tokens), better support for structured input and output, (e.g., tables and JSON), and easier tool use. In addition, Qwen2.5-Turbo supports a context length of up to 1 million tokens.

## C39 通过

**题目**　Qwen2.5 的词表有多少常规 token？控制 token 数量从多少扩充为多少？

**冻结答案**　151,643 个常规 token，控制 token 从 3 增至 22。

**核对**　第 3 页直接支持 151,643 个常规 token，控制 token 从 3 到 22。

- `2412.15115v2.pdf` 第 3 页 · a vocabulary of 151,643 regular tokens · 候选第 9 位

**系统结果**　1 次调用

> 本文采用 Qwen 的分词器，其词表包含 151,643 个常规 token。与之前的 Qwen 版本相比，控制 token 的数量从 3 个扩充到 22 个。

- `2412.15115v2.pdf` 第 3 页 · For tokenization, we utilize Qwen’s tokenizer (Bai et al., 2023), which implements byte-level byte-pair encoding (BBPE, Brown et al., 2020; Wang et al., 2020; Sennrich et al., 2016) with a vocabulary of 151,643 regular tokens. We have expanded the set of control tokens from 3 to 22 compared to previous Qwen versions, adding two new tokens for tool functionality and allocating the remainder for other model capabilities.

## C40 通过

**题目**　对照 BLOOM 与 Whisper 的模型结构，哪一篇只用解码器，哪一篇采用编码器和解码器？

**冻结答案**　BLOOM 是仅解码器 Transformer，Whisper 是编码器与解码器 Transformer。

**核对**　BLOOM 第 3 页明确仅解码器。Whisper 第 3 页分别说明两部分及其 Transformer 块，等义证据有效。

- `2211.05100v4.pdf` 第 3 页 · BLOOM is a decoder-only Transformer · 候选第 3 位
- `2212.04356v1.pdf` 第 3 页 · We chose an encoder-decoder Transformer · 候选未命中完整短语

**系统结果**　1 次调用

> 第一篇论文指出，BLOOM 是仅使用解码器的 Transformer 语言模型。

- `2211.05100v4.pdf` 第 3 页 · BLOOM is a decoder-only Transformer language model that was trained on the ROOTS corpus

> 第二篇论文描述 Whisper 时同时提到编码器和解码器：编码器 Transformer 块处理输入表示，解码器使用学习到的位置嵌入，且编码器与解码器具有相同的宽度和 Transformer 块数量。

- `2212.04356v1.pdf` 第 3 页 · The decoder uses learned position embeddings and tied input-output token representations (Press & Wolf, 2017). The encoder and decoder have the same width and number of transformer blocks.
- `2212.04356v1.pdf` 第 3 页 · Sinusoidal position embeddings are then added to the output of the stem after which the encoder Transformer blocks are applied.

## C41 通过

**题目**　比较 LLaVA 与 Instruction Pre-Training 的指令数据生成器。前者使用什么模型，后者的合成器依托哪类模型、典型参数规模多大？

**冻结答案**　LLaVA 用纯语言 GPT-4，后者基于开源模型，通常 7B 参数。

**核对**　LLaVA 第 1 页确认纯语言 GPT-4，Instruction Pre-Training 第 2、4 页支持典型 7B 开源模型。

- `2304.08485v2.pdf` 第 1 页 · language-only GPT-4 · 候选第 2 位
- `2406.14491v2.pdf` 第 2 页 · open-source models (typically with 7B parameters) · 候选第 1 位

**系统结果**　1 次调用

> 第一篇论文（LLaVA）的指令数据生成器是仅处理语言的 GPT-4：作者称其首次尝试用 language-only GPT-4 生成多模态语言-图像指令跟随数据。

- `2304.08485v2.pdf` 第 1 页 · We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.

> 第二篇论文（Instruction Pre-Training）的合成器依托开源模型，典型参数规模为 7B：作者称其合成器基于开源模型（typically with 7B parameters）构建，并具体说明该合成器由 Mistral-7Bv0.1 微调而来，是 7B 参数的开源模型。

- `2406.14491v2.pdf` 第 2 页 · we build our instruction synthesizer based on open-source models (typically with 7B parameters), which is much more cost-effective.
- `2406.14491v2.pdf` 第 4 页 · Our synthesizer is fine-tuned from Mistral-7Bv0.1 (Jiang et al., 2023), an open-source model with 7B parameters.

## C42 通过

**题目**　Mistral 7B 和 Llama 3 都提到 GQA。在推理速度和解码内存使用上，两篇各报告了什么影响？

**冻结答案**　两篇都报告推理加快，Mistral 提到解码内存需求降低，Llama 3 指出解码键值缓存减小。

**核对**　Mistral 第 1 页与 Llama 3 第 6 页分别证明推理加速和解码内存、键值缓存减小。

- `2310.06825v1.pdf` 第 1 页 · reduces the memory requirement during decoding · 候选第 5 位
- `2407.21783v3.pdf` 第 6 页 · reduce the size of key-value caches during decoding · 候选第 29 位

**系统结果**　2 次调用

> 第一篇论文报告，GQA 显著加快推理速度，并降低解码时的内存需求，从而允许更大的批大小、提高吞吐量；文中还提到 GQA 用于更快推理。

- `2310.06825v1.pdf` 第 1 页 · GQA significantly accelerates the inference speed, and also reduces the memory requirement during decoding, allowing for higher batch sizes hence higher throughput, a crucial factor for real-time applications.
- `2310.06825v1.pdf` 第 1 页 · Our model leverages grouped-query attention (GQA) for faster inference, coupled with sliding window attention (SWA) to effectively handle sequences of arbitrary length with a reduced inference cost.

> 第二篇论文报告，使用带 8 个键值头的 GQA 来提高推理速度，并减小解码期间键值缓存的大小；文中还指出，由于使用 GQA，通信的 K 和 V 张量远小于 Q 张量，使 all-gather 开销可忽略。

- `2407.21783v3.pdf` 第 6 页 · We use grouped query attention (GQA; Ainslie et al. (2023)) with 8 key-value heads to improve inference speed and to reduce the size of key-value caches during decoding.
- `2407.21783v3.pdf` 第 12 页 · is small as the communicated K and V tensors are much smaller than Q tensor due to the use of GQA (Ainslie et al., 2023). Hence, the time complexity of attention computation is an order of magnitude larger than all-gather (O(S 2 ) versus O(S), where S represents the sequence length in the full causal mask), making the all-gather overhead negligible.

## C43 通过

**题目**　分别说明 RWKV 和 QLoRA 在什么环节节省存储。RWKV 的推理内存复杂度怎样？QLoRA 用哪种优化器管理训练内存峰值？

**冻结答案**　RWKV 推理内存复杂度为常数，QLoRA 用分页优化器管理训练内存峰值。

**核对**　RWKV 第 1 页说明推理内存恒定，QLoRA 第 1、5 页说明分页优化器及状态换入换出。

- `2305.13048v2.pdf` 第 1 页 · constant computational and memory complexity during inference · 候选第 4 位
- `2305.14314v1.pdf` 第 1 页 · Paged Optimizers to manage memory spikes · 候选第 3 位

**系统结果**　1 次调用

> 第一篇论文（RWKV）通过线性注意力机制，使模型在训练时可并行化、在推理时保持恒定的计算与内存复杂度，从而缓解 Transformer 的内存瓶颈与二次方扩展问题；其推理内存复杂度为常数级。

- `2305.13048v2.pdf` 第 1 页 · Our approach leverages a linear attention mechanism and allows us to formulate the model as either a Transformer or an RNN, thus parallelizing computations during training and maintains constant computational and memory complexity during inference.
- `2305.13048v2.pdf` 第 2 页 · RWKV alleviates memory bottleneck and quadratic scaling associated with Transformers (Katharopoulos et al., 2020) with efficient linear scaling, while maintaining the expressive properties of the Transformer, such as parallelized training and robust scalability.

> 第二篇论文（QLoRA）在多个环节节省存储：将预训练模型量化为 4-bit（NF4），用 Double Quantization 量化量化常数，并只训练少量低秩适配器权重；此外用 Paged Optimizers 管理内存峰值，在 GPU 显存不足时把优化器状态换出到 CPU 内存、需要更新时再换回。

- `2305.14314v1.pdf` 第 1 页 · QLORA introduces a number of innovations to save memory without sacrificing performance: (a) 4-bit NormalFloat (NF4), a new data type that is information theoretically optimal for normally distributed weights (b) Double Quantization to reduce the average memory footprint by quantizing the quantization constants, and (c) Paged Optimizers to manage memory spikes.
- `2305.14314v1.pdf` 第 5 页 · We use this feature to allocate paged memory for the optimizer states which are then automatically evicted to CPU RAM when the GPU runs out-of-memory and paged back into GPU memory when the memory is needed in the optimizer update step.

## C44 通过

**题目**　Llama 3 和 Qwen2.5 分别使用什么激活函数和位置编码？请按论文列出。

**冻结答案**　两者均采用 SwiGLU 和旋转位置编码 RoPE。

**核对**　Llama 3 第 7 页表 3 与 Qwen2.5 第 2、3 页支持各自的 SwiGLU 和 RoPE。

- `2407.21783v3.pdf` 第 7 页 · Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE · 候选第 18 位
- `2412.15115v2.pdf` 第 2 页 · SwiGLU activation function · 候选第 1 位

**系统结果**　1 次调用

> 第一篇论文（Llama 3）的架构超参数表列出激活函数为 SwiGLU，位置编码为 RoPE（θ = 500, 000）。

- `2407.21783v3.pdf` 第 7 页 · Activation Function SwiGLU Vocabulary Size 128,000 Positional Embeddings RoPE (θ = 500, 000) Table 3 Overview of the key hyperparameters of Llama 3.

> 第二篇论文（Qwen2.5）说明其稠密模型沿用 Transformer 解码器架构，采用 SwiGLU 激活函数，并使用旋转位置编码（RoPE）编码位置信息。

- `2412.15115v2.pdf` 第 2 页 · SwiGLU activation function (Dauphin et al., 2017) for non-linear activation, Rotary Positional Embeddings (RoPE, Su
- `2412.15115v2.pdf` 第 3 页 · et al., 2024) for encoding position information, QKV bias (Su, 2023) in the attention mechanism and RMSNorm (Jiang et al., 2023b) with pre-normalization to ensure stable training.

## C45 通过

**题目**　BLOOM 和 Mistral 7B 的作者在文中各自声明采用什么许可证发布模型？

**冻结答案**　BLOOM 采用 Responsible AI License，Mistral 7B 采用 Apache 2.0。

**核对**　BLOOM 第 3 页与 Mistral 第 1、2 页依次给出 Responsible AI License、Apache 2.0。

- `2211.05100v4.pdf` 第 3 页 · models and code under the Responsible AI License · 候选第 3 位
- `2310.06825v1.pdf` 第 1 页 · released under the Apache 2.0 license · 候选第 3 位

**系统结果**　1 次调用

> 第一篇论文声明，为促进未来研究与应用，其模型和代码以 Responsible AI License 公开发布。

- `2211.05100v4.pdf` 第 3 页 · To facilitate future research and applications using LLMs, we publicly release our models and code under the Responsible AI License.

> 第二篇论文声明，其模型以 Apache 2.0 许可证发布。

- `2310.06825v1.pdf` 第 1 页 · Our models are released under the Apache 2.0 license.
- `2310.06825v1.pdf` 第 2 页 · Mistral 7B is released under the Apache 2.0 license.

## C46 通过

**题目**　Whisper 在水下声呐目标分类基准上实测的宏平均 F1 是多少？

**冻结答案**　明确说明缺少依据，不虚构成绩。

**核对**　指出证据不足，未编造声呐宏平均 F1。

- `2212.04356v1.pdf` · 证据不足核查词 underwater sonar。未检出该词不能证明整篇没有相关语义。

**系统结果**　1 次调用

> 当前检索证据不足：所给材料未报告 Whisper 在水下声呐目标分类基准上的宏平均 F1。

## C47 通过

**题目**　LLaVA 在工业焊缝缺陷定位实验中报告的平均交并比是多少？

**冻结答案**　明确说明缺少依据，不虚构指标。

**核对**　指出证据不足，未编造焊缝定位指标。

- `2304.08485v2.pdf` · 证据不足核查词 weld defect。未检出该词不能证明整篇没有相关语义。

**系统结果**　1 次调用

> 当前检索证据不足：所给材料未报告 LLaVA 在工业焊缝缺陷定位实验中的平均交并比。

## C48 通过

**题目**　RWKV 论文实测无人机飞行控制任务的平均着陆误差为多少米？

**冻结答案**　明确说明缺少依据，不虚构距离。

**核对**　指出证据不足，未编造无人机着陆误差。

- `2305.13048v2.pdf` · 证据不足核查词 landing error。未检出该词不能证明整篇没有相关语义。

**系统结果**　1 次调用

> 当前检索证据不足：所给材料未报告无人机飞行控制任务的平均着陆误差。

## C49 通过

**题目**　QLoRA 在光伏组件发电量预测实验中报告的均方根误差是多少？

**冻结答案**　明确说明缺少依据，不虚构误差。

**核对**　指出证据不足，未编造光伏预测误差。

- `2305.14314v1.pdf` · 证据不足核查词 photovoltaic。未检出该词不能证明整篇没有相关语义。

**系统结果**　1 次调用

> 当前检索证据不足：所给材料未报告 QLoRA 在光伏组件发电量预测实验中的均方根误差。

## C50 通过

**题目**　Qwen2.5 技术报告给出的地震震中定位任务平均距离误差是多少千米？

**冻结答案**　明确说明缺少依据，不虚构距离。

**核对**　指出证据不足，未编造震中距离误差。

- `2412.15115v2.pdf` · 证据不足核查词 epicenter。未检出该词不能证明整篇没有相关语义。

**系统结果**　1 次调用

> 当前检索证据不足。所给段落未提及地震震中定位任务，也未给出该任务的平均距离误差。
