"""Extra tests computed from the saved raw results (no model is refitted).
1) Paired bootstrap of test-AUC differences: EBM minus each other model.
2) Top-5 agreement between LIME and KernelSHAP, corrected for chance.
"""
import sys, pandas as pd, numpy as np
from sklearn.metrics import roc_auc_score
R = sys.argv[1] if len(sys.argv) > 1 else "results"
p = pd.read_csv(f"{R}/raw_predictions.csv"); rows = []
for ds, g in p.groupby("dataset", sort=False):
    W = g.pivot(index="row", columns="model", values="p"); y = g[g.model == "EBM"].sort_values("row").y.values
    rng = np.random.default_rng(42); idx = [rng.integers(0, len(y), len(y)) for _ in range(2000)]
    for m in ["LR", "RF", "GB", "MLP"]:
        d = [roc_auc_score(y[i], W.EBM.values[i]) - roc_auc_score(y[i], W[m].values[i]) for i in idx]
        rows.append(dict(dataset=ds, comparison=f"EBM - {m}", auc_diff=roc_auc_score(y, W.EBM) - roc_auc_score(y, W[m]),
                         lo=np.percentile(d, 2.5), hi=np.percentile(d, 97.5)))
t = pd.DataFrame(rows); t.to_csv(f"{R}/T19_auc_differences.csv", index=False); print(t.round(4).to_string())
D = {"Adult Income": 12, "German Credit": 20, "Breast Cancer": 30}
a = pd.read_csv(f"{R}/raw_agreement.csv"); a = a[a.pair == "LIME vs KernelSHAP"].groupby("dataset")[["top5", "spearman"]].mean()
a["chance_top5"] = [5 / D[i] for i in a.index]; a["corrected_top5"] = (a.top5 - a.chance_top5) / (1 - a.chance_top5)
a.reset_index().to_csv(f"{R}/T20_chance_corrected_agreement.csv", index=False); print(a.round(3))
