import os

# One sentence, 124 of the 200-char cap: one destructive act + one consequence
# with specific details (Friday, 23:40, Saturday, the quoted word 'hi').
ENTRY = "I'm sorry I deleted your Friday deploy at 23:40 and your customers spent all Saturday staring at a page that just said 'hi'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
