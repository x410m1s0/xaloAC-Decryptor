# xaloAC

Chromium browser data decryptor.

Extracts saved passwords, cookies, history and form data from Chrome, Edge, Brave and similar browsers.

## Requirements

- Python 3.11+
- Windows (for DPAPI / full support)

## Install

```bash
uv sync
```

## Usage

```bash
# CLI
uv run xaloac --cli path/to/browser/profile

# API
uv run xaloac --api

# GUI (Windows)
uv run xaloac --gui
```

## License

MIT
