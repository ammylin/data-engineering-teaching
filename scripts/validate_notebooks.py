from pathlib import Path
import nbformat

root = Path(__file__).resolve().parents[1]
paths = list(root.rglob("*.ipynb"))
for path in paths:
    if ".venv" not in path.parts:
        nbformat.validate(nbformat.read(path, as_version=4))
print(f"Validated notebook schemas: {len(paths)} notebooks.")
