import re
import sys
from collections import Counter
from pathlib import Path

FAILED_PATTERN = re.compile(
    r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)
THRESHOLD = 3


def analyze_log(log_path: str, threshold: int = THRESHOLD) -> None:
    path = Path(log_path)
    if not path.is_file():
        print(f"[!] Log file not found: {log_path}")
        sys.exit(1)

    ip_counts = Counter()
    user_counts = Counter()
    total_failures = 0

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            match = FAILED_PATTERN.search(line)
            if match:
                total_failures += 1
                ip_counts[match.group("ip")] += 1
                user_counts[match.group("user")] += 1

    print(f"=== F-Shield SSH Log Report: {log_path} ===")
    print(f"Total failed login attempts: {total_failures}")
    print(f"Alert threshold: >= {threshold} failed attempts\n")

    flagged = [(ip, count) for ip, count in ip_counts.most_common() if count >= threshold]
    if flagged:
        print("[ALERT] Potential brute-force IPs:")
        for ip, count in flagged:
            print(f"  - {ip}: {count} failed attempts")
    else:
        print("[OK] No IPs exceeded the failure threshold.")

    if user_counts:
        print("\nTop targeted usernames:")
        for user, count in user_counts.most_common(5):
            print(f"  - {user}: {count}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "sample_auth.log"
    analyze_log(target)
