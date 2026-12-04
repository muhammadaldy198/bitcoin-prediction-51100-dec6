# Bitcoin price call for the Dec 6 close.
import os

ENTRY = (
    "BTC closes Dec 6 at $51,100: the $49,369 second low held above the "
    "$49,000 shelf, so shorts cover toward the $52,900 realized-price "
    "ceiling and $51,100 is that range's midpoint. Wrong on a close "
    "under $49,369, which opens $47,500."
)

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
