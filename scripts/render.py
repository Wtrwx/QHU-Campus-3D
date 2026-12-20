"""Render one or more stills, using only Blender and the packed scene.

Example from the repository root:
blender -b --disable-autoexec QHU-Campus.blend --python-exit-code 1 \
    -P scripts/render.py -- --scene Faculties --frames 5 6 8 11 --width 960
"""

import argparse
import sys
from pathlib import Path

import bpy

SCENES = {
    "Film": "01 · Film",
    "Prints": "02 · Prints",
    "Survey": "03 · Survey",
    "Faculties": "04 · 学院写真",
}


def positive(value):
    n = int(value)
    if n < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return n


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=SCENES, default="Film")
    parser.add_argument("--frames", type=positive, nargs="+", required=True)
    parser.add_argument("--width", type=positive, default=960)
    parser.add_argument("--samples", type=positive, default=32)
    parser.add_argument(
        "--device",
        choices=["CPU", "METAL", "CUDA", "OPTIX", "HIP", "ONEAPI"],
        default="CPU",
    )
    parser.add_argument("--out", type=Path, default=Path("renders"))
    parser.add_argument("--jpg", action="store_true", help="Write JPEG instead of PNG")
    args = parser.parse_args(argv)
    # Rendering a non-active scene can resolve camera markers against the old frame.
    scene = bpy.data.scenes.get(SCENES[args.scene])
    if scene is None:
        parser.error(
            f"Missing {SCENES[args.scene]}. Check your release and input file."
        )
    bpy.context.window.scene = scene
    frames = list(dict.fromkeys(args.frames))
    if max(frames) > scene.frame_end:
        parser.error(f"{args.scene} has frames 1–{scene.frame_end}")
    args.out.mkdir(parents=True, exist_ok=True)
    ext = ".jpg" if args.jpg else ".png"
    targets = {n: args.out.resolve() / f"{args.scene}-{n:04d}{ext}" for n in frames}
    for path in targets.values():
        if path.exists():
            raise FileExistsError(f"Choose another --out directory to preserve {path}")
    scene.cycles.device = "CPU"
    if args.device != "CPU":
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = args.device
        prefs.refresh_devices()
        for dev in prefs.devices:
            dev.use = dev.type == args.device
        if not any(dev.use for dev in prefs.devices):
            raise RuntimeError(
                f"No {args.device} device detected. Retry with --device CPU"
            )
        scene.cycles.device = "GPU"
    scene.cycles.samples = args.samples
    portraits = args.scene == "Faculties"
    scene.cycles.adaptive_min_samples = min(args.samples, 12 if portraits else 6)
    if portraits:
        scene.cycles.adaptive_threshold = 0.016 if args.width >= 3840 else 0.020
    r = scene.render
    r.resolution_x = args.width
    r.resolution_y = round(args.width * 9 / 16)
    r.resolution_percentage = 100
    r.image_settings.file_format = "JPEG" if args.jpg else "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.quality = 97 if portraits else 93
    r.use_motion_blur = False
    r.use_stamp_filename = False
    r.use_stamp_date = False
    r.use_persistent_data = len(frames) > 1
    for n, path in targets.items():
        scene.frame_set(n)
        r.filepath = str(path)
        print(
            f"Rendering {scene.name}, frame {n}, {scene.camera.name} -> {path}",
            flush=True,
        )
        bpy.ops.render.render(write_still=True, scene=scene.name)
        if not path.is_file() or not path.stat().st_size:
            raise RuntimeError(f"Failed to save {path}")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
