import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I pressed my own snooze, dreamed I rang at six, then woke up expecting a thank-you note.")
