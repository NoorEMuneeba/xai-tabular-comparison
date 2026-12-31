# Additional result tables

Rounded to four decimals. The full-precision files are in `raw_results.zip`.

## Datasets (Table 2)

| dataset | instances_raw | instances_used | features | numeric | categorical | missing_values | duplicate_rows | positive_rate | train | test | mean_abs_corr | share_corr_above_0_7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Adult Income | 48842 | 10000 | 12 | 5 | 7 | 6465 | 6374 | 0.2393 | 8000 | 2000 | 0.0933 | 0.0000 |
| German Credit | 1000 | 1000 | 20 | 7 | 13 | 0 | 0 | 0.3000 | 800 | 200 | 0.0794 | 0.0000 |
| Breast Cancer | 569 | 569 | 30 | 30 | 0 | 0 | 0 | 0.3726 | 455 | 114 | 0.4238 | 0.1701 |

## Effect of standardisation (Table 6)

| dataset | model | standardised | cv_auc | cv_sd |
|---|---|---|---|---|
| Adult Income | LR | True | 0.8979 | 0.0066 |
| Adult Income | LR | False | 0.8970 | 0.0065 |
| Adult Income | RF | True | 0.9044 | 0.0060 |
| Adult Income | RF | False | 0.9044 | 0.0060 |
| Adult Income | GB | True | 0.9132 | 0.0074 |
| Adult Income | GB | False | 0.9132 | 0.0074 |
| Adult Income | MLP | True | 0.9023 | 0.0067 |
| Adult Income | MLP | False | 0.8853 | 0.0117 |
| German Credit | LR | True | 0.7838 | 0.0561 |
| German Credit | LR | False | 0.7840 | 0.0544 |
| German Credit | RF | True | 0.7867 | 0.0440 |
| German Credit | RF | False | 0.7864 | 0.0440 |
| German Credit | GB | True | 0.7849 | 0.0330 |
| German Credit | GB | False | 0.7847 | 0.0329 |
| German Credit | MLP | True | 0.7607 | 0.0516 |
| German Credit | MLP | False | 0.4933 | 0.0771 |
| Breast Cancer | LR | True | 0.9958 | 0.0052 |
| Breast Cancer | LR | False | 0.9926 | 0.0062 |
| Breast Cancer | RF | True | 0.9890 | 0.0076 |
| Breast Cancer | RF | False | 0.9890 | 0.0076 |
| Breast Cancer | GB | True | 0.9932 | 0.0060 |
| Breast Cancer | GB | False | 0.9932 | 0.0060 |
| Breast Cancer | MLP | True | 0.9820 | 0.0171 |
| Breast Cancer | MLP | False | 0.9117 | 0.0336 |

## Grid search range (Table 7)

| dataset | model | min | max | range |
|---|---|---|---|---|
| Adult Income | EBM | 0.9144 | 0.9150 | 0.0006 |
| Adult Income | GB | 0.9001 | 0.9116 | 0.0115 |
| Adult Income | LR | 0.8936 | 0.8979 | 0.0043 |
| Adult Income | MLP | 0.8972 | 0.9023 | 0.0051 |
| Adult Income | RF | 0.8870 | 0.9063 | 0.0194 |
| Breast Cancer | EBM | 0.9971 | 0.9974 | 0.0003 |
| Breast Cancer | GB | 0.9879 | 0.9932 | 0.0053 |
| Breast Cancer | LR | 0.9911 | 0.9958 | 0.0046 |
| Breast Cancer | MLP | 0.9746 | 0.9820 | 0.0074 |
| Breast Cancer | RF | 0.9874 | 0.9890 | 0.0015 |
| German Credit | EBM | 0.7822 | 0.7848 | 0.0026 |
| German Credit | GB | 0.7675 | 0.7773 | 0.0098 |
| German Credit | LR | 0.7603 | 0.7838 | 0.0235 |
| German Credit | MLP | 0.7563 | 0.7607 | 0.0044 |
| German Credit | RF | 0.7767 | 0.7885 | 0.0118 |

## Time per explanation (Table 8)

| dataset | model | method | ms_per_explanation |
|---|---|---|---|
| Adult Income | LR | LIME | 29.1915 |
| Adult Income | LR | KernelSHAP | 259.6921 |
| Adult Income | RF | LIME | 103.2116 |
| Adult Income | RF | KernelSHAP | 553.6843 |
| Adult Income | RF | TreeSHAP | 20.3975 |
| Adult Income | GB | LIME | 37.4541 |
| Adult Income | GB | KernelSHAP | 266.2173 |
| Adult Income | GB | TreeSHAP | 2.5465 |
| Adult Income | MLP | LIME | 85.3154 |
| Adult Income | MLP | KernelSHAP | 392.9532 |
| Adult Income | EBM | LIME | 25.1104 |
| Adult Income | EBM | KernelSHAP | 93.5397 |
| Adult Income | EBM | EBM native | 0.0154 |
| German Credit | LR | LIME | 73.9301 |
| German Credit | LR | KernelSHAP | 271.8762 |
| German Credit | RF | LIME | 183.3177 |
| German Credit | RF | KernelSHAP | 516.1523 |
| German Credit | RF | TreeSHAP | 13.7545 |
| German Credit | GB | LIME | 79.5549 |
| German Credit | GB | KernelSHAP | 331.0012 |
| German Credit | GB | TreeSHAP | 3.0582 |
| German Credit | MLP | LIME | 114.0882 |
| German Credit | MLP | KernelSHAP | 384.0225 |
| German Credit | EBM | LIME | 80.7027 |
| German Credit | EBM | KernelSHAP | 110.5806 |
| German Credit | EBM | EBM native | 0.0209 |
| Breast Cancer | LR | LIME | 186.2317 |
| Breast Cancer | LR | KernelSHAP | 136.0383 |
| Breast Cancer | RF | LIME | 177.4707 |
| Breast Cancer | RF | KernelSHAP | 425.2070 |
| Breast Cancer | RF | TreeSHAP | 8.4033 |
| Breast Cancer | GB | LIME | 145.3446 |
| Breast Cancer | GB | KernelSHAP | 304.9722 |
| Breast Cancer | GB | TreeSHAP | 1.8056 |
| Breast Cancer | MLP | LIME | 134.4654 |
| Breast Cancer | MLP | KernelSHAP | 273.5400 |
| Breast Cancer | EBM | LIME | 190.4774 |
| Breast Cancer | EBM | KernelSHAP | 190.1366 |
| Breast Cancer | EBM | EBM native | 0.0314 |

## Faithfulness for correct and wrong predictions (Section 4.6)

| dataset | scheme | correct | pgi | n |
|---|---|---|---|---|
| Adult Income | conditional | False | 0.1449 | 76 |
| Adult Income | conditional | True | 0.1501 | 444 |
| Adult Income | marginal | False | 0.1731 | 76 |
| Adult Income | marginal | True | 0.1807 | 444 |
| Breast Cancer | conditional | False | 0.2302 | 8 |
| Breast Cancer | conditional | True | 0.0283 | 512 |
| Breast Cancer | marginal | False | 0.2604 | 8 |
| Breast Cancer | marginal | True | 0.1570 | 512 |
| German Credit | conditional | False | 0.1708 | 125 |
| German Credit | conditional | True | 0.1470 | 395 |
| German Credit | marginal | False | 0.1842 | 125 |
| German Credit | marginal | True | 0.1599 | 395 |

## Agreement for correct and wrong predictions (Section 4.6)

| dataset | correct | top5 | spearman | n |
|---|---|---|---|---|
| Adult Income | False | 0.7385 | 0.6892 | 65 |
| Adult Income | True | 0.7269 | 0.6559 | 375 |
| Breast Cancer | False | 0.6286 | 0.6008 | 7 |
| Breast Cancer | True | 0.7455 | 0.7634 | 433 |
| German Credit | False | 0.6981 | 0.7896 | 106 |
| German Credit | True | 0.7036 | 0.7941 | 334 |

## Explainer settings (Figure 3)

| method | parameter | value | ms_per_explanation | spearman_to_treeshap | rmse_to_treeshap | seed_spearman | seed_top5 |
|---|---|---|---|---|---|---|---|
| KernelSHAP | nsamples | 100.0000 | 64.5268 | 0.9006 | 0.0073 | 0.8481 | 0.8667 |
| KernelSHAP | nsamples | 250.0000 | 90.1746 | 0.9602 | 0.0048 | 0.9403 | 0.9733 |
| KernelSHAP | nsamples | 500.0000 | 113.1435 | 0.9697 | 0.0047 | 0.9612 | 0.9600 |
| KernelSHAP | nsamples | 1000.0000 | 133.1738 | 0.9766 | 0.0047 | 0.9736 | 0.9600 |
| KernelSHAP | nsamples | 2000.0000 | 320.1014 | 0.9801 | 0.0045 | 0.9829 | 1.0000 |
| KernelSHAP | nsamples | 4000.0000 | 662.2965 | 0.9883 | 0.0044 | 0.9906 | 0.9867 |
| LIME | num_samples | 500.0000 | 24.8430 | 0.5612 |  | 0.6585 | 0.6800 |
| LIME | num_samples | 1000.0000 | 23.4129 | 0.6364 |  | 0.7727 | 0.8133 |
| LIME | num_samples | 5000.0000 | 77.6469 | 0.7193 |  | 0.9049 | 0.9467 |
| LIME | num_samples | 10000.0000 | 138.0670 | 0.7337 |  | 0.9381 | 0.9733 |
| LIME | kernel_width | 0.8390 | 77.5754 | 0.7337 |  | 0.8160 | 0.7867 |
| LIME | kernel_width | 1.6770 | 184.0065 | 0.7304 |  | 0.9070 | 0.9467 |
| LIME | kernel_width | 3.3540 | 100.0414 | 0.7193 |  | 0.9049 | 0.9467 |
| LIME | kernel_width | 6.7080 | 78.2790 | 0.7219 |  | 0.9039 | 0.9467 |

## ROC-AUC differences of the EBM (Table 12)

| dataset | comparison | auc_diff | lo | hi |
|---|---|---|---|---|
| Adult Income | EBM - LR | 0.0217 | 0.0152 | 0.0283 |
| Adult Income | EBM - RF | 0.0133 | 0.0079 | 0.0185 |
| Adult Income | EBM - GB | 0.0028 | -0.0003 | 0.0061 |
| Adult Income | EBM - MLP | 0.0157 | 0.0094 | 0.0224 |
| German Credit | EBM - LR | -0.0167 | -0.0413 | 0.0083 |
| German Credit | EBM - RF | 0.0038 | -0.0325 | 0.0398 |
| German Credit | EBM - GB | 0.0075 | -0.0297 | 0.0437 |
| German Credit | EBM - MLP | -0.0051 | -0.0367 | 0.0257 |
| Breast Cancer | EBM - LR | -0.0040 | -0.0137 | 0.0014 |
| Breast Cancer | EBM - RF | -0.0008 | -0.0114 | 0.0078 |
| Breast Cancer | EBM - GB | -0.0013 | -0.0074 | 0.0023 |
| Breast Cancer | EBM - MLP | -0.0040 | -0.0182 | 0.0051 |

## Chance-corrected agreement, LIME vs KernelSHAP (Section 4.9)

| dataset | top5 | spearman | chance_top5 | corrected_top5 |
|---|---|---|---|---|
| Adult Income | 0.6570 | 0.5542 | 0.4167 | 0.4120 |
| Breast Cancer | 0.6730 | 0.7064 | 0.1667 | 0.6076 |
| German Credit | 0.5980 | 0.7180 | 0.2500 | 0.4640 |

## Additivity check of the SHAP values

| dataset | model | method | max_additivity_error |
|---|---|---|---|
| Adult Income | LR | KernelSHAP | 1.3e-16 |
| Adult Income | RF | KernelSHAP | 1.1e-16 |
| Adult Income | RF | TreeSHAP | 1.3e-08 |
| Adult Income | GB | KernelSHAP | 1.1e-16 |
| Adult Income | GB | TreeSHAP | 5.3e-09 |
| Adult Income | MLP | KernelSHAP | 1.1e-16 |
| Adult Income | EBM | KernelSHAP | 1.1e-16 |
| German Credit | LR | KernelSHAP | 2.2e-16 |
| German Credit | RF | KernelSHAP | 1.4e-16 |
| German Credit | RF | TreeSHAP | 6.2e-09 |
| German Credit | GB | KernelSHAP | 1.1e-16 |
| German Credit | GB | TreeSHAP | 4.9e-09 |
| German Credit | MLP | KernelSHAP | 2.2e-16 |
| German Credit | EBM | KernelSHAP | 1.1e-16 |
| Breast Cancer | LR | KernelSHAP | 2.2e-16 |
| Breast Cancer | RF | KernelSHAP | 2.2e-16 |
| Breast Cancer | RF | TreeSHAP | 1.1e-08 |
| Breast Cancer | GB | KernelSHAP | 2.2e-16 |
| Breast Cancer | GB | TreeSHAP | 4.3e-09 |
| Breast Cancer | MLP | KernelSHAP | 2.2e-16 |
| Breast Cancer | EBM | KernelSHAP | 2.2e-16 |

## Config

```json
{
  "SEED": 42,
  "ADULT_N": 10000,
  "N_BG": 50,
  "N_EXPLAIN": 40,
  "N_STAB": 15,
  "N_NOISE": 3,
  "N_SEEDS": 3,
  "NOISE_SD": 0.05,
  "TOP_K": 5,
  "N_DRAWS": 25,
  "SYN_RHOS": [
    0.0,
    0.3,
    0.6,
    0.9
  ],
  "SYN_REPS": 3,
  "SYN_EXPLAIN": 30,
  "runtime_min": 48.77153658866882
}
```

## Environment

```json
{
  "python": "3.13.18",
  "platform": "Linux-6.6.159+-x86_64-with-glibc2.39",
  "cpu_count": 2,
  "numpy": "2.4.6",
  "pandas": "2.2.3",
  "scipy": "1.16.3",
  "scikit-learn": "1.6.1",
  "shap": "0.54.1",
  "lime": "0.2.0.1",
  "interpret-core": "0.7.8",
  "matplotlib": "3.10.0",
  "cpu": "Intel(R) Xeon(R) CPU @ 2.20GHz",
  "ram_gb": 13.6
}
```
