import subprocess
import re

terms = ["彻底", "极致", "真正", "极易", "必须", "实测", "已核实", "已核对", "保证", "一定"]

print("=== RAW COUNTS IN content/ AND _site/ ===")
for t in terms:
    c_out = subprocess.run(f"grep -rn \"{t}\" content/ | grep -v 'width: 100%' | wc -l", shell=True, capture_output=True, text=True).stdout.strip()
    s_out = subprocess.run(f"grep -rn \"{t}\" _site/ | grep -v 'width: 100%' | wc -l", shell=True, capture_output=True, text=True).stdout.strip()
    print(f"{t}: content={c_out}, _site={s_out}")

print("\n=== EXACT MATCHES IN content/ FOR: 彻底, 极致, 真正, 极易 ===")
for t in ["彻底", "极致", "真正", "极易"]:
    res = subprocess.run(f"grep -rn \"{t}\" content/", shell=True, capture_output=True, text=True).stdout.strip()
    if res:
        print(f"\n--- TERM: {t} ---")
        for line in res.split("\n")[:20]:
            print(line)
