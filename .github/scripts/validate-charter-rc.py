#!/usr/bin/env python3
"""Fail-closed quality checks for the bilingual Eternal Wisdom Charter RC."""
from pathlib import Path
import argparse
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"
ERRORS = []

def fail(message):
    ERRORS.append(message)
    print(f"::error::{message}")

def run(*args):
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout

def source_checks(path, label):
    text = path.read_text(encoding="utf-8")
    if re.search(r"^<PARSED TEXT FOR PAGE:\s*\d+\s*/\s*\d+>\s*$", text, re.M):
        fail(f"{label}: source contains PDF page-extraction markers; restore/clean the canonical editable source before building.")
    if "\ufffd" in text or "\u25a1" in text:
        fail(f"{label}: source contains replacement or square placeholder characters.")
    if not text.strip():
        fail(f"{label}: source is empty.")

def check_pdf(path, label, require_persian=False):
    if not path.is_file() or path.stat().st_size < 5000:
        fail(f"{label}: PDF missing or implausibly small.")
        return
    info = run("pdfinfo", str(path))
    pages_match = re.search(r"^Pages:\s+(\d+)", info, re.M)
    if not pages_match or int(pages_match.group(1)) < 2:
        fail(f"{label}: could not verify a valid multi-page PDF.")
        return
    fonts = run("pdffonts", str(path))
    font_rows = [line for line in fonts.splitlines()[2:] if line.strip()]
    if not font_rows:
        fail(f"{label}: no font records found.")
    elif any(not re.search(r"\byes\b", row) for row in font_rows):
        fail(f"{label}: one or more PDF fonts are not embedded.")
    extracted = run("pdftotext", "-enc", "UTF-8", str(path), "-")
    if "\ufffd" in extracted or "\u25a1" in extracted:
        fail(f"{label}: extracted PDF text contains replacement/square glyphs.")
    if require_persian and not re.search(r"[\u0600-\u06ff]", extracted):
        fail(f"{label}: no Persian/Arabic-script text detected in extracted PDF.")
    print(f"Checked {label}: {pages_match.group(1)} pages; font embedding and text extraction inspected.")

def check_docx(path, label, require_persian=False):
    if not path.is_file() or path.stat().st_size < 2000:
        fail(f"{label}: DOCX missing or implausibly small.")
        return
    try:
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("word/document.xml")
        root = ET.fromstring(xml)
        text = "".join(node.text or "" for node in root.iter() if node.tag.endswith("}t"))
        if not text.strip():
            fail(f"{label}: document text is empty.")
        if "\ufffd" in text or "\u25a1" in text:
            fail(f"{label}: document contains replacement/square placeholder characters.")
        if require_persian and not re.search(r"[\u0600-\u06ff]", text):
            fail(f"{label}: no Persian/Arabic-script text found in DOCX.")
    except Exception as exc:
        fail(f"{label}: invalid DOCX package ({exc}).")

parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--source-only", action="store_true")
mode.add_argument("--artifacts-only", action="store_true")
args = parser.parse_args()

if args.source_only or not args.artifacts_only:
    source_checks(ROOT / "charter" / "CHARTER.md", "Persian source")
    source_checks(ROOT / "charter" / "CHARTER-EN.md", "English source")

if args.artifacts_only:
    check_pdf(DIST / "Eternal-Wisdom-Charter-FA-RC.pdf", "Persian PDF", True)
    check_pdf(DIST / "Eternal-Wisdom-Charter-EN-RC.pdf", "English PDF", True)
    check_docx(DIST / "Eternal-Wisdom-Charter-FA-RC.docx", "Persian DOCX", True)
    check_docx(DIST / "Eternal-Wisdom-Charter-EN-RC.docx", "English DOCX", True)

if ERRORS:
    print(f"Quality gate failed with {len(ERRORS)} error(s). No RC is eligible for release.")
    sys.exit(1)
print("Automated checks passed. Human visual review is still required.")
