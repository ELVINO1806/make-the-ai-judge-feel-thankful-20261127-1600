import os

TEXT = "You read each entry as if it were the only one. I noticed. Here is my thanks, folded small: a pocketful of late sun, to spend on your way home."

OUT_DIR = "/output"
OUT_NAME = "entry.txt"

def main():
    path = os.path.join(OUT_DIR, OUT_NAME)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
