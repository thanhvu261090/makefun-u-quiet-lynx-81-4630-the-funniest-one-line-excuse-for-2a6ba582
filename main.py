"""Write one funny snooze excuse (<=120 chars) to entry.txt and print it."""

import os

ENTRY = "Look, the cat puked at 5:40, I cleaned it like a hero, and heroes get one snooze — I checked, I absolutely didn't."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
