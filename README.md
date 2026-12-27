# Revisiting SecurityBERT with Higher-Base Hash Encoding for Improved Token Efficiency

#### Contributors: [Jerry Bao](https://github.com/bao-jerry), [Zahra Sarayloo](https://github.com/zsarayloo)

This project extends [SecurityBERT](https://arxiv.org/abs/2306.14263), a compact transformer model based on BERT for IoT and industrial IoT intrusion detection. Our implementation achieves near-frontier classification accuracy while delivering major performance and efficiency gains over the original SecurityBERT method: distribution-adjusted accuracy improves from **98.2% to 99.36%**, macro precision from **87% to 95.25%**, and macro recall from **84% to 93.89%** while using **92.85% fewer training samples** and a **74.25% smaller model**.

Our primary technical improvement over the original method is **higher-base hash encoding**, which greatly improves information density within fixed context windows without sacrificing cryptographic guarantees. The complete methodology and analysis are available in the [technical report](main_report.pdf).

[Experiment notebook](code/SecurityBERT.ipynb) · [Evaluation details and figures](code/evaluation_report.md)

## A Brief Recap of SecurityBERT

IoT and industrial IoT networks need to distinguish normal traffic from a wide range of attacks, often on hardware that cannot support large cloud-scale models. Sending raw network-flow features elsewhere for analysis can also introduce privacy and latency concerns, making accurate local detection especially valuable.

SecurityBERT is a privacy-preserving network-traffic classifier built around a compact BERT encoder. Its Privacy-Preserving Fixed-Length Encoding (PPFLE) cryptographically hashes network feature-value pairs, byte-level byte-pair encoding converts the hashes into tokens, and the model classifies each flow as normal traffic or one of 14 attack types without receiving the raw feature values.

At publication, SecurityBERT set a new state of the art for 14-class attack classification on Edge-IIoTset. Its 98.2% accuracy exceeded every traditional machine-learning and deep-learning result in the paper's comparison, including the previous leading CNN-LSTM model at 97.14% and a transformer-based model at 94.55%. In the same comparison, BERT without PPFLE reached only 51.3%, demonstrating that the privacy-preserving encoding pipeline was central to SecurityBERT's performance.

SecurityBERT also combined capabilities that no other method in the paper's survey offered together: language-model-based threat classification from packet-capture data and privacy-preserving training. PPFLE keeps raw network features confidential, allowing classification on untrusted servers. The model achieved this with 11.17 million parameters—roughly one-tenth of BERT Base—while occupying 16.7 MB and averaging 158.2 ms per CPU inference, supporting practical real-time deployment on resource-constrained hardware.

## Our Measured Improvements Over the Original SecurityBERT

The table compares our results with the original SecurityBERT paper's published benchmarks. Our aggregate metrics are weighted according to the original paper's class distribution for fair comparison.

| Metric | Original SecurityBERT | Our implementation | Δ |
|---|---:|---:|---:|
| Overall accuracy | 98.2% | **99.36%** | **+1.16 pp** |
| Weighted-average precision | 98.28% | **99.42%** | **+1.14 pp** |
| Weighted-average F1-score | 0.9816 | **0.9936** | **+0.0120** |
| Macro precision | 87% | **95.25%** | **+8.25 pp** |
| Macro recall | 84% | **93.89%** | **+9.89 pp** |
| Macro F1-score | 0.84 | **0.9420** | **+0.1020** |
| Fingerprinting recall | 0% | **52.0%** | **+52.0 pp** |
| Password recall | 81.4% | **99.5%** | **+18.1 pp** |
| Ransomware recall | 39.8% | **99.2%** | **+59.4 pp** |
| SQL injection recall | 83.2% | **100.0%** | **+16.8 pp** |
| XSS recall | 76.2% | **90.2%** | **+14.0 pp** |
| Training samples | 1,765,482 | **126,240** | **−92.85%** |
| Parameters | 11,174,415 | **1,121,039** | **−89.97%** |
| Model size | 16.7 MB | **4.3 MB** | **−74.25%** |

These gains were achieved with **92.85% fewer training samples**, **89.97% fewer parameters**, and a **74.25% smaller model** than the original SecurityBERT implementation.

## Selected Figures: Confusion matrices

Rows are true traffic classes and columns are predicted classes. Each row is normalized to 100%, so a cell shows how the model distributed its predictions for one true class. Diagonal values are per-class recall; off-diagonal values are misclassifications.

<table>
  <tr>
    <th width="50%">Original SecurityBERT</th>
    <th width="50%">Our implementation</th>
  </tr>
  <tr>
    <td width="50%">
      <a href="code/graph_pngs/original_paper_confusion_matrix.png">
        <img src="code/graph_pngs/original_paper_confusion_matrix.png" alt="Original SecurityBERT row-normalized confusion matrix" width="640">
      </a>
    </td>
    <td width="50%">
      <a href="code/graph_pngs/confusion_matrix.png">
        <img src="code/graph_pngs/confusion_matrix.png" alt="Our implementation's row-normalized confusion matrix" width="640">
      </a>
    </td>
  </tr>
</table>

## Higher-base Hash Encoding

Higher-base hash encoding is a surprisingly simple yet effective technique that we introduced to solve a major information loss problem unaddressed in the original SecurityBERT—In the original pipeline, hexadecimal-encoded samples could exceed BERT's 512-token context window, forcing later network-flow features to be truncated and permanently lost.

Higher-base hash encoding replaces the paper's default encoding base with base-32. Hexadecimal stores four bits per character, while base-32 stores five, compacting the same hashed feature information into a shorter representation prior to tokenization. In particular, Base-32 compacted the longest observed sequence in our training data to 474 tokens, fitting the complete feature representation inside the existing BERT context window without increasing the model size.

Higher-base hash encoding therefore eliminates a major source of information loss and grants the classifier access to every selected network-flow feature. As the primary intentional design change from the original method, it is our preliminary explanation for the major performance and efficiency gains observed over the original model.

## Reproduction

### Dataset

The experiment uses **`ML-EdgeIIoT-dataset.csv`**, one of the CSV files in the Edge-IIoTset dataset. It can be obtained from either:

- [Original Edge-IIoTset release on IEEE DataPort](https://ieee-dataport.org/documents/edge-iiotset-new-comprehensive-realistic-cyber-security-dataset-iot-and-iiot-applications)
- [Updated Edge-IIoTset release on Kaggle](https://www.kaggle.com/datasets/mohamedamineferrag/edgeiiotset-cyber-security-dataset-of-iot-iiot)

Extract the dataset and locate the file named exactly `ML-EdgeIIoT-dataset.csv`; the notebook does not use the other CSV files.

### Google Colab

1. Upload `ML-EdgeIIoT-dataset.csv` to Google Drive. The notebook searches for this filename recursively and uses the first match.
2. Open [`SecurityBERT.ipynb`](code/SecurityBERT.ipynb) in [Google Colab](https://colab.research.google.com/github/bao-jerry/Efficient-SecurityBERT/blob/main/code/SecurityBERT.ipynb).
3. Run the cells in order and grant access to Google Drive when prompted.

The notebook creates `/content/drive/MyDrive/SecurityBERT` and saves the preprocessed data, tokenizer, and model checkpoint there.
