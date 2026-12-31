from pp.pairs import resolve_targets, sample_pairs, build_pairs
from collections import Counter
from pathlib import Path
import pandas as pd
import json
import csv

snopes_path = Path("data/interim/r1/snopes.jsonl")
sample_path = Path("data/labels/r1_pilot.csv")

with open(snopes_path, encoding="utf-8") as file:
    snopes = [json.loads(line) for line in file]

targets = resolve_targets(snopes, Path("data/corpus/arctic_shift"))
pairs = build_pairs(snopes, targets)
snope_sample = sample_pairs(pairs)

def get_recoverable():
    with open(sample_path, mode="r", encoding="utf-8") as sample:
        reader = csv.DictReader(sample)
        for csv_row, sample_row in zip(reader, snope_sample, strict=True):
            if csv_row["snope_id"] != sample_row["snope_id"]:
                raise ValueError("Pilot sample does not match new sample")

    total = sum(p.get("recoverable") == True for p in pairs)
    sample_total = sum(s.get("recoverable") == True for s in snope_sample)

    print(f"Number of recoverable total pairs: {total} | Percentage: {total/len(pairs):.3%}")
    print(f"Number of recoverable sample pairs: {sample_total} | Percentage: {sample_total/len(snope_sample):.3%}")

def get_missing_targets():
    post_ct = 0
    comment_ct = 0

    post_pref = "t3_"
    comment_pref = "t1_"

    missing = [snope for snope in snopes if targets[snope["parent_id"]] is None]

    posts = pd.read_parquet("data/corpus/arctic_shift/posts/subreddit=politics/2016-09.parquet", columns=["id"])
    posts["converted_id"] = [int(value, 36) for value in posts["id"]]
    posts_min = posts["converted_id"].min()

    comments = pd.read_parquet("data/corpus/arctic_shift/comments/subreddit=politics/2016-09.parquet", columns=["id"])
    comments["converted_id"] = [int(value, 36) for value in comments["id"]]
    comments_min = comments["converted_id"].min()

    for entry in missing:
        if entry["parent_id"].startswith(post_pref) and int(entry["parent_id"].removeprefix(post_pref), 36) < posts_min:
            post_ct += 1
        elif entry["parent_id"].startswith(comment_pref) and int(entry["parent_id"].removeprefix(comment_pref), 36) < comments_min:
            comment_ct += 1

    print(f"Target posts before Sep: {post_ct}")
    print(f"Target comments before Sep: {comment_ct}")  
    print(f"Total targets before Sep: {post_ct + comment_ct}")


def get_repeated_snope_text():
    snope_texts = [snope["snope_text"] for snope in snope_sample]
    print(f"Num duplicated snope sample body text: {len(snope_texts) - len(set(snope_texts))}")

    counts = Counter([pair["snope_text"] for pair in pairs])
    total = sum(counts[each["snope_text"]] > 1 for each in snope_sample)

    print(f"Num sample body texts duplicated in full snope corpus: {total}")


def get_max_pairs_thread():
    link_id = []
    for snope in snope_sample:
        link_id.append(next((row["link_id"] for row in snopes if row["id"] == snope["snope_id"]), None))

    print(f"Most pairs that come from one thread: {pd.Series(link_id).value_counts().max()}")
        
get_recoverable()
get_missing_targets()
get_repeated_snope_text()
get_max_pairs_thread()