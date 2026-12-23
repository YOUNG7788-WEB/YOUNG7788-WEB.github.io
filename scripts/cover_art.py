"""Paths and responsive markup shared by cards and article mastheads."""

from html import escape
from pathlib import Path

CARD_SIZES = '(max-width: 800px) 50vw, (max-width: 1280px) 31vw, 390px'
ARTICLE_SIZES = '(max-width: 46rem) 93vw, min(41vw, 39rem)'
PREVIEW_SIZES = '(max-width: 680px) calc(100vw - 34px), 440px'
COVER_DIRECTORY = 'assets/night-prints/paper-20261212'
SITE_ROOT = Path(__file__).resolve().parents[1]


def cover_files(article_id):
    prefix = f'{COVER_DIRECTORY}/{article_id}'
    if not (SITE_ROOT / f'{prefix}-960.webp').is_file():
        prefix = f'assets/night-prints/{article_id}'
    return f'{prefix}-960.webp', f'{prefix}-1536.webp'


def cover_vector(article_id):
    name = f'assets/night-prints/plates/{article_id}.svg'
    return name if (SITE_ROOT / name).is_file() else cover_files(article_id)[1]


def cover_sources(article_id, sizes):
    compact, large = cover_files(article_id)
    vector = cover_vector(article_id)
    if vector.endswith('.svg'):
        # Direct vector illustration: resolution-independent and much smaller
        # than either backwards-compatible raster rendition.
        return f'src="/{vector}" srcset="/{vector} 3840w" sizes="{escape(sizes, quote=True)}"'
    return f'src="/{compact}" srcset="/{compact} 960w, /{large} 1536w" sizes="{escape(sizes, quote=True)}"'
