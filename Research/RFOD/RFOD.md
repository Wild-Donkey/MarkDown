# RFOD：面向混合类型表格数据的异常检测

RFOD 用随机森林逐列重建表格，从观测值与预测值之间的偏差识别异常记录，并定位可疑字段。论文发表于 ICDE 2026。在 15 个公开表格数据集上，RFOD 的 AUROC 平均排名为 **1.80**。

项目包括评分方法、Python 性能优化、数据集实验、C++ 随机森林原型，以及 CS5344 助教工作中的 RFOD baseline。C++ 原型在 2025 年 4–5 月已开始开发，NUS 访学实习在 7–9 月。合同从 7 月 1 日起，7 月 7 日实际赴校。

- [实现与评分](Implementation.md)
- [基准实验](Benchmarks.md)
- [应用实验](Dataset_Experiments.md)
- [Python RFOD 性能优化](Performance.md)
- [C++ 随机森林](Random_Forest_CPP.md)
- [CS5344 助教与 RFOD baseline](CS5344.md)
- [公开预印本中文译文](Paper_Translation.md) · [论文 DOI](https://doi.org/10.1109/ICDE65706.2026.00165) · [论文代码](https://github.com/YihaoAng/RFOD)
- [原始记录](log/)
