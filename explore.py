"""Preview in a sandbox. External connections require an explicit command-line flag."""
from pathlib import Path
import os
import re
import sys
import json
from urllib.parse import urlsplit
import httpx
from originchain import Client
from run import QUESTIONS

def required(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit("Set " + name + " using a secret manager or a private shell.")
    return value


def get(url, **options):
    response = httpx.get(url, timeout=20, follow_redirects=False, **options)
    if not response.is_success:
        raise SystemExit(f"Service returned HTTP {response.status_code}. Check permissions and endpoint.")
    return response.json()


with Client.from_env() as db:
    selected = db.sql.run(QUESTIONS[1]).rows

print("OriginChainDB sample",selected)
if sys.argv[1:] == ["--fetch"]:
    work = required("OPENALEX_WORK")
    if not re.fullmatch(r"W[0-9]+",work):
        raise SystemExit("Expected a W followed by digits")
    article = get("https://api.openalex.org/works/"+work)
    print(article["id"], article["cited_by_count"])
