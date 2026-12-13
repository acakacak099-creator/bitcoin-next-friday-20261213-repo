import os

ENTRY = (
    "BTC closes Friday, Dec 18 at $47,250: quarterly options expiry "
    "pins price to max pain as dealer gamma hedging absorbs every push "
    "in holiday-thin spot books."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
