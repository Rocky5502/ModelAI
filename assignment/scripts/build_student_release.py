"""Build a student-only ZIP without instructor materials or solutions."""
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parents[1]
for name in ['predictions.csv','comparison_predictions.csv','digit_images.npz']:
    if not (ROOT/'data'/name).is_file(): raise SystemExit('Run scripts/prepare_data.py first.')
out=ROOT.parent/'student_release.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for folder in ['student','data','extensions']:
        for fp in sorted((ROOT/folder).rglob('*')):
            if fp.is_file() and '__pycache__' not in fp.parts and '.ipynb_checkpoints' not in fp.parts and fp.suffix!='.pyc':
                z.write(fp,fp.relative_to(ROOT))
    for name in ['requirements.txt','tests/test_student.py','LICENSE_NOTES.md','REFERENCES.md']:
        z.write(ROOT/name,name)
    z.write(ROOT.parent/'LICENSE','LICENSE')
    z.writestr('README.md','Install requirements.txt, open student/assignment.md and student/assignment_starter.ipynb, implement student/student_code.py, then run python -m pytest -q tests/test_student.py. Data are included.\n')
print('built',out)
