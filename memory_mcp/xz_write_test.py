import pathlib
import sys
import time

sys.path.insert(0, "/app/memory_mcp")
import backend  # noqa: E402

stamp = str(int(time.time()))
tag = "XZTEST" + stamp
title = "小智写入测试 " + tag
content = "这是一条由语音助手写入链路测试生成的记忆 %s，用于验证 memory_write 与 memory_correct。" % tag

print("WRITE >>>")
out = backend.memory_write(title, content, tags="测试," + tag, importance=0.4)
print(out)

ids = []
for line in out.splitlines():
    if "ID:" in line:
        ids.append(line.split("ID:")[1].split("）")[0].strip())
mid = ids[0] if ids else None

print("RECALL >>>")
print(backend.memory_recall(tag, 3)[:400])

if mid:
    print("CORRECT >>>")
    out2 = backend.memory_correct(mid, content + " 已由 memory_correct 更正。", note="写入链路测试")
    print(out2)
    for line in out2.splitlines():
        if "ID:" in line:
            nid = line.split("ID:")[1].split("（")[0].strip()
            if nid and nid not in ids:
                ids.append(nid)

print("IDS:", ids)
pathlib.Path("/app/.xz_test_ids.txt").write_text("\n".join(ids) + "\n")