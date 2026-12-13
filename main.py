import os

ENTRY_LINE = (
    "At 7:58 my stapler, Deborah, unionized; "
    "I spent nine minutes negotiating paperclip benefits and lost."
)
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def write_entry():
    text = ENTRY_LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length out of range")
    payload = text + "\n"
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(os.path.join(OUTPUT_DIR, OUTPUT_NAME), "w", encoding="utf-8") as handle:
            handle.write(payload)
    except Exception:
        try:
            with open(OUTPUT_NAME, "w", encoding="utf-8") as handle:
                handle.write(payload)
        except Exception:
            pass


def main():
    write_entry()


if __name__ == "__main__":
    main()
