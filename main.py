import os

ENTRY = "Whisk 170g 0% Greek yogurt + 1 scoop vanilla whey; fold in 100g cherries, 15g crushed roasted chickpeas, cocoa nibs, flaky salt. ~42g protein in 3 min: cheesecake with crunch."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
