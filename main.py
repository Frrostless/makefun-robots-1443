import os

# The Robots Moved In entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "The automatic feeder knows the dog's dinner to the gram; the dog now sits by it at 5:59 and looks at me like I'm the backup system."

assert 1 <= len(ENTRY) <= 240, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
