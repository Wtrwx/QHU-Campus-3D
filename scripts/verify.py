"""Validate a local copy of the v1.2.1 Blender release without rendering."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
data = bpy.data
FACULTIES = "04 · 学院写真"
SUBJECTS = (159, 150, 33, 124, 45, 47, 125, 139, 91, 131, 56, 45, 139, 56)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def assets():
    for group in (
        "libraries",
        "sounds",
        "movieclips",
        "fonts",
        "volumes",
        "cache_files",
    ):
        require(len(getattr(data, group)) == 0, f"Unexpected data: {group}")
    require(not any(t.use_module for t in data.texts), "Unexpected executable text")
    require(not bpy.utils.blend_paths(packed=False), "External file dependencies")
    expected = {
        t["file"]: t["sha256"]
        for t in json.loads((ROOT / "docs/textures.json").read_text(encoding="utf-8"))
    }
    found = {}
    for im in data.images:
        if im.source in {"VIEWER", "GENERATED"}:
            continue
        require(im.source == "FILE" and im.packed_file, f"Unpacked image: {im.name}")
        key = Path(im.filepath).name
        require(im.filepath == "//textures/" + key, f"Unexpected path: {im.name}")
        found[key] = sha256(im.packed_file.data).hexdigest()
    require(found == expected and len(found) == 31, "Texture checksums differ")
    print(f"{len(found)} packed images validated")


def check_collections():
    models = {o["uid"]: o for o in data.objects if "uid" in o}
    require(
        set(models) == {f"QHU_{i:03}" for i in range(1, 232)}, "Incomplete asset index"
    )
    require(sum("uid" in o for o in data.objects) == len(models), "Repeated asset ID")
    require(
        Counter(o["tier"] for o in models.values()) == {1: 31, 2: 19, 3: 181},
        "Unexpected tiers",
    )
    require(
        sum(bool(o.get("part_of")) for o in models.values()) == 37, "Nested volumes"
    )
    for index, label in (
        (45, "智行楼"),
        (46, "基础工业训练中心"),
        (55, "实验楼"),
        (56, "药学院"),
        (139, "雨化楼"),
    ):
        obj = models[f"QHU_{index:03d}"]
        require(label in obj.name and label in obj["name"], f"Asset name: {index}")
        require(len(obj.data.polygons) >= 20000, f"Missing facade details: {index}")
    for label in ("药学院门庭与花坡", "草坡收边"):
        obj = data.objects.get(f"QHU_056 · {label}")
        require(obj is not None and obj.get("site") == "QHU_056", label)
        require(all(obj.name in scene.objects for scene in data.scenes), label)
    for key, obj in models.items():
        require(obj.type == "MESH" and len(obj.data.polygons), f"Empty mesh: {key}")
        require(key == f"QHU_{obj['survey_frame']:03}", f"Wrong view: {key}")
        require(
            all(s.objects.get(obj.name) == obj for s in data.scenes),
            f"Unshared object: {key}",
        )
        require(
            not obj.get("part_of") or obj["part_of"] in models, f"Missing parent: {key}"
        )
        require(
            "source_outline" not in obj and "gis_id" not in obj,
            f"Unexpected metadata: {key}",
        )
    counts = Counter()
    for obj in data.objects:
        if "plant_count" in obj:
            require(
                len(obj.data.vertices) == obj["plant_count"],
                f"Plant distribution: {obj.name}",
            )
            counts[obj["detail"]] += obj["plant_count"]
    require(
        counts == {0: 514, 1: 2066, 2: 9299, 3: 33485},
        f"Unexpected plant counts: {counts}",
    )
    print(f"{len(models)} shared assets, {sum(counts.values())} rapeseed instances")
    print("Nested objects:", sum(bool(obj.get("part_of")) for obj in models.values()))


def university_marks():
    group = data.collections.get("62 · 校名与校徽")
    require(
        group is not None and not group.hide_render and not group.hide_viewport,
        "Missing university marks",
    )
    expected = {
        **{
            ("wordmark", site): 4
            for site in ("QHU_095", "QHU_158", "QHU_204", "QHU_056")
        },
        **{("seal", site): 1 for site in ("QHU_033", "QHU_047", "QHU_045", "QHU_139")},
    }
    counts = Counter((o.get("qhu_mark"), o.get("site")) for o in group.objects)
    require(counts == expected, "Check the four inscriptions and four emblems")
    for o in group.objects:
        require(o.type == "MESH" and len(o.data.polygons) > 0, o.name)
        require(not o.hide_render and not o.hide_viewport, o.name)
        require(o.get("source") == "https://www.qhu.edu.cn/xxgk/qdbz/index.htm", o.name)
        require(all(s.objects.get(o.name) == o for s in data.scenes), o.name)
        if o["qhu_mark"] == "seal":
            slots = 1 if o["site"] in {"QHU_045", "QHU_139"} else 3
            require(o["artboard"] == 1 and len(o.material_slots) == slots, o.name)
        else:
            require(o["artboard"] == 2, o.name)
    for gate in ("南门", "北门", "东门", "药学院"):
        for char in "青海大学":
            require(f"{gate} · 校名 {char}" in group.objects, f"{gate} · {char}")
    print("University marks validated at eight locations")


def east_water_tower():
    tower = next(o for o in data.objects if o.get("uid") == "QHU_142")
    require(tower.get("structure") == "水塔" and "水塔" in tower.name, "Water tower")
    require(len(tower.vertex_groups) == 5, "Missing water tower parts")
    require(
        all(slot.name.startswith("水塔 · ") for slot in tower.material_slots),
        "Unexpected facade material",
    )
    mesh = bmesh.new()
    try:
        mesh.from_mesh(tower.data)
        require(all(e.is_manifold and e.is_contiguous for e in mesh.edges), "Tower seams")
        require(mesh.calc_volume(signed=True) > 0, "Tower normals")
    finally:
        mesh.free()
    # The tower's support is narrower than the tank. Detect a return to the
    # generic straight residential shell even if the asset name is unchanged.
    lower = [v.co.xy.length for v in tower.data.vertices if 1 < v.co.z < 18]
    upper = [v.co.xy.length for v in tower.data.vertices if 22 < v.co.z < 33]
    require(lower and upper and max(lower) < 2.6 < 3.8 < max(upper), "Tower profile")
    for ob in data.objects:
        if ob.type != "MESH":
            continue
        owners = ob.data.attributes.get("qhu_uid")
        if owners:
            require(all(p.value != 142 for p in owners.data), "Windows on water tower")
        if ob.name.startswith(("窗 · ", "分体外机 ×")) and "instance_count" in ob:
            require(ob["instance_count"] == len(ob.data.vertices), "Instance count")
            for v in ob.data.vertices:
                offset = ob.matrix_world @ v.co - tower.matrix_world.translation
                require(offset.xy.length > 4.5 or offset.z < 0, "Stray tower attachment")
    scene = data.scenes["03 · Survey"]
    cam = data.objects["Survey_142"]
    # Blender has not evaluated a camera in an inactive scene on first load.
    previous, frame = bpy.context.window.scene, scene.frame_current
    try:
        bpy.context.window.scene = scene
        scene.frame_set(142)
        scene.view_layers[0].update()
        require(scene.camera == cam, "Survey 142 marker")
        for corner in tower.bound_box:
            p = world_to_camera_view(scene, cam, tower.matrix_world @ Vector(corner))
            require(p.z > 0 and 0 < p.x < 1 and 0 < p.y < 1, "Survey 142 clips tower")
    finally:
        scene.frame_set(frame)
        bpy.context.window.scene = previous
    print("East track water tower verified, with no residential windows or AC units")


def cameras():
    specs = {
        "01 · Film": (1296, 16),
        "02 · Prints": (20, 20),
        "03 · Survey": (231, 231),
        FACULTIES: (14, 14),
    }
    require(set(data.scenes.keys()) == set(specs), "Check the selected Blender file")
    for scene in data.scenes:
        end, count = specs[scene.name]
        require(scene.get("asset_version") == "1.2.1", f"Version: {scene.name}")
        require(not scene.render.use_stamp_filename, f"File stamp: {scene.name}")
        require(
            scene.render.filepath.startswith("//renders/"), "Unexpected output path"
        )
        require(
            not scene.sequence_editor and not scene.render.use_sequencer,
            "Unexpected VSE",
        )
        require(
            (scene.frame_start, scene.frame_end) == (1, end), "Unexpected frame range"
        )
        require(scene.render.fps / scene.render.fps_base == 24, "Unexpected frame rate")
        marks = sorted((m.frame, m.camera) for m in scene.timeline_markers if m.camera)
        require(
            len(marks) == count and len(set(c for _, c in marks)) == count,
            "Camera count",
        )
        require(marks[0][0] == 1 and marks[-1][0] <= end, "Invalid camera range")
        schools = []
        for i, (frame, cam) in enumerate(marks, 1):
            require(cam.name in scene.objects and cam.type == "CAMERA", cam.name)
            if scene.name == FACULTIES:
                require(i == frame == cam["frame"], f"Marker: {cam.name}")
                require(cam["subject"] == f"QHU_{SUBJECTS[i-1]:03d}", cam.name)
                require(cam["view"] == ("facade" if i <= 11 else "detail"), cam.name)
                require(cam.name.startswith(f"{i:02d} · "), cam.name)
                if i <= 11:
                    schools.extend(cam["school"].split("、"))
                else:
                    require(cam["school"] in schools, cam.name)
            if scene.name.endswith("Survey"):
                require(
                    i == frame
                    and cam.name == f"Survey_{i:03}"
                    and cam["subject"] == f"QHU_{i:03}",
                    cam.name,
                )
            if scene.name.endswith("Prints"):
                require(frame == i, cam.name)
                if i in (19, 20):
                    expected = {19: "South_Inscription", 20: "Sculpture_Emblem"}
                    require(cam.name == expected[i], cam.name)
        if scene.name == FACULTIES:
            require(len(schools) == len(set(schools)) == 13, "Faculty coverage")
            require(
                (scene.render.resolution_x, scene.render.resolution_y) == (3840, 2160),
                "4K output",
            )
            require("清夏 · 日照" in scene.objects, "Missing faculty lighting")
            frame = scene.frame_current
            for n, camera in marks:
                scene.frame_set(n)
                require(scene.camera == camera, f"Inactive camera: {n}")
            scene.frame_set(frame)
        if scene.name.endswith("Film"):
            require(
                len(scene.timeline_markers) == 32
                and marks[-1][0] == 726
                and marks[-1][1].name == "P",
                "Flight markers",
            )
        print(f"{scene.name} · {len(marks)} cameras · frames 1–{end}")


if __name__ == "__main__":
    assets()
    check_collections()
    university_marks()
    east_water_tower()
    cameras()
    print("QHU Campus 3D verification passed.")
