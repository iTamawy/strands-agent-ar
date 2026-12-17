"""أداة قراءة صفحات الويب والسيرفرات المحلية — قراءة بس.

Read-only tool: GET a URL and return its text. Works for both live
websites and local servers on your home network (the agent runs on
your machine, so it can reach anything your machine can reach):

    fetch_url("https://example.com")
    fetch_url("http://192.168.1.10:8080/status")

It never sends data, never logs in, and never changes anything.
"""

import urllib.request

from strands import tool

MAX_CHARS = 8000


@tool
def fetch_url(url: str) -> str:
    """Fetch the text of a web page or a local server URL.

    Use it to read a live website or to check a local server
    (e.g. a status page on your home network). Read-only: it never
    sends data, never logs in, and never changes anything.

    Args:
        url: The full URL to fetch, e.g. "https://example.com"
             or "http://192.168.1.10:8080/status".

    Returns:
        str: The page text (first 8000 characters), or an error message.
    """
    req = urllib.request.Request(url, headers={"User-Agent": "strands-agent-ar"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read().decode("utf-8", errors="ignore")
    except Exception as e:
        return f"Could not fetch {url}: {e}"
    text = " ".join(raw.split())
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS] + "... (truncated)"
    return text
