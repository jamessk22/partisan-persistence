from pathlib import Path
from collections.abc import Iterator
import pandas as pd
import re
import json

FACT_CHECK_DOMAINS: tuple[str, ...] = ("snopes.com", "politifact.com")

def has_fact_check_link(text: str) -> bool:
    # returns if there is a FACT_CHECK_DOMAINS link; handles http/https, www., m., subdomains, markdown links
    text = text.lower()
    
    pattern = r"(?:https?://|www\.)([a-z0-9.-]+)"
    path_pattern = r"([a-z0-9.-]+)/"
    hosts = re.findall(pattern, text) + re.findall(path_pattern, text)

    for host in hosts:
        host = host.rstrip(".")
        for domain in FACT_CHECK_DOMAINS:
            if host == domain or host.endswith("." + domain):
                return True
    return False
    

def extract_snopes(subreddit_dir: Path) -> Iterator[dict]:
    """Yield one dict for each comment that links to a fact-checking site.

    Takes one subreddit's comments folder (the one holding the monthly Parquet files) and loads one
    month at a time, in date order. Each dict has id, body, parent_id, link_id and created_utc (a
    UTC string such as 2016-09-01T01:13:46Z). No author fields.
    """
    paths = sorted(subreddit_dir.glob("*.parquet"))

    if not paths:
        raise FileNotFoundError(f"No .parquet files in {subreddit_dir}")

    for path in paths:
        month = pd.read_parquet(path, columns=["id", "body", "parent_id", "link_id", "created_utc"])
        month = month[month["body"].map(has_fact_check_link)]
        month["created_utc"] = month["created_utc"].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        yield from month.to_dict("records")


if __name__ == "__main__":
    # write snopes.jsonl
    data_path = Path("data/corpus/arctic_shift/comments/subreddit=politics")

    output = Path("data/interim/r1/snopes.jsonl")
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "w", encoding="utf-8") as out:
        for row in extract_snopes(data_path):
            out.write(json.dumps(row) + "\n")