from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


def read_docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as zf:
        xml = zf.read("word/document.xml")
    root = ET.fromstring(xml)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    texts = []
    for t in root.findall(".//w:t", ns):
        texts.append(t.text or "")
    return "".join(texts)


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        return read_docx_text(path)
    return path.read_text(encoding="utf-8")


def find_citations(text: str) -> list[int]:
    # Matches [1], <sup>[1]</sup>, and adjacent markers like [1][2].
    return [int(m.group(1)) for m in re.finditer(r"\[(\d{1,3})\]", text)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check first-appearance order of numeric citations.")
    parser.add_argument("path", type=Path)
    args = parser.parse_args()

    text = read_text(args.path)
    citations = find_citations(text)
    seen = []
    for n in citations:
        if n not in seen:
            seen.append(n)

    expected = list(range(1, len(seen) + 1))
    ok = seen == expected
    print(f"citations_total={len(citations)} unique_first_appearance={seen}")
    if ok:
        print("ordered_citations=OK")
    else:
        print(f"ordered_citations=FAIL expected_first_appearance={expected}")
        for idx, (actual, exp) in enumerate(zip(seen, expected), 1):
            if actual != exp:
                print(f"first_mismatch_position={idx} actual=[{actual}] expected=[{exp}]")
                break


if __name__ == "__main__":
    main()
