"""One Line to Your Boss You'd Never Send.

Writes a single line (at most 200 characters) to /output/entry.txt.
The moment: the boss who calls the team "a family", denies PTO for a
sister's wedding, then asks for Christmas cover because family comes first.
"""

import os

LINE = (
    "You called us a family, denied my PTO for my sister's wedding, "
    "then asked me to cover Christmas Eve because 'family comes first' "
    "— so when's the inheritance, Dad?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
