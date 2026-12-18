"""Generate a single, editable rapeseed plant without any project data.

Use Blender in background mode, with factory defaults and no open scene.
The optional --level ranges from 0 (macro) to 3 (distant).
The optional --variant changes a deterministic random seed.
"""

import argparse
import random
import sys
from math import sin, cos, pi, sqrt, tau
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector as V


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--level", type=int, choices=range(4), default=0)
    parser.add_argument(
        "--variant", type=int, choices=range(100), default=0, metavar="0–99"
    )
    parser.add_argument("--out", type=Path, default=Path("rapeseed.blend"))
    args = parser.parse_args(
        sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    )
    if not bpy.app.background or bpy.data.filepath:
        parser.error("Run with blender -b --factory-startup and no input file.")
    if args.out.suffix != ".blend" or args.out.exists():
        parser.error("Choose an unused .blend file as output.")
    return args


args = arguments()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
library = bpy.data.collections.new("Brassica napus")
scene.collection.children.link(library)
Z = V((0, 0, 1))
X = V((1, 0, 0))
Y = V((0, 1, 0))

M = []


def mat(name, c, rough=0.52, trans=0.0):
    m = bpy.data.materials.new("油菜 · " + name)
    m.use_nodes = True
    m.diffuse_color = (*c, 1.0)
    t = m.node_tree
    n = t.nodes.new
    link = t.links.new
    t.nodes.clear()
    bs = n("ShaderNodeBsdfPrincipled")
    out = n("ShaderNodeOutputMaterial")
    out.location = (232, 0)
    link(bs.outputs[0], out.inputs[0])
    bs.inputs["Base Color"].default_value = (*c, 1)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Specular IOR Level"].default_value = 0.25
    if trans:
        back = n("ShaderNodeBsdfTranslucent")
        back.location = (-120, -525)
        back.inputs["Color"].default_value = (*c, 1)
        mix = n("ShaderNodeMixShader")
        mix.location = (298, 45)
        out.location = (524, 45)
        mix.inputs[0].default_value = trans
        link(bs.outputs[0], mix.inputs[1])
        link(back.outputs[0], mix.inputs[2])
        link(mix.outputs[0], out.inputs[0])
    M.append(m)
    return len(M) - 1


stem = mat("茎 · 菠菜绿", (0.085, 0.216, 0.029), 0.48, 0.13)
sprout = mat("花梗", (0.238, 0.396, 0.044), 0.53, 0.23)
bud = mat("含苞", (0.382, 0.547, 0.049), 0.45, 0.32)
husk = mat("萼片", (0.116, 0.25, 0.018), 0.62, 0.23)
leaves = [
    mat("叶片 %d" % i, c, 0.59, 0.24)
    for i, c in enumerate(
        [
            (0.037, 0.135, 0.052),
            (0.065, 0.196, 0.049),
            (0.029, 0.125, 0.036),
            (0.082, 0.209, 0.073),
            (0.103, 0.258, 0.05),
        ]
    )
]
rib = mat("叶脉", (0.187, 0.337, 0.092), 0.57, 0.12)
petals = [
    mat("花瓣 %d" % i, c, 0.46, 0.35)
    for i, c in enumerate(
        [
            (0.986, 0.645, 0.003),
            (0.98, 0.76, 0.007),
            (1.0, 0.84, 0.015),
            (0.979, 0.55, 0.003),
            (1.0, 0.792, 0.006),
        ]
    )
]
heart = mat("花心", (0.944, 0.412, 0.003), 0.47, 0.15)
anther = mat("花药", (0.98, 0.524, 0.009), 0.46, 0.08)
filament = mat("花丝", (0.952, 0.792, 0.078), 0.43, 0.28)


class Mesh:
    def __init__(self):
        self.v = []
        self.f = []
        self.m = []

    def pts(self, pp):
        i = len(self.v)
        self.v.extend([tuple(x) for x in pp])
        return i

    def face(self, idx, m):
        self.f.append(idx)
        self.m.append(m)

    def connect(self, p, q, c, m, loop=True):
        for j in range(c if loop else c - 1):
            k = (j + 1) % c
            self.face((p + j, p + k, q + k, q + j), m)

    def stem(self, points, radii, m, count=5, cap=False):
        axis = (points[-1] - points[0]).normalized()
        u = axis.orthogonal().normalized()
        v = axis.cross(u)
        loop = [
            cos(i * tau / count) * u + sin(i * tau / count) * v for i in range(count)
        ]
        for j, (p, r) in enumerate(zip(points, radii)):
            idx = self.pts([p + r * a for a in loop])
            if j:
                self.connect(prev, idx, count, m)
            prev = idx
        if cap:
            self.face(tuple(idx + i for i in range(count)), m)

    def oval(self, c, axis, w, h, m, res=5):
        u = axis.orthogonal().normalized()
        v = axis.cross(u)
        # Rounded shoulder for the foreground buds. Use a slightly pointed
        # profile at the apex and a more nearly spherical one for droplets.
        if res >= 5 and (m == bud or m in petals or m == dew):
            res = 10 if m == dew else 9
            ps = [u * cos(tau * j / res) + v * sin(tau * j / res) for j in range(res)]
            k = self.pts([c - axis * h])
            for j in range(1, 7):
                t = -cos(j * pi / 7)
                radius = sin(j * pi / 7) * (1.0 if m == dew else 1.0 - 0.129 * t)
                row = self.pts([c + axis * h * t + a * (radius * w) for a in ps])
                if j == 1:
                    for i in range(res):
                        self.face((k, row + (i + 1) % res, row + i), m)
                else:
                    self.connect(row - res, row, res, m)
            k = self.pts([c + axis * h])
            for i in range(res):
                self.face((row + i, row + (i + 1) % res, k), m)
            return
        ps = [u * cos(tau * j / res) + v * sin(tau * j / res) for j in range(res)]
        k = self.pts(
            [c - axis * h]
            + [c + a * w - axis * (h * 0.25) for a in ps]
            + [c + a * (w * 0.78) + axis * (h * 0.56) for a in ps]
            + [c + axis * h]
        )
        for j in range(res):
            a = k + 1 + j
            b = k + 1 + (j + 1) % res
            self.face((k, b, a), m)
            self.face((a, b, b + res, a + res), m)
            self.face((a + res, b + res, k + 1 + 2 * res), m)

    def box(self, p, u, v, h, m):
        base = [p - u - v, p + u - v, p + u + v, p - u + v]
        a = self.pts(base + [p + Z * h for p in base])
        self.connect(a, a + 4, 4, m)
        self.face((a + 4, a + 5, a + 6, a + 7), m)
        self.face((a + 3, a + 2, a + 1, a), m)

    def finish(self, name, collection, soft=True, proto=False):
        mesh = bpy.data.meshes.new(name)
        mapping = {v: i for i, v in enumerate(sorted(set(self.m)))}
        for k in mapping:
            mesh.materials.append(M[k])
        mesh.from_pydata(self.v, [], self.f)
        mesh.polygons.foreach_set(
            "material_index", np.array([mapping[j] for j in self.m], dtype=np.int32)
        )
        if soft:
            mesh.polygons.foreach_set("use_smooth", np.ones(len(self.m), dtype=bool))
        mesh.update()
        o = bpy.data.objects.new(name, mesh)
        collection.objects.link(o)
        if proto:
            o.hide_render = True
            o.hide_set(True)
        return o


dew = mat("雨滴", (0.702, 0.864, 0.826), 0.074)
wd = next(t for t in M[dew].node_tree.nodes if t.type == "BSDF_PRINCIPLED")
wd.inputs["Transmission Weight"].default_value = 0.96
wd.inputs["IOR"].default_value = 1.333
wd.inputs["Specular IOR Level"].default_value = 0.5
golden = pi * (3 - sqrt(5))


def radial(a):
    return V((cos(a), sin(a), 0.0))


def blade(m, r, p, a, length, width, level, upper=False):
    # A wavy, lobed leaf wrapped around a pale midrib. Lower leaves droop.
    u = radial(a)
    v = Z.cross(u)
    tw = r.uniform(-0.42, 0.42)
    bend = r.uniform(-0.22, 0.22)
    matid = r.choice(leaves)
    lift = r.uniform(0.29, 0.92) + (0.27 if upper else 0)
    sag = r.uniform(0.5, 0.96) - (0.28 if upper else 0.0)
    ring = (
        [0.13, 0.26, 0.44, 0.29, 0.51, 0.43, 0.76, 0.91, 0.82, 0.53, 0.04]
        if not upper
        else [0.1, 0.25, 0.58, 0.73, 0.85, 0.83, 0.72, 0.49, 0.34, 0.19, 0.018]
    )
    n = (10, 5, 3, 3)[level]
    spine = []
    for j in range(n + 1):
        t = j / n
        w = width * ring[round(t * 10)] * (1 + 0.08 * sin(a + t * 14))
        c = p + length * (u * t + v * (bend * t * t) + Z * (lift * t - sag * t * t))
        b = v + Z * (tw * sin(pi * 0.7 * t) + 0.09 * sin(t * 16.0 + a))
        spine.append(c)
        row = m.pts([c + b * w * d + Z * (abs(d) * 0.19 * w) for d in (-1, 0, 1)])
        if j:
            m.connect(row - 3, row, 3, matid, False)
    if level < 2:
        m.stem(spine, [0.0016 * (1 - 0.91 * j / n) for j in range(n + 1)], rib, 3)
    if level == 0 and r.random() < 0.28:
        m.oval(spine[int(n * 0.74)] + Z * 0.0018, Z, 0.0025, 0.0018, dew, 7)


def corolla(m, r, c, n, level, tint, factor=1.0):
    # Four petals with a thin claw, rising edges and a cupped, lightly notched limb.
    a = n.orthogonal().normalized()
    b = n.cross(a)
    phi = r.uniform(0, tau)
    length = factor * r.uniform(0.0137, 0.0177)
    width = length * r.uniform(0.33, 0.49)
    col = r.choice([tint, tint, r.choice(petals)])
    for k in range(4):
        angle = phi + k * (pi / 2) + r.uniform(-0.097, 0.097)
        u = a * cos(angle) + b * sin(angle)
        v = n.cross(u)
        L = length * r.uniform(0.91, 1.1)
        w = width * r.uniform(0.91, 1.07)
        rise = r.uniform(0.08, 0.3)
        curl = r.uniform(-0.15, 0.18)
        if level == 0:
            for j, (t, scale) in enumerate(
                (
                    (0.03, 0.08),
                    (0.28, 0.31),
                    (0.56, 0.85),
                    (0.78, 1.0),
                    (0.954, 0.73),
                    (1.0, 0.34),
                )
            ):
                root = (
                    c
                    + u * (L * t)
                    + n * L * (rise * t + 0.125 * sin(t * pi) + curl * t**3)
                )
                ring = m.pts(
                    [
                        root
                        + v * (w * scale * d)
                        + n
                        * w
                        * (0.24 * d * d * scale + 0.06 * d * sin(phi * 4 + t * 5))
                        + u * L * (d * d * (0.021 if j == 5 else -0.042) * scale)
                        for d in (-1, -0.52, 0, 0.52, 1)
                    ]
                )
                if j:
                    m.connect(ring - 5, ring, 5, heart if j == 1 else col, False)
            if r.random() < 0.077:
                t = 0.706
                point = (
                    c
                    + u * (L * t)
                    + n * (L * (rise * t + 0.125 * sin(t * pi) + curl * t**3) + 0.00048)
                    + v * (w * r.uniform(-0.48, 0.48))
                )
                rad = r.uniform(0.00062, 0.00145)
                m.oval(point, n, rad, rad * 0.74, dew, 6)
        elif level == 1:
            start = m.pts(
                [
                    c
                    + u * (L * t)
                    + v * w * x
                    + n
                    * L
                    * (rise * t + 0.105 * sin(t * pi) + curl * t**3 + 0.068 * abs(x))
                    for t, x in (
                        (0.01, 0),
                        (0.53, -0.79),
                        (0.82, -1.0),
                        (1.0, -0.39),
                        (1.0, 0.39),
                        (0.82, 1.0),
                        (0.53, 0.79),
                        (0.64, 0),
                    )
                ]
            )
            for j in range(7):
                m.face((start + j, start + (j + 1) % 7, start + 7), col)
        else:
            start = m.pts(
                [
                    c,
                    c + u * (L * 0.68) - v * w + n * L * 0.27,
                    c + u * L + n * L * rise,
                    c + u * (L * 0.68) + v * w + n * L * 0.27,
                ]
            )
            m.face(tuple(range(start, start + 4)), col)
    if level == 0:
        m.oval(c - n * 0.00086, n, 0.00334, 0.0019, husk, 6)
        m.oval(c + n * 0.0006, n, 0.0028, 0.0017, heart, 6)
        # Four long stamens, two short stamens around a green style.
        for j in range(6):
            aa = phi + 0.22 + j * tau / 6
            axis = a * cos(aa) + b * sin(aa)
            tip = c + axis * 0.0034 + n * (0.0048 if j % 3 == 0 else 0.0062)
            m.stem(
                [c + axis * 0.00084, c + n * 0.0024 + axis * 0.00183, tip],
                [0.00034, 0.00028, 0.00019],
                filament,
                3,
            )
            m.oval(tip, axis, 0.00042, 0.00083, anther, 4)
        m.stem([c, c + n * 0.0059], [0.00091, 0.00038], bud, 4, True)
    elif level == 1:
        m.oval(c + n * 0.0005, n, 0.0032, 0.00265, heart, 4)


def raceme(m, r, p, v, level, tint, size):
    # Axillary pedicels spiral upwards. Green siliques below the open flowers,
    # short upright unopened buds at the apical meristem.
    angle = r.random() * tau
    h = r.uniform(0.071, 0.104) * size
    n = (13, 11, 9, 7)[level] + r.randint(-2, 2)
    u = V((v.x, v.y, 0))
    axis = (Z + u * 0.43).normalized()
    top = p + axis * h
    m.stem([p, top], [0.00193, 0.00078], sprout, 4 if level < 2 else 3, True)
    for j in range(n):
        t = j / (n - 1)
        a = angle + golden * j + r.uniform(-0.22, 0.22)
        sp = radial(a)
        start = p + axis * (t * h * 0.89)
        extent = r.uniform(0.027, 0.041) * size * (1 - 0.61 * t)
        center = (
            start
            + sp * extent
            + axis * (size * (0.024 - 0.008 * t) + r.uniform(-0.004, 0.005))
        )
        if level <= 1:
            m.stem(
                [
                    start,
                    start + sp * extent * 0.4 + axis * 0.0035,
                    start + sp * extent * 0.72 + axis * 0.009,
                    center,
                ],
                [0.00084, 0.00069, 0.00061, 0.00052],
                sprout,
                4 if level == 0 else 3,
            )
        elif level == 2:
            m.stem([start, center], [0.001, 0.00068], sprout, 3)
        normal = (
            sp * (0.96 - 0.36 * t) + axis * (0.28 + 0.94 * t + r.uniform(-0.25, 0.31))
        ).normalized()
        corolla(m, r, center, normal, level, tint, (1.17 - 0.34 * t) * size)
    if level <= 2:
        for j in range([14, 9, 4][level]):
            a = angle + j * golden
            sp = radial(a)
            t = j / [14, 9, 4][level]
            start = top - axis * 0.011 * (1 - t)
            up = (axis + sp * (0.81 - 0.62 * t)).normalized()
            end = start + up * (0.022 - 0.008 * t) * size
            if level < 2:
                m.stem([start, end], [0.00072, 0.00059], sprout, 3)
            m.oval(
                end,
                up,
                (0.00367 - 0.00175 * t) * size,
                (0.0064 - 0.0028 * t) * size,
                bud if t > 0.21 else r.choice([bud, petals[2]]),
                5 if level == 0 else 3,
            )
    if level < 2:
        for j in range(r.randint(2, 5)):
            u = radial(angle + golden * (j + 1.71))
            base = p - axis * (j * 0.019 + 0.014)
            tip = base + u * 0.022 + axis * 0.013
            m.stem(
                [base, base + u * 0.013 + axis * 0.004, tip],
                [0.00092, 0.00083, 0.0007],
                sprout,
                4,
            )
            m.stem(
                [
                    tip,
                    tip + u * 0.005 + Z * 0.005,
                    tip + u * 0.009 + Z * 0.012,
                    tip + u * 0.014 + Z * 0.028,
                    tip + u * 0.016 + Z * 0.039,
                    tip + u * 0.017 + Z * 0.044,
                ],
                [0.0007, 0.0014, 0.0018, 0.00165, 0.0012, 0.00024],
                husk,
                6,
            )


def plant(level, variant):
    m = Mesh()
    r = random.Random(107241 + level * 3701 + variant * 29)
    phi = r.random() * tau
    u = radial(phi)
    v = Z.cross(u)
    lean = u * r.uniform(0.012, 0.086)
    bow = v * r.uniform(-0.038, 0.038)

    def body(t):
        return Z * t + lean * t * t + bow * sin(t * pi)

    h = 0.901
    color = r.choice(petals)
    count = (11, 8, 6, 4)[level]
    m.stem(
        [body(h * j / count) for j in range(count + 1)],
        [0.0054 - 0.00345 * j / count for j in range(count + 1)],
        stem,
        7 if not level else 4 if level == 1 else 3,
    )
    raceme(m, r, body(h), lean * 4, level, color, 1.05)
    num = (5, 5, 4, 3)[level] + r.randint(0, 1)
    for j in range(num):
        k = j / num
        angle = phi + j * golden + r.uniform(-0.25, 0.27)
        u = radial(angle)
        base = body(0.33 + 0.422 * k)
        end = body(0.842 - r.uniform(0, 0.122) * (1 - k * 0.45)) + u * r.uniform(
            0.101, 0.214
        ) * (1 - 0.37 * k)
        side = (end + base) * 0.5 + u * 0.044
        m.stem(
            [base, side, end], [0.00345, 0.00231, 0.00162], stem, 5 if level == 0 else 3
        )
        raceme(
            m,
            r,
            end,
            u * 0.75,
            level,
            r.choice([color, r.choice(petals)]),
            r.uniform(0.76, 1.025),
        )
        if level < 3:
            blade(
                m,
                r,
                base,
                angle + 0.219,
                0.149 - 0.052 * k,
                0.024 - 0.006 * k,
                level,
                True,
            )
            blade(m, r, side, angle + 1.48, 0.091, 0.012, level, True)
    for j in range(8 if level < 2 else 6):
        t = 0.079 + j * 0.083
        blade(
            m,
            r,
            body(t),
            phi + j * golden - 0.62,
            r.uniform(0.171, 0.237) * (1 - 0.48 * t),
            r.uniform(0.038, 0.057) * (1 - 0.59 * t),
            level,
        )
    obj = m.finish(
        "油菜 · %s %02d" % (["带露花序", "花枝", "盛花", "田边"][level], variant + 1),
        library,
        True,
        False,
    )
    obj["Model"] = (
        "Brassica napus · 四瓣、六蕊、顶生总状花序、角果"
        if not level
        else "Brassica napus"
    )
    return obj


obj = plant(args.level, args.variant)
obj["credit"] = "Wtrwx · QHU-Campus-3D · CC BY 4.0"
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == "VIEW_3D":
            view = area.spaces.active
            view.shading.color_type = "MATERIAL"
            view.region_3d.view_location = (0, 0, 0.5)
            view.region_3d.view_distance = 1.6
args.out.parent.mkdir(parents=True, exist_ok=True)
print(obj.name, len(obj.data.polygons), "faces")
bpy.ops.wm.save_as_mainfile(filepath=str(args.out.resolve()), compress=True)
