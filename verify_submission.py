"""Read-only standard-library replay of the finite-ring witness package."""
import importlib.util
import json
from pathlib import Path
import re
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_tables", ROOT / "check_tables.py")
tables = importlib.util.module_from_spec(spec)
sys.modules["check_tables"] = tables
spec.loader.exec_module(tables)
rows = tables.check()
if len(rows) != 14:
    raise ValueError("The complete fourteen-witness family is required")

appendix = []
current = None
for line in (ROOT / "cycles.txt").read_text().splitlines():
    header = re.fullmatch(r"\s*(\w+-\d+-\d+)\s*/\s*([12])\s*", line)
    if header:
        current = (header[1], int(header[2]), [])
        appendix.append(current)
    elif line.strip():
        if current is None:
            raise ValueError("Witness values before an appendix heading")
        current[2].extend(int(value) for value in line.split())
if appendix != rows:
    raise ValueError("Printed witness appendix differs from reconstructed tables")

source = (ROOT / "DaisyTables.lean").read_text()
if source != (ROOT / "TablesProof" / "DaisyTables.lean").read_text():
    raise ValueError("Standalone Lean witness source differs")
definitions = {
    name: json.loads(values)
    for name, values in re.findall(r"def ([APQ]\d+) : List Nat := (\[[^\n]*\])", source)
}
for index, (tag, mark, cycle) in enumerate(rows, 1):
    suffix = f"{index:02}"
    if definitions["A" + suffix] != cycle:
        raise ValueError("Lean and independently reconstructed cycle disagree: " + tag)
    if mark == 2:
        kind, base, digits, _ = tables.structure(tag)
        p = [tables.trans(x, kind, base, digits) for x in cycle]
        q = [tables.trans(x, kind, base, digits) for x in p]
        if definitions["P" + suffix] != p or definitions["Q" + suffix] != q:
            raise ValueError("Lean and reconstructed auxiliary rows disagree: " + tag)

runpy.run_path(str(ROOT / "check_rings.py"), run_name="__main__")
print("PASS: fourteen witnesses, printed appendix, Lean transcription, nonsplit lifts and matrix-ring controls")
