import json
from pathlib import Path

extensions = ("*.py", "*.ui", "*.qrc", "*.qml", "*.ts")
files = [
    p.as_posix()
    for ext in extensions
    for p in Path(".").rglob(ext)
    if not any(Path(p).name.startswith(x) for x in ("ui_", "rc_", "."))
    and ".venv" not in p.parts
    and Path(__file__).name not in p.parts
]

files.sort()
if "main.py" in files:
    files.remove("main.py")
    files.insert(0, "main.py")

print(f"""
[tool.pyside6-project]
files = {json.dumps(files, indent=4)}
""")
