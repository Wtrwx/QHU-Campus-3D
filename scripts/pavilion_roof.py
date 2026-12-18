"""Closed, folded roof of QHU_126, with integral spandrels. Units are metres.

The model is relative to the centre of the pavilion at pavement height.
The roof soffit meets the octagonal header on the same eight planes as
the supporting walls. High folds land at the midpoint of each side.
"""
from collections import Counter
from math import cos, pi, sin


def folded_roof():
    """Return shared vertices and (triangle, material key) pairs."""
    vertices = [(0.0, 0.0, 5.494), (0.0, 0.0, 4.192)]
    faces = []
    overhang = 6.879
    bearing = 6.166
    half = cos(pi / 8)
    for i in range(16):
        angle = i * pi / 8 - 0.176
        high = i % 2
        radius = overhang * (half * 1.127 if high else 1.0)
        height = 6.553 if high else 4.967
        inner = bearing * (half if high else 1.0)
        # Follow the underside of this fold all the way out to the fascia.
        soffit = height - 0.274
        lintel = 5.22 + (soffit - 5.22) * inner / radius
        for r, h in [(radius, height), (radius, soffit), (inner, lintel),
                     (inner, 4.192)]:
            vertices.append((r * cos(angle), r * sin(angle), h))

    for i in range(16):
        a = 2 + 4 * i
        b = 2 + 4 * ((i + 1) % 16)
        faces.append(((0, a, b), "KioskEave"))
        # The apron, the underside and the gable are three continuous bands.
        for offset, material in enumerate(("KioskEave", "Lime", "CanopyGreen")):
            left, right = a + offset, b + offset
            faces.extend([((left, left + 1, right + 1), material),
                          ((left, right + 1, right), material)])
        faces.append(((1, b + 3, a + 3), "CanopyGreen"))
    return vertices, faces


def check():
    """Every edge must occur exactly twice, in opposite directions."""
    vertices, faces = folded_roof()
    edges = Counter()
    for tri, _ in faces:
        for u, v in zip(tri, tri[1:] + tri[:1]):
            edges[u, v] += 1
    if any(n != 1 or edges[b, a] != 1 for (a, b), n in edges.items()):
        raise ValueError("Open or inconsistently oriented fold")
    if len(vertices) - len(edges) // 2 + len(faces) != 2:
        raise ValueError("Unexpected roof topology")
    print(f"Closed roof: {len(vertices)} vertices, {len(edges)//2} edges, {len(faces)} triangles")


if __name__ == "__main__":
    check()
