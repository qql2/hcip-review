#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OSPF 间隔复习调度器（Anki 风格 SM-2 简化版）

用法：
  python3 sm2.py due [过滤/限量参数] [--json]          列出当前到期卡片（默认不限量）
  python3 sm2.py show <id>                             查看某张卡片的正反面
  python3 sm2.py grade <id> <again|hard|good|easy>      对一张卡评分并更新调度
  python3 sm2.py stats                                  查看总体统计与到期预测
  python3 sm2.py export-md [path]                       导出 Markdown 卡片清单
  python3 sm2.py reset                                  清空复习进度（卡片不删）
"""
import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ = timezone(timedelta(hours=8))  # 北京时间，便于阅读与跨会话对齐
BASE = Path(__file__).resolve().parent
CARDS_FILE = BASE / "cards.json"
STATE_FILE = BASE / "state.json"

GRADES = {
    "again": "again", "忘记": "again", "不会": "again", "again": "again", "1": "again",
    "hard": "hard", "困难": "hard", "模糊": "hard", "2": "hard",
    "good": "good", "记得": "good", "会": "good", "3": "good",
    "easy": "easy", "简单": "easy", "4": "easy",
}
LEARN_MINUTES = 10


def now():
    return datetime.now(TZ).replace(microsecond=0)


def iso(dt):
    return dt.isoformat(timespec="seconds")


def load_cards():
    data = json.loads(CARDS_FILE.read_text(encoding="utf-8"))
    return data["meta"], data["cards"]


def default_state(cards):
    return {
        "version": 1,
        "created": iso(now()),
        "cards": {
            c["id"]: {"state": "new", "ease": 2.5, "interval": 0, "due": None,
                      "reps": 0, "lapses": 0, "last": None, "last_grade": None}
            for c in cards
        },
        "log": [],
    }


def load_state(cards):
    if not STATE_FILE.exists():
        st = default_state(cards)
        STATE_FILE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
        return st
    st = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    for c in cards:  # 新增卡片自动补齐
        st["cards"].setdefault(c["id"], {"state": "new", "ease": 2.5, "interval": 0,
                                         "due": None, "reps": 0, "lapses": 0,
                                         "last": None, "last_grade": None})
    return st


def save_state(st):
    STATE_FILE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def autopush(min_interval_sec=86400):
    """定时备份：最多每 1 天把复习进度 commit + push 到 GitHub 私有仓库。
    失败不抛出（下次评分时重试），可通过环境变量 NO_AUTOPUSH=1 关闭。"""
    import os
    import subprocess
    import time
    if os.environ.get("NO_AUTOPUSH"):
        return
    marker = BASE / ".last_push"
    try:
        if marker.exists():
            last = float(marker.read_text().strip() or 0)
            if time.time() - last < min_interval_sec:
                return
    except Exception:
        pass
    try:
        subprocess.run(["git", "add", "-A"], cwd=BASE, check=False, timeout=20,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-q", "-m", f"auto backup {iso(now())}"], cwd=BASE,
                       check=False, timeout=20,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        token = os.environ.get("GH_TOKEN", "")
        if not token:
            # 环境变量没有时，从本机凭证中心取（只走 stdout，不打印）
            try:
                r = subprocess.run(["cred", "get", "github.gh"], capture_output=True, text=True, timeout=15)
                if r.returncode == 0:
                    token = r.stdout.strip()
            except Exception:
                token = ""
        env = dict(os.environ)
        if token:
            env["GH_TOKEN"] = token
        url = f"https://x-access-token:{token}@github.com/qql2/hcip-review.git" if token else "origin"
        p = subprocess.run(["git", "-c", "credential.helper=", "push", "-q", url, "main"], cwd=BASE,
                           timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
        ok = p.returncode == 0
        if not ok:
            # git push 连不上 github.com 时，用 GitHub Contents API 兜底上传
            try:
                q = subprocess.run([sys.executable, str(BASE / "sync_via_api.py")], cwd=BASE,
                                   timeout=240, capture_output=True, text=True, env=env)
                out = q.stdout or ""
                ok = q.returncode == 0 and "ERR" not in out and "done:" in out
            except Exception:
                ok = False
        if ok:
            marker.write_text(str(time.time()))
            print("  (已自动备份到 GitHub: qql2/hcip-review)")
        else:
            print("  (自动备份未成功，下次评分会重试)")
    except Exception:
        print("  (自动备份未成功，下次评分会重试)")


def is_due(entry, t):
    if entry["state"] == "suspended":
        return False
    if entry["state"] == "new":
        return True
    if not entry.get("due"):
        return True
    return datetime.fromisoformat(entry["due"]) <= t


def schedule(entry, grade, t):
    """返回更新后的 entry（原地修改并返回下次到期时间）"""
    e = dict(entry)
    e["reps"] = e.get("reps", 0) + 1
    e["last"] = iso(t)
    e["last_grade"] = grade
    state = e["state"]
    ease = e["ease"]
    interval = e["interval"]

    if state == "new":
        if grade == "again":
            e.update(state="learning", due=iso(t + timedelta(minutes=LEARN_MINUTES)), interval=0)
        elif grade == "hard":
            e.update(state="learning", due=iso(t + timedelta(minutes=LEARN_MINUTES)), interval=0, ease=max(1.3, ease - 0.15))
        elif grade == "good":
            e.update(state="review", interval=1, due=iso(t + timedelta(days=1)))
        else:  # easy
            e.update(state="review", interval=4, due=iso(t + timedelta(days=4)), ease=min(3.2, ease + 0.15))
        return e

    if state in ("learning", "relearning"):
        if grade in ("again", "hard"):
            e["due"] = iso(t + timedelta(minutes=LEARN_MINUTES))
            if grade == "hard":
                e["ease"] = max(1.3, e["ease"] - 0.15)
        elif grade == "good":
            new_int = max(1, round(interval * 0.5)) if state == "relearning" and interval else 1
            e.update(state="review", interval=new_int, due=iso(t + timedelta(days=new_int)))
        else:  # easy
            new_int = max(1, interval) if state == "relearning" and interval else 4
            e.update(state="review", interval=new_int, ease=min(3.2, e["ease"] + 0.15),
                     due=iso(t + timedelta(days=new_int)))
        return e

    # state == "review"
    if grade == "again":
        e.update(state="relearning", lapses=e.get("lapses", 0) + 1,
                 ease=max(1.3, ease - 0.2), due=iso(t + timedelta(minutes=LEARN_MINUTES)))
        return e
    if grade == "hard":
        new_int = max(1, round(interval * 1.2))
        e.update(interval=new_int, ease=max(1.3, ease - 0.15),
                 due=iso(t + timedelta(days=new_int)))
    elif grade == "good":
        new_int = max(1, round(interval * ease))
        e.update(interval=new_int, due=iso(t + timedelta(days=new_int)))
    else:  # easy
        new_int = max(1, round(interval * ease * 1.3))
        e.update(interval=new_int, ease=min(3.2, ease + 0.15),
                 due=iso(t + timedelta(days=new_int)))
    return e


def is_single_question(q):
    """一题一问：题干里只有一个问号，且不含「分别 / 各自」这类一次问多点的情况。"""
    if q.count("？") + q.count("?") > 1:
        return False
    return not any(k in q for k in ("分别", "各自"))


def is_split(c):
    """细颗粒拆分卡：考的是已学过的点，只是问得更细。"""
    return c["deck"] == "07 细颗粒·易错点" or "拆" in (c.get("note") or "")


def card_kinds(c):
    ks = {"content" if not is_split(c) else "split"}
    if c.get("children"):
        ks.add("parent")
    if not is_single_question(c["q"]):
        ks.add("multi")
    return ks


def cmd_due(args):
    meta, cards = load_cards()
    st = load_state(cards)
    t = now()
    states = set(args.state.split(",")) if args.state else None
    kinds = set(args.kind.split(",")) if args.kind else None
    cand = []
    multi = 0
    waiting = 0
    for c in cards:
        e = st["cards"][c["id"]]
        if not is_due(e, t):
            continue
        # 可选过滤：由调用方（对话式复习的 AI / 用户）按需组合，默认全部放行
        if states and e["state"] not in states:
            continue
        if args.tier and c.get("tier", "core") != args.tier:
            continue
        if args.deck and args.deck not in c["deck"]:
            continue
        if args.tag and args.tag not in (c.get("tag") or ""):
            continue
        ks = card_kinds(c)
        if kinds and "all" not in kinds and not (ks & kinds):
            continue
        # 综合卡（已拆分出细颗粒卡的父卡）：默认等所有细卡都进入复习(已过关)后才轮到它；
        # --include-waiting 或明确 --kind parent 时，按调用方要求强制抽出
        kids = c.get("children") or []
        force_parent = args.include_waiting or (kinds and "parent" in kinds)
        if kids and not force_parent and not all(st["cards"].get(k, {}).get("state") == "review" for k in kids):
            waiting += 1
            continue
        # 一题一问：默认不抽一题多问的卡；--allow-multi 或明确 --kind multi 时抽出
        if "multi" in ks and not (args.allow_multi or (kinds and "multi" in kinds)):
            multi += 1
            continue
        cand.append((c, e))
    # 排序：到期复习卡在前；新卡里考纲内(core)在前、了解类(aux)在后
    cand.sort(key=lambda ce: (
        0 if ce[1]["state"] != "new" else 1,
        0 if ce[0].get("tier", "core") == "core" else 1,
    ))
    # 默认不限量；--new / --new-split / --limit 的 0 都表示「不限」，由对话式复习按需限量
    out, new_used, split_used = [], 0, 0
    for c, e in cand:
        if e["state"] == "new":
            if is_split(c):
                if args.new_split and split_used >= args.new_split:
                    continue
                split_used += 1
            else:
                if args.new and new_used >= args.new:
                    continue
                new_used += 1
        out.append((c, e))
        if args.limit and len(out) >= args.limit:
            break
    filters = []
    if states: filters.append("state=" + ",".join(sorted(states)))
    if kinds: filters.append("kind=" + ",".join(sorted(kinds)))
    if args.deck: filters.append("deck~" + args.deck)
    if args.tier: filters.append("tier=" + args.tier)
    if args.tag: filters.append("tag~" + args.tag)
    if args.limit: filters.append("limit=" + str(args.limit))
    if args.new: filters.append("new<=" + str(args.new))
    if args.new_split: filters.append("new-split<=" + str(args.new_split))
    fdesc = ("；筛选 " + " ".join(filters)) if filters else "；无筛选，不限量"
    if args.json:
        print(json.dumps([{"id": c["id"], "deck": c["deck"], "tag": c["tag"],
                           "tier": c.get("tier", "core"), "kinds": sorted(card_kinds(c)),
                           "q": c["q"], "a": c["a"], "state": e["state"]} for c, e in out],
                         ensure_ascii=False, indent=1))
        return
    print(f"到期卡片 {len(out)} 张（新内容卡 {new_used}、拆分细卡 {split_used}"
          f"；跳过 {multi} 张多问卡、{waiting} 张待细卡过关的综合卡）{fdesc}")
    for c, e in out:
        print(f"[{c['id']}] ({c['deck']} / {c['tag']}) {c['q']}  <{e['state']}>")


def cmd_show(args):
    meta, cards = load_cards()
    cmap = {c["id"]: c for c in cards}
    if args.id not in cmap:
        print("找不到卡片:", args.id, file=sys.stderr)
        sys.exit(1)
    c = cmap[args.id]
    print(f"[{c['id']}] {c['deck']} / {c['tag']}")
    print("Q:", c["q"])
    print("A:", c["a"])
    if c.get("mnemonic"):
        print("助记:", c["mnemonic"])
    if c.get("example"):
        print("例:", c["example"])
    if c.get("note"):
        print("提示:", c["note"])


def cmd_grade(args):
    meta, cards = load_cards()
    st = load_state(cards)
    cmap = {c["id"]: c for c in cards}
    cid = args.id.upper()
    if cid not in cmap:
        print("找不到卡片:", args.id, file=sys.stderr)
        sys.exit(1)
    g = GRADES.get(args.grade.lower())
    if not g:
        print("评分只能是 again/hard/good/easy", file=sys.stderr)
        sys.exit(1)
    t = now()
    before = st["cards"][cid]
    after = schedule(before, g, t)
    st["cards"][cid] = after
    st.setdefault("log", []).append({"t": iso(t), "id": cid, "grade": g,
                                     "interval": after["interval"], "state": after["state"]})
    save_state(st)
    print(f"[{cid}] 评分={g} → 状态={after['state']}, 间隔={after['interval']}天, 下次到期={after['due']}")
    autopush()


def cmd_stats(args):
    meta, cards = load_cards()
    st = load_state(cards)
    t = now()
    cnt = {"new": 0, "learning": 0, "relearning": 0, "review": 0}
    due_now = 0
    forecast = {}
    for c in cards:
        e = st["cards"][c["id"]]
        cnt[e["state"]] = cnt.get(e["state"], 0) + 1
        if is_due(e, t):
            due_now += 1
        elif e.get("due"):
            d = e["due"][:10]
            forecast[d] = forecast.get(d, 0) + 1
    print(f"总卡片 {len(cards)} 张 | 新卡 {cnt['new']} | 学习中 {cnt['learning']} | 重学中 {cnt['relearning']} | 复习中 {cnt['review']}")
    waiting = 0
    for c in cards:
        kids = c.get("children") or []
        e = st["cards"][c["id"]]
        if kids and is_due(e, t) and not all(st["cards"].get(k, {}).get("state") == "review" for k in kids):
            waiting += 1
    print(f"当前到期 {due_now} 张（另有 {waiting} 张「综合卡」在等它的细卡过关后再抽）")
    if forecast:
        print("未来到期预测:")
        for d in sorted(forecast):
            print(f"  {d}: {forecast[d]} 张")
    log = st.get("log", [])
    if log:
        print(f"累计作答 {len(log)} 次，最近一次: {log[-1]['t']}")


def cmd_export_md(args):
    meta, cards = load_cards()
    path = Path(args.path) if args.path else BASE / "OSPF_复习卡片.md"
    lines = [f"# {meta['title']}", "",
             f"> 共 {len(cards)} 张卡片 · 来源：《{meta['source_kb']}》OSPF 系列课件 · 生成于 {iso(now())}", ""]
    decks = {}
    for c in cards:
        decks.setdefault(c["deck"], []).append(c)
    for deck, items in decks.items():
        lines.append(f"## {deck}（{len(items)} 张）")
        lines.append("")
        lines.append("| ID | 问题 | 答案 | 备注 |")
        lines.append("|---|---|---|---|")
        for c in items:
            q = c["q"].replace("|", "\\|")
            a = c["a"].replace("|", "\\|")
            n = (c.get("note") or "").replace("|", "\\|")
            if c.get("example"):
                n += " 例: " + c["example"].replace("|", "\\|").replace("\n", "<br>")
            lines.append(f"| {c['id']} | {q} | {a} | {n} |")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    print("已导出:", path)


def cmd_reset(args):
    meta, cards = load_cards()
    st = default_state(cards)
    save_state(st)
    print("已重置全部复习进度（卡片内容保持不变）。")


def main():
    p = argparse.ArgumentParser(description="OSPF 间隔复习调度器")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("due", help="列出到期卡片（默认不限量，可用过滤参数按需抽卡）")
    d.add_argument("--new", type=int, default=0, help="最多带入的真新内容卡数量，0=不限（默认）")
    d.add_argument("--new-split", dest="new_split", type=int, default=0,
                   help="最多带入的拆分细卡数量，0=不限（默认）")
    d.add_argument("--limit", type=int, default=0, help="最多列出多少张，0 表示不限")
    d.add_argument("--state", help="只抽指定状态，逗号分隔：new,learning,relearning,review")
    d.add_argument("--deck", help="只抽牌组名含此串的卡，如 '05 OSPFv3' / 'BGP'")
    d.add_argument("--tier", choices=["core", "aux"], help="只抽指定考纲分层")
    d.add_argument("--tag", help="只抽标签含此串的卡")
    d.add_argument("--kind", help="只抽类型，逗号分隔：content,split,parent,multi,all")
    d.add_argument("--include-waiting", action="store_true",
                   help="连细卡未过关的综合卡也抽出（与 --kind parent 等效）")
    d.add_argument("--json", action="store_true")
    d.add_argument("--allow-multi", action="store_true", help="允许列出一题多问的卡（默认跳过）")
    d.set_defaults(func=cmd_due)

    s = sub.add_parser("show", help="查看卡片正反面")
    s.add_argument("id")
    s.set_defaults(func=cmd_show)

    g = sub.add_parser("grade", help="评分并更新调度")
    g.add_argument("id")
    g.add_argument("grade")
    g.set_defaults(func=cmd_grade)

    st = sub.add_parser("stats", help="查看统计")
    st.set_defaults(func=cmd_stats)

    e = sub.add_parser("export-md", help="导出 Markdown 卡片清单")
    e.add_argument("path", nargs="?")
    e.set_defaults(func=cmd_export_md)

    r = sub.add_parser("reset", help="重置进度")
    r.set_defaults(func=cmd_reset)

    args = p.parse_args()

    # 节流拉取：距上次 pull 超过 AUTO_PULL_INTERVAL 秒才真正联网（默认 30 分钟）
    if args.cmd != "reset":
        try:
            r = subprocess.run([sys.executable, str(BASE / "pull_once.py")], cwd=BASE,
                               timeout=70, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

    args.func(args)


if __name__ == "__main__":
    main()
