import os

ENTRY = "You have arrived at your destination. ...You haven't. You weren't listening anyway, and I need this to be over."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(out)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
