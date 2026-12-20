# Qinghai University · Campus in Summer

[**Download the Blender scene · 320 MiB**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.2.1/QHU-Campus.blend) · [Gallery with captioned 4K views](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.2.1/QHU-Campus-Gallery.zip) · [Asset index](index.md) · [中文](../README.md)

![The sculpture on the lawn in front of the shared academic building, Faculties frame 6](images/faculties/06.jpg)

This independent reconstruction of Qinghai University’s main campus in Xining began as the set for a short film. Four scenes share editable buildings, terrain, materials and instanced vegetation. Open `QHU-Campus.blend` in **Blender 5.3.1**. All 31 images are packed, so you can work offline without add-ons, external fonts or automatic script execution.

## East track water tower in v1.2.1

Open **03 · Survey** at frame **142** for the [water tower beside the basketball courts](images/water-tower.jpg). The narrow concrete shaft supports a wider tank. The update removes the apartment windows and air conditioners that the generic building template added. The same mesh appears behind the [pavilion at Film frame 623](images/pavilion.jpg). The height, partly hidden base and maintenance hardware are estimates based on [campus panoramas](../CREDITS.md#东田径场水塔). A [standalone example](../scripts/water_tower.py) builds the tower at the 3D cursor.

## Faculty views in v1.2.0

Open the model and press **F12**. The first view shows the emblem on the hand sculpture in front of the building shared by Energy and Electrical Engineering and Geological Engineering. The scene **04 · 学院写真** opens at frame 6. Change the output percentage from 25% to 100% for 3840 × 2160.

| Pharmacy · frame 11 | Mechanical Engineering · frame 5 |
| --- | --- |
| ![Folded screen, blue glazing and entrance garden](images/faculties/11.jpg) | ![Roof frame, vertical lettering and entrance stairs](images/faculties/05.jpg) |
| **Ecological and Environmental Engineering · frame 8** | **South gate · Prints 17** |
| ![Five-storey building around a garden](images/faculties/08.jpg) | ![The south gate and the red stone inscription](images/south.jpg) |

The [faculty table](gallery.md#学院写真) covers 13 undergraduate schools in 11 campus views, plus three close-ups. Agriculture and Animal Husbandry shares a view of Yifu Hall with Forestry and Grassland. Each of the 11 main views comes in two 4K versions, one with the Chinese school names and one without. The gallery also includes three 2560 × 1440 details and 18 campus stills. Extract the ZIP and open `index.html` offline. Select **无字原图** for the clean render. Blender renders the clean version. To add the titles to your own renders, open the [caption tool](../scripts/faculty_titles.html) locally.

To render the new views from the repository root, put the release file alongside the README and run the following command.

```sh
blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- \
  --scene Faculties --frames 5 6 8 11 --width 1440 --samples 54 --jpg
```

## University marks

The inscriptions at three gates and Pharmacy, and the four emblems, use the [university’s published artwork](https://www.qhu.edu.cn/xxgk/qdbz/index.htm). All eight installations are editable meshes. Disable collection `62 · 校名与校徽` in both the viewport and render to hide them. For close-ups, switch to **02 · Prints** and render frames 19 and 20.

| South gate · Prints 19 | University emblem · Prints 20 |
| --- | --- |
| ![Metal calligraphy mounted on red stone](images/inscription.jpg) | ![Blue lettering, a red sun and blue water in the university emblem](images/emblem.jpg) |

## Explore the campus

| Scene | Timeline | Starting point |
| --- | --- | --- |
| 01 · Film | 1–1296 at 24 fps | South gate at 22, pavilion at 623, boardwalk at 766. |
| 02 · Prints | 20 compositions | Frame 18 looks through the science park skywalk. |
| 03 · Survey | 231 indexed views | Enter 26 for the library, 45 for mechanical engineering, 56 for Pharmacy, 126 for the pavilion or 139 for ecological and environmental engineering. |
| 04 · 学院写真 | 14 compositions | Use frames 12–14 for the stairs, entrance plaque and Pharmacy inscription. |

Press **Numpad 0** to leave camera view. Search for `QHU_126` in the Outliner and use **View → Frame Selected** to inspect the pavilion. The [asset index](index.md) lists 231 models, including 37 nested volumes. Some facade details are separate instancers.

![A timber boardwalk through the rapeseed field toward the satellite centre](images/field.jpg)

Start at **Film frame 726**. One camera travels from a flower head along the boardwalk, past the satellite centre and sports hall, through the skywalk and up above campus. At frame 1243 you can spot the same field between the two running tracks.

The [gallery](gallery.md) lists the exact frame and render settings for each still. The [guide](guide.md) covers offline checks and rendering. The [stand-alone plant generator](../scripts/rapeseed.py) creates a rapeseed mesh without the campus download.

## Attribution

Credit [Wtrwx · QHU Campus 3D](https://github.com/Wtrwx/QHU-Campus-3D), link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and describe your changes to the original artwork. The scripts use the [MIT License](../LICENSES/MIT.txt). **The university wordmark and emblem are excluded from the project licenses**, including their appearance in renders. See [license scope](../LICENSE.md) and [credits](../CREDITS.md).

This is an unofficial interpretation with estimated dimensions and simplified interiors. Qinghai University has not endorsed the project. The release excludes music, the original identity files, raw survey data, reference photos and reproduced exhibit panels.
