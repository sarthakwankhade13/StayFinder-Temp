"""Private StayFinder photos. Only persistent object references belong in rows."""

from pathlib import Path
from uuid import uuid4

BUCKET = "stayfinder-photos"
PREFIX = f"storage://{BUCKET}/"
MAX_BYTES = 3 * 1024 * 1024


def is_stored(photo):
    return isinstance(photo, str) and photo.startswith(PREFIX)


def prepare_photo(source):
    with Path(source).open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Choose a photo smaller than 3 MiB.")
    if data.startswith(b"\xff\xd8\xff"):
        extension, mime = "jpg", "image/jpeg"
    elif data.startswith(b"\x89PNG\r\n\x1a\n"):
        extension, mime = "png", "image/png"
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        extension, mime = "webp", "image/webp"
    else:
        raise ValueError("Choose a JPEG, PNG, or WebP photo.")
    return data, extension, mime


def save_photo(client, folder, prepared):
    if client is None:
        raise RuntimeError("Photo storage is not configured")
    data, extension, mime = prepared
    key = f"{folder}/{uuid4().hex}.{extension}"
    client.storage.from_(BUCKET).upload(key, data, {"content-type": mime})
    return PREFIX + key


def read_photo(client, photo):
    if is_stored(photo):
        return client.storage.from_(BUCKET).download(photo[len(PREFIX):])
    # Legacy rows refer to photos in these two local directories.
    path = Path(photo).resolve()
    if not any(path.is_relative_to(Path(folder).resolve()) for folder in ("profiles", "room_images")):
        raise ValueError("Unknown photo location")
    return path.read_bytes()
