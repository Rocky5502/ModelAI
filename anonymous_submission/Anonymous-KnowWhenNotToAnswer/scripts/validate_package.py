from pathlib import Path
import subprocess,sys
import numpy as np,pandas as pd
root=Path(__file__).resolve().parents[1]
required=['index.html','student/assignment.html','student/assignment_starter.ipynb','student/student_code.py','instructor/instructor_guide.html','instructor/reference_solution.py','instructor/rubric.md','data/predictions.csv','tests/test_reference.py']
missing=[p for p in required if not (root/p).exists()]
if missing: raise SystemExit('Missing: '+', '.join(missing))
df=pd.read_csv(root/'data'/'predictions.csv'); cols=[f'p{i}' for i in range(10)]
assert set(df['split'])=={'calibration','test'}
assert np.allclose(df[cols].sum(axis=1).to_numpy(),1.0,atol=2e-8)
assert df['label'].between(0,9).all()
res=subprocess.run([sys.executable,'-m','pytest','-q',str(root/'tests'/'test_reference.py')],cwd=root)
if res.returncode: raise SystemExit(res.returncode)
print('PACKAGE VALIDATION PASSED')
