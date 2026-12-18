# Qinghai University · Campus in Summer

[Download the editable Blender scene (311 MiB)](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.0.0/QHU-Campus.blend) · [Asset index](index.md) · [中文](../README.md)

![A boardwalk leading through the rapeseed field toward the satellite centre](images/field.jpg)

This independent reconstruction of Qinghai University’s main campus in Xining started as the set for a short film. The scene includes editable meshes, instanced foliage, lighting, materials and native camera animation. All 31 images are packed. Open the file in Blender 5.3.1 without add-ons, fonts or automatic script execution.

**Try frame 726 in Film.** A single camera takes you from a flower head along the boardwalk, past the satellite centre and sports hall, through the science park skywalk, then up above campus. At frame 1243, the same field is visible between the two running tracks.

| Scene | Timeline | Starting point |
| --- | --- | --- |
| 01 · Film | 1–1296 at 24 fps | Frame 22 for the south gate, 623 for the pavilion, 766 for the view above. |
| 02 · Prints | 18 compositions | Frame 18 looks through the skywalk. |
| 03 · Survey | 231 indexed views | Frame 26 shows the library. Frame 126 shows the pavilion. |

Choose a scene in the top bar. Press **F12** to render or **Numpad 0** to leave camera view. Search the Outliner for `QHU_126` and use **View → Frame Selected**. All three scenes share their environment. There are 231 indexed models, including 37 nested volumes. Some facade details live in separate instancer objects.

![The folded roof and open colonnade of the octagonal pavilion](images/pavilion.jpg)

The [guide](guide.md) includes commands for stills and file checks. The [plant generator](../scripts/rapeseed.py) can create a stand-alone rapeseed mesh without downloading the campus.

Original assets and images are licensed under [CC BY 4.0](../LICENSE.md). Python scripts are licensed under [MIT](../LICENSES/MIT.txt). Credit **Wtrwx · QHU Campus 3D**, link to the source and license, and indicate changes. See [credits](../CREDITS.md) for third-party terms.

This is an unofficial visual interpretation with estimated dimensions and simplified interiors. The release excludes music, university insignia, original survey data, reference photographs and reproduced exhibit panels.
