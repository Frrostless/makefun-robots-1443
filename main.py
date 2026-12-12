import os

# The Robots Moved In entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "The washing machine texts me when it's done, then texts my wife when I ignore it; even the laundry has an escalation policy."

assert 1 <= len(ENTRY) <= 240, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
