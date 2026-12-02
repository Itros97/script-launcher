"""Writing PNG files with the standard library alone, shared by capture.py and photo.py."""

import struct
import zlib
from pathlib import Path


def png_chunk(kind: bytes, data: bytes) -> bytes:
	"""One PNG chunk: length, type, data and CRC."""
	return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def write_png(path: Path, width: int, height: int, rgb: bytes) -> None:
	"""Write tightly packed 8-bit RGB rows as a PNG file."""
	row = width * 3
	raw = b"".join(b"\x00" + rgb[y * row : (y + 1) * row] for y in range(height))
	header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
	png = b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", header) + png_chunk(b"IDAT", zlib.compress(raw, 6)) + png_chunk(b"IEND", b"")
	path.write_bytes(png)
