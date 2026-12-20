# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 4 - File Handling & Introduction to NumPy
# Question Number : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML)
# ==============================================================================

"""ETL pipeline reading CSV records and exporting JSON, XML, and styled HTML."""

import csv
import html
import json
from pathlib import Path
from statistics import mean
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "records.csv"
JSON_FILE = BASE_DIR / "cleaned_records.json"
XML_FILE = BASE_DIR / "cleaned_records.xml"
HTML_FILE = BASE_DIR / "report_table.html"

SAMPLE_ROWS = [
    ["ID", "Name", "Category", "Score", "Status"],
    ["S01", "Manjeet Kumar", "CSE", "91.5", "Active"],
    ["S02", "Aarav Sharma", "CSE", "84.0", "Active"],
    ["S03", "Priya Nair", "ECE", "78.5", "Active"],
    ["S04", "Rohan Verma", "ME", "62.0", "Inactive"],
    ["S05", "Sneha Iyer", "CSE", "95.0", "Active"],
    ["S06", "Karan Patel", "ECE", "71.0", "Active"],
    ["S07", "Ananya Gupta", "IT", "88.5", "Active"],
    ["S08", "Vikram Singh", "ME", "54.5", "Inactive"],
    ["S09", "Neha Joshi", "IT", "81.0", "Active"],
    ["S10", "Aditya Rao", "CSE", "76.0", "Active"],
    ["S11", "Pooja Das", "ECE", "68.5", "Active"],
    ["S12", "Rahul Mehta", "IT", "90.0", "Active"],
]


def create_sample_csv() -> None:
    """Create sample records.csv with 12 student records."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(SAMPLE_ROWS)


def run_etl(threshold: float = 75.0) -> None:
    """Read CSV, compute summary stats, filter by threshold, and export JSON/XML/HTML."""
    records = []
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append({
                "ID": row["ID"].strip(),
                "Name": row["Name"].strip(),
                "Category": row["Category"].strip(),
                "Score": float(row["Score"]),
                "Status": row["Status"].strip(),
            })

    scores = [r["Score"] for r in records]
    group_counts = {}
    for r in records:
        group_counts[r["Category"]] = group_counts.get(r["Category"], 0) + 1

    summary = {
        "total_records": len(records),
        "mean_score": round(mean(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "count_per_group": group_counts,
        "filter_threshold": threshold,
    }

    cleaned = [r for r in records if r["Score"] >= threshold and r["Status"] == "Active"]

    # 1. Export JSON
    json_payload = {
        "student": "Manjeet Kumar",
        "erp": "RU-25-11746",
        "unit": "Unit 4 - Q4.2",
        "summary_statistics": summary,
        "filtered_records": cleaned,
    }
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(json_payload, f, indent=2)

    # 2. Export XML
    root = ET.Element("ETLReport", student="Manjeet Kumar", erp="RU-25-11746", unit="Unit 4 - Q4.2")
    stats_el = ET.SubElement(root, "SummaryStatistics")
    for key in ("total_records", "mean_score", "min_score", "max_score", "filter_threshold"):
        el = ET.SubElement(stats_el, key)
        el.text = str(summary[key])

    groups_el = ET.SubElement(stats_el, "GroupCounts")
    for cat, cnt in group_counts.items():
        g_el = ET.SubElement(groups_el, "Group", name=cat)
        g_el.text = str(cnt)

    records_el = ET.SubElement(root, "FilteredRecords")
    for rec in cleaned:
        rec_el = ET.SubElement(records_el, "Record", id=rec["ID"])
        for field in ("Name", "Category", "Score", "Status"):
            f_el = ET.SubElement(rec_el, field)
            f_el.text = str(rec[field])

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)

    # 3. Export styled HTML table
    rows_html = "\n".join(
        f"        <tr><td>{html.escape(r['ID'])}</td><td>{html.escape(r['Name'])}</td>"
        f"<td>{html.escape(r['Category'])}</td><td>{r['Score']:.1f}</td>"
        f"<td>{html.escape(r['Status'])}</td></tr>"
        for r in cleaned
    )
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Unit 4 Q4.2 ETL Report - Manjeet Kumar</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; background: #f8fafc; color: #1e293b; }}
    h1 {{ color: #0f172a; margin-bottom: 4px; }}
    .meta {{ color: #475569; margin-bottom: 16px; }}
    table {{ border-collapse: collapse; width: 100%; max-width: 760px; background: #fff; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 8px 12px; text-align: left; }}
    th {{ background: #1e3a8a; color: #fff; }}
    tr:nth-child(even) {{ background: #f1f5f9; }}
  </style>
</head>
<body>
  <h1>Structured Data ETL Report (Score &gt;= {threshold})</h1>
  <div class="meta">Name: Manjeet Kumar | ERP: RU-25-11746 | Unit 4 - Q4.2</div>
  <p><strong>Mean:</strong> {summary['mean_score']} | <strong>Min:</strong> {summary['min_score']} | <strong>Max:</strong> {summary['max_score']} | <strong>Groups:</strong> {html.escape(str(group_counts))}</p>
  <table>
    <thead>
      <tr><th>ID</th><th>Name</th><th>Category</th><th>Score</th><th>Status</th></tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html_doc)

    print("==================================================")
    print("  Unit 4 | Q4.2 Structured Data ETL Pipeline      ")
    print("  Manjeet Kumar | ERP: RU-25-11746                ")
    print("==================================================")
    print(f"Summary Statistics : {summary}")
    print(f"Filtered Records   : {len(cleaned)} of {len(records)} (Score >= {threshold}, Active)")
    print(f"Generated Files    : {CSV_FILE.name}, {JSON_FILE.name}, {XML_FILE.name}, {HTML_FILE.name}")


def main() -> None:
    create_sample_csv()
    run_etl(threshold=75.0)


if __name__ == "__main__":
    main()
