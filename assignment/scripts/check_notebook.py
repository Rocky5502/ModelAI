"""Execute a temporary notebook with instructor functions; never modify student files."""
from pathlib import Path
import tempfile
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "student" / "assignment_starter.ipynb"
nb = nbformat.read(source, as_version=4)
old = "import student_code as s"
new = "sys.path.insert(0, str(ROOT/'instructor'))\nimport reference_solution as s"
matches = [cell for cell in nb.cells if cell.cell_type == "code" and old in cell.source]
if len(matches) != 1:
    raise RuntimeError("Expected exactly one student-code import in the notebook.")
matches[0].source = matches[0].source.replace(old, new)
with tempfile.TemporaryDirectory(prefix="modelai-notebook-") as tmp:
    NotebookClient(
        nb, timeout=180, kernel_name="python3",
        resources={"metadata": {"path": str(ROOT)}},
    ).execute()
    nbformat.write(nb, Path(tmp) / "executed.ipynb")
print("PASS: instructor-mode notebook execution; student sources unchanged")
