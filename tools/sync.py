# -*- coding: utf-8 -*-
"""把 rules.md 同步到各工具的常驻指令文件。

用法:
    python tools/sync.py --list-tools
    python tools/sync.py --tool workbuddy --out <path>          # 写入（需标记块或空文件）
    python tools/sync.py --tool workbuddy --out <path> --check   # 只比对，退出码 1=不一致
    python tools/sync.py --tool codex --print                     # 打印到 stdout

安全策略:
    - 目标文件不存在 -> 新建（含标记块）
    - 目标文件含标记块 -> 只替换块内内容，块外手写内容不动
    - 目标文件存在但无标记块 -> 拒绝，提示手工加标记或 --force
    退出码: 0=成功/一致, 1=不一致, 2=参数或目标错误
"""
import argparse
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = os.path.join(os.path.dirname(HERE), "rules.md")
BEGIN = "<!-- agent-rules:begin -->"
END = "<!-- agent-rules:end -->"

LOG_TARGETS = {
    "workbuddy": "当日流水",
    "codex": "方案或交付说明",
    "claude-code": "PR 描述或交付说明",
    "generic": "工作日志",
}


def render(tool):
    if tool not in LOG_TARGETS:
        print("[ERROR] unknown tool: %s" % tool)
        sys.exit(2)
    text = io.open(RULES, encoding="utf-8").read().rstrip() + "\n"
    return text.replace("{{LOG_TARGET}}", LOG_TARGETS[tool])


def block(body):
    return "%s\n%s%s\n" % (BEGIN, body, END)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tool", choices=sorted(LOG_TARGETS))
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--print", dest="print_only", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--list-tools", action="store_true")
    a = ap.parse_args()

    if a.list_tools:
        for k, v in sorted(LOG_TARGETS.items()):
            print("%s -> %s" % (k, v))
        return 0

    if not a.tool:
        print("[ERROR] --tool required")
        return 2

    body = render(a.tool)

    if a.print_only or not a.out:
        sys.stdout.write(body)
        return 0

    path = os.path.abspath(os.path.expanduser(a.out))
    new_block = block(body)

    if not os.path.isfile(path):
        if a.check:
            print("[MISSING] %s" % path)
            return 1
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, "w", encoding="utf-8", newline="\n").write(new_block)
        print("[CREATE] %s" % path)
        return 0

    old = io.open(path, encoding="utf-8").read()

    if BEGIN in old and END in old:
        head, rest = old.split(BEGIN, 1)
        _, tail = rest.split(END, 1)
        updated = head + new_block.rstrip("\n") + tail
        if a.check:
            ok = updated == old
            print("[%s] %s" % ("OK" if ok else "DIFF", path))
            return 0 if ok else 1
        io.open(path, "w", encoding="utf-8", newline="\n").write(updated)
        print("[UPDATE] %s" % path)
        return 0

    if a.check:
        print("[NO-MARKER] %s" % path)
        return 1
    if not a.force:
        print("[REFUSE] %s 无标记块；先手工加 %s / %s，或加 --force 整体覆盖" % (path, BEGIN, END))
        return 2

    io.open(path, "w", encoding="utf-8", newline="\n").write(new_block)
    print("[OVERWRITE] %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
