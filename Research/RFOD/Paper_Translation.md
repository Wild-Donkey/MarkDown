# RFOD：基于随机森林的表格数据异常检测

> 中文译文依据 [arXiv:2510.08747v1](https://arxiv.org/abs/2510.08747v1)，2025 年 10 月 9 日公开的 13 页预印本。[英文全文 PDF](https://arxiv.org/pdf/2510.08747v1)
>
> 作者：Yihao Ang、Peicheng Yao、Yifan Bao、Yushuo Feng、Qiang Huang、Anthony K. H. Tung、Zhiyong Huang。预印本注明，Yushuo Feng 的相关工作在新加坡国立大学实习期间完成。
>
> 按原章次译写，图以文字说明。ICDE 2026 出版版采用题名《RFOD: Random Forest-Based Outlier Detection for Mixed-Type Tabular Data》，另见 [IEEE Xplore 论文页](https://ieeexplore.ieee.org/document/11629329/)。

## 摘要

网络安全、金融和医疗都用表格记录业务数据。漏掉一条异常记录，可能造成业务中断或经济损失。尽管数据挖掘和深度学习取得了进展，许多现有方法仍难以处理混合类型表格数据。它们常依赖会损失语义信息的编码方案，而且通常难以指出具体哪些值导致了异常。

为解决这些问题，本文提出面向表格数据的随机森林异常检测框架 RFOD。RFOD 为每一列训练一个随机森林，用其他列预测这一列，再看实际值偏离预测值多少。数值列用回归，类别列用分类，类别的含义得以保留。RFOD 使用修正 Gower 距离（AGD）计算单元格异常分数。对数值列，AGD 用分位数调节误差尺度。对类别列，它看模型给实际类别分配了多少概率。随后，RFOD 通过不确定性加权平均（UWA）将单元格分数汇总为记录级分数。在 15 个真实数据集上的实验表明，RFOD 的检测性能整体优于所比较的基线，也能扩展到大数据集并提供异常解释。

## 1 引言

异常记录的各个值可能都很常见，组合起来却不符合大多数记录的规律。漏掉这类记录，可能影响分析结论或业务运行。在网络安全、金融欺诈检测、医疗和工业监测中，检测结果既要及时，也要能说明异常来自哪里 [6, 7, 10, 13, 15, 34, 35, 45, 48]。

表格异常检测有两个相互关联的目标：识别异常记录，并定位造成异常的特征值。与图像或文本等相对同质的数据形式相比，表格通常同时包含数值列和类别列，各列分布不同，彼此又有复杂的依赖关系 [5, 8, 18, 24]。异常往往只发生在少数单元格，因此仅给整行评分难以定位问题。

LOF、IF、OCSVM、ECOD 和 OutlierTree 等数据挖掘方法通常基于距离、局部密度或统计特征。此类方法实现简单、运行较快，但可能忽略列之间的关系，因而漏掉只有结合其他列才显得反常的值。Deep SVDD、DevNet、ICL、SLAD 和 DIF 等方法尝试通过潜在表示捕捉复杂依赖。它们通常面向数值输入，处理类别特征时要做编码，且模型较难解释异常分数从何而来。图 1 给出 15 个数据集的总体比较，显示各方法在检测精度和耗时上的差异。

RFOD 对每一列训练一片森林，以其他列预测这个特征。推理时重建每个单元格，度量观测值与预测值的偏差，再结合预测不确定性汇总为行分数。框架由四部分组成：

1. **逐特征随机森林。** 用其余字段预测目标列，学习列之间的关系，也便于定位只影响少数列的异常。
2. **森林剪枝。** 用每棵树训练时未抽到的样本评估这棵树，保留表现较好的树，减少噪声和计算成本。
3. **修正 Gower 距离。** 数值列用分位数调整误差尺度，类别列按实际类别的预测概率评分。
4. **不确定性加权平均。** 各棵树的预测越一致，该单元格的异常分数在整行中权重越高。

稿件报告 RFOD 在 AUROC、AUC-PR、F1、准确率和 Log-Loss 上均取得最优平均表现，称相对表现最好的对照，AUROC 最多提高 9.1%，测试延迟平均降低 91.2%。训练和推理分别按什么单位计时，见第 5.3 节。

## 2 相关工作

### 2.1 数据挖掘方法

传统方法用统计量、局部密度或样本间距判断一条记录是否反常。IF [31] 递归地随机划分数据，用样本被隔离所需的平均路径长度评分。LOF [12] 比较样本和邻居的局部密度，适用于密度不均匀的场景。OCSVM [51] 拟合包围正常样本的决策边界，将边界之外的点视为异常。ECOD [29] 利用经验分布的尾概率识别罕见观测。OutlierTree [18] 用其余特征生成决策树，再检查目标列的实际值是否符合落入的分支。

这些方法在混合类型数据上可能因编码丢掉类别信息，也可能漏掉只有结合其他列才显得反常的值。许多方法难以将异常定位到单元格。RFOD 利用逐特征重建定位异常，并通过集成平均和选择性剪枝提高稳定性。

### 2.2 深度学习方法

Deep SVDD [42] 在潜在空间学习包围正常样本的超球体，将偏离该区域的样本视为异常。DevNet [38] 显式建模正常与已知异常之间的差异，适用于异常标签有限的半监督设置。ICL [43] 用自监督对比学习突出一条记录内部不一致的部分。SLAD [53] 学习对尺度敏感的变换，以识别细微异常。DIF [52] 将神经网络嵌入和隔离森林结合。

这些方法大多针对数值输入。独热编码或类别嵌入可能增加维度或损失语义，而且通常难以从异常分数追溯到具体字段。RFOD 的逐列重建无需依赖复杂嵌入，并通过 AGD 与 UWA 处理混合类型字段与预测不确定性。

## 3 问题定义

训练表为 $X_{\mathrm{train}}\in\mathbb R^{n\times d}$，有 $n$ 条记录和 $d$ 列；测试表为 $X_{\mathrm{test}}\in\mathbb R^{m\times d}$，有 $m$ 条记录。用 $x_{i,j}$ 表示第 $i$ 行第 $j$ 列，用 $x_i$ 表示第 $i$ 行，用 $x_{\cdot j}$ 表示第 $j$ 列。实数空间记号沿用原稿，特征实际可包含类别值。

**定义 3.1（异常检测）。** 对测试表中每个单元格分配异常分数 $s_{i,j}$，得到矩阵 $S_{\mathrm{cell}}=[s_{i,j}]\in\mathbb R^{m\times d}$。设 $g:\mathbb R^d\to\mathbb R$ 是聚合函数，那么第 $i$ 行的异常分数为

$$
s_{\mathrm{row},i}=g([s_{i,1},\dots,s_{i,d}]).
$$

所有行的分数组成向量 $s_{\mathrm{row}}\in\mathbb R^m$。分数越高，记录越可能异常。单元格分数用来定位反常的字段，行分数用来对全体记录排序。

**表 1　主要符号。**

| 符号 | 含义 |
| --- | --- |
| $X_{\mathrm{train}}\in\mathbb R^{n\times d}$ | 有 $n$ 条记录和 $d$ 个特征的训练表 |
| $x_i\in\mathbb R^d$ | 第 $i$ 条记录 |
| $x_{\cdot j}\in\mathbb R^n$ | 训练表的第 $j$ 个特征 |
| $RF_j$ | 为第 $j$ 个特征训练的随机森林 |
| $\beta$ | 剪枝后保留的树占原森林的比例 |
| $X_{\mathrm{test}}\in\mathbb R^{m\times d}$ | 有 $m$ 条记录的测试表 |
| $\widehat X_{\mathrm{test}}\in\mathbb R^{m\times d}$ | 重建后的测试表 |
| $\mathrm{AGD}^{(\mathrm{num})}$ | 数值特征的修正 Gower 距离 |
| $\mathrm{AGD}^{(\mathrm{cat})}$ | 类别特征的修正 Gower 距离 |
| $\alpha$ | 数值特征 AGD 的分位数参数 |
| $S_{\mathrm{cell}}\in\mathbb R^{m\times d}$ | 单元格异常分数矩阵 |
| $U\in\mathbb R^{m\times d}$ | 预测不确定性矩阵 |
| $W\in\mathbb R^{m\times d}$ | 置信度权重矩阵 |
| $s_{\mathrm{row}}\in\mathbb R^m$ | 各行的异常分数 |

## 4 RFOD 框架

图 2 展示整个流程。每列各训练一个森林。选出要保留的树后，用它们预测测试数据，并根据各树的预测差异估计不确定性。AGD 将重建偏差转为单元格分数，UWA 将其汇总为行分数。

### 4.1 逐特征随机森林

对于第 $j$ 个特征，以该列作为训练目标 $y^{(j)}_{\mathrm{train}}$，将其从输入中去掉，得到 $X^{(j)}_{\mathrm{train}}$。由此形成 $d$ 组相互重叠的训练集，分别拟合下式。

$$
RF_j:X^{(j)}_{\mathrm{train}}\in\mathbb R^{n\times(d-1)}
\longrightarrow y^{(j)}_{\mathrm{train}}\in\mathbb R^n.
\tag{1}
$$

类别目标用分类森林，数值目标用回归森林。每片森林都从正常样本里学习目标列与其他列的关系。这种分解能够捕捉局部和整体的列间依赖，减少直接拟合联合分布面临的维数问题，也便于对不同目标列并行训练。

### 4.2 森林剪枝

森林中的部分树贡献有限，增加了存储与推理成本，也可能引入噪声。对每棵树，用该树训练时没抽到的样本（OOB 样本）评估预测效果。分类用 AUROC，回归用决定系数 $R^2$。给定 $t$ 棵树，将它们按得分由高到低排列，保留最好的 $\lfloor\beta t\rfloor$ 棵，其中 $\beta\in(0,1]$。

**例 4.1。** 图 3 对三个数值预测任务依次试验 5% 至 100% 的保留比例，每次增加 5 个百分点。绿柱表示每棵树在 OOB 样本上的 $R^2$，实线是保留不同树数时的测试 MSE，虚线是完整森林的 MSE。只有少数树有效时，保留前 20% 使测试 MSE 降低约 16.6%。约半数树有效时，$\beta=0.5$ 附近已经趋于稳定。各棵树的预测表现接近时，保留约 80% 仍可缩小森林，且精度损失很小。

### 4.3 修正 Gower 距离

剪枝后，对测试表作逐列重建，得到 $\widehat X_{\mathrm{test}}$。单元格分数比较实际观测 $x_{i,j}$ 和重建值 $\hat x_{i,j}$。欧氏距离和余弦距离通常假定数据类型一致。Gower 距离可以处理数值和类别列，但原始数值距离按全距缩放，容易受极端值影响。用四分位距替换全距后也仍可能不适合强偏斜分布。类别距离只看预测类别是否与实际类别相同，忽略模型对类别分配的概率。

**定义 4.1（数值特征）。** 使用第 $j$ 列的上下分位数之差缩放重建误差。

$$
\mathrm{AGD}^{(\mathrm{num})}(x_{i,j},\hat x_{i,j})
=\frac{|x_{i,j}-\hat x_{i,j}|}{Q_{1-\alpha}(x_{\cdot j})-Q_\alpha(x_{\cdot j})},
\qquad 0<\alpha<0.5 .
\tag{2}
$$

**例 4.2。** 图 4 取 Pageblocks 的一个偏斜数值特征。正常记录的实际值和预测值接近，异常记录的重建误差较大。全距缩放、四分位距缩放以及 $\alpha=0.05$ 的 AGD 给异常单元格分别打出 0.30、4.74 和 1.34。相同 AGD 设置下正常单元格为 0.04。改变 $\alpha$ 可以在接近全距和接近四分位距的缩放之间调节。

**定义 4.2（类别特征）。** 设 $p(x_{i,j})$ 为分类森林分给实际类别的概率，则

$$
\mathrm{AGD}^{(\mathrm{cat})}(x_{i,j},\hat x_{i,j})=1-p(x_{i,j}).
\tag{3}
$$

**表 2　类别特征的概率评分示例。**

| 实际类别 | 预测类别 | 实际类别的预测概率 | Gower 距离 | AGD |
| --- | --- | ---: | ---: | ---: |
| A | A | 0.8 | 0 | 0.2 |
| A | A | 0.6 | 0 | 0.4 |
| A | B | 0.3 | 1 | 0.7 |
| A | A | 0.5 | 0 | 0.5 |
| A | C | 0.1 | 1 | 0.9 |
| A | B | 0.2 | 1 | 0.8 |

**例 4.3。** 普通 Gower 距离在类别相同时记 0，不同时记 1。AGD 会根据实际类别的概率调整分数。即使预测类别相同，模型把握不同，异常分数也不同。对所有单元格应用各自对应的公式，即可得到异常分数矩阵。

### 4.4 不确定性加权平均

简单平均会默认各列同样可靠。某些列的重建本来就不稳定，直接给这些列同等权重可能放大噪声。RFOD 用同一片森林中各树预测的标准差 $u_{i,j}$ 表示分歧，并按行归一化再转为置信度：

$$
\tilde u_{i,j}=\frac{u_{i,j}}{\sum_{k=1}^d u_{i,k}}, \qquad
w_{i,j}=1-\tilde u_{i,j}.
$$

将单元格异常分数乘以各自的置信度权重，然后按列取平均：

$$
s_{\mathrm{row},i}=\frac1d\sum_{j=1}^d w_{i,j}s_{i,j}.
$$

较小的树间分歧对应较高权重。原稿用消融实验检验这种加权对排序的贡献。

### 4.5 完整算法与复杂度

**算法 1　RFOD。** 输入正常训练表、测试表、分位数参数 $\alpha$ 和保留比例 $\beta$，输出每个单元格的分数和每一行的分数。

1. 初始化重建矩阵 $\widehat X_{\mathrm{test}}$ 和不确定性矩阵 $U$。
2. 遍历目标列 $j$。去掉输入中的第 $j$ 列，对类别目标拟合分类森林，对数值目标拟合回归森林。按各树在 OOB 样本上的得分保留前 $\lfloor\beta t\rfloor$ 棵树。
3. 用其余列预测测试表中的第 $j$ 列，记录重建值，并统计树间标准差。
4. 按列类型计算 AGD，形成 $S_{\mathrm{cell}}$。
5. 对不确定性按行归一化并取补值得到 $W$。计算 $W\odot S_{\mathrm{cell}}$ 后取行均值，返回两个层级的分数。

若树大致平衡，单个森林的训练成本估计为 $O(tnd\log n)$，逐列训练共需 $O(tnd^2\log n)$。原稿将 $m$ 条测试记录的推理复杂度记为 $O(tmd\log m)$。不同目标列与同一森林中的树可以并行，若 $c$ 个计算单元均匀承担任务，每个计算单元的训练成本约为 $O(tnd^2\log n/c)$。推理中还可以进一步按样本、特征和树拆分任务。

> 译注：原稿以 $\log m$ 表示单树推理成本。实际遍历成本取决于训练得到的树深；若以平衡树深 $O(\log n)$ 近似，整体遍历成本应以该树深计。此处保留原稿给出的复杂度表达式。

## 5 实验

实验考察六个问题：RFOD 能否提高检测精度，训练与推理能否满足实践需要，剪枝、AGD 和 UWA 分别影响哪些指标，分数能否指出异常出在哪些字段，以及样本量和超参数变化时结果如何。

### 5.1 实验设置

实验覆盖 15 个公开数据集，包括网络安全、金融、医疗及其他领域。对照组包括 ECOD、LOF、IF、OCSVM 和 OutlierTree 五种数据挖掘方法，以及 Deep SVDD、SLAD、DevNet、DIF 和 ICL 五种深度学习方法。

训练使用 50% 的正常样本。其余正常样本与全部异常样本合为测试集。AUROC 衡量整体排序，AUC-PR 更关注类别不平衡时的精确率和召回率。F1 与准确率依赖阈值；Log-Loss 衡量预测概率对标签的拟合。训练与测试都记录实际经过的时间。

各基线采用其原论文推荐的参数，深度模型统一训练 50 轮。对需要预先指定异常比例（contamination）的模型，使用数据集标注的比例。Deep SVDD 的输入维度设为对应数据集的特征数。硬件为 Intel Xeon Platinum 8480C（3.80 GHz）、256 GB 内存和 NVIDIA H100 GPU。

**表 3　实验数据集。** 保留公开预印本中报告的统计。

| 领域 | 数据集 | 样本数 | 特征数 | 异常比例 |
| --- | --- | ---: | ---: | ---: |
| 网络安全 | Backdoor | 95,329 | 42 | 2.44% |
| 网络安全 | DoS | 109,353 | 42 | 14.95% |
| 网络安全 | KDD | 4,898,430 | 41 | 19.86% |
| 网络安全 | Spambase | 4,601 | 57 | 39.40% |
| 金融 | Bank | 45,211 | 16 | 11.70% |
| 金融 | Ethereum | 9,841 | 47 | 22.14% |
| 金融 | Fraud | 284,807 | 30 | 0.17% |
| 金融 | Online Fraud | 80,000 | 6 | 0.14% |
| 医疗 | Arrhythmia | 452 | 279 | 45.80% |
| 医疗 | Cardiotocography | 2,126 | 22 | 22.15% |
| 医疗 | Pima | 768 | 8 | 34.90% |
| 医疗 | Thyroid | 6,916 | 21 | 3.61% |
| 其他 | Ionosphere | 351 | 34 | 35.90% |
| 其他 | Pageblocks | 5,473 | 10 | 10.23% |
| 其他 | Wine | 4,898 | 11 | 25.38% |

### 5.2 检测精度

图 5 汇总 15 个数据集上的检测指标。RFOD 在若干单项对照中落后于 OCSVM、LOF、DIF 或 SLAD。原稿认为没有一种基线能在各种数据集上持续领先 RFOD，并报告 RFOD 相比数据挖掘基线的平均 AUC-PR 提升为 46.7%，相比深度学习基线的 AUROC 提升为 24.8%。

**表 4　15 个数据集上的平均排名。** 数值越低，排名越好。

| 方法 | AUROC | AUC-PR | F1 | Accuracy | Log-Loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| ECOD | 7.40 | 7.47 | 7.00 | 6.77 | 6.93 |
| LOF | 6.00 | 6.27 | 6.63 | 6.50 | 4.73 |
| IF | 5.13 | 5.73 | 5.07 | 5.53 | 5.47 |
| OCSVM | 4.67 | 5.00 | 4.47 | 5.20 | 5.20 |
| OT | 7.53 | 7.27 | 10.30 | 8.83 | 9.73 |
| Deep SVDD | 6.13 | 6.00 | 7.13 | 5.20 | 6.40 |
| SLAD | 5.20 | 5.07 | 4.77 | 6.00 | 5.20 |
| DevNet | 9.93 | 10.07 | 8.57 | 8.77 | 9.60 |
| DIF | 6.53 | 6.13 | 5.40 | 5.60 | 4.27 |
| ICL | 5.67 | 5.07 | 4.87 | 5.27 | 5.73 |
| **RFOD** | **1.80** | **1.93** | **1.80** | **2.33** | **2.73** |

图 6 逐一比较 RFOD 与不同基线的 AUROC。每个点对应一个数据集，横轴是基线的得分，纵轴是 RFOD 的得分。对角线表示两者相同，虚线标出 10% 的差距。每张子图报告平均绝对差、RFOD 胜出的数据集比例，以及 RFOD 至少超过基线 10% 的比例。例如，对 DevNet 的比较中，RFOD 在全部 15 个数据集上胜出，原稿报告平均 AUROC 差约 0.43。与 ICL 比较时，平均 AUROC 差约为 0.07，RFOD 在 93% 的数据集上领先。

### 5.3 训练和推理效率

图 7 报告 15 个数据集的训练和测试时间。数据挖掘方法通常训练较快，但 LOF 在 Backdoor、DoS、KDD、Bank 和 Fraud 上发生内存不足。深度学习模型要迭代多个训练轮次，对高维数据通常更耗时。

RFOD 为每列训练一片森林，训练通常慢于部分轻量的数据挖掘基线。原稿另报告**每特征训练时间**（TPF），即训练总时间除以特征数，便于估计预测一列需要多少训练时间，以及按列并行能分摊多少工作。推理阶段通过剪枝减少树遍历，原稿另报告**每测试样本耗时**（TPS），即测试总时间除以测试样本数。图中斜线柱分别表示这两种换算后的耗时。总时间、TPF 和 TPS 对应不同的比较单位。

### 5.4 消融实验

图 8 比较完整模型和三种各只更改一处的做法：保留整片森林、把 AGD 换成 Gower 距离，以及用等权平均代替 UWA。在各组实验中，其他部分保持相同。

剪枝在 Bank、Ethereum 和 Thyroid 等数据集上改善 AUROC 和 AUC-PR。AGD 的影响最大。以 DoS 为例，改用普通 Gower 距离后，原稿报告 AUROC 由约 0.96 降至 0.41，AUC-PR 由约 0.94 降至 0.31。Spambase、Thyroid 和 Pageblocks 等数据的偏斜或重尾分布也体现了稳健缩放的作用。改为等权聚合后，原稿观察到部分数据集的评分有所下降，包括 Backdoor 和 DoS。加权使树间预测分歧大的单元格在行分数中的影响较小。

### 5.5 案例分析

图 9–11 分别展示医疗（Pima）、网络安全（DoS）和金融（Bank）的案例。正文以 Pima 为例。Pima 含八个生理特征，热图对比 RFOD、OCSVM 和 DIF 在 100 条样本上的单元格异常分数，前 50 条是正常样本，后 50 条是异常样本。RFOD 在正常记录上的高分较少，异常记录的高分也较集中于具体字段。另外两种方法的热图有更多整行或整列的高分，定位较难。

图 9(b) 比较一条异常记录的血压、BMI、年龄与各自的森林预测值。模型的预测落在数据比较集中的区间，这条记录的血压和 BMI 高于预测值，年龄则低于按其他字段推断的水平。条件预测提供了单看各列直方图时较难得到的解释。图 10 和图 11 以相同方式展示 DoS 和 Bank 的异常分数热图，以及单条记录中哪些字段反常。

### 5.6 可扩展性

图 12 用 KDD 比较 1%、5%、10%、20%、50% 和 100% 六档训练量。图中对应的训练样本数分别为 19,628、98,141、196,282、392,565、981,412 和 1,962,825。即使只使用 1% 的训练数据，图中的主要检测指标仍较高。运行时间分解为建树、剪枝和测试，建树时间随训练样本数量近似线性增长，每条测试记录的平均耗时则相对稳定。图中，建树和剪枝用总耗时除以特征数，测试用总耗时除以测试样本数。

### 5.7 参数敏感性

图 13 在 Backdoor、DoS、Bank、Cardiotocography、Thyroid 和 Wine 上扫描 AGD 的分位参数，取值为 0.001、0.002、0.005、0.01、0.02、0.05、0.1、0.2、0.25，比较 AUROC 和 AUC-PR。原稿报告较小的参数通常表现较好，建议多数应用在 0.01 至 0.02 间取值。原稿还将过小参数的数值不稳定归因于两个分位数之间的距离过窄。

> 译注：按式（2），降低 $\alpha$ 会扩大或维持两个分位数之间的距离。原稿第 5.7 节对此的文字解释与公式方向不一致。译文保留实验报告及推荐值，不将该解释当作公式推论。

## 6 结论

RFOD 将表格数据中的异常检测转化为逐列条件重建。专用随机森林负责预测各特征，AGD 兼顾偏斜的数值分布与类别预测置信度，UWA 将单元格的异常信号汇总成行分数，剪枝降低存储和推理开销。在 15 个真实数据集的对照中，RFOD 整体表现领先。医疗、网络安全和金融案例进一步展示了两类解释用途：按行排序找到优先排查的记录，并定位其中最值得检查的字段。

## 参考文献

著录信息保留原文，序号沿用 arXiv 预印本。

**[1]** Stefan Aeberhard and M. Forina. 1992. Wine. UCI Machine Learning Repository.

**[2]** Charu Aggarwal. 2017. Outlier Analysis. Springer International Publishing.

**[3]** Haleh Akrami, Anand A Joshi, Jian Li, Sergül Aydöre, and Richard M Leahy. 2022. A robust variational autoencoder using beta divergence. Knowledge-based systems 238 (2022), 107886.

**[4]** Vagif Aliyev. 2020. Ethereum Fraud Detection Dataset. https://www.kaggle.com/datasets/vagifa/ethereum-frauddetection-dataset.

**[5]** Yihao Ang, Qiang Huang, Yifan Bao, Anthony KH Tung, and Zhiyong Huang. 2023. TSGBench: Time Series Generation Benchmark. Proceedings of the VLDB Endowment 17, 3 (2023), 305–318.

**[6]** Yihao Ang, Qiang Huang, Anthony KH Tung, and Zhiyong Huang. 2023. A Stitch in Time Saves Nine: Enabling Early Anomaly Detection with Correlation Analysis. In ICDE. 1832–1845.

**[7]** Yihao Ang, Qiang Huang, Anthony KH Tung, and Zhiyong Huang. 2024. EADS: An Early Anomaly Detection System for Sensor-Based Multivariate Time Series. In ICDE. 5433–5436.

**[8]** Yihao Ang, Qiang Wang, Qiang Huang, Yifan Bao, Xinyu Xi, Anthony KH Tung, Chen Jin, and Zhiyong Huang. 2025. CTBench: Cryptocurrency Time Series Generation Benchmark. arXiv preprint arXiv:2508.02758 (2025).

**[9]** Tharindu R Bandaragoda, Kai Ming Ting, David Albrecht, Fei Tony Liu, Ye Zhu, and Jonathan R Wells. 2018. Isolation-based anomaly detection using nearest- neighbor ensembles. Computational Intelligence 34, 4 (2018), 968–998.

**[10]** Yifan Bao, Yihao Ang, Qiang Huang, Anthony KH Tung, and Zhiyong Huang. 2024. Towards controllable time series generation. arXiv preprint arXiv:2403.03698 (2024).

**[11]** Liron Bergman and Yedid Hoshen. 2020. Classification-Based Anomaly Detection for General Data. In ICLR.

**[12]** Markus M Breunig, Hans-Peter Kriegel, Raymond T Ng, and Jörg Sander. 2000. LOF: Identifying Density-Based Local Outliers. In SIGMOD. 93–104.

**[13]** D. Campos and J. Bernardes. 2000. Cardiotocography. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C51S4N.

**[14]** Guilherme O Campos, Arthur Zimek, Jörg Sander, Ricardo JGB Campello, Barbora Micenková, Erich Schubert, Ira Assent, and Michael E Houle. 2016. On the evaluation of unsupervised outlier detection: measures, datasets, and an empirical study. Data Mining and Knowledge Discovery (DMKD) 30 (2016), 891–927.

**[15]** Bokai Cao, Mia Mao, Siim Viidu, and Philip Yu. 2018. Collective fraud detection capturing inter-transaction dependency. In KDD 2017 Workshop on Anomaly Detection in Finance. 66–75.

**[16]** Raghavendra Chalapathy and Sanjay Chawla. 2019. Deep Learning for Anomaly Detection: A Survey. arXiv preprint arXiv:1901.03407 (2019).

**[17]** Varun Chandola, Arindam Banerjee, and Vipin Kumar. 2009. Anomaly detection: A survey. ACM Computing Surveys (CSUR) 41, 3 (2009), 1–58.

**[18]** David Cortes. 2020. Explainable outlier detection through decision tree condi- tioning. arXiv preprint arXiv:2001.00636 (2020).

**[19]** Andrea Dal Pozzolo, Olivier Caelen, Reid A Johnson, and Gianluca Bontempi. 2015. Calibrating probability with undersampling for unbalanced classification. In 2015 IEEE Symposium on Computational Intelligence and Data Mining (CIDM). 159–166. https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

**[20]** Marcello D’Orazio. 2021. Distances with mixed type variables some modified Gower’s coefficients.

**[21]** Markus Goldstein and Andreas Dengel. 2012. Histogram-Based Outlier Score (HBOS): A Fast Unsupervised Anomaly Detection Algorithm. KI-2012: Poster and Demo Track 1 (2012), 59–63.

**[22]** John C Gower. 1971. A general coefficient of similarity and some of its properties. Biometrics 27 (1971), 857–971.

**[23]** H. Guvenir, Burak Acar, Haldun Muderrisoglu, and R. Quinlan. 1997. Arrhythmia. UCI Machine Learning Repository.

**[24]** Songqiao Han, Xiyang Hu, Hailiang Huang, Minqi Jiang, and Yue Zhao. 2022. ADBench: Anomaly Detection Benchmark. In NeurIPS. 32142–32159.

**[25]** Johanna Hardin and David M Rocke. 2004. Outlier detection in the multiple clus- ter setting using the minimum covariance determinant estimator. Computational Statistics & Data Analysis 44, 4 (2004), 625–638.

**[26]** Mark Hopkins, Erik Reeber, George Forman, and Jaap Suermondt. 1999. Spam- base. UCI Machine Learning Repository.

**[27]** Hans-Peter Kriegel, Matthias Schubert, and Arthur Zimek. 2008. Angle-Based Outlier Detection in High-Dimensional Data. In KDD. 444–452.

**[28]** Zheng Li, Yue Zhao, Nicola Botta, Cezar Ionescu, and Xiyang Hu. 2020. COPOD: Copula-Based Outlier Detection. In ICDM. 1118–1123.

**[29]** Zheng Li, Yue Zhao, Xiyang Hu, Nicola Botta, Cezar Ionescu, and George H Chen. 2022. ECOD: Unsupervised Outlier Detection Using Empirical Cumulative Distribution Functions. TKDE 34, 5 (2022), 1454–1495.

**[30]** Boyang Liu, Ding Wang, Kaixiang Lin, Pang-Ning Tan, and Jiayu Zhou. 2021. RCA: A Deep Collaborative Autoencoder Approach for Anomaly Detection. In IJCAI. 1505–1511.

**[31]** Fei Tony Liu, Kai Ming Ting, and Zhi-Hua Zhou. 2008. Isolation Forest. In ICDM. 413–422.

**[32]** Donato Malerba. 1994. Page Blocks Classification. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5J590.

**[33]** S. Moro, P. Rita, and P. Cortez. 2014. Bank Marketing. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5K306.

**[34]** Nour Moustafa and Jill Slay. 2015. UNSW-NB15: a comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set). In 2015 military communications and information systems conference (MilCIS). 1–6.

**[35]** Nour Moustafa and Jill Slay. 2016. The evaluation of Network Anomaly Detection Systems: Statistical analysis of the UNSW-NB15 data set and the comparison with the KDD99 data set. Information Security Journal: A Global Perspective 25, 1-3 (2016), 18–31.

**[36]** Guansong Pang, Longbing Cao, Ling Chen, and Huan Liu. 2018. Learning representations of ultrahigh-dimensional data for random distance-based outlier detection. In KDD. 2041–2050.

**[37]** Guansong Pang, Chunhua Shen, Longbing Cao, and Anton Van Den Hengel. 2021. Deep learning for anomaly detection: A review. ACM Computing Surveys (CSUR) 54, 2 (2021), 1–38.

**[38]** Guansong Pang, Chunhua Shen, and Anton van den Hengel. 2019. Deep anomaly detection with deviation networks. In KDD. 353–362.

**[39]** Tomás Pevný. 2016. Loda: Lightweight on-Line Detector of Anomalies. Machine Learning 102, 2 (2016), 275–304.

**[40]** Chen Qiu, Timo Pfrommer, Marius Kloft, Stephan Mandt, and Maja Rudolph. 2021. Neural transformation learning for deep anomaly detection beyond images. In ICML. 8703–8714.

**[41]** Ross Quinlan. 1986. Thyroid Disease. UCI Machine Learning Repository.

**[42]** Lukas Ruff, Robert Vandermeulen, Nico Goernitz, Lucas Deecke, Shoaib Ahmed Siddiqui, Alexander Binder, Emmanuel Müller, and Marius Kloft. 2018. Deep one-class classification. In International Conference on Machine Learning (ICML). 4393–4402.

**[43]** Tom Shenkar and Lior Wolf. 2022. Anomaly Detection for Tabular Data with Internal Contrastive Learning. In ICLR.

**[44]** V. Sigillito, S. Wing, L. Hutton, and K. Baker. 1989. Ionosphere. UCI Machine Learning Repository.

**[45]** Jack W Smith, James E Everhart, William C Dickson, William C Knowler, and Robert Scott Johannes. 1988. Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. In Proceedings of the Annual Symposium on Computer Applications and Medical Care. 261–265.

**[46]** Salvatore Stolfo, Wei Fan, Wenke Lee, Andreas Prodromidis, and Philip Chan. 1999. KDD Cup 1999 Data. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C51C7N.

**[47]** Yue Sun, Rick S Blum, and Parv Venkitasubramaniam. 2025. Unifying Explainable Anomaly Detection and Root Cause Analysis in Dynamical Systems. arXiv preprint arXiv:2502.12086 (2025).

**[48]** Jianrong Tao, Jianshi Lin, Shize Zhang, Sha Zhao, Runze Wu, Changjie Fan, and Peng Cui. 2019. Mvan: Multi-view attention networks for real money trading detection in online games. In KDD. 2536–2546.

**[49]** David MJ Tax and Robert PW Duin. 2004. Support Vector Data Description. Machine Learning 54 (2004), 45–66.

**[50]** Hu Wang, Guansong Pang, Chunhua Shen, and Congbo Ma. 2021. Unsupervised representation learning by predicting random distances. In IJCAI. 2950–2956.

**[51]** Xuan Wang and Youlu Xing. 2019. An online support vector machine for the open-ended environment. Expert Systems with Applications 120 (2019), 72–86.

**[52]** Hongzuo Xu, Guansong Pang, Yijie Wang, and Yongjun Wang. 2023. Deep isolation forest for anomaly detection. IEEE Transactions on Knowledge and Data Engineering (TKDE) 35, 12 (2023), 12591–12604.

**[53]** Hongzuo Xu, Yijie Wang, Juhui Wei, Songlei Jian, Yizhou Li, and Ning Liu. 2023. Fascinating supervisory signals and where to find them: Deep anomaly detection with scale learning. In International Conference on Machine Learning (ICML). 38655–38673.

**[54]** Yue Zhao, Xiyang Hu, Cheng Cheng, Cong Wang, Changlin Wan, Wen Wang, Jianing Yang, Haoping Bai, Zheng Li, Cao Xiao, et al. 2021. SUOD: Accelerating Large-Scale Unsupervised Heterogeneous Outlier Detection. Proceedings of Machine Learning and Systems 3 (2021), 463–478.

**[55]** Yue Zhao, Zain Nasrullah, Maciej K Hryniewicki, and Zheng Li. 2019. LSCP: Locally selective combination in parallel outlier ensembles. In SDM. 585–593.

**[56]** Bo Zong, Qi Song, Martin Renqiang Min, Wei Cheng, Cristian Lumezanu, Daeki Cho, and Haifeng Chen. 2018. Deep Autoencoding Gaussian Mixture Model for Unsupervised Anomaly Detection. In ICLR.
