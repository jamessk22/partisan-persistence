from pathlib import Path
import pandas as pd

PAPER_SNOPES = 8084

p = Path("data/interim/r1/snopes.jsonl")

df = pd.read_json(p, lines=True, convert_dates=False)

count = len(df)
print(f"Total snopes: {count} | % vs {PAPER_SNOPES}: {(count - PAPER_SNOPES) / PAPER_SNOPES:.3%}")

months = {"Sep": "2016-09", "Oct": "2016-10", "Nov": "2016-11", "Dec": "2016-12"}
for month, value in months.items():
    total = (df["created_utc"].str.startswith(value)).sum()
    print(f"Total snopes in {month}: {total}")

unique_parent = df["parent_id"].nunique()
print(f"Total snopes with unique parent_id: {unique_parent} | % vs {PAPER_SNOPES}: {(unique_parent - PAPER_SNOPES) / PAPER_SNOPES:.3%}")

unique_body = df["body"].nunique()
print(f"Total snopes with unique body: {unique_body} | % vs {PAPER_SNOPES}: {(unique_body - PAPER_SNOPES) / PAPER_SNOPES:.3%}")

unique = len(df.drop_duplicates(subset=["body"]).drop_duplicates(subset=["parent_id"]))
print(f"Total unique snopes: {unique} | % vs {PAPER_SNOPES}: {(unique - PAPER_SNOPES) / PAPER_SNOPES:.3%}")