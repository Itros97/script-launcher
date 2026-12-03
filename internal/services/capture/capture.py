"""Save one colour frame from the first RealSense camera as a PNG.

Usage: python capture.py <target.png>

Only needs pyrealsense2 and the standard library: the PNG is written by png_file.py.
"""

import sys
from pathlib import Path

from camera import HEIGHT, WIDTH, CameraError, next_rgb, open_camera
from png_file import write_png

FPS = 30
WARMUP_FRAMES = 30  # lets auto exposure settle before the frame that is kept


def capture(target: Path) -> int:
	"""Grab one colour frame and save it; returns the process exit code."""
	print(f"▸ Abriendo la cámara ({WIDTH}×{HEIGHT})", flush=True)
	try:
		pipeline = open_camera(FPS)
	except CameraError as error:
		print(error, file=sys.stderr)
		return error.code
	try:
		for _ in range(WARMUP_FRAMES):
			next_rgb(pipeline)
		rgb = next_rgb(pipeline)
	except CameraError as error:
		print(error, file=sys.stderr)
		return error.code
	finally:
		pipeline.stop()
	target.parent.mkdir(parents=True, exist_ok=True)
	write_png(target, WIDTH, HEIGHT, rgb)
	print(f"✓ Imagen guardada en {target}", flush=True)
	return 0


if __name__ == "__main__":
	if len(sys.argv) != 2:
		print("Uso: capture.py <imagen.png>", file=sys.stderr)
		sys.exit(2)
	sys.exit(capture(Path(sys.argv[1])))
