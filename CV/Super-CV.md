[TOC]

# Yushuo Feng

u202315134@hust.edu.cn · +86 156 6268 5866 · Wuhan, China  
[个人主页](https://wild-donkey.github.io/) · [GitHub](https://github.com/Wild-Donkey)

> 这是一份内容尽可能完整的长期 CV。制作具体版本时，直接从本文件删去不相关章节、细节和项目即可。本文件不收录身份证号、护照号、证件图片、精确街道地址或紧急联系人信息。

## Education

### Huazhong University of Science and Technology (HUST) · Wuhan, China

**Bachelor of Engineering in Computer Science and Technology** · Sep 2023 – expected Jun 2027  
School of Computer Science and Technology · Turing cohort · Full-time, campus-based programme · Main Campus

- GPA: **4.52/5.00**
- Cumulative average: **90.4/100**
- Main language of instruction: Chinese
- Discipline: Science, Technology, Engineering, Mathematics, Health Sciences (STEMM)
- Selected grades: Machine Learning Experiments 100; Computer Telecommunications and Network Experiments 98; Computer Architecture 97; Compiler Principles 96; Logic and Computer Systems Design 95; Design and Analysis of Algorithms 95; Data Structure 95.
- Degree classification: not applicable / not yet assigned.
- Degree conferred date: not yet applicable.
- Cohort ranking: not recorded.
- Captain, HUST ACM Competitive Programming Team · appointed Jun 2025.

### 华中科技大学（HUST）· 武汉

**计算机科学与技术专业，工学学士** · 2023 年 9 月 – 预计 2027 年 6 月  
计算机科学与技术学院 · 图灵班 · 全日制本科 · 主校区

- GPA：**4.52/5.00**；累计平均分：**90.4/100**。
- 主要授课语言为中文，专业属于 STEM 领域。
- 代表性课程成绩：机器学习实验 100 分，计算机通信与网络实验 98 分，计算机组成原理 97 分，编译原理 96 分，逻辑与计算机系统设计 95 分，算法设计与分析 95 分，数据结构 95 分。
- 目前尚无已授予的学位等级和毕业日期，年级排名尚未记录。
- 自 2025 年 6 月起担任 HUST ACM 竞赛队队长。

## Research Experience

### National University of Singapore (NUS) · Research Intern

**Apr 2025 – Sep 2025**

Research project: **[Random Forest-Based Outlier Detection for Mixed-Type Tabular Data (RFOD)](../Research/RFOD/RFOD.md)**

- Co-developed and evaluated an unsupervised outlier-detection method that uses [random forests](../Artificial_Intelegence/Random_Forest.md) to reconstruct each feature from the remaining features and flags discrepancies between observed and reconstructed values.
- Refactored the Python prototype and reworked memory allocation and data layout to improve runtime and memory efficiency.
- Refined the Gower distance calculation to balance numerical and categorical features.
- Proposed adaptive forest pruning that caches each tree’s validation predictions and reuses them to evaluate different forest sizes.
- Evaluated outlier rankings on mixed-type tabular data using precision-at-k curves and explored extensions to [time-series data](../Time_Series/TSFM.md).
- Drafted the algorithm and complexity-analysis sections of the paper.
- Standardized score and label outputs for comparisons with competing detectors. Used precision-at-k and cell-level reconstruction errors to investigate ranking failures, and compared feature-scoring and pruning variants.
- Constructed a 48-step pre-failure labeling window for SCANIA and excluded the final 48 steps of normal vehicle trajectories where the outcome could not be confirmed. Compared record-level detection with vehicle-level evaluation.
- Built record- and loan-level delinquency experiments on loans with 14 monthly reports. Adding first- and second-order differences raised record-level RFOD F1 from 0.043 to 0.226 and AUROC from 0.524 to 0.663. At the loan level, mean-only features gave a higher F1 than adding minima and maxima (0.208 vs. 0.167).
- Built the RFOD baseline as a CS5344 teaching assistant. Preprocessed four source tables, produced three score tables, and joined anomaly scores to ground-truth labels by ID for evaluation.
- Implemented classification and regression forests in C++, exposed them via Cython, and parallelized tree construction with OpenMP. Replaced per-tree sample copies with row indices, changed training storage to column-major, corrected noncontiguous inputs at the Python–C++ boundary, and benchmarked against scikit-learn on Pima.
- Replaced per-tree validation sampling with a shared validation set in the Python RFOD prototype. On nine KDD features, pruning took 19–91× less time, including 91.3× for the service feature.
- Reused encoded inputs and retained only the observed-class probability from each tree. The revised Python prototype handled 2,543,040 KDD test records with 41 features in one batch after the earlier implementation had required batching.
- In the project benchmark, RFOD achieved mean AUROC 0.8745, AUC-PR 0.7348, and F1 0.7412. Its mean AUROC rank was 1.80 across 15 public tabular datasets. See the [experiment archive](../Research/RFOD/RFOD.md) for benchmark and profiling details.

### 新加坡国立大学（NUS）· 研究实习生

**2025 年 4 月 – 2025 年 9 月**

研究方向：**[面向混合类型表格数据的随机森林异常检测（RFOD）](../Research/RFOD/RFOD.md)**

- 参与设计一种无监督异常检测方法：用[随机森林](../Artificial_Intelegence/Random_Forest.md)根据其他特征重建目标特征，再通过观测值与重建值之间的偏差识别异常。
- 重构 Python 原型，重新设计内存分配和数据布局，改善运行时间与内存使用效率。
- 改进 Gower 距离，使数值特征与类别特征能够在同一距离度量中得到更合理的平衡。
- 提出自适应剪枝方案，在验证集上缓存每棵树的预测，评估不同保留树数时复用预测结果。
- 在混合类型表格数据上用 precision-at-k 曲线评估异常排序，并探索向[时间序列数据](../Time_Series/TSFM.md)扩展。
- 负责论文中的算法描述与复杂度分析部分。
- 统一 RFOD 与基线的分数和标签输出，结合 precision-at-k 和单元格重建误差定位排序失误，并对比评分与剪枝变体。
- 为 SCANIA 定义故障前 48 步的预警窗口，去掉无法确认结果的正常车辆末尾 48 步，并对照逐条记录和整车的评估结果。
- 对每笔有 14 份月报的贷款，分别构建逐月和整笔贷款的拖欠检测实验。加入一阶、二阶差分后，逐月检测的 RFOD F1 从 0.043 升至 0.226，AUROC 从 0.524 升至 0.663。按整笔贷款汇总时，只用均值比加入最小值和最大值效果更好，F1 分别为 0.208 和 0.167。
- 担任 CS5344 助教，搭建 RFOD baseline，预处理 4 张输入表，生成 3 张异常分数表，再按 ID 关联真实标签用于评估。
- 用 C++ 实现分类和回归森林，通过 Cython 暴露接口，并用 OpenMP 按树并行建树。以行索引替代逐树样本副本，将训练数据改为按列存储，修正 Python 传入非连续数组时的预测错误，并在 Pima 上与 scikit-learn 做对照。
- 将 Python RFOD 中每棵树分别取验证样本的做法改为共用验证集。KDD 的 9 个特征上，剪枝阶段提速约 19–91 倍，其中 service 特征为 91.3 倍。
- 共用编码后的输入数据，逐树只保留实际类别的概率，使此前需分批运行的 KDD 测试集可一次处理 2,543,040 条记录、41 个特征。
- 在项目基准的汇总表中，RFOD 的平均 AUROC 为 0.8745、AUC-PR 为 0.7348、F1 为 0.7412。在 15 个公开表格数据集上的 AUROC 平均排名为 1.80。实验设置与计时见 [RFOD 实验档案](../Research/RFOD/RFOD.md)。

### Publication

Yihao Ang, Peicheng Yao, Yifan Bao, **Yushuo Feng**, Qiang Huang, Anthony K. H. Tung, and Zhiyong Huang. “RFOD: Random Forest-Based Outlier Detection for Mixed-Type Tabular Data.” *42nd IEEE International Conference on Data Engineering (ICDE)*, 2026.  
[DOI](https://doi.org/10.1109/ICDE65706.2026.00165) · [Code](https://github.com/YihaoAng/RFOD)

论文：Yihao Ang、Peicheng Yao、Yifan Bao、**Yushuo Feng**、Qiang Huang、Anthony K. H. Tung、Zhiyong Huang，《RFOD：面向混合类型表格数据的随机森林异常检测》，发表于 *第 42 届 IEEE International Conference on Data Engineering（ICDE）*，2026 年。

## Internship Experience

### ByteDance · E-commerce Search Backend Intern

**Aug 2026 – Present** · `search_ies_ecom` / `search_eternal_ecom`

Independently optimized performance, reduced response payloads, and streamlined code for [C++](../Engineering/C++14.md) e-commerce search. The work spanned IES orchestration, Eternal fine ranking, Monad retrieval, and Marine inference dependencies.

- Traced downstream usage of 1,744 response fields across services and removed 613 unused fields, shrinking the payload from 455 KB to 282 KB. In an experiment, service response P90 latency dropped by 16 ms and IES end-to-end latency dropped by nearly 20 ms.
- Tuned parsing parallelism, reducing full-batch parsing time from 12.2 ms to 7.9 ms (1.55× speedup).
- Reworked iteration order and hash lookups in generative reranking ExampleBatch (EB) assembly at the same degree of parallelism, halving assembly time from 12 ms to 6 ms. In an experiment, service response P90 latency dropped by 10 ms and blended-ranking P90 latency dropped by 8 ms.
- Built a six-stage pipeline to hard-code 4,277 A/B experiment parameters with zero observed hits, removing 19,525 net lines of code.
- Removed over 1,000 redundant include directives from the Eternal codebase.
- Removed unused cache paths, redundant instrumentation, and dead code to simplify the codebase and improve runtime performance.
- Refactored SmartUI Generator to eliminate locking, saving approximately 5,000 CPU cores at peak across mall and vertical search. The function’s share of single-instance CPU time dropped from 1.55% to 0.17% in flame graphs.
- Resolved production alerts and fixed routing defects.
- Added sampling to EB assembly instrumentation and removed redundant probes, reducing instrumentation latency by roughly 30% in the sampled group.
- Designed a probe to measure field overlap between Unisearch EB and the main fine-ranking pipeline. Production measurements showed approximately 1,269 candidate documents, 1,071 EB rows (783 goods, 166 video, 122 live), and 307 candidates selected by the join. The `match_source` breakdown was 62% `fine_rank`, 21% `extra_doc`, and 17% `none`. The probe design is finalized and the IES dual run is pending.

### 字节跳动 · 电商搜索后端实习生

**2026 年 8 月至今** · `search_ies_ecom` / `search_eternal_ecom`

独立负责电商搜索 [C++](../Engineering/C++14.md) 后端的多项性能优化、回包治理与代码瘦身工作，覆盖 IES 编排层、Eternal 精排、Monad 召回与 Marine 推理依赖。

- 审计 1,744 个回包字段的跨链路消费关系，删除 613 个无消费字段，回包体积从 455 KB 降至 282 KB。实验中出口 P90 延迟降低 16 ms，IES 侧端到端延迟降低近 20 ms。
- 调整解析并行度，整批解析耗时从 12.2 ms 降至 7.9 ms，提速约 1.55 倍。
- 在保持并行度不变的情况下，重构生成式 rerank 的 ExampleBatch（EB）组装枚举顺序与哈希查找，组装耗时从 12 ms 降至 6 ms。实验中出口 P90 延迟降低 10 ms，混排 P90 延迟降低 8 ms。
- 搭建零命中 A/B 实验参数的六阶段固化流水线，固化 4,277 个参数，净删 19,525 行代码。
- 清理 Eternal 仓库中逾 1,000 条冗余 include 指令。
- 删除无效缓存链路、冗余打点和死代码，简化代码结构并改善运行性能。
- 重构 SmartUI Generator 并去锁，mall 和 vertical 高峰期合计节省约 5,000 个 CPU 核。单实例火焰图中，该函数的 CPU 时间占比从 1.55% 降至 0.17%。
- 处理线上告警并修复路由缺陷。
- 对 EB 组装打点引入采样并清理冗余打点，采样组打点延迟降低约 30%。
- 设计 Unisearch EB 与主精排字段重合收敛探针。线上候选约 1,269 个 doc，EB 约 1,071 行（goods 783、video 166、live 122），join 选中池约 307 个候选。`match_source` 分布为 `fine_rank` 62%、`extra_doc` 21%、`none` 17%。方案已定，IES 双跑待执行。

### Huawei · AI Infrastructure Intern

**2026**

- Contributed to porting the open-source [MegaTriton Kernel](../Engineering/MegaTriton_Kernel_Ascend_Port.md) to Huawei Ascend, adapting inference operators to the accelerator’s execution model.
- Investigated numerical mismatches in [MoE grouped quantized matrix multiplication](../Engineering/MegaTriton_Kernel_Ascend_Port.md#moe-分组量化矩阵乘法) by checking global workspace row strides and comparing integer accumulations and quantization scaling against a reference implementation.
- Worked with Triton, Ascend-oriented kernel development and inference infrastructure, alongside [CUDA](../Cuda.md), [CMake](../Engineering/Cmake.md) and [Ubuntu](../Engineering/Ubuntu_for_WF.md).

### 华为 · AI 基础设施实习生

**2026 年**

- 参与将开源 [MegaTriton Kernel](../Engineering/MegaTriton_Kernel_Ascend_Port.md) 迁移到华为昇腾平台，根据加速器的执行模型适配推理算子。
- 排查 [MoE grouped quantized matmul](../Engineering/MegaTriton_Kernel_Ascend_Port.md#moe-分组量化矩阵乘法) 的数值不一致问题，检查全局 workspace 的 row stride，并分阶段对照整数累加与量化缩放的参考结果。
- 相关技术栈包括 Triton、Ascend kernel 开发、推理基础设施，以及 [CUDA](../Cuda.md)、[CMake](../Engineering/Cmake.md) 和 [Ubuntu](../Engineering/Ubuntu_for_WF.md)。

## Algorithmic Work and Research Projects

### Algorithm Competition and Algorithm Education

**Since 2017**

- Dedicated several years to algorithm competitions, building a broad foundation in data structures, graph algorithms, dynamic programming, string algorithms and mathematical problem solving.
- Worked as a course architect and led a problem-setting team, gaining experience in organizing learning content, designing problems and explaining algorithms to other students.
- Frequently rewrote and extended algorithms after solving problems, turning contest solutions into longer technical notes and reusable implementations.
- Maintained a long-running collection of algorithm notes, contest retrospectives and problem solutions in the [Markdown library](../README.md).

### 算法竞赛与算法教学

**自 2017 年起**

- 长期参加信息学与程序设计竞赛，系统积累了数据结构、图论、动态规划、字符串算法和数学算法方面的训练。
- 曾负责课程内容设计，并带领出题小组，参与组织学习内容、设计题目和讲解算法。
- 习惯在完成题目后继续重写和扩展算法，把竞赛解法整理成技术文章和可复用实现。
- 长期维护算法笔记、竞赛复盘和题解，相关材料集中在 [Markdown 知识库](../README.md) 中。

### FHQ Weight-Balanced Leafy Tree

**Independent data-structure design · 2022** · [Technical note](../Datastructure/FHQ_Weight_Baclanced_Leafy_Tree.md)

- Combined the split-and-merge operations of FHQ Treap with the balancing strategy of a weight-balanced leafy tree (WBLT).
- Designed a balanced tree that supports the interval operations associated with FHQ-style split and merge while retaining deterministic balancing rather than relying on randomized priorities.
- Extended the implementation with persistent versions through copy-on-write, relative-address node management and reference-count-based memory reclamation.
- Used the structure to solve a sequence problem and documented the design, split / merge operations, persistence mechanism and memory recycling in detail.

### FHQ 权重平衡叶子树

**独立数据结构设计 · 2022 年** · [技术笔记](../Datastructure/FHQ_Weight_Baclanced_Leafy_Tree.md)

- 将 FHQ Treap 的分裂合并思想与 WBLT 的平衡策略结合起来，设计了一种能够进行区间操作的权重平衡叶子树。
- 通过确定性的旋转维护树深度，不依赖随机优先级，同时保留 FHQ 风格数据结构便于分裂和合并的特点。
- 进一步实现了可持久化版本：通过写时复制处理共享节点，用相对地址管理内存池节点，并通过引用计数回收不再使用的节点。
- 以序列问题为例完整记录了分裂、合并、持久化和内存回收的实现细节。

### Tape-Storage IO Scheduler

**Group project · C** · [Project repository](https://github.com/leixy2004/project_hw_mass_store)

- Implemented an IO scheduler for a tape-storage system, where the objective is to arrange read requests while accounting for head-seek time, tape-belt wear, motor wear and read time.
- Constructed candidate transitions between IO requests by evaluating seek and motor costs, then grouped compatible requests into access chains.
- Used a Kruskal-like edge-selection process with bucketed transition costs, disjoint-set structures and directional constraints to connect requests without invalid chain links.
- Ordered the resulting chains with a nearest-neighbor heuristic and applied simulated annealing to improve the chain order and the final request sequence.
- Computed and reported addressing duration, read duration, tape-belt wear, motor wear and invalid-IO statistics for the generated schedule.

### 磁带存储系统 IO 调度器

**小组项目 · C 语言** · [项目仓库](https://github.com/leixy2004/project_hw_mass_store)

- 面向磁带存储系统实现 IO 调度器：在安排读请求顺序时，同时考虑磁头寻址时间、磁带带体磨损、电机磨损和数据读取时间。
- 根据请求之间的寻址代价和电机启停代价，建立候选转移关系，并将能够连续访问的请求组织成若干访问链。
- 采用类似 Kruskal 的边选择过程，把转移代价分桶处理，并结合并查集和方向约束，避免生成不合法的链连接。
- 先用最近邻方法对访问链排序，再用模拟退火分别优化链的排列和最终 IO 序列。
- 对生成的调度结果统计寻址时长、读取时长、带体磨损、电机磨损和错误 IO 数量。

### Additional Research Assistant Projects

- **Cost-Effective Continuous Learning for Edge Intelligence Models Based on Data Clipping** · Worked as a research assistant on a continuous-learning approach intended to reduce the effect of data shift / concept drift. The proposed direction used a Mixture-of-Experts framework to process data from different domains; the project was at an early research stage and required further refinement and validation.
- **Routing-Based Search Algorithms for Vector Databases** · Worked on a research project about graph-based approximate nearest-neighbor search for vector databases, including comparing routing algorithms, implementing candidate methods, running performance tests and contributing to the eventual paper.

### 其他研究助理项目

- **基于数据裁剪的边缘智能模型低成本持续学习方法研究**：参与连续学习方向的研究助理工作，目标是减少数据分布变化和概念漂移对模型的影响。研究方案尝试使用 Mixture of Experts 处理来自不同领域的数据；项目当时仍处于早期阶段，需要继续完善方法并进行验证。
- **基于路由的向量数据库搜索算法研究**：参与图结构近似最近邻搜索方向的研究，计划比较不同路由算法，完成候选方案的实现和性能测试，并参与后续论文整理。

### LLaMA Architecture Code Reading

**PyTorch / transformer implementation study** · [Code-reading notes](../Artificial_Intelegence/Llama.md)

- Read through the implementation of a LLaMA-style decoder-only language model and traced how configuration values determine the dimensions and data flow of each layer.
- Studied RMSNorm, rotary position embeddings, the separation between query heads and key-value heads, and the resulting tensor shapes in attention computation.
- Followed the decoder-layer path from input normalization through self-attention and the MLP block, including the reshape, transpose and contiguous-memory steps used to assemble attention outputs.

### LLaMA 架构代码阅读

**PyTorch / Transformer 实现分析** · [代码阅读笔记](../Artificial_Intelegence/Llama.md)

- 阅读 LLaMA 风格 decoder-only 语言模型的实现，沿着配置参数追踪各层的维度和数据流。
- 重点分析 RMSNorm、旋转位置编码，以及 query head 与 key-value head 分离后对注意力张量形状的影响。
- 逐步梳理 decoder layer 从输入归一化、自注意力到 MLP 的执行路径，并记录 attention 输出在 reshape、transpose 和连续内存整理过程中的变化。

## Selected Projects

### ReplayMod Reality · Geospatial and Video Desktop Application

**Started Jun 2026 · Electron, React, C++, MapLibre GL JS, deck.gl, FFmpeg**

[Project notes](../Engineering/ReplayMod_Reality.md) · [GitHub repository](https://github.com/Wild-Donkey/ReplayMod_Reality)

- Built a desktop application that synchronizes GPS tracks with a map and timeline.
- Interpolated positions between recorded GPS samples to provide continuous movement along the track.
- Integrated action-camera video with GPS tracks.
- Added export of transparent track overlays for use in video-editing workflows.
- Moved dataset processing into a persistent C++ service. Timeline queries and trajectory fitting reuse data held in memory and pass dataset handles across process boundaries.
- In a macOS arm64 benchmark, reduced median fitting-and-merge time from 212.49 ms to 10.44 ms versus the earlier C++ path, using 500,000 source points and 36,001 fitted points. Timing included the Node-to-native round trip.
- Added Windows x64 portable packaging and regression coverage for loading the desktop UI, importing GPS CSV data through Electron IPC, and shutting down without leaving tracked processes running.

### ReplayMod Reality · 地理信息与视频桌面应用

**2026 年 6 月开始 · Electron、React、C++、MapLibre GL JS、deck.gl、FFmpeg**

[项目笔记](../Engineering/ReplayMod_Reality.md) · [GitHub 仓库](https://github.com/Wild-Donkey/ReplayMod_Reality)

- 开发一款把 GPS 轨迹、地图和时间轴结合起来的桌面应用，用统一的时间线浏览空间移动过程。
- 对离散采样点之间的位置进行插值，使轨迹能够以连续方式呈现。
- 将运动相机视频与 GPS 轨迹对齐，并支持导出透明轨迹图层，方便后续视频剪辑。
- 将数据集处理迁入常驻 C++ 服务。时间轴查询和轨迹拟合复用内存中的数据，通过数据集句柄发起跨进程请求。
- 在 macOS arm64 同输入基准中，以 50 万个原始点生成 36,001 个拟合点，拟合加合并的中位耗时由初次 C++ 路径的 212.49 ms 降至 10.44 ms，计时包含 Node 到原生进程的往返。
- 支持 Windows x64 便携打包，并给桌面页面加载、通过 Electron IPC 导入 GPS CSV、关窗后回收受跟踪进程补充了回归检查。

### Parallel C++ Implementation of RFOD

**Independent project · Jul 2025 · C++, OpenMP**

- Reimplemented the [random-forest](../Artificial_Intelegence/Random_Forest.md) functionality needed by RFOD in [C++](../Engineering/C++14.md) rather than relying directly on scikit-learn.
- Parallelized random forest computation with OpenMP on a server with more than 200 CPU cores and optimized memory layout.

### RFOD 的并行 C++ 实现

**个人项目 · 2025 年 7 月 · C++、OpenMP**

- 独立用 [C++](../Engineering/C++14.md) 重写 RFOD 所需的随机森林功能，减少对 scikit-learn 黑盒实现的依赖。
- 使用 OpenMP 在拥有 200 多个 CPU 核心的服务器上并行运行随机森林计算，并优化内存布局。
- 该项目是对 RFOD 研究工作的工程化延伸，也用于深入理解算法从 Python 原型落地到高性能实现时的取舍。

### NeuroRush · Unity Game Demo

**Team Lead · Jun 2025 · Unity**

- Led a five-person team that delivered [NeuroRush](../Engineering/NeuroRush.md), a Unity game demo, in about one month and earned 97/100 in the course.
- Assigned programming, technical art, physics, and gameplay work around teammates’ strengths and established a remote workflow for development and shared computing resources.
- Implemented character and enemy movement, built procedurally generated city blocks, and integrated both into the playable demo.

### NeuroRush · Unity 游戏 Demo

**项目负责人 · 2025 年 6 月 · Unity**

- 带领 5 人团队在约一个月内交付 Unity 游戏 Demo [NeuroRush](../Engineering/NeuroRush.md)，课程成绩为 97/100。
- 按成员专长分配代码、技术美术、物理和玩法工作，并建立远程协作流程，协调开发环境和计算资源。
- 实现角色与敌人的移动系统及程序化城市街区生成，并在可试玩的 Demo 中完成联调。

### Steam Concurrent-Player Time-Series Analysis

**Team Lead · Oct 2024 · C++, Python, Manim**

- Used [Fourier-transform-based convolution](../Mathematics/Polynomial/Convolution.md) to analyze Steam concurrent-player time series.
- Processed and explored temporal patterns in player-count data using [time-series methods](../Time_Series/TSFM.md).
- Visualized the analysis and results with Manim.

### Steam 同时在线人数时间序列分析

**项目负责人 · 2024 年 10 月 · C++、Python、Manim**

- 使用基于[傅里叶变换卷积](../Mathematics/Polynomial/Convolution.md)的方法分析 Steam 同时在线人数的时间序列。
- 处理玩家数量数据，观察其中的周期性与时间变化模式，并用[时间序列方法](../Time_Series/TSFM.md)组织分析过程。
- 使用 Manim 将分析过程和结果制作成可视化演示。

### Real-Time Rendering Denoising for Mobile Devices

**Undergraduate thesis · Nov 2026 – present**

[Research notes](../Engineering/Mobile_Rendering_Denoising.md)

- Surveyed spatial filtering, temporal reprojection and learned fusion for low-sample-count Monte Carlo rendering. Organized the research around sample reuse, history validation and temporal stability.
- Completed a Chinese translation of the assigned paper on adaptive fusion for real-time Monte Carlo denoising. The thesis will explore depth- and normal-guided filtering under mobile compute and memory-bandwidth constraints.

### 面向移动端的实时渲染图像降噪

**本科毕业设计 · 2026 年 11 月至今**

[研究笔记](../Engineering/Mobile_Rendering_Denoising.md)

- 围绕低采样率 Monte Carlo 渲染调研空间滤波、历史重投影和学习型融合，按样本复用、历史有效性和时序稳定性整理技术路线。
- 完成任务书指定的实时 Monte Carlo 自适应融合降噪论文中文译稿。课题后续拟在移动端算力与带宽约束下，研究利用深度和法线特征的滤波方法。

## Awards and Competitive Programming

- **Gold Medal**, 2025 ICPC Asia Shanghai Regional Contest.
- **Bronze Medal**, 2024 ICPC Asia East Continent Final Contest.
- **Gold Medal**, 2024 ICPC Asia Hangzhou Regional Contest.
- **Silver Medal**, 2023 ICPC Asia Hefei Regional Contest.
- **Bronze Medal**, 2022 Asia-Pacific Informatics Olympiad (APIO), China division, Nanjing on-site contest.
- **Silver Medal**, 2021 ICPC China Shanghai High and Middle School Programming Contest; ranked 39th nationally.
- Captain, HUST ACM Competitive Programming Team, appointed Jun 2025.

- 2025 年 [ICPC 国际大学生程序设计竞赛亚洲区域赛上海站](https://registration.nerc.icpc.global/regionals/finder/Shanghai-2026)：金牌。
- 2024 年[第 49 届 ICPC 国际大学生程序设计竞赛亚洲区域赛（杭州）](https://icpc.pku.edu.cn/docs/20250313164131774748.pdf)：金牌。
- 2024 年 [EC Final](https://registration.nerc.icpc.global/regionals/finder/Xian-2025)：铜牌。
- 2023 年[第 48 届 ICPC 国际大学生程序设计竞赛亚洲区域赛（合肥）](https://icpc.pku.edu.cn/docs/20231012154635175381.pdf)：银牌。
- 2022 年[亚太地区信息学奥林匹克（APIO）中国区南京现场活动](https://www.noi.cn/hjmd/mdgs/2022/2022-06-06/763703.shtml)：铜牌。
- 2021 年[第 1 届 ICPC 青少年程序设计竞赛（中国上海）](https://www.lcez.cn/ztjsshow-23-979-1.html)：银牌，全国第 39 名。
- 2025 年 6 月起担任 HUST ACM 竞赛队队长。

### Selected Competitive-Programming Milestones

- Began studying Olympiad in Informatics in 2017.
- Ranked 2nd in CSP-S1 2020 with 77 points.
- Ranked 1st in a 2021 dynamic-programming and graph-theory training camp.
- Ranked 18th in CSP-S 2021 with 240 points and 18th in NOIP 2021 with 248 points.
- Ranked 24th in SDOI 2022 with 162 points, with an overall ranking of 23rd.
- Scored 151.36 points and ranked 94th in APIO 2022.
- Reached substantial milestones in long-term problem solving, including 500 accepted problems on Luogu and sustained work on advanced data structures such as link-cut trees, suffix automata and weight-balanced trees. See the [competition record](../Others/Luogu.user.main.md).

### 竞赛经历中的代表性节点

- 2017 年开始学习信息学奥赛。
- CSP-S 2020 初赛取得 77 分，排名第 2。
- 2021 年 DP 与图论训练营排名第 1。
- CSP-S 2021 取得 240 分，排名第 18；NOIP 2021 取得 248 分，排名第 18。
- SDOI 2022 取得 162 分，排名第 24，综合排名第 23。
- APIO 2022 取得 151.36 分，排名第 94。
- 长期积累算法题与高级数据结构，洛谷通过题目达到 500 道，并持续研究 Link-Cut Tree、后缀自动机和权重平衡树等主题；详细时间线见[竞赛记录](../Others/Luogu.user.main.md)。

## Technical Skills

### Programming Languages

C, C++, Python, Rust, Shell

### Accelerator and Systems Programming

Ascend C, Triton, OpenMP, Linux, C++ backend development, parallel programming, memory and data-layout optimization

### Machine Learning and Data Processing

PyTorch, scikit-learn, random forests, outlier detection, mixed-type tabular data, Gower distance, precision-at-k evaluation, time-series analysis

### Platforms and Frameworks

Huawei Ascend, Electron, React, MapLibre GL JS, FFmpeg, Unity, Manim. Related technical notes include [operating systems](../System/OS.md), [CUDA](../Cuda.md), [C++14](../Engineering/C++14.md), [attention](../Artificial_Intelegence/Attention.md) and [KV caching](../Artificial_Intelegence/KV_caching.md).

### Areas of Interest and Experience

Algorithms and data structures; competitive programming; machine learning systems; AI infrastructure; inference kernels; backend performance optimization; parallel computation; IO scheduling; tape-storage systems; outlier detection; time-series analysis; geospatial visualization; desktop application development.

- 编程语言：C、C++、Python、Rust、Shell。
- 加速器与系统开发：Ascend C、Triton、OpenMP、Linux、C++ 后端、并行编程、内存与数据布局优化。
- 机器学习与数据处理：PyTorch、scikit-learn、随机森林、异常检测、混合类型表格数据、Gower 距离、precision-at-k 评估、时间序列分析。
- 平台与框架：华为昇腾、Electron、React、MapLibre GL JS、FFmpeg、Unity、Manim。
- 主要方向：算法与数据结构、竞赛编程、机器学习系统、AI 基础设施、推理 kernel、后端性能优化、并行计算、IO 调度、磁带存储系统、异常检测、时间序列分析、地理信息可视化和桌面应用开发。
- 其他技术积累：阅读过 [LLaMA](../Artificial_Intelegence/Llama.md) 等大语言模型的代码，并学习过机器学习的基础理论和 PyTorch 相关实践。

## Interests and Motivation

### Engineering-oriented interests

- Interested in spaceflight and the engineering principles behind rockets and major aerospace missions; enjoys explaining technical mechanisms and following new developments in the field.
- Interested in mechanical engineering, precision instruments, transportation and foundational industrial systems. Has practical experience assembling and upgrading computers, diagnosing hardware problems and helping friends replace components.
- Drawn to engineering work that turns scientific and algorithmic ideas into reliable tools and systems. Interested in combining algorithmic training with physical intuition to work on applied problems.
- Interested in potential applications of computing and algorithms in aerospace, medicine and other fields where reliable engineering can create direct practical value.

### 工程兴趣与个人动机

- 长期关注航天发射以及火箭工作的工程原理，喜欢跟踪重大航天任务，也喜欢跟别人讲解相关技术过程。
- 对机械工程、精密仪器、交通工具和基础工业有持续兴趣。曾长期组装、升级电脑，帮助身边的人排查硬件问题和更换计算机部件。
- 更偏好能够把科学和算法转化为可靠工具、设备与系统的工程工作，希望把算法训练和物理直觉结合起来解决实际问题。
- 对计算技术和算法在航天、医学等领域中的应用保持兴趣，关注技术如何从理论进入真实系统并产生直接价值。

## Online Work and Knowledge Archive

- [Personal website and blog](https://wild-donkey.github.io/)
- [GitHub](https://github.com/Wild-Donkey)
- [Codeforces](https://codeforces.com/profile/BL_HLD)
- [Cnblogs](https://www.cnblogs.com/Wild-Donkey/)
- [Bilibili](https://space.bilibili.com/179337056)

### 个人网站与知识档案

- [个人主页与博客](https://wild-donkey.github.io/)
- [GitHub](https://github.com/Wild-Donkey)
- [Codeforces](https://codeforces.com/profile/BL_HLD)
- [Cnblogs](https://www.cnblogs.com/Wild-Donkey/)
- [哔哩哔哩](https://space.bilibili.com/179337056)

## Languages

- Chinese: native language.
- IELTS, Nov 2026: **Overall 7.0** — Listening 7.5, Reading 8.0, Writing 6.5, Speaking 6.0.

- 中文：母语。
- 雅思（2026 年 11 月）：**总分 7.0**，听力 7.5、阅读 8.0、写作 6.5、口语 6.0。

## Additional Information

- Nationality: Chinese.
- Country of birth: China.
- Current city: Wuhan, Hubei, China.
- Home city: Jinan, Shandong, China.
- NUS alumnus: No.
- Singapore residency status: Foreigner; Singapore pass not applicable.
- GRE: no score recorded.
- GMAT: no score recorded.
- LinkedIn: not recorded.
- Scopus ID: not recorded.

- 国籍：中国；出生国：中国。
- 现居中国湖北武汉，家庭所在地为山东济南。
- 不是 NUS 校友；新加坡身份为外国人，目前没有适用的新加坡准证。
- GRE 和 GMAT 尚无成绩记录。
- LinkedIn 和 Scopus ID 尚未记录。

## Application Documents and Records

The following records are available in the local application materials and should be attached only when required by a specific application:

- University transcript and grading-scale documentation.
- Degree / enrolment-status documentation.
- IELTS score report.
- Standardised-test score report, if applicable.

申请材料中已有或可核对的文件包括：大学成绩单及评分标准材料、在读或学籍证明、雅思成绩单，以及在具体项目要求时提交的标准化考试成绩报告。
