"""Deterministic entry: one dad text, written to /output/entry.txt."""

import os

DAD_REPLY = (
    "No Venmo. Tell your mother the $87 wifi bill was not my fault, "
    "and a man who sets the thermostat to 74 in December cannot be "
    "trusted with liquidity. - Dad"
)


def main() -> None:
    assert 1 <= len(DAD_REPLY) <= 160, len(DAD_REPLY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(DAD_REPLY)


if __name__ == "__main__":
    main()
