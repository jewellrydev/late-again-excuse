import os

ENTRY = "Sorry I'm late \u2014 my neighbour's parrot memorised my door code, locked me out, and spent half an hour ordering takeaway in my voice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
