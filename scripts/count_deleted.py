from pathlib import Path
import pyarrow.compute as pc
import pyarrow.parquet as pq

CORPUS = Path("data/corpus/arctic_shift")
TEXT_COLUMNS = {"comments": "body", "posts": "selftext"}

# Parekh et al. (2020), Table 1, r/politics. The paper doesn't say how it counted deletions.
PAPER_COUNTS = {"[deleted]": 194786, "[removed]": 140092}

totals = dict.fromkeys(PAPER_COUNTS, 0)
for kind, column in TEXT_COLUMNS.items():
    paths = sorted((CORPUS / kind / "subreddit=politics").glob("*.parquet"))
    if not paths:
        raise FileNotFoundError(f"No .parquet files for {kind} in {CORPUS}")

    for marker in totals:
        count = sum(pq.read_table(path, columns=[column], filters=pc.field(column) == marker).num_rows
                    for path in paths)
        totals[marker] += count
        print(f"{kind} {marker}: {count}")

for marker, paper in PAPER_COUNTS.items():
    print(f"Total {marker}: {totals[marker]} | paper: {paper} | difference: {totals[marker] - paper:+}")
