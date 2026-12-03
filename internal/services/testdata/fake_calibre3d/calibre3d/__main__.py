"""Fake calibre3d command line: plano, centrar, medir <nombre>, patron <nombre> --real L A E and demo, writing files shaped like the real ones.

FAKE_CALIBRE_FAIL=1 makes every command fail as a missing camera would, and FAKE_CALIBRE_NO_COLOR=1
leaves a measurement's capture without its colour picture.
"""

import json
import os
import struct
import sys
import zipfile
import zlib
from datetime import datetime
from pathlib import Path


def png(path: Path, rgb=(30, 120, 200), width=8, height=4) -> None:
	"""Write a small solid PNG."""
	def chunk(kind, data):
		return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
	raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
	header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
	path.parent.mkdir(parents=True, exist_ok=True)
	path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def npy(shape: tuple, descr: str, data: bytes) -> bytes:
	"""An array in numpy's .npy format, version 1."""
	header = repr({"descr": descr, "fortran_order": False, "shape": shape}).encode("latin1")
	header += b" " * (63 - (10 + len(header)) % 64) + b"\n"
	return b"\x93NUMPY\x01\x00" + struct.pack("<H", len(header)) + header + data


def captura(path: Path, rgb=(150, 110, 70), width=8, height=4) -> None:
	"""Write a capture as numpy.savez_compressed does: depth and, unless told not to, colour."""
	with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
		archive.writestr("prof_mm.npy", npy((height, width), "<f4", bytes(4 * width * height)))
		if os.environ.get("FAKE_CALIBRE_NO_COLOR") != "1":
			archive.writestr("color.npy", npy((height, width, 3), "|u1", bytes(rgb) * width * height))


def now() -> str:
	return datetime.now().isoformat(timespec="seconds")


def plano(folder: Path) -> None:
	folder.mkdir(parents=True, exist_ok=True)
	info = {"normal": [0, 0, -1], "d": 133.0, "altura_camara_mm": 133.0, "rms_mm": 0.04, "cobertura": 1.0, "fecha": now()}
	(folder / "plano.json").write_text(json.dumps(info))
	print("Plano guardado: cámara a 133.0 mm, ruido 0.040 mm RMS, 100% de la imagen en el plano.")


def medir(folder: Path, nombre: str) -> None:
	resultados = folder / "resultados"
	resultado = {"largo_mm": 61.234, "ancho_mm": 40.5, "espesor_mm": 19.875, "feret_max_mm": 62.0, "aviso": ["Pieza lejos del centro"]}
	datos = {"nombre": nombre, "fecha": now(), "resultado": resultado, "bruto": resultado, "correccion": {}}
	resultados.mkdir(parents=True, exist_ok=True)
	(resultados / f"{nombre}.json").write_text(json.dumps(datos, ensure_ascii=False))
	png(resultados / f"{nombre}_mapa.png", (200, 60, 30))
	png(resultados / f"{nombre}_vista.png")
	if folder.name == "datos":  # the real one saves the capture only when it used the camera, never in the demo
		captura(resultados / f"{nombre}_captura.npz")
	print("  Largo   :   61.234 mm")
	print(f"Resultados en {resultados}/{nombre}.*")


def patron(folder: Path, nombre: str, real: list) -> None:
	"""Add the pattern to calibracion.json with a fixed correction, as the real one adds and refits."""
	ruta = folder / "calibracion.json"
	cal = json.loads(ruta.read_text()) if ruta.exists() else {"patrones": []}
	largo, ancho, espesor = (float(size) for size in real)
	medido = {"largo": largo - 1, "ancho": ancho - 1, "espesor": espesor}
	cal["patrones"].append({"nombre": nombre, "real": {"largo": largo, "ancho": ancho, "espesor": espesor}, "medido": medido, "fecha": now()})
	cal["correccion"] = {"k_xy": 1.0, "off_xy": 1.0, "k_z": 1.0, "off_z": 0.0}
	folder.mkdir(parents=True, exist_ok=True)
	ruta.write_text(json.dumps(cal, ensure_ascii=False))
	png(folder / "resultados" / f"patron_{nombre}_vista.png")
	print(f"Patrón '{nombre}': medido L={largo - 1:.3f} A={ancho - 1:.3f} E={espesor:.3f}")
	print(f"Corrección actual: L,A = 1.00000·x +1.000   E = 1.00000·x +0.000  ({len(cal['patrones'])} patrones)")


def main(argv) -> int:
	if os.environ.get("FAKE_CALIBRE_FAIL") == "1":
		print("RuntimeError: No device connected", file=sys.stderr)
		return 1
	command = argv[0]
	if command == "plano":
		plano(Path("datos"))
	elif command == "centrar":
		png(Path("datos") / "resultados" / "centrado_vista.png")
		print("Centrado (dentro de 2.0 mm). Fija la plantilla.")
	elif command == "medir":
		medir(Path("datos"), argv[1])
	elif command == "patron":
		if argv[2:3] != ["--real"] or len(argv) != 6:
			print("uso: patron <nombre> --real LARGO ANCHO ESPESOR", file=sys.stderr)
			return 2
		patron(Path("datos"), argv[1], argv[3:6])
	elif command == "demo":
		plano(Path("demo"))
		medir(Path("demo"), "demo_canto")
	else:
		print(f"orden desconocida: {command}", file=sys.stderr)
		return 2
	return 0


if __name__ == "__main__":
	sys.exit(main(sys.argv[1:]))
