"""Audit signed coverage cancellation using already evaluated holdouts."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).parent

def main():
    rows=[]
    for dataset,path in [("synthetic","study_results/replicates.csv"),("wine","empirical_results/replicates.csv")]:
        df=pd.read_csv(ROOT/path)
        for (seed,nominal),g in df.groupby(["seed","nominal"]):
            overall=g[g.group=="all"].iloc[0]; sub=g[g.group!="all"]
            assert len(sub)==2 and sub.n.sum()==overall.n
            weights=sub.n.to_numpy()/overall.n
            signed=sub.coverage.to_numpy()-nominal
            pooled=abs(overall.coverage-nominal)
            group_error=np.dot(weights,abs(signed))
            assert np.isclose(np.dot(weights,signed),overall.coverage-nominal)
            cancellation=group_error-pooled
            assert cancellation>=-1e-10
            rows.append((dataset,seed,nominal,pooled,group_error,max(0.,cancellation)))
    df=pd.DataFrame(rows,columns=["dataset","seed","nominal","pooled_abs_gap","weighted_abs_group_gap","cancellation"])
    assert len(df)==390
    out=ROOT/"audit_results"; out.mkdir(exist_ok=True)
    df.to_csv(out/"replicates.csv",index=False)
    s=df.groupby(["dataset","nominal"])[["pooled_abs_gap","weighted_abs_group_gap","cancellation"]].mean()
    s.to_csv(out/"summary.csv")
    fig,axs=plt.subplots(1,2,figsize=(10,4),sharey=True)
    for ax,(label,g) in zip(axs,s.reset_index().groupby("dataset")):
        g.set_index("nominal")[["pooled_abs_gap","weighted_abs_group_gap"]].plot.bar(ax=ax)
        ax.set(title=label,ylabel="Mean absolute coverage gap")
    fig.tight_layout(); fig.savefig(out/"audit.svg"); plt.close(fig); print(s)

if __name__=="__main__": main()
