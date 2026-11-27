import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
run_cmd = [
    "allure", "generate",
    str(base / "report"),
    "-o", str(base / "new_report"),
    "--clean",
]

result = subprocess.run(run_cmd, capture_output=True, text=True)
if result.returncode != 0:
    print("生成失败：", result.stderr)
else:
    print("生成成功：", result.stdout)