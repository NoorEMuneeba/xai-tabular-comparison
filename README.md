# Explainable Machine Learning on Tabular Data

A comparative evaluation of the faithfulness, stability and agreement of feature-attribution methods (LIME, KernelSHAP, TreeSHAP) and the built-in explanations of an explainable boosting machine (EBM).

**Author:** Noor E Muneeba, M.Sc. Computer Engineering, Istanbul Arel University  
**Course:** YCEN105 Essentials of Data Mining (Dr. Anıl Sezgin, Assistant Professor)  
**Paper:** [PDF](NoorEMuneeba_Final_Paper.pdf)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NoorEMuneeba/xai-tabular-comparison/blob/main/notebooks/XAI_Tabular_Comparison.ipynb)

![Research framework](results/figures/research_framework.svg)

## Research questions

| | Question | Short answer |
|---|---|---|
| RQ1 | How faithful are the explanations? | KernelSHAP scored higher than LIME in 30 of 30 comparisons (25 significant) |
| RQ2 | How stable are they? | Seed-to-seed rank correlation: KernelSHAP 0.967, LIME 0.904 |
| RQ3 | Do the methods agree, and what does feature correlation change? | LIME and KernelSHAP share 64% of the top five features; correlation acts mainly through the trained model |
| RQ4 | Is a glass-box model a real alternative? | EBM had the highest ROC-AUC on Adult Income and no significant loss on the other datasets |

## Key result

When the true formula is explained, SHAP gives no credit to irrelevant features at any correlation level. A trained random forest gives them 5.6% of the credit without correlation and 27.5% at a correlation of 0.9, while its ROC-AUC hardly changes.

![Synthetic results](results/figures/fig5_synthetic.svg)

## Repository structure

```
NoorEMuneeba_Final_Paper.pdf   final paper
notebooks/                     Colab notebook with all experiments
analysis/                      extra tests computed from the saved results
results/                       result tables (CSV and Markdown)
  figures/                     all figures (SVG)
  raw_results.zip              raw per-instance results and full-precision files
```

## How to reproduce

**Google Colab:** open the notebook and choose *Runtime > Run all*. The full run took about 49 minutes on a CPU runtime.

**Local (Python 3.13):**

```bash
pip install -r requirements.txt
jupyter notebook notebooks/XAI_Tabular_Comparison.ipynb
unzip -o results/raw_results.zip -d results
python analysis/extra_tests.py results   # ROC-AUC differences and chance-corrected agreement
```

Datasets are downloaded automatically. The random seed is 42; run times differ between machines.

## Where to find the numbers in the paper

| Paper | File in `results/` |
|---|---|
| Table 2 | `ADDITIONAL_TABLES.md` |
| Tables 3 and 4 | `T2_performance.csv` |
| Table 5 | `T3_cross_validation.csv` |
| Table 6 | `ADDITIONAL_TABLES.md` |
| Table 7 | `T5_grid_search.csv`, `ADDITIONAL_TABLES.md` |
| Table 8 | `T2_performance.csv`, `ADDITIONAL_TABLES.md` |
| Table 9 | `T7_class_level.csv` |
| Table 10 | `T10_agreement.csv`, `ADDITIONAL_TABLES.md` |
| Table 11 | `T17_synthetic.csv`, `T18_synthetic_agreement.csv` |
| Table 12 | `ADDITIONAL_TABLES.md` |
| Table A1 | `T8_faithfulness.csv`, `T13_wilcoxon.csv` |
| Figure 3 | `ADDITIONAL_TABLES.md` |
| Figure 5 | `T9_stability.csv` |

## Data

- [Adult Income](https://www.openml.org/d/1590) (OpenML)
- [German Credit](https://www.openml.org/d/31) (OpenML)
- Breast Cancer Wisconsin (Diagnostic), included in scikit-learn
- Synthetic data, generated in the notebook

## AI use

An AI assistant (Claude, Anthropic) helped to write the code, analyse the results and draft the paper, with the permission of the course instructor.
