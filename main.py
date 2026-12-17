"""Write one funny, realistic prediction about ordinary life in 2030."""

import os


PREDICTION = (
    "2030 headline: Local dad finally defeats the smart-home thermostat "
    "after a three-year war, celebrates by opening a window."
)


def main() -> None:
    line = " ".join(PREDICTION.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"prediction must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must fit on one line")
    if "2030" not in line:
        raise ValueError("prediction must be about the world in 2030")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise RuntimeError("entry.txt read-back did not match the prediction")


if __name__ == "__main__":
    main()
