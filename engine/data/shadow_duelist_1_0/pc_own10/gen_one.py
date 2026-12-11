# PC job 9d: one generate() run with the class + ascendancy locked, on the own10 image (1.0 data, PROVISIONAL).
import json, sys, time
sys.path.insert(0, "/app/engine")
from generate import generate, plan_build, options
cls, asc, out = sys.argv[1], sys.argv[2], sys.argv[3]
t0 = time.time()
res = generate({"class": cls, "ascendancy": asc}, workers=3)
json.dump({"class": cls, "ascendancy": asc, "seconds": round(time.time() - t0), "plan": plan_build(res),
           "options": options(res)}, open(out, "w"), indent=1, default=str)
print("DONE", asc, round(time.time() - t0), "s")
