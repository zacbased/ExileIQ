import base64
import zlib

import pytest

from exileiq.maxroll_import import decode_pob_share_code, import_maxroll_build


def test_decode_pob_share_code_returns_valid_xml():
    xml = b'<PathOfBuilding2><Build level="80" /></PathOfBuilding2>'
    code = base64.urlsafe_b64encode(zlib.compress(xml)).decode().rstrip("=")
    assert decode_pob_share_code(code) == xml


def test_decode_rejects_non_share_code():
    with pytest.raises(ValueError, match="valid PoB2 share code"):
        decode_pob_share_code("not-a-build")


def test_import_maxroll_build_downloads_and_saves_xml(monkeypatch, tmp_path):
    xml = b'<PathOfBuilding2><Build level="80" /></PathOfBuilding2>'
    code = base64.urlsafe_b64encode(zlib.compress(xml))
    class Response:
        def __enter__(self):
            return self
        def __exit__(self, *_args):
            return None
        def read(self, _limit):
            return code

    seen = {}
    def fake_urlopen(request, timeout):
        seen["url"] = request.full_url
        seen["timeout"] = timeout
        return Response()

    monkeypatch.setattr("exileiq.maxroll_import.urlopen", fake_urlopen)
    path = import_maxroll_build("https://maxroll.gg/poe2/pob/4w7iom02", tmp_path)
    assert path.name == "Maxroll-4w7iom02.xml"
    assert path.read_bytes() == xml
    assert seen["url"] == "https://maxroll.gg/poe2/api/pob/4w7iom02"


def test_import_rejects_unrecognized_url(tmp_path):
    with pytest.raises(ValueError, match="Maxroll PoB2 share link"):
        import_maxroll_build("https://example.com/build", tmp_path)
