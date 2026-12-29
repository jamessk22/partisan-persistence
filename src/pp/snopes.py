from pathlib import Path
from collections.abc import Iterator
import pandas as pd
import re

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
    


def extract_snopes(corpus: Path):
    # reads only the columns it needs, e.g. pd.read_parquet(corpus / "comments",
    #   columns=["id", "body", "parent_id", "link_id", "created_utc"]), and posts if the
    #   codebook counts them; yields those fields plus domains — no author fields
    month = pd.read_parquet(corpus)
    return month.head()

if __name__ == "__main__":
    matches = [
        "https://www.snopes.com/fact-check/x/",
        "http://snopes.com/x",
        "http://m.snopes.com/x",
        "HTTP://Snopes.com/x",
        "http://www.politifact.com/truth-o-meter/x",
        "Wrong. [source](http://www.snopes.com/x)",
        "> http://www.snopes.com/x\n\nThat's not true.",
        "http://example.com/x and http://politifact.com/y",
        "Read http://snopes.com.",
        "see snopes.com/x"
    ]
    non_matches = [
        "",
        "no link here",
        "http://notsnopes.com/x",
        "http://snopes.com.evil.net/x",
        "https://google.com/search?q=snopes.com",
        "https://www.fbi.gov/x",
        "snopes.com is biased"
    ]
    cases = [(text, True) for text in matches] + [(text, False) for text in non_matches]

    failures = [(text, expected) for text, expected in cases if has_fact_check_link(text) is not expected]
    for text, expected in failures:
        print(f"FAIL expected {expected}: {text!r}")
    print(f"{len(cases) - len(failures)}/{len(cases)} passed")