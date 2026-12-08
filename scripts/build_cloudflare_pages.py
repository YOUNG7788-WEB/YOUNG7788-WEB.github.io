"""Build the public ZIP for Cloudflare Pages Direct Upload."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from check_site_security import validate


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "zhangyoung-notes-public.zip"
PUBLIC_FILES = (
    "index.html", "404.html", "article.html", "lite.html", "app.js",
    "article.js", "favicon.svg", "feed.xml", "robots.txt", "search-index.json",
)
PUBLIC_DIRECTORIES = ("assets", "en", "posts")
HEADERS = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: no-referrer

/feed.xml
  Content-Type: application/rss+xml; charset=utf-8
"""


def main():
    validate(ROOT)
    files = [ROOT / name for name in PUBLIC_FILES]
    for directory in PUBLIC_DIRECTORIES:
        files.extend(path for path in (ROOT / directory).rglob("*") if path.is_file())

    with TemporaryDirectory(dir=ROOT) as temporary_directory:
        staged = Path(temporary_directory) / OUTPUT.name
        with ZipFile(staged, "w", ZIP_DEFLATED) as archive:
            for path in sorted(files):
                if path.resolve() != path:
                    raise ValueError(f"Unexpected linked file: {path.relative_to(ROOT)}")
                archive.write(path, path.relative_to(ROOT).as_posix())
            archive.writestr("_headers", HEADERS)
        staged.replace(OUTPUT)
    print(f"Packed {len(files) + 1} public files into {OUTPUT.name}")


if __name__ == "__main__":
    main()
