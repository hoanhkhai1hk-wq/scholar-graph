# 证据笔记

原文依据与个人批注分别记录；收藏不代表已经人工核对。

## Attention Is All You Need

创建：2026-12-11T04:25:07.000308+00:00；更新：2026-12-11T04:25:09.034639+00:00

### 原文依据

> Encoder:  The encoder is composed of a stack of N = 6 identical layers\. Each layer has two sub\-layers\. The first is a multi\-head self\-attention mechanism, and the second is a simple, positionwise fully connected feed\-forward network\. We employ a residual connection \[11\] around each of the two sub\-layers, followed by layer normalization \[1\]\. That is, the output of each sub\-layer is LayerNorm\(x \+ Sublayer\(x\)\), where Sublayer\(x\) is the function implemented by the sub\-layer itself\. To facilitate these residual connections, all sub\-layers in the model, as well as the embedding layers, produce outputs of dimension d model  = 512\.

[返回原文 · 第 3 页](<http://127.0.0.1:13749/read/paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697?page=3&chunk=paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697-p0003-c00031>)

章节：3 Model Architecture / 3\.1 Encoder and Decoder Stacks
段落：paper\-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697\-p0003\-c00031
段落位置：[0.175, 0.635, 0.826, 0.731]
人工核对：未记录

### 个人批注（个人判断）

我的判断：6层是本文配置，不能直接推广为所有 Transformer 的固定层数。

## paper\-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d

创建：2026-12-11T04:25:16.913754+00:00；更新：2026-12-11T04:25:16.913754+00:00

### 原文依据

> Encoder: The encoder is composed of a stack of N = 6 identical layers\. Each layer has two

[返回原文 · 第 2 页](<http://127.0.0.1:13749/read/paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d?page=2&chunk=paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d-p0002-c00104>)

章节：3 Model Architecture / 3\.1 Encoder and Decoder Stacks
段落：paper\-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d\-p0002\-c00104
段落位置：[0.17483660130718953, 0.7570977917981072, 0.8243464052287581, 0.7703470031545742]
人工核对：未记录

### 个人批注（个人判断）

未添加个人批注。
