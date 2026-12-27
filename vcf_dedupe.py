import sys

cards = [c.strip() for c in sys.stdin.read().split("END:VCARD") if c.strip()]
seen, dupes = set(), 0
for card in cards:
    if card in seen:
        dupes += 1
    seen.add(card)
print(f"unique | {'#' * min(len(seen), 40)} ({len(seen)})")
print(f"dupes  | {'#' * min(dupes, 40)} ({dupes})")