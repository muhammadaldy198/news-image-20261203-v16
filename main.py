import shutil
from pathlib import Path

# Thursday 3 December 2026 world news in one image (76 stories).
src = Path(__file__).with_name("entry.png")
dst = Path("/output/entry.png")
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, dst)
print(f"wrote {dst} ({dst.stat().st_size} bytes)")
