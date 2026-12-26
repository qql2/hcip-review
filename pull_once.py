#!/usr/bin/env python3
"""节流拉取 GitHub 仓库：距上次 pull 超过 min_interval_sec 秒才执行 git pull。

用法: python3 pull_once.py [min_interval_sec]   # 默认 1800（30 分钟）
"""
import os, subprocess, sys, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
MARKER = BASE / ".last_pull"


def main():
    min_interval = int(sys.argv[1]) if len(sys.argv) > 1 else 1800
    try:
        last = float(MARKER.read_text().strip() or 0)
        if time.time() - last < min_interval:
            print("skip pull (recent)")
            return 0
    except Exception:
        pass
    try:
        token = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True,
                               timeout=10).stdout.strip()
        if token:
            url = f"https://x-access-token:{token}@github.com/qql2/hcip-review.git"
            cmd = ["git", "-c", "credential.helper=", "pull", "--ff-only", "-q", url, "main"]
        else:
            cmd = ["git", "pull", "--ff-only", "-q"]
        p = subprocess.run(cmd, cwd=BASE, timeout=60)
    except Exception as e:
        print("pull failed:", e)
        return 1
    if p.returncode == 0:
        MARKER.write_text(str(time.time()))
        print("pulled")
    else:
        print("pull failed (exit %d)" % p.returncode)
    return p.returncode


if __name__ == "__main__":
    sys.exit(main())
