"""Offline batch download regressions using a mock HTTPS transport."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "download_gallery.sh"
TRANSPORT = """import io, os, urllib.request
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError
class Response(io.BytesIO):
    def __init__(self, name):
        super().__init__(b'image payload')
        self.headers = Message()
        self.headers['Content-Type'] = 'text/html' if name == 'bad.jpg' else 'image/jpeg'
class Opener:
    def open(self, request, timeout):
        name = request.full_url.rsplit('/', 1)[-1]
        with Path(os.environ['REQUEST_LOG']).open('a') as output:
            print(name, file=output)
        if name == 'limit.jpg':
            raise HTTPError(request.full_url, 429, 'Slow down', {}, None)
        return Response(name)
urllib.request.build_opener = lambda handler: Opener()
"""


class DownloaderTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.log = self.root / "requests"
        (self.root / "sitecustomize.py").write_text(TRANSPORT)

    def run_list(self, *paths):
        urls = ["https://images.example/" + path for path in paths]
        (self.root / "urls.txt").write_text("\n".join(urls))
        return subprocess.run(["bash", str(SCRIPT), "urls.txt", "out", "https://gallery.example/", "1"],
                              cwd=self.root, env={**os.environ, "PYTHONPATH": str(self.root),
                              "REQUEST_LOG": str(self.log), "GALLERY_IMAGE_HOST": "images.example"},
                              capture_output=True, text=True)

    def test_stops_after_first_rate_limit(self):
        result = self.run_list("limit.jpg", "later.jpg")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("429", result.stderr)
        self.assertEqual(self.log.read_text().splitlines(), ["limit.jpg"])

    def test_saves_once_and_skips_existing(self):
        self.assertEqual(self.run_list("a.jpg").returncode, 0)
        self.assertEqual((self.root / "out" / "a.jpg").read_bytes(), b"image payload")
        self.assertIn("skipped 1", self.run_list("a.jpg").stdout)
        self.assertEqual(self.log.read_text().splitlines(), ["a.jpg"])

    def test_rejects_signed_urls_duplicate_names_and_nonimages(self):
        self.assertNotEqual(self.run_list("a.jpg?credential=fixture").returncode, 0)
        self.assertNotEqual(self.run_list("x/a.jpg", "y/a.jpg").returncode, 0)
        self.assertFalse(self.log.exists())
        self.assertNotEqual(self.run_list("bad.jpg").returncode, 0)
        self.assertFalse((self.root / "out" / "bad.jpg").exists())
