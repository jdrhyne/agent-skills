#!/usr/bin/env bash
set -euo pipefail
exec python3 - "$@" <<'PY'
from itertools import islice
import os
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def public_url(value):
    url = urlsplit(value)
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.password is not None or url.query or url.fragment
            or url.port not in (443, None)):
        raise ValueError("expected an HTTPS URL without credentials, query or fragment")
    return url


def main():
    if len(sys.argv) not in (4, 5):
        raise ValueError("usage: download_gallery.sh <urls_file> <output_dir> <referer> [1-8]")
    source, output, referer = sys.argv[1:4]
    origin = public_url(referer)
    host = os.environ.get("GALLERY_IMAGE_HOST", origin.hostname).lower()
    workers = int(sys.argv[4]) if len(sys.argv) == 5 else 4
    if not 1 <= workers <= 8:
        raise ValueError("parallel downloads must be between 1 and 8")

    directory = Path(output)
    urls = {}
    for line in Path(source).read_text().splitlines():
        if not line.strip():
            continue
        value = line.strip()
        url = public_url(value)
        name = url.path.rsplit("/", 1)[-1]
        if url.hostname != host or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._%-]*", name):
            raise ValueError("URL outside approved host or unsupported image filename")
        key = name.casefold()
        if key in urls and urls[key][0] != value:
            raise ValueError("two image URLs share a filename; choose separate batches")
        urls[key] = (value, name)

    directory.mkdir(parents=True, exist_ok=True)
    def download(item):
        value, name = item
        destination = directory / name
        if destination.is_symlink() or (destination.exists() and not destination.is_file()):
            raise ValueError(f"unexpected output entry: {name}")
        if destination.is_file():
            return "skipped"
        req = Request(value, headers={"Referer": referer})
        with build_opener(NoRedirect).open(req, timeout=30) as response:
            if not response.headers.get_content_type().startswith("image/"):
                raise ValueError(f"response is not an image: {name}")
            with tempfile.NamedTemporaryFile(dir=directory) as temp:
                size = 0
                while chunk := response.read(65536):
                    temp.write(chunk)
                    size += len(chunk)
                if not size:
                    raise ValueError(f"empty image: {name}")
                expected = response.headers.get("Content-Length")
                if expected is not None and size != int(expected):
                    raise ValueError(f"incomplete image: {name}")
                temp.flush()
                try:
                    os.link(temp.name, destination)
                except FileExistsError:
                    return "skipped"
        return "saved"

    results = []
    items = iter(urls.values())
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while batch := list(islice(items, workers)):
            results.extend(pool.map(download, batch))
    print(f"Saved {results.count('saved')}, skipped {results.count('skipped')} existing.")


try:
    main()
except HTTPError as error:
    sys.exit(f"Download failed with HTTP {error.code}")
except (OSError, URLError, ValueError) as error:
    sys.exit(f"Download failed: {error}")
PY
