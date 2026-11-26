from dataclasses import dataclass, field


@dataclass(frozen=True)
class Subreddit:
    name: str  # exactly as Arctic Shift returns it in `subreddit`
    id: str


SUBREDDITS = {"politics": Subreddit("politics", "t5_2cneq")}


@dataclass
class Report:
    ok: bool
    rows: int
    problems: list[str] = field(default_factory=list)  # line number, id, field name only; never a value
    details: dict = field(default_factory=dict)
