import os

# Grandma signs her text, reassures the family she got to church,
# and saves her little vanity for the very last words.
LINE = (
    "This is Grandma, dear. I waved at the church security camera "
    "so you'd see I arrived safely, and looking nice."
)

out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
