import sys

sys.path.insert(0, "/app/memory_mcp")
import backend  # noqa: E402

out = backend.memory_recall("子皓名字", 2)
print("RECALL >>>")
print(out[:700])
print("<<<")

mid = None
for line in out.splitlines():
    if "ID:" in line:
        mid = line.split("ID:")[1].split("|")[0].strip()
        break
print("memory_id:", mid)
if mid:
    print("GET >>>")
    print(backend.memory_get(mid)[:500])
    print("<<<")
print("NEG >>>")
print(backend.memory_recall("量子引力火锅配方", 3)[:200])