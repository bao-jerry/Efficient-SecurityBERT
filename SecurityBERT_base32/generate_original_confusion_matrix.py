"""Render the original paper's confusion matrix in the base-32 notebook format.

The source percentages were OCR-transcribed from Figure 8 of the original
SecurityBERT paper (https://arxiv.org/abs/2306.14263) and manually checked
against the figure. The source CSV preserves the paper's original label order
and values.
This script validates the transcription, maps the abbreviated paper labels to
the notebook labels, reorders both axes, and applies the plotting parameters
used by SecurityBERT_base32.ipynb.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


EXPERIMENT_DIR = Path(__file__).resolve().parent
SOURCE_CSV = (
    EXPERIMENT_DIR
    / "comparison_data"
    / "original_paper_confusion_matrix_ocr.csv"
)
REORDERED_CSV = (
    EXPERIMENT_DIR
    / "comparison_data"
    / "original_paper_confusion_matrix_notebook_order.csv"
)
OUTPUT_PNG = (
    EXPERIMENT_DIR
    / "graph_pngs"
    / "original_paper_confusion_matrix.png"
)

PAPER_LABELS = [
    "Normal",
    "UDP",
    "ICMP",
    "SQL",
    "Pass",
    "TCP",
    "HTTP",
    "Scan",
    "Upload",
    "Back",
    "Port",
    "XSS",
    "Rans",
    "Fing",
    "MITM",
]

PAPER_TO_NOTEBOOK = {
    "Normal": "Normal",
    "UDP": "DDoS_UDP",
    "ICMP": "DDoS_ICMP",
    "SQL": "SQL_injection",
    "Pass": "Password",
    "TCP": "DDoS_TCP",
    "HTTP": "DDoS_HTTP",
    "Scan": "Vulnerability_scanner",
    "Upload": "Uploading",
    "Back": "Backdoor",
    "Port": "Port_Scanning",
    "XSS": "XSS",
    "Rans": "Ransomware",
    "Fing": "Fingerprinting",
    "MITM": "MITM",
}

# This is the exact class_names order recorded in SecurityBERT_base32.ipynb.
NOTEBOOK_LABELS = [
    "Backdoor",
    "DDoS_HTTP",
    "DDoS_ICMP",
    "DDoS_TCP",
    "DDoS_UDP",
    "Fingerprinting",
    "MITM",
    "Normal",
    "Password",
    "Port_Scanning",
    "Ransomware",
    "SQL_injection",
    "Uploading",
    "Vulnerability_scanner",
    "XSS",
]


def load_and_validate_ocr() -> pd.DataFrame:
    matrix = pd.read_csv(SOURCE_CSV, index_col="class")

    if list(matrix.index) != PAPER_LABELS:
        raise ValueError("OCR row labels do not match the original paper order.")
    if list(matrix.columns) != PAPER_LABELS:
        raise ValueError("OCR column labels do not match the original paper order.")
    if matrix.shape != (15, 15):
        raise ValueError(f"Expected a 15x15 matrix, found {matrix.shape}.")
    if matrix.isna().any().any():
        raise ValueError("OCR matrix contains missing values.")
    if not matrix.ge(0).all().all() or not matrix.le(100).all().all():
        raise ValueError("OCR percentages must stay within [0, 100].")

    # Published values are rounded to two decimals; allow one-hundredth drift.
    row_error = (matrix.sum(axis=1) - 100).abs()
    if row_error.max() > 0.011:
        bad_rows = row_error[row_error > 0.011].to_dict()
        raise ValueError(f"OCR row totals failed validation: {bad_rows}")

    return matrix


def reorder_for_notebook(matrix: pd.DataFrame) -> pd.DataFrame:
    renamed = matrix.rename(
        index=PAPER_TO_NOTEBOOK,
        columns=PAPER_TO_NOTEBOOK,
    )

    if set(renamed.index) != set(NOTEBOOK_LABELS):
        raise ValueError("Mapped row labels do not match notebook classes.")
    if set(renamed.columns) != set(NOTEBOOK_LABELS):
        raise ValueError("Mapped column labels do not match notebook classes.")

    return renamed.loc[NOTEBOOK_LABELS, NOTEBOOK_LABELS]


def render(matrix: pd.DataFrame) -> None:
    OUTPUT_PNG.parent.mkdir(parents=True, exist_ok=True)

    # These plotting parameters mirror the notebook's percentage matrix cell.
    fig, ax = plt.subplots(figsize=(14, 12))
    sns.heatmap(
        matrix,
        annot=True,
        fmt=".1f",
        cmap="Blues",
        xticklabels=NOTEBOOK_LABELS,
        yticklabels=NOTEBOOK_LABELS,
        linewidths=0.5,
        ax=ax,
        vmin=0,
        vmax=100,
    )
    ax.set_xlabel("Predicted Labels", fontsize=12)
    ax.set_ylabel("True Labels", fontsize=12)
    ax.set_title(
        "Original Paper Confusion Matrix (in %)",
        fontsize=14,
        fontweight="bold",
    )
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    # Match the notebook output's 100-DPI export scale so the two confusion
    # matrices render at the same size when presented side by side.
    plt.savefig(OUTPUT_PNG, dpi=100, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    original_order = load_and_validate_ocr()
    notebook_order = reorder_for_notebook(original_order)
    notebook_order.to_csv(REORDERED_CSV, float_format="%.2f")
    render(notebook_order)
    print(f"Saved reordered matrix: {REORDERED_CSV}")
    print(f"Saved rendered matrix:  {OUTPUT_PNG}")


if __name__ == "__main__":
    main()
