import json

TIMEOUT_BODY = '{"data":null,"error":"Timeout. Maybe slow down a bit"}'
VALIDATION_BODY = '{"error":"Validation error: after must be an integer"}'
HTML_BODY = "<html><body>503 Service Unavailable</body></html>"


class FakeResponse:
    def __init__(self, status_code: int, text: str, headers: dict | None = None):
        self.status_code = status_code
        self.text = text
        self.content = text.encode("utf-8")
        self.headers = headers or {}

    def json(self):
        return json.loads(self.text)


class FakeArctic:
    """Behaves like Arctic Shift's /search: exclusive after/before, `{"data": [...]}`,
    ascending only with sort=asc (descending otherwise, as the real API does).

    `failures` maps a 1-based call number to an exception to raise, or to a
    (status, body) or (status, body, headers) tuple to return instead of a page.
    """

    def __init__(self, records: list[dict], page_size: int = 100, failures: dict | None = None):
        self.records = sorted(records, key=lambda r: r["created_utc"])
        self.page_size = page_size
        self.failures = failures or {}
        self.calls = 0
        self.requests: list[tuple[str, dict]] = []

    def get(self, url, params=None, timeout=None, **kwargs):
        self.calls += 1
        params = dict(params or {})
        self.requests.append((url, params))
        failure = self.failures.get(self.calls)
        if isinstance(failure, BaseException):
            raise failure
        if failure is not None:
            return FakeResponse(*failure)
        after, before, limit = params.get("after"), params.get("before"), params.get("limit")
        if not isinstance(after, int) or not isinstance(before, int):
            return FakeResponse(400, VALIDATION_BODY)
        if limit == "auto":
            count = self.page_size
        elif isinstance(limit, int) and 1 <= limit <= 100:
            count = min(limit, self.page_size)
        else:
            return FakeResponse(400, '{"error":"Validation error: limit"}')
        window = [r for r in self.records if after < r["created_utc"] < before]
        if params.get("sort") != "asc":
            window.reverse()
        page = [dict(r) for r in window[:count]]
        return FakeResponse(200, json.dumps({"data": page}))
