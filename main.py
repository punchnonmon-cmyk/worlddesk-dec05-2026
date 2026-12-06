from pathlib import Path
import os

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
source = Path(__file__).with_name("entry.png")
(out / "entry.png").write_bytes(source.read_bytes())
