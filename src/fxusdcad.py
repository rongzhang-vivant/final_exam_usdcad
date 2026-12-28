import csv
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

base = Path("/data/quant")
data_dir = base / "market-data/bank-of-canada/fxusdcad"
data_dir.mkdir(parents=True, exist_ok=True)
file = data_dir / "fxusdcad.csv"

if not os.path.ismount(base):
    raise SystemExit("错误：/data/quant 没有挂载，停止运行。")

# 第一次运行从 2017 年开始；后续从文件最后日期继续取
start_date = "2017-01-03"
if file.exists():
    with file.open(newline="", encoding="utf-8") as f:
        old_rows = list(csv.DictReader(f))
    if old_rows:
        start_date = max(row["date"] for row in old_rows)

url = (
    "https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?"
    + urlencode({"start_date": start_date})
)

with urlopen(url, timeout=30) as response:
    data = json.load(response)

# 按日期保存；重复日期会更新，不会重复添加
rows = {}
if file.exists():
    with file.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows[row["date"]] = row["usd_cad"]

for item in data.get("observations", []):
    day = item.get("d")
    value = item.get("FXUSDCAD", {}).get("v")
    if day and value:
        rows[day] = value

with file.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "usd_cad"])
    for day in sorted(rows):
        writer.writerow([day, rows[day]])

print(f"完成：共 {len(rows)} 条；最新日期 {max(rows)}")
print(f"文件：{file}")
