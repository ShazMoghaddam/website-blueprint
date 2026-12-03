"""Photos on a public site must not carry metadata, which can include where they were taken."""

from pathlib import Path

import pytest

PHOTOS = sorted((Path(__file__).resolve().parent.parent / "mockups" / "photos").glob("*"))
# Markers of metadata blocks: EXIF (camera, date, GPS), XMP and IPTC.
MARKERS = (b"Exif\x00\x00", b"EXIF", b"XMP ", b"<x:xmpmeta", b"Photoshop 3.0", b"8BIM")


@pytest.mark.parametrize("path", PHOTOS, ids=lambda p: p.name)
def test_photo_has_no_metadata(path):
    assert path.suffix == ".webp", f"{path.name}: use WebP, sized for its slot"
    data = path.read_bytes()
    found = [m.decode("latin-1") for m in MARKERS if m in data]
    assert not found, f"{path.name} still has metadata ({', '.join(found)}): strip it before adding"
