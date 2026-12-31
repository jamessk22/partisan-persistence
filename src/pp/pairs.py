from pathlib import Path
from pp import SEED
import pandas as pd
import json
import csv
import random

def resolve_targets(snopes: list[dict], corpus: Path) -> dict[str, dict | None]:
    comment_pref = "t1_"
    post_pref = "t3_"
    
    targets: dict[str, dict | None] = {snope["parent_id"]: None for snope in snopes}
    
    post_ids = {snope["parent_id"].removeprefix(post_pref) for snope in snopes if snope["parent_id"].startswith(post_pref)}
    comment_ids  = {snope["parent_id"].removeprefix(comment_pref) for snope in snopes if snope["parent_id"].startswith(comment_pref)}

    for path in sorted((corpus / "posts" / "subreddit=politics").glob("*.parquet")):
        month = pd.read_parquet(path, columns=["id", "title", "selftext", "url", "created_utc"])
        month = month[month["id"].isin(post_ids)]
        month["created_utc"] = month["created_utc"].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        for i in month.itertuples():
            targets[post_pref + str(i.id)] = {"id": i.id, "title": i.title, "selftext": i.selftext, "url": i.url, "created_utc": i.created_utc}

    for path in sorted((corpus / "comments" / "subreddit=politics").glob("*.parquet")):
        month = pd.read_parquet(path, columns=["id", "body", "created_utc"])
        month = month[month["id"].isin(comment_ids)]
        month["created_utc"] = month["created_utc"].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        for i in month.itertuples():
            targets[comment_pref + str(i.id)] = {"id": i.id, "body": i.body, "created_utc": i.created_utc}

    return targets


def is_recoverable(target: dict | None) -> bool:
    if not target:
        return False
    if "body" in target:
        return target["body"] != "[deleted]" and target["body"] != "[removed]"
    else:
        return target["selftext"] != "[deleted]" and target["selftext"] != "[removed]"


def build_pairs(snopes: list[dict], targets: dict[str, dict | None]) -> list[dict]:
    pairs = []
    for snope in snopes:
        temp = {}
        temp["snope_id"] = snope["id"]
        temp["parent_id"] = snope["parent_id"]
        temp["snope_text"] = snope["body"]

        target = targets[snope["parent_id"]]
        if target is None:
            temp["target_text"] = ""
        elif "body" in target:
            temp["target_text"] = target["body"]
        else:
            if target["selftext"] != "":
                temp["target_text"] = f"Title: {target["title"]} | Selftext: {target["selftext"]}"
            else:
                temp["target_text"] = f"Title: {target["title"]} | Url: {target["url"]}"

        temp["recoverable"] = is_recoverable(target)
        pairs.append(temp)
    return pairs


def sample_pairs(pairs: list[dict], n: int = 100, seed: int = SEED) -> list[dict]:
    sample = sorted(pairs, key=lambda x: x["snope_id"])
    return random.Random(seed).sample(sample, n)


if __name__ == "__main__":
    snopes_path = Path("data/interim/r1/snopes.jsonl")
    sample_path = Path("data/labels/r1_pilot.csv")
    sample_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(snopes_path, encoding="utf-8") as file:
        snopes = [json.loads(line) for line in file]
    targets = resolve_targets(snopes, Path("data/corpus/arctic_shift"))
    snope_sample = sample_pairs(build_pairs(snopes, targets))

    with open(sample_path, mode="x", newline="", encoding="utf-8") as sample:
        fieldnames = ["snope_id", "parent_id", "target_text", "snope_text", "label", "seconds", "notes"]
        writer = csv.DictWriter(
            sample,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(snope_sample)
