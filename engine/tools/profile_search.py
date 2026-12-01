"""Profile the build search (generate.generate): wall time per round and PoB time per (round, command).
python tools/profile_search.py "Acolyte of Chayula build" [workers]
PoB time is summed over the worker threads, so a round's PoB total can exceed its wall time."""
import sys, os, time, threading, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pob as P
from prompt import parse_prompt
from generate import generate
from check_prompt import catalog

cur = {"round": "setup"}
acc = collections.defaultdict(lambda: [0.0, 0])
lock = threading.Lock()
orig = P.PoB.send
def send(self, cmd, **kw):
    t = time.perf_counter()
    try: return orig(self, cmd, **kw)
    finally:
        dt = time.perf_counter() - t
        with lock:
            a = acc[(cur["round"], cmd)]; a[0] += dt; a[1] += 1
P.PoB.send = send

walls = []   # (round label, start time)
t0 = time.time()
def progress(ev):
    if ev.get("step") == "round":
        cur["round"] = f"{ev['round']}"
        walls.append((f"{ev['round']} {ev.get('label', '')}", time.time()))
def log(*a):
    print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)

req = dict(parse_prompt(sys.argv[1], catalog())["request"])
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 6
walls.append(("setup", t0))
result = generate(req, workers=workers, log=log, progress=progress)
end = time.time()
print(f"TOTAL {end - t0:.0f}s workers {workers}")
for i, (label, ts) in enumerate(walls):
    nxt = walls[i + 1][1] if i + 1 < len(walls) else end
    print(f"ROUND {nxt - ts:7.0f}s  {label[:90]}")
by_round = collections.defaultdict(lambda: [0.0, 0])
for (rnd, cmd), (dt, n) in acc.items(): by_round[rnd][0] += dt; by_round[rnd][1] += n
for rnd, (dt, n) in sorted(by_round.items(), key=lambda x: -x[1][0]): print(f"POB  round {rnd:<6} {dt:8.0f}s {n:7} calls")
for (rnd, cmd), (dt, n) in sorted(acc.items(), key=lambda x: -x[1][0])[:25]:
    print(f"CMD  round {rnd:<6} {cmd:<22} {dt:8.0f}s {n:7} calls {dt / n * 1000:6.0f} ms/call")
