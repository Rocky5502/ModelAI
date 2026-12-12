"""Run structural and instructor reference checks. Starter TODOs are not executed."""
from pathlib import Path
import subprocess,sys,json
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
for rel in ['student/assignment.md','student/assignment_starter.ipynb','student/student_code.py','instructor/guide.md','instructor/rubric.md','instructor/reference_solution.py','data/predictions.csv','data/comparison_predictions.csv','data/digit_images.npz','data/DATA_PROVENANCE.md']:
    if not (ROOT/rel).is_file(): raise SystemExit(f'Missing {rel}; see README')
nb=json.loads((ROOT/'student/assignment_starter.ipynb').read_text())
assert nb['nbformat']==4 and len(nb['cells'])>=26
a=pd.read_csv(ROOT/'data/predictions.csv')
b=pd.read_csv(ROOT/'data/comparison_predictions.csv')
assert a[['sample_id','split','label']].equals(b[['sample_id','split','label']])
assert not a.sample_id.duplicated().any()
assert a.split.value_counts().to_dict()=={'test':540,'calibration':539}
for d in [a,b]:
    p=d[[f'p{i}' for i in range(10)]].to_numpy()
    assert np.isfinite(p).all() and (p>=0).all() and np.allclose(p.sum(1),1)
subprocess.run([sys.executable,'-m','pytest','-q','tests/test_reference.py'],cwd=ROOT,check=True)
print('PASS: notebook, data integrity, split isolation and reference tests')
