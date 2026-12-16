from pathlib import Path

LINE = "I have sat on your face for 11 minutes. The bowl has been empty since 2:47. This is not a drill, human.\n"

def main():
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
