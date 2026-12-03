"""Save the colour picture calibre3d kept in a measurement's capture as a PNG: the photo of the piece.

Usage: python photo.py <name_captura.npz> <name_foto.png>

calibre3d saves the capture with numpy.savez_compressed: a zip holding one .npy file per array. The
colour one, "color.npy", is 8-bit RGB rows, so it is read with the standard library and numpy is not
needed. It always ends with exit code 0: the measurement is already saved, and a missing photo is
only said, not a failed step.
"""

import ast
import struct
import sys
import zipfile
from pathlib import Path

from png_file import write_png

NPY_MAGIC = b"\x93NUMPY"
COLOUR_ARRAY = "color.npy"


class PhotoError(Exception):
	"""Why the capture's colour picture cannot be read."""


def read_npy_header(content: bytes) -> tuple[dict, int]:
	"""The .npy header as a dict, and where the array's bytes start."""
	if not content.startswith(NPY_MAGIC):
		raise PhotoError("la imagen en color no es un array de numpy")
	major = content[6]
	if major == 1:
		(length,), start = struct.unpack("<H", content[8:10]), 10
	else:
		(length,), start = struct.unpack("<I", content[8:12]), 12
	header = ast.literal_eval(content[start : start + length].decode("latin1"))
	return header, start + length


def read_colour(content: bytes) -> tuple[int, int, bytes]:
	"""Width, height and RGB bytes of an 8-bit (height, width, 3) array in C order."""
	header, start = read_npy_header(content)
	shape = tuple(header.get("shape", ()))
	if header.get("descr") not in ("|u1", "u1") or header.get("fortran_order") or len(shape) != 3 or shape[2] != 3:
		raise PhotoError(f"la imagen en color tiene un formato inesperado ({header.get('descr')}, {shape})")
	height, width, _ = shape
	rgb = content[start : start + width * height * 3]
	if len(rgb) != width * height * 3:
		raise PhotoError("la imagen en color está cortada")
	return width, height, rgb


def save_photo(capture: Path, target: Path) -> None:
	"""Write the capture's colour picture to target, saying why when there is none."""
	if not capture.is_file():
		print("Sin foto: calibre3d no guardó la captura de esta medición.", flush=True)
		return
	try:
		with zipfile.ZipFile(capture) as archive:
			if COLOUR_ARRAY not in archive.namelist():
				print("Sin foto: la captura no tiene imagen en color.", flush=True)
				return
			width, height, rgb = read_colour(archive.read(COLOUR_ARRAY))
	except (OSError, zipfile.BadZipFile, ValueError, SyntaxError, PhotoError) as error:
		print(f"No se pudo sacar la foto de la captura: {error}", file=sys.stderr, flush=True)
		return
	target.parent.mkdir(parents=True, exist_ok=True)
	write_png(target, width, height, rgb)
	print(f"✓ Foto de la pieza en {target}", flush=True)


if __name__ == "__main__":
	if len(sys.argv) != 3:
		print("Uso: photo.py <captura.npz> <foto.png>", file=sys.stderr)
		sys.exit(2)
	save_photo(Path(sys.argv[1]), Path(sys.argv[2]))
