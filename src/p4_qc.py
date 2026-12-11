"""Run from repo root: python src/p4_qc.py split | merge [--work local/p4_final]."""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.qc_sample import FIELDS, LOTS, draw, lot_files, summary
from labkit.qc_contract import population, valid_reviews

OUT = Path("ket-qua")
QC = OUT / "qc.csv"
GROUP = "024"
OWNERS = dict(zip(LOTS, ("P1", "P1", "P2", "P3", "P4", "P5")))


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def key(row):
    return tuple(row[k] for k in FIELDS[:5])


def write(path, rows, fields=FIELDS):
    with path.open("x", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["split", "merge"])
    parser.add_argument("--work", type=Path, default=Path("local/p4_final"))
    args = parser.parse_args()
    work = args.work
    files = lot_files(Path("data"), OUT)
    expected = draw(files, GROUP, 60, 8)
    rows = read(QC)
    if Counter(map(key, rows)) != Counter(map(key, expected)):
        sys.exit("Mẫu khác seed 024 hoặc nhãn đã đổi. Rút lại và chấm lại trên bản cuối.")
    if args.action == "split":
        work.mkdir(parents=True, exist_ok=True)
        for owner in sorted(set(OWNERS.values())):
            part = []
            for lot, path in files.items():
                if OWNERS[lot] != owner:
                    continue
                frames = json.loads(path.read_text(encoding="utf-8"))["frames"]
                for row in rows:
                    if row["lot"] == lot:
                        box = frames[row["frame"]][int(row["box_id"][1:]) - 1]
                        part.append(dict(row, pp_id=box.get("pp_id", ""),
                                         x=box["x"], y=box["y"], z=box["z"]))
            write(work / f"{owner}.csv", part, (*FIELDS, "pp_id", "x", "y", "z"))
            print(owner, len(part))
        return

    graded = []
    for owner in sorted(set(OWNERS.values())):
        part = read(work / f"{owner}.csv")
        if any(OWNERS.get(r["lot"]) != owner or r["reviewer"] not in OWNERS.values() for r in part):
            sys.exit(f"{owner}: kiểm tra lô và mã người chấm.")
        graded.extend({k: r[k] for k in FIELDS} for r in part)
    if Counter(map(key, graded)) != Counter(map(key, rows)):
        sys.exit("Thiếu, trùng hoặc sai định danh box.")
    valid = valid_reviews(graded, set(population(files)))
    if len(valid) != len(rows):
        sys.exit("Còn dòng chưa chấm hoặc sai mã lỗi, mức lỗi.")
    by_key = {key(r): r for r in valid}
    if any(r[k] and r[k] != by_key[key(r)][k] for r in rows for k in FIELDS[5:]):
        sys.exit("Phiếu khác dữ liệu đã chấm trong qc.csv, cần đối chiếu trước khi gộp.")
    temp = work / "merged.csv"
    write(temp, valid)
    temp.replace(QC)
    print(json.dumps(summary(valid), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
