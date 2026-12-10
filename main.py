"""make.fun bounty entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt.
"""
import os

LINE = "Your session has expired. Four hours of unsaved work have just been promoted to memory. Please log in again to forget them properly."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
