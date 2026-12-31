"""ASGI entrypoint for Vercel and other Python web hosts."""

import os
import secrets
import tempfile
from pathlib import Path

# Vercel's deployed source directory is read-only. The existing application
# writes uploads, image files, and Excel exports relative to its working dir.
if os.environ.get("VERCEL"):
    runtime_dir = Path(tempfile.gettempdir()) / "stayfinder"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    os.chdir(runtime_dir)

import flet as ft

from SF283 import _local_settings, main

os.environ.setdefault(
    "FLET_SECRET_KEY",
    _local_settings.get("FLET_SECRET_KEY") or secrets.token_urlsafe(32),
)

# Export the web application instead of opening a browser or binding port 8550.
# Vercel supplies the HTTP/ASGI server and routes requests to this object.
app = ft.app(target=main, export_asgi_app=True, upload_dir=str(Path("uploads").resolve()))
