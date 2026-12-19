# Qinghai University · Campus in Summer

[**Download the Blender scene · 312 MiB**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.1.0/QHU-Campus.blend) · [17 rendered stills](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.1.0/QHU-Campus-Gallery.zip) · [Asset index](index.md) · [中文](../README.md)

![The south gate, its truss and the red stone inscription in Prints frame 17](images/south.jpg)

This independent reconstruction of Qinghai University’s main campus in Xining began as the set for a short film. The three scenes share editable buildings, terrain, materials, lighting and instanced vegetation. Open `QHU-Campus.blend` in **Blender 5.3.1**. All 31 images are packed, so you can work offline without add-ons, external fonts or automatic script execution.

## A closer look at the gates

Choose **02 · Prints** in the top bar. Set the timeline to frame **19** and press **F12** to see the raised metal characters on the south gate stone. Advance one frame and render again to see the university emblem on the sculpture.

| South gate · Prints 19 | University emblem · Prints 20 |
| --- | --- |
| ![Metal calligraphy mounted on red stone](images/inscription.jpg) | ![Blue lettering, a red sun and blue water in the university emblem](images/emblem.jpg) |

Version 1.1.0 uses the [university’s published artwork](https://www.qhu.edu.cn/xxgk/qdbz/index.htm) for the inscriptions at the south, north and east gates and the emblems on the sculpture and chemistry building. The geometry lives in collection `62 · 校名与校徽`. Disable the collection for both viewport and rendering to omit all five installations.

## Explore the campus

| Scene | Timeline | Starting point |
| --- | --- | --- |
| 01 · Film | 1–1296 at 24 fps | South gate at 22, pavilion at 623, boardwalk at 766. |
| 02 · Prints | 20 compositions | Frame 18 looks through the science park skywalk. |
| 03 · Survey | 231 indexed views | Enter 26 for the library, 46 for mechanical engineering, 126 for the pavilion or 139 for ecological and environmental engineering. |

Press **Numpad 0** to leave camera view. Search for `QHU_126` in the Outliner and use **View → Frame Selected** to inspect the pavilion. The [asset index](index.md) lists 231 models, including 37 nested volumes. Some facade details are separate instancers.

![A timber boardwalk through the rapeseed field toward the satellite centre](images/field.jpg)

Start at **Film frame 726**. One camera travels from a flower head along the boardwalk, past the satellite centre and sports hall, through the skywalk and up above campus. At frame 1243 you can spot the same field between the two running tracks.

The [gallery](gallery.md) lists the exact frame and render settings for each still. The [guide](guide.md) covers offline checks and rendering. The [stand-alone plant generator](../scripts/rapeseed.py) creates a rapeseed mesh without the campus download.

## Attribution

Credit [Wtrwx · QHU Campus 3D](https://github.com/Wtrwx/QHU-Campus-3D), link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and describe your changes to the original artwork. The scripts use the [MIT License](../LICENSES/MIT.txt). **The university wordmark and emblem are excluded from the project licenses**, including their appearance in renders. See [license scope](../LICENSE.md) and [credits](../CREDITS.md).

This is an unofficial interpretation with estimated dimensions and simplified interiors. Qinghai University has not endorsed the project. The release excludes music, the original identity files, raw survey data, reference photos and reproduced exhibit panels.
