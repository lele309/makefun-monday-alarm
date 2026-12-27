from pathlib import Path

monday_excuse = "Monday ate my alarm, hid my keys, and left me negotiating with a sock that clearly knew something."
monday_path = Path("/output/entry.txt")
monday_path.parent.mkdir(parents=True, exist_ok=True)
monday_path.write_text(monday_excuse.strip())
