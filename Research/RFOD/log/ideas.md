# Ideas

## Refactor RFOD

### Temporal Embedding

Such as sampling samples by time. Like a decision tree was trained on features with some specific timestamps.

Another approach is to split the decision tree by a temporal dimension. Like split with the sample with timestamp in the range of (0, 10) for the top layers and split with the timestamp of (10, 20) for the bottom layers.

### Sliding Window

As we can curve the function in some neighborhood, we lack the ability to capture the global context with Taylor expansion. This is because in real world data, cumulative error is unignorable.

After calculating anomaly scores of each sliding windows, we can follow up every samples' scores and detect when it rises significantly.

### Source Set

RFOD predict a feature with the other features. But as more and more features are included, and the need of predict the entire record with former records, we can preserve a subset of feature "source set" for every feature, to predict the feature with the its source set.

### Multioutput

https://scikit-learn.org/stable/api/sklearn.multioutput.html

Not multiclass

https://scikit-learn.org/stable/modules/multiclass.html

## Predict Next

We can use the values from the former records to predict the next records.

### RFOD Feature weighting

ndcg for feature importance

Shapley value: complexity 2^n.

leave-one-feature-out: pruning after training. (Validation set)

[k frequent items](https://dl.acm.org/doi/pdf/10.1145/3588685): performs scalable clustering over highdimensional, sparse data.

All supervised.

---
## Edge Device

### How to Plug and Play

Smart Edge Gateway Devices for Industrial Equipment (PDF).

### Linking TS Agent & TSG Assistant

Formerly TS Agent use the recommendation from LLMs for model selection, and our job is to replace LLMs to TSG Assistant.

TSG Assistant ->(ChosenModel)-> TS Agent

- SigMMDLoss
Deleted in loss.py but still imported

- execute()
argument tree_record=None, then tree_record.add_ministep
return execution_log, None, then unpack execution_log, diff = execute(Action(...))

plan == None, and don't knowing why

--agent-type TSAgent

[TSG assistant]()
