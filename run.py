"""Illustrate prediction intervals for a synthetic classroom example."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

def main():
    rng=np.random.default_rng(21)
    x=rng.uniform(0,1,(1200,1))
    y=10+5*x[:,0]+rng.normal(size=len(x))
    model=LinearRegression().fit(x[:600],y[:600])
    residual=np.abs(y[600:900]-model.predict(x[600:900]))
    pred=model.predict(x[900:])
    rows=[]
    for alpha in [.2,.1,.05]:
        k=int(np.ceil((len(residual)+1)*(1-alpha)))
        q=np.sort(residual)[k-1] if k<=len(residual) else np.inf
        coverage=np.mean(np.abs(y[900:]-pred)<=q)
        rows.append((1-alpha,coverage,2*q))
    df=pd.DataFrame(rows,columns=["nominal","empirical_coverage","interval_width"])
    assert df.empirical_coverage.between(0,1).all()
    assert np.all(np.diff(df.interval_width)>=0)
    out=Path(__file__).parent/"results"; out.mkdir(exist_ok=True)
    df.to_csv(out/"metrics.csv",index=False)
    fig,ax=plt.subplots(); ax.plot(df.nominal,df.empirical_coverage,"o-",label="Observed")
    ax.plot([.75,1],[.75,1],"--",label="Ideal"); ax.set(xlabel="Nominal coverage",ylabel="Test coverage",title="Split conformal illustration")
    ax.legend(); fig.tight_layout(); fig.savefig(out/"summary.svg"); plt.close(fig)
    print(df.to_string(index=False))

if __name__=="__main__": main()
