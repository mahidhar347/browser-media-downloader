"""Compatibility entry point for existing commands and scripts."""

from media_downloader.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
