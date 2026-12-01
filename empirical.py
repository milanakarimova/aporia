"""Audit split-conformal coverage on real wine-quality scores."""
from pathlib import Path
import hashlib, io, sys
from urllib.request import urlopen
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

URL="https://raw.githubusercontent.com/aniruddhachoudhury/Red-Wine-Quality/master/winequality-red.csv"
SHA="d6a0d9bd24806944818795f22500c46cb6424cbff517aacda36595d3ed9b2daa"

def main():
    raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(URL,timeout=30).read()
    raw=raw.replace(b"\r\n",b"\n").rstrip()+b"\n"
    assert hashlib.sha256(raw).hexdigest()==SHA
    d=pd.read_csv(io.BytesIO(raw)); features=[c for c in d if c!="quality"]
    d=d.drop_duplicates(subset=features)
    x=d[features].to_numpy(); y=d.quality.to_numpy(); a=features.index("alcohol")
    rows=[]
    for seed in range(30):
        xt,xrem,yt,yrem=train_test_split(x,y,test_size=.5,random_state=seed)
        xc,xv,yc,yv=train_test_split(xrem,yrem,test_size=.5,random_state=seed+1000)
        model=make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(xt,yt)
        scores=np.sort(np.abs(yc-model.predict(xc))); error=np.abs(yv-model.predict(xv))
        cutoff=np.median(xt[:,a])
        for nominal in (.8,.9,.95):
            k=int(np.ceil((len(scores)+1)*nominal)); q=scores[k-1] if k<=len(scores) else np.inf
            for name,mask in [("all",np.ones(len(xv),bool)),("low alcohol",xv[:,a]<cutoff),("high alcohol",xv[:,a]>=cutoff)]:
                rows.append((seed,nominal,name,int(mask.sum()),np.mean(error[mask]<=q),2*q))
    df=pd.DataFrame(rows,columns=["seed","nominal","group","n","coverage","width"])
    out=Path(__file__).parent/"empirical_results"; out.mkdir(exist_ok=True)
    df.to_csv(out/"replicates.csv",index=False)
    s=df.groupby(["nominal","group"]).agg(coverage=("coverage","mean"),sd=("coverage","std"),width=("width","mean")); s.to_csv(out/"summary.csv")
    fig,ax=plt.subplots(figsize=(7,4))
    for name,g in s.reset_index().groupby("group"): ax.plot(g.nominal,g.coverage,"o-",label=name)
    ax.plot([.8,.95],[.8,.95],"--",color="black"); ax.set(xlabel="Nominal",ylabel="Observed coverage",title="Wine quality intervals"); ax.legend()
    fig.tight_layout(); fig.savefig(out/"empirical.svg"); plt.close(fig); print(s)

if __name__=="__main__": main()
