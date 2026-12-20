"""QHU_142 • East track water tower. Local origin at grade, +Z up, metres.

The radial section and the small service openings are visual estimates.
Run this file from Blender's text editor to add an independent mesh at the
3D cursor. No scene reset, network, linked images or add-ons are required.
Geometry can also be constructed and checked under standard Python.
"""

from collections import Counter
from math import cos, sin, sqrt, tau

ASSET = "QHU_142"
TITLE = "东田径场水塔"
SHAFT = 2.46
TANK = 3.87
SHOULDER = 20.55
EAVE = 34.37
STEPS = 160
# The angles are measured counter-clockwise from the east side of the tank.
ROTATION = 0.046
CONCRETE = "水塔 · 清水混凝土"
SEAM = "水塔 · 浇筑接缝"
CAP = "水塔 · 压顶"
STEEL = "水塔 · 旧钢"
DEEP = "水塔 · 深孔"
STONE = "水塔 · 勒脚"
COLORS = {
    CONCRETE: "b6b4ac",
    SEAM: "8b8880",
    CAP: "918f86",
    STEEL: "605956",
    DEEP: "272725",
    STONE: "88867e",
}


def vadd(p, q):
    return tuple(a + b for a, b in zip(p, q))


def scale(p, s):
    return tuple(x * s for x in p)


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return y * k - z * j, z * i - x * k, x * j - y * i


def unit(v):
    mag = sqrt(sum(x * x for x in v))
    return scale(v, 1 / mag)


def polar(a, r, z):
    return (r * cos(a), r * sin(a), z)


class Profile:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.materials = []
        self.smooth = []
        self.groups = {}

    def vertex(self, p):
        self.vertices.append(p)
        return len(self.vertices) - 1

    def face(self, indices, mat, smooth=False):
        self.faces.append(tuple(indices))
        self.materials.append(mat)
        self.smooth.append(smooth)

    def join(self, lower, upper, mat, smooth=False):
        assert len(lower) == len(upper)
        for i in range(len(lower)):
            self.face((lower[i - 1], lower[i], upper[i], upper[i - 1]), mat, smooth)

    def post(self, p, q, r, mat=STEEL, n=10):
        direction = unit(vadd(q, scale(p, -1)))
        first = unit(cross(direction, (0, 0, 1) if abs(direction[2]) < 0.98 else (1, 0, 0)))
        second = cross(direction, first)
        offsets = [
            vadd(scale(first, r * cos(i * tau / n)), scale(second, r * sin(i * tau / n)))
            for i in range(n)
        ]
        l, u = ([self.vertex(vadd(center, d)) for d in offsets] for center in (p, q))
        self.face(reversed(l), mat)
        self.join(l, u, mat, True)
        self.face(u, mat)

    def inset(self, ring_a, ring_b, first, span):
        # Keep a common edge loop at the shoulder of each recess. A deep dark
        # reveal gives the small service vents real thickness with no glass.
        lower = [ring_a[i % STEPS] for i in range(first, first + span + 1)]
        upper = [ring_b[i % STEPS] for i in range(first, first + span + 1)]
        edge = lower + upper[::-1]
        back = []
        for index in edge:
            x, y, z = self.vertices[index]
            r = sqrt(x * x + y * y)
            back.append(self.vertex((x * (1 - 0.31 / r), y * (1 - 0.31 / r), z)))
        self.join(edge, back, SEAM)
        for j in range(span):
            self.face((back[j], back[j + 1], back[-2 - j], back[-1 - j]), DEEP)

    def lathe(self, sections):
        """Row format is height, radius, finish, and optional vent sectors."""
        last = None
        for z, r, mat, *recess in sections:
            ring = [
                self.vertex(polar(ROTATION + tau * i / STEPS, r, z)) for i in range(STEPS)
            ]
            if last is None:
                self.face(reversed(ring), mat)
            else:
                openings = recess[0] if recess else ()
                skip = set()
                for start, size in openings:
                    skip.update(j % STEPS for j in range(start, start + size))
                    self.inset(last, ring, start, size)
                for j in range(STEPS):
                    if j in skip:
                        continue
                    k = (j + 1) % STEPS
                    self.face(
                        (last[j], last[k], ring[k], ring[j]),
                        mat,
                        abs(z - previous) > 0.004 and abs(r - old) < 0.01,
                    )
            previous, old = z, r
            last = ring
        self.face(last, mat)

    def section(self, title, start):
        self.groups[title] = (start, len(self.vertices))

    def validate(self):
        directed = Counter()
        for f in self.faces:
            assert len(f) == len(set(f)) and len(f) >= 3
            directed.update(zip(f, f[1:] + f[:1]))
        assert all(n == 1 and directed[b, a] == 1 for (a, b), n in directed.items())
        assert set(self.materials) == set(COLORS)
        assert len(self.faces) == len(self.smooth) == len(self.materials)
        assert sum(j - i for i, j in self.groups.values()) == len(self.vertices)


def geometry():
    t = Profile()
    # Construction lifts are shallow rebates in one continuous cast shell.
    rows = [
        (-0.87, 2.83, STONE),
        (0.09, 2.83, STONE),
        (0.15, 2.76, STONE),
        (0.19, 2.53, STONE),
        (0.31, 2.53, STONE),
        (0.36, SHAFT, STONE),
    ]

    def pour(h, r):
        rows.extend(
            [
                (h - 0.026, r, CONCRETE),
                (h - 0.010, r - 0.012, SEAM),
                (h + 0.008, r - 0.012, SEAM),
                (h + 0.021, r, CONCRETE),
            ]
        )

    for i in range(1, 10):
        pour(i * 2.07, SHAFT)
    rows.extend(
        [
            (19.04, SHAFT, CONCRETE),
            (19.93, SHAFT, CONCRETE, [(79, 6)]),
            (20.46, SHAFT, CONCRETE),
            (20.50, 2.52, SEAM),
            (SHOULDER, 2.59, CONCRETE),
            (20.62, 2.59, CONCRETE),
            (21.49, 3.73, CONCRETE),
            (21.52, 3.77, CONCRETE),
            (21.535, 3.83, SEAM),
            (21.59, TANK, CONCRETE),
        ]
    )
    for h in (23.69, 25.77, 27.90, 30.01, 32.13):
        pour(h, TANK)
    rows.extend(
        [
            (33.43, TANK, CONCRETE),
            (34.02, TANK, CONCRETE, [(4, 3), (43, 3), (82, 3), (117, 3)]),
            (34.19, TANK, CONCRETE),
            (34.218, TANK - 0.014, SEAM),
            (34.24, 3.94, CAP),
            (34.27, 3.975, CAP),
            (EAVE, 3.975, CAP),
            (34.414, 3.94, CAP),
            (34.425, 3.81, CAP),
            (34.448, 3.78, CAP),
            (34.452, 3.65, CAP),
            (34.462, 3.58, CAP),
            (34.485, 3.50, CAP),
            (34.994, 0.27, CAP),
            (35.008, 0.15, CAP),
        ]
    )
    t.lathe(rows)
    t.section("01 · 筒身与水箱", 0)
    start = len(t.vertices)
    # Small iron grille inset below the western shoulder.
    a = ROTATION + 82 * tau / STEPS
    for j in (-0.178, 0, 0.178):
        p = polar(a, SHAFT - 0.108, 19.03)
        foot = vadd(p, (-sin(a) * j, cos(a) * j, 0))
        t.post(foot, vadd(foot, (0, 0, 0.915)), 0.014)
    for h in (19.31, 19.63):
        t.post(polar(a - 0.121, SHAFT - 0.096, h), polar(a + 0.121, SHAFT - 0.096, h), 0.016)
    t.section("02 · 通风格栅", start)
    # Rolled steel guardrail. The short gap above the access ladder is open.
    start = len(t.vertices)
    gap = 0.109
    post_count = 19
    rail_radius = 3.69
    for j in range(post_count):
        a = ROTATION + gap + (tau - 2 * gap) * j / (post_count - 1)
        t.post(polar(a, rail_radius, 34.414), polar(a, rail_radius, 34.536), 0.057, CAP)
        t.post(polar(a, rail_radius, 34.46), polar(a, rail_radius, 35.39), 0.021)
    for h, r in ((34.94, 0.014), (35.38, 0.020)):
        arcs = []
        for j in range(145):
            a = ROTATION + gap + (tau - 2 * gap) * j / 144
            arcs.append(
                [
                    t.vertex(
                        polar(
                            a, rail_radius + r * cos(-tau * i / 8), h + r * sin(-tau * i / 8)
                        )
                    )
                    for i in range(8)
                ]
            )
        t.face(reversed(arcs[0]), STEEL)
        for p, q in zip(arcs, arcs[1:]):
            t.join(p, q, STEEL, True)
        t.face(arcs[-1], STEEL)
    t.section("03 · 顶圈护栏", start)
    # Short access flight attached to the east face. Its exact hardware and
    # the roof hatch are interpretations at the scale of the panorama.
    start = len(t.vertices)

    def east(x, y, z):
        return vadd(polar(ROTATION, x, z), polar(ROTATION + tau / 4, y, 0))

    for y in (-0.245, 0.245):
        t.post(east(4.102, y, 21.55), east(4.102, y, 35.20), 0.024)
        t.post(east(4.102, y, 35.18), east(3.56, y, 35.18), 0.023)
        t.post(east(3.56, y, 35.20), east(3.56, y, 34.44), 0.023)
        for j in range(7):
            h = 21.82 + j * 2.015
            t.post(east(3.84, y, h), east(4.104, y, h), 0.023)
            t.post(east(3.852, y, h), east(3.897, y, h), 0.068)
    for j in range(42):
        h = 21.70 + j * 0.308
        t.post(east(4.10, -0.255, h), east(4.10, 0.255, h), 0.016)
    t.section("04 · 检修梯", start)
    start = len(t.vertices)
    t.post(east(2.28, 0, 34.48), east(2.28, 0, 34.81), 0.395, CONCRETE, 48)
    t.post(east(2.28, 0, 34.808), east(2.28, 0, 34.864), 0.426, STEEL, 48)
    t.post(east(2.27, -0.124, 34.864), east(2.27, -0.124, 34.944), 0.014)
    t.post(east(2.27, 0.124, 34.864), east(2.27, 0.124, 34.944), 0.014)
    t.post(east(2.27, -0.134, 34.94), east(2.27, 0.134, 34.94), 0.014)
    t.post((0, 0, 35.00), (0, 0, 35.17), 0.113, CAP, 32)
    t.post((0, 0, 35.12), (0, 0, 35.50), 0.038)
    t.post((0, 0, 35.48), (0, 0, 37.36), 0.014)
    t.section("05 · 顶部检修口与细杆", start)
    t.validate()
    return t


def color(hex_value):
    return tuple(
        ((int(hex_value[i : i + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in (0, 2, 4)
    ) + (1.0,)


def material(key):
    """Use local coordinates so that the weathering follows an edited object."""
    import bpy

    if key in bpy.data.materials:
        return bpy.data.materials[key]
    mat = bpy.data.materials.new(key)
    mat.diffuse_color = color(COLORS[key])
    if not mat.node_tree:
        mat.use_nodes = True
    graph = mat.node_tree
    shader = next(n for n in graph.nodes if n.type == "BSDF_PRINCIPLED")
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = 0.85
    shader.inputs["Specular IOR Level"].default_value = 0.23
    if key == STEEL:
        shader.inputs["Metallic"].default_value = 0.66
        shader.inputs["Roughness"].default_value = 0.57
    if key not in (CONCRETE, CAP):
        return mat

    def plug(sock, value):
        if isinstance(value, bpy.types.NodeSocket):
            graph.links.new(value, sock)
        else:
            sock.default_value = value

    def node(kind, label=""):
        n = graph.nodes.new("ShaderNode" + kind)
        n.label = label
        return n

    def math(op, a, b=0.0):
        n = node("Math")
        n.operation = op
        plug(n.inputs[0], a)
        plug(n.inputs[1], b)
        return n.outputs[0]

    def mix(f, a, b, label):
        n = node("MixRGB", label)
        for i, s in enumerate((f, a, b)):
            plug(n.inputs[i], color(s) if isinstance(s, str) else s)
        return n.outputs[0]

    def ramp(x, lo, hi, p=0.0, q=1.0):
        n = node("MapRange")
        n.interpolation_type = "SMOOTHERSTEP"
        n.clamp = True
        for i, v in enumerate([x, lo, hi, p, q]):
            plug(n.inputs[i], v)
        return n.outputs[0]

    pos = node("TexCoord", "局部坐标").outputs["Object"]
    split = node("SeparateXYZ")
    plug(split.inputs[0], pos)
    x, y, z = split.outputs

    def noise(label, freq, detail=3.0, stretch=1.0):
        v = pos
        if stretch != 1:
            n = node("VectorMath")
            n.operation = "MULTIPLY"
            plug(n.inputs[0], pos)
            plug(n.inputs[1], (1.0, 1.0, stretch))
            v = n.outputs[0]
        n = node("TexNoise", label)
        plug(n.inputs["Vector"], v)
        n.inputs["Scale"].default_value = freq
        n.inputs["Detail"].default_value = detail
        n.inputs["Roughness"].default_value = 0.62
        return n.outputs["Fac"]

    broad = noise("骨料色差", 0.52, 4.7)
    fines = noise("表面砂眼", 77.0, 2.3)
    grains = noise("旧水泥", 6.1, 3.7)
    tints = ("928f87", "d0cfc7") if key == CONCRETE else ("67655d", "a59f98")
    tint = mix(ramp(broad, 0.18, 0.79), *tints, "水泥底色")
    tint = mix(ramp(grains, 0.20, 0.73, 0.015, 0.182), tint, "686762", "细微斑驳")
    if key == CONCRETE:
        streak = noise("局部垂痕", 3.48, 3.6, 0.088)
        damp = noise("雨水沿壁渗落", 1.52, 3.5, 0.192)
        # Darker patch on the field-facing (west) wall. Falloff is broken
        # along and across the formwork, leaving the sunlit side lighter.
        drip = ramp(streak, 0.29, 0.75, 0.0, 0.62)
        wash = math("MULTIPLY", ramp(damp, 0.29, 0.72), ramp(z, 21.7, 29.6))
        stripe = ramp(math("ABSOLUTE", math("ADD", y, 0.12)), 0.24, 1.84, 1.0, 0.0)
        west = math("MULTIPLY", ramp(x, -2.95, -3.74), stripe)
        at_eave = ramp(z, 32.1, 34.38, 0.075, 0.86)
        under_tank = math("MULTIPLY", ramp(z, 17.55, 20.83), ramp(z, 21.72, 20.8, 0.0, 0.69))
        wet = math("MAXIMUM", at_eave, under_tank)
        stain = math(
            "ADD",
            math("MULTIPLY", wash, math("ADD", 0.19, math("MULTIPLY", west, 0.74))),
            math("MULTIPLY", wet, drip),
        )
        tint = mix(stain, tint, "41423f", "水箱西侧旧雨痕")
        joints = math("MULTIPLY", math("SUBTRACT", z, 21.54), 1 / 2.114)
        phase = math("FRACT", math("ADD", joints, math("MULTIPLY", 0.045, grains)))
        patches = math("MULTIPLY", ramp(phase, 0.81, 1.0), ramp(broad, 0.25, 0.67, 0.0, 0.34))
        tint = mix(
            math("MULTIPLY", patches, ramp(z, 21.60, 22.2)), tint, "575753", "浇筑带边缘"
        )
        tint = mix(
            math("MULTIPLY", ramp(z, 0.96, 0.14, 0.0, 0.67), streak), tint, "4c504d", "塔脚"
        )
    plug(shader.inputs["Base Color"], tint)
    plug(shader.inputs["Roughness"], ramp(grains, 0.23, 0.74, 0.68, 0.93))
    n = node("Bump", "不平整的浇筑面")
    n.inputs["Strength"].default_value = 0.43
    n.inputs["Distance"].default_value = 0.005
    plug(n.inputs["Height"], math("ADD", math("MULTIPLY", grains, 0.68), fines))
    plug(shader.inputs["Normal"], n.outputs["Normal"])
    levels = {}

    def visit(n, depth=0):
        if levels.get(n, -1) >= depth:
            return
        levels[n] = depth
        for slot in n.inputs:
            for link in slot.links:
                visit(link.from_node, depth + 1)

    visit(next(n for n in graph.nodes if n.type == "OUTPUT_MATERIAL"))
    for depth in sorted(set(levels.values())):
        column = [n for n, d in levels.items() if d == depth]
        for j, n in enumerate(column):
            n.location = (400 - depth * 281, ((len(column) - 1) / 2 - j) * 465)
    return mat


def mesh_data():
    """Construct the mesh without changing selection or the active scene."""
    import bpy

    t = geometry()
    mesh = bpy.data.meshes.new(ASSET + " · " + TITLE + " · 网格")
    mesh.from_pydata(t.vertices, [], t.faces)
    keys = list(COLORS)
    for key in keys:
        mesh.materials.append(material(key))
    mesh.polygons.foreach_set("material_index", [keys.index(k) for k in t.materials])
    mesh.polygons.foreach_set("use_smooth", t.smooth)
    mesh.update()
    if mesh.validate():
        raise ValueError("Unexpected changes in tower mesh")
    return mesh, t.groups


def name_parts(obj, groups):
    for key, (first, end) in groups.items():
        obj.vertex_groups.new(name=key).add(list(range(first, end)), 1.0, "REPLACE")


def add():
    import bpy

    mesh, groups = mesh_data()
    tower = bpy.data.objects.new(TITLE + " · 独立示例", mesh)
    bpy.context.collection.objects.link(tower)
    tower.location = bpy.context.scene.cursor.location
    name_parts(tower, groups)
    return tower


if __name__ == "__main__":
    try:
        import bpy
    except ImportError:
        tower = geometry()
        print(
            len(tower.vertices), "vertices,", len(tower.faces), "faces. Edge pairs verified."
        )
    else:
        print("Created:", add().name)
