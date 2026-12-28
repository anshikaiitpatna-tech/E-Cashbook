"""Custom two-tone SVG icons for the home shortcut tiles (works offline)."""

from urllib.parse import quote

# name: (soft tile colour, ink colour, svg shapes). {c} = ink colour.
_ICONS = {
    "home": ("#efe7fb", "#5f259f",
        '<path d="M5 10.5 12 5l7 5.500V19a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1z" fill="{c}" fill-opacity=".18"/>'
        '<path d="M3 11.500 12 4.500l9 7M5.500 10v10h13V10M10 20v-5h4v5"/>'),
    "cashbook": ("#e3f0ff", "#1d5fb8",
        '<rect x="5" y="3" width="14" height="18" rx="2.500" fill="{c}" fill-opacity=".18"/>'
        '<path d="M8.500 3v18M12 8h4M12 12h4"/>'),
    "periods": ("#e1f5ee", "#0b7a5c",
        '<rect x="3" y="6" width="18" height="14" rx="3" fill="{c}" fill-opacity=".18"/>'
        '<path d="M6 6l10-3 1 3M21 11h-5a2 2 0 0 0 0 4h5"/>'),
    "advances": ("#fff0dc", "#b25e09",
        '<rect x="3" y="6" width="18" height="12" rx="2.500" fill="{c}" fill-opacity=".18"/>'
        '<circle cx="12" cy="12" r="2.800"/><path d="M6.500 9.500v.010M17.500 14.500v.010"/>'),
    "bank": ("#e8eafd", "#3f47b5",
        '<path d="M4 9 12 4l8 5z" fill="{c}" fill-opacity=".18"/>'
        '<path d="M4 9 12 4l8 5zM6.500 12v5M12 12v5M17.500 12v5M4 20h16"/>'),
    "brs": ("#fde8ef", "#b3245c",
        '<rect x="5" y="4" width="14" height="17" rx="2.500" fill="{c}" fill-opacity=".18"/>'
        '<path d="M9 3h6v3H9zM8.500 13.500l2.500 2.500 4.500-5"/>'),
    "admin": ("#e9edf2", "#44546a",
        '<path d="M12 3 5 6v5.500c0 4.500 3 7.800 7 9.500 4-1.700 7-5 7-9.500V6z" fill="{c}" fill-opacity=".18"/>'
        '<circle cx="12" cy="10" r="2.300"/><path d="M8.500 16.500c.8-4 6.200-4 7 0"/>'),
}


def nav_icon_css() -> str:
    rules = []
    for name, (tint, ink, shapes) in _ICONS.items():
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
            f'stroke="{ink}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
            f"{shapes.format(c=ink)}</svg>"
        )
        rules.append(
            f'.st-key-nav_{name} button::before {{ background: {tint} url("data:image/svg+xml,{quote(svg)}") '
            f"center / 30px no-repeat; }}"
        )
    return "\n".join(rules)
