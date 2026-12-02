"""Build external citations from the validated public source catalog."""

from html import escape

from catalog import sources


def external(source_id, label):
    url = escape(sources()[source_id]["url"], quote=True)
    return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{escape(label)} ↗</a>'
