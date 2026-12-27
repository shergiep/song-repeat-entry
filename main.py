from pathlib import Path

LINE = (
    "Golden Hour by JVKE: I replay the last chorus on night rides, "
    "waiting for that soft piano to fade like the streetlights outside my window."
)
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE + "\n", encoding="utf-8")
