"""Regenerate both prediction tables and the digit image file from scikit-learn."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
ROOT=Path(__file__).resolve().parents[1]
SEED=27

def main(force=False):
    data=ROOT/'data'
    data.mkdir(exist_ok=True)
    paths=[data/'predictions.csv',data/'comparison_predictions.csv',data/'digit_images.npz']
    if all(p.exists() for p in paths) and not force:
        print("Existing prediction and image files retained; use --force to regenerate.")
        return
    if any(p.exists() for p in paths) and not force:
        raise SystemExit("Partial data bundle present; restore missing files or explicitly use --force.")
    d=load_digits()
    X,y=d.data,d.target
    ids=np.arange(len(y))
    train,temp=train_test_split(ids,test_size=.60,stratify=y,random_state=SEED)
    cal,test=train_test_split(temp,test_size=.50,stratify=y[temp],random_state=SEED)
    assert (len(train),len(cal),len(test))==(718,539,540)
    models=[RandomForestClassifier(n_estimators=80,max_depth=8,min_samples_leaf=2,random_state=SEED,n_jobs=1),
            make_pipeline(StandardScaler(),LogisticRegression(C=100,max_iter=2500,random_state=SEED))]
    for model,path in zip(models,paths[:2]):
        model.fit(X[train],y[train])
        rows=[]
        for split,subset in [('calibration',cal),('test',test)]:
            for sid,pr in zip(subset,model.predict_proba(X[subset])):
                row={'sample_id':int(sid),'split':split,'label':int(y[sid])}
                row.update({f'p{i}':float(pr[i]) for i in range(10)})
                rows.append(row)
        pd.DataFrame(rows).sort_values(['split','sample_id']).to_csv(path,index=False,float_format='%.10f')
        print('wrote',path)
    np.savez_compressed(paths[2],images=d.images,targets=y)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--force',action='store_true',help='explicitly overwrite existing data')
    main(p.parse_args().force)
