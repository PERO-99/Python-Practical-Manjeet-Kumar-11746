# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 4 - File Handling & Introduction to NumPy
# Question Number : 4.1 - Multi-File Log Analyzer & Report Generator
# ==============================================================================

"""Generate server.log, parse metrics using context managers, and write report/audit."""

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOGS = [
    "2026-12-20 09:00:01 INFO Server started on port 8080",
    "2026-12-20 09:01:15 INFO Database connection pool initialized",
    "2026-12-20 09:02:30 WARNING High memory usage detected on worker 1",
    "2026-12-20 09:03:12 INFO User login succeeded for user admin",
    "2026-12-20 09:04:45 ERROR Failed to connect to cache server",
    "2026-12-20 09:05:10 INFO Scheduled backup job started",
    "2026-12-20 09:06:22 WARNING Slow query detected on orders table",
    "2026-12-20 09:07:05 INFO Scheduled backup job completed",
    "2026-12-20 09:08:19 ERROR Timeout while fetching payment gateway",
    "2026-12-20 09:09:40 INFO User login succeeded for user manjeet",
    "2026-12-20 09:10:55 WARNING Disk usage reached 82 percent on volume",
    "2026-12-20 09:11:33 INFO Cache server reconnected successfully",
    "2026-12-20 09:12:48 ERROR Unhandled exception in report service",
    "2026-12-20 09:13:14 INFO Request processed in 45ms",
    "2026-12-20 09:14:29 WARNING Retry attempt 2 for payment gateway",
    "2026-12-20 09:15:02 INFO Payment gateway responded with status 200",
    "2026-12-20 09:16:18 INFO Session token refreshed for user manjeet",
    "2026-12-20 09:17:41 ERROR Permission denied on /var/log/secure",
    "2026-12-20 09:18:50 WARNING Worker 2 response latency above threshold",
    "2026-12-20 09:19:30 INFO Health check passed for all services",
    "2026-12-20 09:20:11 INFO Metrics snapshot exported to storage",
    "2026-12-20 09:21:05 ERROR Connection reset by peer during sync",
]


def generate_sample_log() -> None:
    """Write sample server log entries using 'w' mode."""
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")


def analyze_log() -> dict:
    """Read server.log using 'r' mode and compute statistics."""
    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counter = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            tokens = line.strip().split()
            total_words += len(tokens)

            if len(tokens) >= 3 and tokens[2] in severity_counts:
                severity_counts[tokens[2]] += 1
                message_tokens = re.findall(r"[a-zA-Z]+", " ".join(tokens[3:]).lower())
                word_counter.update(message_tokens)

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity": dict(severity_counts),
        "top_5_words": word_counter.most_common(5),
    }


def write_report_and_audit(stats: dict) -> None:
    """Write formatted report to report.txt ('w') and append to audit.txt ('a')."""
    report_lines = [
        "==================================================",
        "           SERVER LOG ANALYSIS REPORT             ",
        "  Name: Manjeet Kumar | ERP: RU-25-11746          ",
        "  Unit 4 | Q4.1 Multi-File Log Analyzer           ",
        "==================================================",
        f"Log Source      : {LOG_FILE.name}",
        f"Total Lines     : {stats['total_lines']}",
        f"Total Words     : {stats['total_words']}",
        f"Total Characters: {stats['total_chars']}",
        "",
        "Severity Breakdown:",
        f"  INFO          : {stats['severity']['INFO']}",
        f"  WARNING       : {stats['severity']['WARNING']}",
        f"  ERROR         : {stats['severity']['ERROR']}",
        "",
        "Top 5 Most Frequent Message Words:",
    ]
    for rank, (word, count) in enumerate(stats["top_5_words"], start=1):
        report_lines.append(f"  {rank}. {word:<12} -> {count}")
    report_lines.append("==================================================")

    report_text = "\n".join(report_lines) + "\n"
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report_text)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(
            f"[{timestamp}] Analyzed {LOG_FILE.name} | "
            f"Lines={stats['total_lines']} Errors={stats['severity']['ERROR']} -> {REPORT_FILE.name}\n"
        )

    print(report_text)
    print(f"Saved: {LOG_FILE.name}, {REPORT_FILE.name}, {AUDIT_FILE.name}")


def main() -> None:
    generate_sample_log()
    stats = analyze_log()
    write_report_and_audit(stats)


if __name__ == "__main__":
    main()
