import os

# Entry for make.fun: Turn $25 Into More in 7 Days: One Line.
# The brief: one line, at most 240 characters, judged pairwise on a lawful,
# concrete, plausible plan — what is bought, at what price, how the $25 is
# split, a checkable target, a first step that starts today, and a fallback
# if the first attempt does not pay. The pick of three drafts: thrift-store
# mechanical keyboards are cheap, cleanable in an evening, and resell at a
# well-known markup; the day-5 price drop is the built-in fallback. Writes the line to /output/entry.txt.
LINE = "Buy 12 dusty mechanical keyboards at thrift stores for $2 each ($24), clean and photograph them tonight, list tomorrow at $15 each on eBay and Marketplace — target $120+ by day 7; anything unsold drops to $9 on day 5."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
