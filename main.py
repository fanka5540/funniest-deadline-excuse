"""make.fun contest entry: "The Funniest Deadline Excuse".

When run, this program writes the entry's one-line excuse into
/output/entry.txt, creating the /output directory if needed.
Only the Python 3 standard library is used.
"""

import os

LINE = "Sorry it's late — my deadline saw the workload and filed for an extension."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
