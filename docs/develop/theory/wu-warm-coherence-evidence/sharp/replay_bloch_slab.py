"""Replay the authenticated lower-slab certificate with exact integer bounds."""
import gzip
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from bloch_cover import DOMAIN, CUTS, install, F
import integer_bernstein
import sharp_cover


def main():
    compressed = (Path(__file__).resolve().parent / "bloch-certificate.json.gz").read_bytes()
    assert hashlib.sha256(compressed).hexdigest() == (
        "5983024669533eac3bcaf1b0978907bb479ddb1a1d8ed7b1b1032056f998ab7a")
    raw = gzip.decompress(compressed)
    assert hashlib.sha256(raw).hexdigest() == (
        "c4f704adcff349b8eb3ec9f36bb300f34c1b0d8d0a9d02f9ed5ee2c1294a5d8f")
    with TemporaryDirectory(prefix="bloch-slab-") as directory:
        target = Path(directory) / "bloch-certificate.json"
        target.write_bytes(raw)
        install([(i, j, k, F(t), F(s))
                 for i, j, k, t, s in json.loads(CUTS.read_text())])
        sharp_cover.DOMAIN = DOMAIN
        sharp_cover.TARGET = target
        sharp_cover.h.bounds = integer_bernstein.bounds
        sharp_cover.verify()


if __name__ == "__main__":
    main()
