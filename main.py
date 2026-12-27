from pathlib import Path

hostage_line = "Monday ate my alarm, drank my coffee, and left my keys in Friday's coat—I'm not late, I'm being held hostage by the calendar."
hostage_path = Path("/output/entry.txt")
hostage_path.parent.mkdir(parents=True, exist_ok=True)
hostage_path.write_text(hostage_line.strip(), encoding="utf-8")
