# 青大之夏 · 青海大学主校区

**QHU Campus 3D**　西宁，青海　/　Blender 5.3.1　/　Cycles

[**下载可编辑模型 · 311 MiB**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.0.0/QHU-Campus.blend)　｜　[231 个模型索引](docs/index.md)　｜　[使用手册](docs/guide.md)　｜　[English](docs/english.md)

![油菜花之间的木栈道向前转弯，通往卫星中心的白色球顶。Film 第 766 帧](docs/images/field.jpg)

打开 `QHU-Campus.blend`，把时间轴拖到 **第 726 帧**。镜头从一枝油菜花开始，沿木栈道向前，越过卫星中心和体育馆，从科技园连廊退出来，最后升到校园上空。到 **第 1243 帧**，还能在两座田径场之间看见刚才那片花田。

这是为短片《青大之夏》搭建的青海大学主校区。公开版保留了可编辑的建筑、地形、材质、几何节点、灯光和相机动画。**三套机位共用同一座校园**，改动一扇窗，从地面看和从空中看都会一起更新。

## 先看哪儿

下载上方的单个 `.blend` 文件，用 **Blender 5.3.1** 打开。31 张贴图和环境光已打包，离线可用。无需安装插件、字体或启用自动执行脚本。GitHub 的 **Code → Download ZIP** 只包含文档、配图和工具，模型放在 [Releases](https://github.com/Wtrwx/QHU-Campus-3D/releases/tag/v1.0.0)。

| 在右上角切换场景 | 时间轴 | 可以试试 |
| --- | --- | --- |
| `01 · Film` | 1–1296 帧，24 fps | 第 22 帧看南门，第 623 帧看八角亭，第 766 帧看花田。第 726 帧起是一条 571 帧的连续运镜。 |
| `02 · Prints` | 18 个独立构图 | 第 17 帧看南门双塔和桁架，第 18 帧从科技园连廊回望。 |
| `03 · Survey` | 每帧对应一个模型编号 | 输入 `26` 到图书馆，`126` 到八角亭，`145` 到卫星中心，`158` 到南门。 |

打开时使用实体视图。按 **F12** 看带材质和光照的画面，按 **小键盘 0** 离开相机。在大纲中搜索 `QHU_126`，选中后将鼠标移入视口，按 **小键盘句点** 框显八角亭。没有小键盘时可用「视图 → 框显所选」。

| 南门 · Film 22 | 八角亭 · Film 623 |
| --- | --- |
| ![南门桁架、伸缩门与红石校名](docs/images/gate.jpg) | ![八角亭的八面折板、柱廊和窗下的暖水瓶](docs/images/pavilion.jpg) |
| **图书馆 · Survey 26** | **科技园连廊 · Prints 18** |
| ![从台阶一侧看图书馆立面和长廊](docs/images/library.jpg) | ![从科技园玻璃连廊向外看林荫道和远山](docs/images/skywalk.jpg) |

## 从一枝花到一片花田

| 近看花序 · Film 726 | 越过栈道 · Survey 145 |
| --- | --- |
| ![近景中的花瓣、花苞和分枝](docs/images/flower.jpg) | ![卫星中心接收罩、环廊与入口](docs/images/station.jpg) |

集合 `36` 里的 **45,364 株油菜** 由 22 个原型实例化。近景保留了花瓣、花药、花苞和叶脉，远景逐级简化。想调整花色，可以修改原型的花瓣材质。想换一株的朝向，可以在种植点上改 `株向` 属性。

只想拿一株花做自己的场景，可以单独下载 [rapeseed.py](scripts/rapeseed.py)，用 Blender 在空场景里生成一株。这个脚本独立运行，无需下载整座校园。

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/rapeseed.py -- --level 0 --variant 3 --out flower.blend
```

## 从上空辨认校园

![从空中看两座田径场、中间的花田和卫星中心。Film 第 1243 帧](docs/images/campus.jpg)

[模型索引](docs/index.md)列出 231 个编号，其中有 37 个附属体量。比如卫星中心的基座、上层和白色球顶分别是 `QHU_145`、`QHU_144` 和 `QHU_143`。远处楼群以体量为主，近景地标有更细的门窗、屋顶和台阶。多数建筑只做了外观。

- [使用手册](docs/guide.md)介绍相机、实例、命令行渲染和文件校验。
- [八角亭折板屋顶](scripts/pavilion_roof.py)给出共享顶点、三角面和闭合检查。
- [来源与制作说明](CREDITS.md)记录了地形、材质、字体和公开版处理方式。

## 使用与署名

这是个人制作的校园可视化作品。楼高、窗格、室内、道路及景观有推测和艺术处理，不能作为测绘或施工依据。作品未经校方发布或背书。公开版无音轨，校名改用思源宋体，未附带校徽、实景展板、原始照片或原始地图数据。

原创模型、图文和配图使用 **[CC BY 4.0](LICENSE.md)**，脚本使用 **[MIT](LICENSES/MIT.txt)**。署名时可以复制下面一行，并注明你做的修改。

> [QHU Campus 3D](https://github.com/Wtrwx/QHU-Campus-3D) · Wtrwx · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

欢迎在 [Issues](https://github.com/Wtrwx/QHU-Campus-3D/issues) 里指出和实景有出入的地方。附上模型编号、场景和帧号，就能从同一个角度复查。
