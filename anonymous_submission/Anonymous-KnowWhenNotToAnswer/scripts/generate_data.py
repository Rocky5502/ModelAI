"""Rebuild data/predictions.csv deterministically."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

SEED=27
root=Path(__file__).resolve().parents[1]
X,y=load_digits(return_X_y=True); ids=np.arange(len(y))
X_train,X_temp,y_train,y_temp,id_train,id_temp=train_test_split(X,y,ids,test_size=0.60,stratify=y,random_state=SEED)
X_cal,X_test,y_cal,y_test,id_cal,id_test=train_test_split(X_temp,y_temp,id_temp,test_size=0.50,stratify=y_temp,random_state=SEED)
clf=RandomForestClassifier(n_estimators=80,max_depth=8,min_samples_leaf=2,random_state=SEED,n_jobs=1)
clf.fit(X_train,y_train)
rows=[]
for split,ids_s,yy,pp in [('calibration',id_cal,y_cal,clf.predict_proba(X_cal)),('test',id_test,y_test,clf.predict_proba(X_test))]:
    for sid,yt,pr in zip(ids_s,yy,pp):
        r={'sample_id':int(sid),'split':split,'label':int(yt)}; r.update({f'p{i}':float(pr[i]) for i in range(10)}); rows.append(r)
pd.DataFrame(rows).sort_values(['split','sample_id']).to_csv(root/'data'/'predictions.csv',index=False,float_format='%.10f')
print('wrote',root/'data'/'predictions.csv')
