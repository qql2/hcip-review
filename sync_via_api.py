#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""当 git push 连不上 github.com 时的备用备份：用 GitHub Contents API 上传文件。
用法：python3 sync_via_api.py [file1 file2 ...]   （不带参数则上传全部受跟踪文件）
依赖环境变量 GH_TOKEN。
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO = "qql2/hcip-review"
BRANCH = "main"
API = f"https://api.github.com/repos/{REPO}/contents/"
HDR = {
    "Authorization": "Bearer " + os.environ.get("GH_TOKEN", ""),
    "Accept": "application/vnd.github+json",
    "User-Agent": "ospf-review-sync",
    "Content-Type": "application/json",
}
DEFAULT_FILES = ["README.md", "sm2.py", "cards.json", "state.json", "OSPF_复习卡片.md", "sync_via_api.py"]


def get_sha(path):
    url = API + urllib.parse.quote(path) + f"?ref={BRANCH}"
    req = urllib.request.Request(url, headers=HDR)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode()).get("sha")
    except urllib.error.HTTPError:
        return None


def put(path):
    with open(path, "rb") as f:
        content = base64.b64encode(f.read()).decode()
    body = {"message": f"sync {path}", "content": content, "branch": BRANCH}
    sha = get_sha(path)
    if sha:
        body["sha"] = sha
    req = urllib.request.Request(API + urllib.parse.quote(path),
                                 data=json.dumps(body).encode(), headers=HDR, method="PUT")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.loads(r.read().decode())
            print("OK", path, d.get("content", {}).get("size"))
            return True
    except urllib.error.HTTPError as e:
        print("ERR", path, e.code, e.read().decode()[:200])
        return False


if __name__ == "__main__":
    files = sys.argv[1:] or DEFAULT_FILES
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    ok = sum(put(f) for f in files)
    print(f"done: {ok}/{len(files)}")
