import os

# The alarm clock speaks for itself, and it kept the receipts.
ENTRY = (
    "I rang 11 times. You negotiated like a hostage negotiator, "
    "so I accepted your terms: five more minutes, forty times in a row."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
