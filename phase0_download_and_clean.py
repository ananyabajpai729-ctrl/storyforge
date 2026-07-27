"""
StoryForge — Phase 0: Corpus Download & Cleaning
--------------------------------------------------
Downloads the classic speculative-fiction corpus from Project Gutenberg,
strips the license header/footer, and saves clean text files.
"""

import json
import re
import time
from pathlib import Path

import requests

BOOKS = [
    {"slug": "shelley_frankenstein",    "title": "Frankenstein",                          "author": "Mary Shelley",       "id": 84},
    {"slug": "wells_time_machine",      "title": "The Time Machine",                      "author": "H. G. Wells",        "id": 35},
    {"slug": "wells_war_of_the_worlds", "title": "The War of the Worlds",                 "author": "H. G. Wells",        "id": 36},
    {"slug": "wells_doctor_moreau",     "title": "The Island of Doctor Moreau",           "author": "H. G. Wells",        "id": 159},
    {"slug": "verne_20000_leagues",     "title": "Twenty Thousand Leagues Under the Sea", "author": "Jules Verne",        "id": 164},
    {"slug": "verne_80_days",           "title": "Around the World in Eighty Days",       "author": "Jules Verne",        "id": 103},
    {"slug": "stevenson_jekyll_hyde",   "title": "Strange Case of Dr Jekyll and Mr Hyde", "author": "R. L. Stevenson",    "id": 43},
    {"slug": "doyle_lost_world",        "title": "The Lost World",                        "author": "Arthur Conan Doyle", "id": 139},
    {"slug": "poe_works_vol1",          "title": "The Works of Edgar Allan Poe, Vol. 1",  "author": "Edgar Allan Poe",    "id": 2147},
    {"slug": "poe_works_vol2",          "title": "The Works of Edgar Allan Poe, Vol. 2",  "author": "Edgar Allan Poe",    "id": 2148},
]

URL_TEMPLATE = "https://www.gutenberg.org/ebooks/{id}.txt.utf-8"

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

START_RE = re.compile(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", re.IGNORECASE | re.DOTALL)
END_RE = re.compile(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", re.IGNORECASE | re.DOTALL)


def strip_gutenberg_boilerplate(raw_text: str) -> str:
    start_match = START_RE.search(raw_text)
    end_match = END_RE.search(raw_text)
    start_idx = start_match.end() if start_match else 0
    end_idx = end_match.start() if end_match else len(raw_text)
    return raw_text[start_idx:end_idx].strip()


def normalize_whitespace(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def download_book(book: dict) -> str:
    url = URL_TEMPLATE.format(id=book["id"])
    resp = requests.get(url, timeout=30, headers={"User-Agent": "StoryForge-corpus-builder/1.0"})
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def main():
    manifest = []
    all_cleaned = []

    for book in BOOKS:
        print(f"Downloading: {book['title']} ({book['author']}) [id={book['id']}] ...")
        try:
            raw = download_book(book)
        except requests.RequestException as e:
            print(f"  !! Failed to download {book['title']}: {e}")
            continue

        cleaned = strip_gutenberg_boilerplate(raw)
        cleaned = normalize_whitespace(cleaned)

        out_path = RAW_DIR / f"{book['slug']}.txt"
        out_path.write_text(cleaned, encoding="utf-8")

        word_count = len(cleaned.split())
        manifest.append({
            "slug": book["slug"], "title": book["title"], "author": book["author"],
            "gutenberg_id": book["id"], "word_count": word_count, "path": str(out_path),
        })
        all_cleaned.append(f"\n\n===== {book['title']} by {book['author']} =====\n\n{cleaned}")
        print(f"  -> {word_count:,} words saved to {out_path}")
        time.sleep(1)

    Path("data/corpus.txt").write_text("".join(all_cleaned), encoding="utf-8")
    Path("data/corpus_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    total_words = sum(m["word_count"] for m in manifest)
    print("\n----------------------------------------")
    print(f"Done. {len(manifest)}/{len(BOOKS)} books downloaded.")
    print(f"Total corpus size: {total_words:,} words")


if __name__ == "__main__":
    main()