# Base-32 Evaluation Report

This report inventories all graphs, figures, and tables generated after the `## 3. Evaluation & Visualizations` header in [SecurityBERT_base32.ipynb](SecurityBERT_base32.ipynb). The PNG files were extracted from the notebook's saved outputs, so they represent the recorded base-32 experiment without rerunning it.

Unless explicitly identified as support-adjusted, the metrics below use the notebook's native 31,560-sample test distribution.

## Evaluation inventory

| Notebook section | Artifact | Type | Asset or location |
|---|---|---|---|
| Final evaluation | Test loss and accuracy | Summary | [Final evaluation](#final-evaluation) |
| 3a. Epoch Training & Test Loss / Accuracy | Training and test curves | Figure | [loss_accuracy_curves.png](graph_pngs/loss_accuracy_curves.png) |
| 3b. Classification Report | Per-class and aggregate metrics | Table | [Classification report](#classification-report) |
| 3c. Confusion Matrix | Row-normalized confusion matrix | Figure | [confusion_matrix.png](graph_pngs/confusion_matrix.png) |
| 3c. Confusion Matrix | Raw-count confusion matrix | Figure | [confusion_matrix_counts.png](graph_pngs/confusion_matrix_counts.png) |
| 3d. ROC AUC Curves | One-vs-rest ROC curves | Figure | [roc_curves.png](graph_pngs/roc_curves.png) |
| 3d. ROC AUC Curves | Per-class ROC AUC scores | Table | [ROC AUC scores](#roc-auc-scores) |
| 3e. Per-Class Metrics Bar Chart | Precision, recall, and F1 by class | Figure | [per_class_metrics.png](graph_pngs/per_class_metrics.png) |
| 3f. Final Results Summary | Accuracy, F1, and model size | Summary | [Final results summary](#final-results-summary) |

## Final evaluation

| Metric | Recorded value |
|---|---:|
| Test loss | 0.0790 |
| Test accuracy | 0.9686 (96.86%) |

## Training and test loss/accuracy

The left panel shows training and test loss across four epochs. The right panel shows training and test accuracy over the same period.

![Training and test loss and accuracy](graph_pngs/loss_accuracy_curves.png)

## Classification report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Backdoor | 0.9902 | 0.8936 | 0.9394 | 2,039 |
| DDoS_HTTP | 0.9090 | 0.9465 | 0.9274 | 2,112 |
| DDoS_ICMP | 0.9915 | 0.9993 | 0.9954 | 2,818 |
| DDoS_TCP | 1.0000 | 1.0000 | 1.0000 | 2,049 |
| DDoS_UDP | 0.9997 | 0.9997 | 0.9997 | 2,900 |
| Fingerprinting | 0.9720 | 0.5200 | 0.6775 | 200 |
| MITM | 1.0000 | 1.0000 | 1.0000 | 243 |
| Normal | 1.0000 | 1.0000 | 1.0000 | 4,860 |
| Password | 0.8562 | 0.9955 | 0.9206 | 1,998 |
| Port_Scanning | 0.9659 | 1.0000 | 0.9827 | 2,014 |
| Ransomware | 0.9090 | 0.9918 | 0.9486 | 2,185 |
| SQL_injection | 0.9995 | 0.9995 | 0.9995 | 2,062 |
| Uploading | 0.9948 | 0.8379 | 0.9096 | 2,054 |
| Vulnerability_scanner | 0.9995 | 0.9980 | 0.9988 | 2,015 |
| XSS | 0.9413 | 0.9015 | 0.9210 | 2,011 |
| **Macro average** | **0.9686** | **0.9389** | **0.9480** | **31,560** |
| **Weighted average** | **0.9706** | **0.9686** | **0.9680** | **31,560** |
| **Accuracy** |  |  | **0.9686** | **31,560** |

## Confusion matrix (percent)

This row-normalized matrix shows the percentage distribution of predictions within each true class. Each row sums to approximately 100%.

![Row-normalized confusion matrix](graph_pngs/confusion_matrix.png)

## Confusion matrix (raw counts)

This matrix presents the underlying test-set prediction counts before row normalization.

![Raw-count confusion matrix](graph_pngs/confusion_matrix_counts.png)

## ROC curves

The receiver operating characteristic plot shows one-vs-rest performance for all 15 classes.

![Per-class ROC curves](graph_pngs/roc_curves.png)

## ROC AUC scores

| Class | ROC AUC |
|---|---:|
| DDoS_TCP | 1.000000 |
| MITM | 1.000000 |
| Normal | 1.000000 |
| DDoS_UDP | 1.000000 |
| Vulnerability_scanner | 1.000000 |
| SQL_injection | 0.999993 |
| Port_Scanning | 0.999893 |
| DDoS_ICMP | 0.999869 |
| Ransomware | 0.999279 |
| Backdoor | 0.999230 |
| Uploading | 0.998374 |
| Password | 0.998333 |
| DDoS_HTTP | 0.998211 |
| XSS | 0.998144 |
| Fingerprinting | 0.993252 |

## Per-class precision, recall, and F1-score

This grouped bar chart compares precision, recall, and F1-score across all 15 classes.

![Per-class precision, recall, and F1-score](graph_pngs/per_class_metrics.png)

## Final results summary

| Metric | Recorded value |
|---|---:|
| Overall accuracy | 0.9686 (96.86%) |
| Macro F1-score | 0.9480 |
| Weighted-average F1-score | 0.9680 |
| Model parameters | 1,121,039 |
| Model size | 4.3 MB |

## Comparison adjusted to the original paper's support distribution

The notebook's native aggregate metrics reflect its 31,560-sample test distribution, whereas the original paper reports results over a substantially different 441,371-sample class distribution. Comparing the two sets of aggregate metrics directly would therefore mix model performance with differences in class prevalence.

### Adjustment method

The adjustment uses the base-32 experiment's raw confusion matrix rather than weighting already-aggregated scores:

1. Each true-class row is converted into conditional prediction rates.
2. Each row is rescaled to that class's support in the original paper.
3. Precision, recall, F1, and accuracy are recomputed from the resulting estimated confusion matrix.

In notation, each confusion-matrix row is rescaled as

```text
adjusted_count[class, prediction]
    = observed_count[class, prediction]
    × original_support[class]
    ÷ experiment_support[class]
```

This estimates how the base-32 model would score under the original class distribution, assuming its conditional error pattern within each true class remains stable. It is a distribution-adjusted estimate, not an evaluation on the original paper's exact test samples.

### Comparable aggregate metrics

The original-paper column uses the accuracy and macro values reported in Table VI. Its weighted-average precision and weighted-average F1-score are reconstructed from the displayed per-class metrics and supports because the published weighted-average row is rounded to two decimal places.

| Metric | Base-32 native | Base-32 adjusted | Original paper | Adjusted comparison |
|---|---:|---:|---:|---:|
| Accuracy | 96.86% | **99.36%** | 98.20% | **+1.16 pp** |
| Weighted-average precision | 97.06% | **99.42%** | ≈98.28% | **≈ +1.14 pp** |
| Weighted-average F1-score | 0.9680 | **0.9936** | ≈0.9816 | **≈ +0.0120** |
| Macro precision | 96.86% | **95.25%** | 87% | **≈ +8.25 pp** |
| Macro recall | 93.89% | **93.89%** | 84% | **≈ +9.89 pp** |
| Macro F1-score | 0.9480 | **0.9420** | 0.84 | **≈ +0.1020** |

Macro recall is unchanged because rescaling a true-class row does not alter that class's recall. Precision and F1 are recomputed because changing class prevalence changes the false-positive composition for each predicted class.

### Metrics intentionally not adjusted

- **Test loss:** The saved aggregate loss cannot be transferred to another support distribution without per-class or per-sample loss values.
- **Training curves:** These describe the actual optimization run and should not be rewritten as counterfactual values.
- **ROC AUC:** The original comparison table does not provide a matching weighted ROC AUC, and support-adjusting it would require a clearly specified multiclass aggregation without producing a useful like-for-like comparison.
- **Row-normalized confusion matrix:** Its rows already represent conditional prediction rates and therefore do not change when only class supports are rescaled.
