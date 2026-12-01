"""Repeated coverage audit in a fictional heteroscedastic classroom."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

OUT=Path(__file__).parent/"study_results"

def conformal_quantile(scores, alpha):
    k=int(np.ceil((len(scores)+1)*(1-alpha)))
    return float(np.sort(scores)[k-1]) if k<=len(scores) else np.inf

def main():
    OUT.mkdir(exist_ok=True)
    rows=[]
    for seed in range(100):
        rng=np.random.default_rng(seed)
        x=rng.uniform(size=(1500,1))
        y=10+5*x[:,0]+rng.normal(size=len(x))*(.5+2*x[:,0])
        model=LinearRegression().fit(x[:600],y[:600])
        scores=np.abs(y[600:1000]-model.predict(x[600:1000]))
        error=np.abs(y[1000:]-model.predict(x[1000:]))
        for nominal in (.8,.9,.95):
            q=conformal_quantile(scores,1-nominal)
            for group,mask in [("all",np.ones(500,dtype=bool)),("low x",x[1000:,0]<.5),("high x",x[1000:,0]>=.5)]:
                rows.append((seed,nominal,group,int(mask.sum()),np.mean(error[mask]<=q),2*q))
    df=pd.DataFrame(rows,columns=["seed","nominal","group","n","coverage","width"])
    assert len(df)==900 and df.coverage.between(0,1).all()
    summary=df.groupby(["nominal","group"]).agg(mean_coverage=("coverage","mean"),sd_coverage=("coverage","std"),mean_width=("width","mean"))
    df.to_csv(OUT/"replicates.csv",index=False); summary.to_csv(OUT/"summary.csv")
    fig,ax=plt.subplots(figsize=(7,4))
    for group,g in summary.reset_index().groupby("group"):
        ax.plot(g.nominal,g.mean_coverage,"o-",label=group)
    ax.plot([.8,.95],[.8,.95],"--",color="black",label="Nominal")
    ax.set(xlabel="Nominal marginal coverage",ylabel="Mean empirical coverage",ylim=(.5,1.02))
    ax.legend(); fig.tight_layout(); fig.savefig(OUT/"study.svg"); plt.close(fig)
    print(summary.to_string())

if __name__=="__main__": main()
