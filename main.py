from pathlib import Path

monday_mess_line = "Monday ate my alarm, hid my keys in yesterday's jeans, and left one sock in charge of negotiations."
monday_mess_path = Path("/output/entry.txt")
monday_mess_path.parent.mkdir(parents=True, exist_ok=True)
monday_mess_path.write_text(monday_mess_line.strip())
