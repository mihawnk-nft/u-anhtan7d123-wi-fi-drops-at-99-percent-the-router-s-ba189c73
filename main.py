# Entry for make.fun: "Wi-Fi Drops at 99 Percent: The Router's
# Funniest One-Line Excuse".
#
# Pure Python standard library, deterministic: the same bytes on every
# run, no randomness, no network, no input. Writes one line (87 of the
# allowed 180 characters) to /output/entry.txt.
import os

LINE = (
    "I stopped at 99%: the last 1% saw your download history "
    "and entered witness protection."
)


def main():
    targets = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir not in targets:
        targets.append(env_dir)
    written = False
    for out in targets:
        try:
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            written = True
        except OSError:
            continue
    if not written:
        # Last resort for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
