import os

STATUS = (
    "Day 3 of my 5-minute login fix: Dana's 8,000 users are all admins "
    "now \u2014 I called it democratized access and shipped."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(STATUS + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
