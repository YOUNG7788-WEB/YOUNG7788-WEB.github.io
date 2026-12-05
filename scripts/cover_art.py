"""Paths and responsive markup shared by cards and article mastheads."""

from html import escape

CARD_SIZES = '(max-width: 800px) 50vw, (max-width: 1280px) 31vw, 390px'
ARTICLE_SIZES = '(max-width: 30rem) 36vw, (max-width: 46rem) min(90vw, 480px), (max-width: 96rem) 32vw, 520px'
PREVIEW_SIZES = '(max-width: 680px) calc(100vw - 34px), 440px'


def cover_files(article_id):
    prefix = f'assets/night-prints/{article_id}'
    return f'{prefix}-960.webp', f'{prefix}-1536.webp'


def cover_sources(article_id, sizes):
    compact, large = cover_files(article_id)
    return f'src="/{compact}" srcset="/{compact} 960w, /{large} 1536w" sizes="{escape(sizes, quote=True)}"'
