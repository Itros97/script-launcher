# Calibre3D

---

The Calibre3D profile is for the calibre3d project: a Python program that measures pieces with a
RealSense camera. It is meant for people who have never used a terminal: choose the project's
folder once, press one button, and everything it needs is installed.

## Using it

1. Choose **Calibre3D** in the profile selector.
2. Press **Elegir carpeta** and choose the folder of the calibre3d project (the one that holds the
   `calibre3d` package and `prueba.sh`). It is remembered.
3. Press **Preparar entorno**. The installation shows on the right, line by line.
4. When it ends, the status turns **Listo**.

## Which requirements file is installed

The camera library has a different name on each computer, so there is one requirements file per
platform. **Preparar entorno** installs the first of these the project has:

1. This computer's own file: `requirements-macos.txt` on a Mac, `requirements-linux.txt` anywhere
   else.
2. `requirements.txt`.

The **Entorno** card says which one ("Se instalará requirements-macos.txt."). A project can carry
both platform files and work on both computers; an old `requirements.txt` that only works on Linux
is then ignored on the Mac without touching it.

When the project has none, the card says "Sin requirements.txt: se usará la plantilla de macOS" (or
Linux), and **Preparar entorno** first writes that computer's template into the project and then
installs it.

| Package | `requirements-linux.txt` | `requirements-macos.txt` | Why |
|---|---|---|---|
| `numpy>=1.24` | ✓ | ✓ | Point clouds and depth images. |
| `scipy>=1.10` | ✓ | ✓ | Fitting the plane, segmenting and measuring the piece. |
| `matplotlib>=3.7` | ✓ | ✓ | The thickness heat maps and the views (PNG). |
| `pyrealsense2>=2.55` | ✓ | | The RealSense camera; **Ver cámara** and **Guardar imagen** need it too. |
| `pyrealsense2-macosx>=2.56` | | ✓ (Apple silicon only) | The same camera library. Intel publishes no macOS wheels, so `pyrealsense2` cannot be installed on a Mac at all; this community build imports the same way (`import pyrealsense2`) and needs macOS 15 or later. |

On an Intel Mac the camera line's condition (`platform_machine == "arm64"`) skips it, and the rest
still works (**Demo sin cámara** included).

A requirements file that lists no packages (only comments or blank lines) installs nothing and
skips pip, so it needs no internet. The **Plantilla Linux** and **Plantilla macOS** buttons write
those templates into the project without installing, to add to the project's repository or to
compare. They never overwrite a file: if it already exists they say so and leave it as it is.

## The status

| Status | Means | What to do |
|---|---|---|
| 🔴 Sin proyecto | No folder chosen, or it is gone. | Press **Elegir carpeta**. |
| 🔴 Sin entorno | The folder has no `.venv`. | Press **Preparar entorno**. |
| 🟠 Incompleto | `.venv` exists, but `import calibre3d` fails in it. | Read the reason under the status (below). |

When the environment is incomplete, the card says why, from what Python answered:

| Reason shown | Means |
|---|---|
| En esta carpeta no está el programa calibre3d | The folder chosen is not the one with the `calibre3d` package: choose the project's folder, the one with `prueba.sh`. |
| Esta carpeta tiene prueba.sh pero le falta la carpeta calibre3d/ | The right folder, but only `prueba.sh` was copied: copy the whole project, `calibre3d/` included. |
| Falta la librería X: añade Y a requirements.txt | calibre3d imports a library that is not installed; Y is its pip name (`cv2` → `opencv-python`). |
| Error al cargar calibre3d: … | Another error while importing; the text is Python's last line. |
| 🟢 Listo | `import calibre3d` works in `.venv`. | Nothing. |

The status is checked when the profile is first shown, when a folder is chosen, when an
installation ends, and when you press **Comprobar**. It is not checked on every frame: the check
starts Python once, which takes a moment.

## What "Preparar entorno" does

In the project folder, one after the other, stopping at the first that fails:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-macos.txt   # or -linux, or requirements.txt
```

The file is picked as described above; without any it writes the template first. With one that lists no
packages it only creates `.venv` and says there was nothing to install. An
existing `.venv` is reused, not deleted. Pressing it again on a ready environment (**Volver a
preparar**) installs whatever is missing.

It needs an internet connection. The environment is always made with the launcher's own Python 3.12
on Linux (x86-64, ARM) and macOS (Apple silicon, Intel), so every computer runs the same, tested
version. The **Python** card, the first one, shows whether it is installed and offers **Instalar
Python 3.12**; while it is missing that is the primary button and **Preparar entorno** is a quiet
one, and pressing **Preparar entorno** anyway downloads Python first.

The download is a ready-made Python from
[python-build-standalone](https://github.com/astral-sh/python-build-standalone): no installer and
no password. Its checksum is pinned in `internal/domain/python_download.go`, so a damaged or altered
file is refused, and it is unpacked through a sibling folder, so a cut connection never leaves a
half-installed Python. It lives in `python-3.12.15/` inside the config folder
(`~/.config/script-launcher/` on Linux, `~/Library/Application Support/script-launcher/` on macOS)
and every project uses it.

On any other computer the card is hidden and the computer's own `python3` is used (on macOS the
python.org or Homebrew one; Apple's `/usr/bin/python3` does not count, since without the developer
tools it only opens a dialog).

## Calibrating and measuring

Once the status is **Listo**, the **Medir** card runs calibre3d's steps in order, each with what to
do before pressing it:

| Button | Runs | Do first |
|---|---|---|
| **1. Plano** | `python -m calibre3d plano` | Leave the mat empty. Once done, it says when and how noisy ("Hecho el 1 nov, 22:10 · ruido 0,04 mm"), from `datos/plano.json`. |
| **2. Centrar** | `python -m calibre3d centrar` | Put a coin on the cross. Its output says how far to move the mat; `centrado_vista.png` shows under it. |
| **3. Patrón** | `python -m calibre3d patron <name> --real L A E` | Put a piece of known size inside the circle. It asks for the pattern's name and its real length, width and thickness in mm (decimal point or comma). Beside the button: "Sin calibrar", or how many patterns there are and the correction they give ("2 patrones · L,A ×1,0012 +0,95 mm · E ×1,0000 +0,02 mm"), from `datos/calibracion.json`. `patron_<name>_vista.png` shows under its output. |
| **4. Medir** | `python -m calibre3d medir <name>`, then the photo (below) | Put the piece inside the circle. It asks for the piece's name (letters, digits, `-`, `_`); a name already measured is refused, so no result is overwritten. Without a plane it says "Haz primero el plano", but lets you go on, as calibre3d does. |
| **Demo sin cámara** | `python -m calibre3d demo` | Nothing: it measures a simulated piece, to try everything without the camera. |

While a step runs, its output shows live in **Actividad** and the other steps, the photo and the
camera wait. The live camera is closed before each step (with a notice), since calibre3d needs the
camera alone.

When **Medir** or the demo ends well, the launcher reads the result file calibre3d left
(`datos/resultados/<name>.json`, or `demo/resultados/demo_canto.json`) and shows a strip at the top
of **Actividad** with the length, width, thickness and maximum Feret diameter, the minimum prism,
and calibre3d's warnings. It stays there, whatever runs next, until another measurement replaces
it. Under the output come the photo of the piece (`_foto.png`), the heat map (`_mapa.png`) and the
view (`_vista.png`).

### The minimum prism

The minimum prism is the smallest box that holds the piece, as calibre3d fits it: the rectangle of
least area around its footprint (length × width), raised to its thickness. It is the dashed red
rectangle in the heat map. The strip draws it as a box in proportion, its sides named L, A and E,
and beside it its three sides and its volume:

```
Prisma mínimo
61,23 × 40,50 × 19,88 mm · 49,29 cm³
```

The volume is the box's (length × width × thickness), not the stone's: a rounded stone fills only
part of it.

### The photo of the piece

While measuring, calibre3d keeps what the camera saw, colour included, in
`datos/resultados/<name>_captura.npz`. Once `medir` ends well, the launcher takes the colour picture
out of it and saves it as `datos/resultados/<name>_foto.png`: the photo of the piece at the very
moment it was measured, without opening the camera again. The script that does it,
`internal/services/capture/photo.py`, reads the file with Python's standard library, so it needs
nothing besides what calibre3d already installs.

| Message under the output | Means |
|---|---|
| ✓ Foto de la pieza en … | The photo is saved and shows first under the output. |
| Sin foto: la captura no tiene imagen en color. | The camera sent no colour picture this time: the measurement is fine, only without a photo. |
| Sin foto: calibre3d no guardó la captura de esta medición. | calibre3d left no capture, which it only does when it measures with the camera. |
| No se pudo sacar la foto de la captura: … (in red) | The capture could not be read. The measurement is still saved and the step still ends well. |

The demo measures a simulated piece and has no photo.

If a step fails, its error shows in red under **Actividad** and the last result stays as it was.

`plantilla` (the mat's PDF) is not a button yet: run it from a terminal in the project folder.

### Calibrating with patterns

Without a calibration, calibre3d shows what it measured as it is, and with a real camera the length
and width tend to come out slightly short (the bottom of a rounded edge is below the 0.3 mm
threshold and the camera smooths the edges). **3. Patrón** corrects that: calibre3d measures a piece
whose real sizes you typed, adds it to `datos/calibracion.json` and fits `real = k·measured + b`
again; every later **Medir** applies it on its own (the demo never does).

- The correction is only as good as the real sizes: measure the patterns with a caliper, to a
  hundredth if you can.
- Use two or more patterns whose sizes differ by at least 5 mm, so the scale is fitted and not only
  the offset; a pattern measured again with the same name adds one more sample.
- Prefer patterns shaped like the pieces (a rounded edge if they are rounded), centred like them.
- The launcher cannot remove patterns: to start the calibration over, delete
  `datos/calibracion.json`.

## The library

The **Biblioteca** card (shown once a project is chosen, even before its environment is ready)
opens the library on the right: every measurement calibre3d saved in `datos/resultados/`, newest
first, 20 per page. Each row has a checkbox, the name and date, the length, width, thickness and
maximum Feret diameter in millimetres, the volume of the minimum prism in cm³, a ⚠ when calibre3d left a warning (hover it to read it), and
its own export and delete buttons. **Volver** goes back to **Actividad**; any step or the camera
also brings it back.

The demo's result (`demo/`) and the centring (`centrado.json`) are not pieces and are not listed. A
result file that cannot be read is left out, with a notice saying how many.

### Filtering

- **Buscar por nombre** keeps the measurements whose name holds the text, in any case.
- **Largo**, **Ancho** and **Espesor** each take a minimum and a maximum in millimetres, with a
  comma or a point (`12,5` or `12.5`). An empty field does not filter and both ends are included. A
  field that is not a number turns red and is ignored.
- **Limpiar** empties every filter.

The count above ("2 de 37 mediciones") says how many pass the filter.

### Exporting to CSV

**Exportar CSV** offers the selected measurements, this page, or all of them (all that pass the
filter); the button on a row exports that one alone. A folder picker asks where, starting in the
last folder used, and the file is named after the moment: `mediciones-2026-11-24_153012.csv`. It
never overwrites a file.

The CSV is made for a spreadsheet in Spanish: `;` between fields and a decimal comma.

```
nombre;fecha;largo_mm;ancho_mm;espesor_mm;feret_max_mm;prisma_mm3;avisos
pieza1;2026-11-24T15:30:12;61,2300;40,5000;19,8750;62,0000;49286,3231;Pieza lejos del centro
```

`prisma_mm3` is the volume of the minimum prism in cubic millimetres. Several warnings are joined
with ` | `. An unknown date is left empty.

### Deleting

The button on a row deletes that measurement; **Borrar seleccionadas (n)** deletes the selection
(**Toda la página** selects or clears the page). Both ask first. Deleting removes the result file,
its pictures (`_mapa.png`, `_vista.png`) and its photo (`_foto.png`), and cannot be undone.
calibre3d's own capture (`_captura.npz`) and thickness grid (`_espesor.npy`) are left in place.

## Seeing the camera

Once the status is **Listo**, **Ver cámara** in the **Cámara** card shows the camera live in the
**Actividad** panel: the colour picture at 1280×720, about 15 frames a second, fitted to the
panel in 16:9, with the camera's messages under it. **Parar cámara** closes it.

The camera also closes by itself when you switch to another profile and when the window closes,
so it is never left busy. While it is open the window redraws with every frame, which costs some
processor; closed, the window goes back to sleeping until something happens.

Behind it, `preview.py` (shipped inside the launcher, run with the project's `.venv/bin/python`)
writes each frame to its standard output as `RSF1`, the width and height as big-endian 16-bit
numbers, and the RGB bytes. The launcher keeps only the latest frame and paints it.

## Saving a photo

Once the status is **Listo**, the **Cámara** card offers **Guardar imagen**:

1. Press **Guardar imagen**. A dialog asks for the photo's name.
2. Type a name (letters, digits, `-` and `_`, no spaces, up to 64 characters) and press **Guardar**
   or Enter. A name already used is refused, so nothing is overwritten.
3. With the camera open (**Ver cámara**), the photo is exactly the frame on screen, saved by the
   launcher without touching the camera. With it closed, the camera opens, skips 30 frames so its
   exposure settles, saves one colour frame at 1280×720 to `datos/fotos/<name>.png` inside the
   project, and closes again.

The capture is a small Python script that ships inside the launcher (`internal/services/capture/capture.py`).
It runs with the project's own `.venv/bin/python` and only needs `pyrealsense2`, which
`requirements.txt` installs; the PNG is written with Python's standard library. It does not depend
on how the calibre3d package is written.

Only one program can use the camera at a time: do not save a photo while another program has the
camera open.

| Message | Means |
|---|---|
| No se encuentra ninguna RealSense conectada. | No camera is connected, or it is not detected. |
| No está instalado pyrealsense2 | The environment lacks the camera library: press **Preparar entorno**. |
| La cámara no responde | The camera did not send frames for 5 seconds. |
| La cámara aún está arrancando | The live view has no frame yet: wait a moment and save again. |

## Limits

**Listo** means the package imports. It does not prove the camera is connected or that every
dependency imported only later (inside a command) is installed.

The photo capture, the live view and the steps that use the camera have only been tested against
stand-ins for `pyrealsense2` and calibre3d, not a real camera. The photo of a piece was checked
against a capture written by numpy itself, read back pixel by pixel. The demo was run with the real
calibre3d project.
