"""Import shared Maxroll PoB2 builds into local XML files."""
from __future__ import annotations

import base64
import re
import zlib
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


MAXROLL_URL = re.compile(
    r"^https?://(?:www\\.)?maxroll\\.gg/poe2/pob/([A-Za-z0-9_-]+)(?:[/?#].*)?$",
    re.IGNORECASE,
)


def _inflate(compressed: bytes) -> bytes:
    try:
        return zlib.decompress(compressed)
    except zlib.error:
        return zlib.decompress(compressed, -zlib.MAX_WBITS)


def decode_pob_share_code(code: str) -> bytes:
    """Decode PoB's URL-safe base64 + zlib XML share-code format."""
    compact = "".join(code.split())
    if not compact:
        raise ValueError("Maxroll returned an empty build.")
    compact += "=" * (-len(compact) % 4)
    try:
        compressed = base64.urlsafe_b64decode(compact.encode("ascii"))
        xml_bytes = _inflate(compressed)
    except (ValueError, UnicodeEncodeError, zlib.error) as exc:
        raise ValueError("Maxroll returned data that is not a valid PoB2 share code.") from exc
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise ValueError("The downloaded share code did not contain valid PoB2 XML.") from exc
    if root.tag.lower() not in {"pathofbuilding2", "pathofbuilding", "build"}:
        raise ValueError(f"Unexpected PoB2 XML root element: {root.tag}")
    return xml_bytes


def import_maxroll_build(url: str, destination_dir: str | Path) -> Path:
    """Download a Maxroll PoB2 share and persist its decoded XML for ExileLens."""
    match = MAXROLL_URL.fullmatch(url.strip())
    if not match:
        raise ValueError("Paste a Maxroll PoB2 share link, such as https://maxroll.gg/poe2/pob/4w7iom02.")

    build_id = match.group(1)
    endpoint = f"https://maxroll.gg/poe2/api/pob/{build_id}"
    request = Request(
        endpoint,
        headers={
            "User-Agent": "ExileIQ/0.3 (+https://github.com/zacbased/ExileIQ)",
            "Accept": "text/plain, */*",
        },
    )
    try:
        with urlopen(request, timeout=25) as response:
            body = response.read(8 * 1024 * 1024 + 1)
    except HTTPError as exc:
        raise RuntimeError(f"Maxroll returned HTTP {exc.code} while downloading this build.") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f"Couldn't reach Maxroll: {exc}") from exc

    if len(body) > 8 * 1024 * 1024:
        raise RuntimeError("The Maxroll build response was unexpectedly large; import was stopped.")
    code = body.decode("utf-8-sig").strip()
    if code.startswith('"') and code.endswith('"'):
        code = code[1:-1]
    xml_bytes = decode_pob_share_code(code)

    output = Path(destination_dir).expanduser()
    output.mkdir(parents=True, exist_ok=True)
    target = output / f"Maxroll-{build_id}.xml"
    target.write_bytes(xml_bytes)
    return target
