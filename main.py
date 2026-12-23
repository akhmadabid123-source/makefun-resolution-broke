"""Broken-resolution one-liner entry; deterministic, no network."""
import os

ENTRY = ("I resolved to meal-prep every Sunday; by 12:04 I'd eaten Monday's "
         "chicken over the sink and called it quality control.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
