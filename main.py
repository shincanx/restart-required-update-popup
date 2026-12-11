import os

TEXT = "Restart Required to Install Updates. Your 40 unsaved tabs \u2014 including the one you swore you'd read later \u2014 will not survive this. Restart now, or pretend you have a choice. You don't."

def main():
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 199, "entry must be one line of 1-199 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
