"""Checks every open-access resource URL live.

  python source/verify_links.py

Each URL is fetched with a normal browser user agent. Results are separated into
confirmed (2xx), dead (404/410/DNS/timeout), and bot-blocked (403/429/challenge).
Dead links fail the gate. Bot-blocked links are reported so they can be checked
in a real browser before shipping.
"""

from __future__ import annotations

import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "content", "open-access-resources.md")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0.0.0 Safari/537.36")


def main():
    with open(RES, "r", encoding="utf-8") as fh:
        text = fh.read()
    entries = re.findall(r"\|\s*(W\d{2})\s*\|\s*([^|]*?)\s*\|\s*(https?://[^|]+?)\s*\|", text)
    if len(entries) < 20:
        print("FAIL only %d resource entries parsed" % len(entries))
        return 1
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    confirmed, dead, blocked = [], [], []
    for wid, name, url in entries:
        url = url.strip()
        code = None
        err = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*"})
                with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
                    code = resp.getcode()
                    resp.read(2048)
                err = None
                break
            except urllib.error.HTTPError as exc:
                code = exc.code
                err = None
                if code in (403, 429):
                    break
                time.sleep(1.5)
            except Exception as exc:
                code = type(exc).__name__
                err = exc
                time.sleep(1.5)
        if err is None and code is not None and isinstance(code, int):
            if 200 <= code < 300:
                confirmed.append((wid, code, url))
            elif code in (403, 429):
                blocked.append((wid, code, url))
            else:
                dead.append((wid, code, url))
        else:
            dead.append((wid, code or "error", url))
    for wid, code, url in confirmed:
        print("OK   %s %s %s" % (wid, code, url))
    for wid, code, url in blocked:
        print("BLOCKED %s %s %s" % (wid, code, url))
    for wid, code, url in dead:
        print("FAIL %s %s %s" % (wid, code, url))
    print("confirmed=%d blocked=%d dead=%d" % (len(confirmed), len(blocked), len(dead)))
    if dead:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
