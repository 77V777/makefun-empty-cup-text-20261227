import os
TEXT = "hi. it's me, your mug. empty since noon. the 3pm meeting is in 4 minutes and i am the only one here who can save you. refill. now."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
