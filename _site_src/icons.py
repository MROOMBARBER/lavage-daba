"""Small outline symbols shared by the pages, including the WhatsApp link."""

SYMBOLS = {
    'phone': '<path d="m6 2.8 2.2-.2c.6 0 1.1.3 1.3 1l1 3.5c.2.7 0 1.3-.5 1.7L8.5 10a15 15 0 0 0 5.6 5.6l1.3-1.6c.4-.5 1-.7 1.6-.5l3.6 1c.6.2.9.6.9 1.2l-.2 2.2c-.1 2-1.8 3.6-3.9 3.4C9.8 20.4 3.6 14.3 2.7 6.7 2.4 4.6 4 3 6 2.8Z"/>',
    'pin': '<path d="M20 10c0 5.5-8 12-8 12S4 15.5 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 6.5V12l3.5 2"/>',
    'shield': '<path d="M12 2.5 20 6v5c0 5.6-3.5 8.8-8 10.8C7.5 19.8 4 16.6 4 11V6l8-3.5Z"/><path d="m8.6 11.9 2.3 2.3 4.8-5"/>',
    'arrow': '<path d="M3 12h17m-7-7 7 7-7 7"/>',
    'up': '<path d="M5 19 19 5M6 5h13v13"/>',
    'down': '<path d="M12 3v17m-7-7 7 7 7-7"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
    'close': '<path d="M5 5l14 14M5 19 19 5"/>',
    'check': '<path d="m4 12 5 5L20 6"/>',
    'plus': '<path d="M5 12h14M12 5v14"/>',
    'shine': '<path d="M10 3c1.5 7 2.5 8.1 9 9.5-6.5 1.4-7.5 2.4-9 9.5-1.3-7.1-2.4-8.1-9-9.5C7.6 11.1 8.7 10 10 3ZM19 1v6m-3-3h6m-2 13v4m-2-2h4"/>',
    'drop': '<path d="M12 2C10.1 5.5 5 10.7 5 14.5a7 7 0 0 0 14 0C19 10.7 13.9 5.5 12 2ZM8.5 14.5c.2 1.5 1.1 2.6 2.5 3"/>',
    'compare': '<rect x="2.5" y="4" width="7.5" height="16" rx="1.5"/><rect x="14" y="4" width="7.5" height="16" rx="1.5"/>',
    'star': '<path fill="currentColor" stroke="none" d="m12 1.4 3.3 6.7 7.4 1.1-5.4 5.2 1.3 7.4-6.6-3.5-6.6 3.5 1.3-7.4-5.4-5.2 7.4-1.1Z"/>',
    'wa': '<path stroke-width="1.95" d="M3.6 17.1a9.7 9.7 0 1 1 3.6 3.4L2 22l1.6-4.9Z"/><path fill="currentColor" stroke="none" d="M8.2 6.8c.2-.2.5-.3.9-.3h.5c.3 0 .5.2.7.7l1 2.4c.1.4-.1.6-.3.9l-.8.9c-.1.2.1.5.2.7.8 1.3 2 2.3 3.3 2.8.3.1.5 0 .7-.2l1-1.2c.2-.3.4-.3.8-.1l2.3 1.1c.3.2.3.3.3.6-.1 1.4-1.1 2.5-2.9 2.6-1.4 0-3.6-.8-5.6-2.5-1.5-1.3-3.5-3.7-3.5-5.7 0-1.1.6-2.1 1.4-2.7Z"/>',
}


def sprite():
    symbols = "".join(f'<symbol id="i-{key}" viewBox="0 0 24 24">{path}</symbol>'
                      for key, path in SYMBOLS.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="0" height="0" class="sprite">{symbols}</svg>'


def icon(key):
    if key not in SYMBOLS:
        raise KeyError(key)
    return f'<svg aria-hidden="true" class="ico" viewBox="0 0 24 24"><use href="#i-{key}"/></svg>'
