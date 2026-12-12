import os

# The Robots Moved In entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "Our robot vacuum has mapped the house so well that Dad now asks it where his glasses are, and it pauses like it's disappointed."

assert 1 <= len(ENTRY) <= 240, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
