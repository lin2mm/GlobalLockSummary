import subprocess

def run_cmd(cmd):
    return subprocess.check_output(cmd, shell=True, text=True).strip().splitlines()

# Files in local HEAD
local_files = set(run_cmd("git ls-tree -r --name-only HEAD"))
# Files in remote f5bae51
remote_files = set(run_cmd("git ls-tree -r --name-only origin/arena/01a0a966-globallocksummary"))

only_local = sorted(list(local_files - remote_files))
only_remote = sorted(list(remote_files - local_files))
both = sorted(list(local_files & remote_files))

# Check which files differ among common files
diff_files = sorted(run_cmd("git diff --name-only origin/arena/01a0a966-globallocksummary HEAD"))

print(f"Total files in local HEAD: {len(local_files)}")
print(f"Total files in remote: {len(remote_files)}")
print(f"1. Only in local HEAD: {len(only_local)}")
print(f"2. Only in remote f5bae51: {len(only_remote)}")
print(f"3. In both: {len(both)}")
print(f"4. Modified across branches: {len(diff_files)}")

print("\n--- Samples of Only Local ---")
for f in only_local[:10]:
    print(" +", f)

print("\n--- Samples of Only Remote ---")
for f in only_remote[:10]:
    print(" -", f)

print("\n--- Samples of Differing Common Files ---")
for f in diff_files[:15]:
    print(" ~", f)
