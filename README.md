# 青大之夏 · 青海大学主校区三维模型

**QHU Campus 3D**　西宁，青海　/　Blender 5.3.1　/　Cycles　/　[v1.2.1](https://github.com/Wtrwx/QHU-Campus-3D/releases/tag/v1.2.1)

[**下载可编辑模型 · 320 MiB**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.2.1/QHU-Campus.blend)　｜　[**下载图集 · 含 4K 院名版**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.2.1/QHU-Campus-Gallery.zip)　｜　[模型索引](docs/index.md)　｜　[使用手册](docs/guide.md)　｜　[English](docs/english.md)

![从东院草坪看智慧大厦，金属手形雕塑托起青海大学校徽。学院写真第 6 帧](docs/images/faculties/06.jpg)

打开 `QHU-Campus.blend`，按 **F12**，先看智慧大厦前的校徽雕塑。把时间轴移到 **第 11 帧**，沿花坡望向药学院，阳光勾出蓝色玻璃前一排折板的轮廓。

这座西宁的校园最初为短片《青大之夏》而建。**v1.2.0** 重建了药学院、智行楼与雨化楼，新增 **04 · 学院写真**。按[青海大学本科招生网](https://zsw.qhu.edu.cn/xyzy/index.htm)的学院目录，13 个学院对应 11 张楼组主图，另有 3 张建筑近景。

## 老操场边的水塔

| 东田径场 · Survey 142 | 从八角亭回望 · Film 623 |
| --- | --- |
| ![看台与篮球场旁的混凝土水塔，远处是花田和卫星中心](docs/images/water-tower.jpg) | ![从八角亭的折板屋顶向后看，水塔立在两排宿舍之间](docs/images/pavilion.jpg) |

**v1.2.1** 修正了东田径场西南角的水塔。选择 `03 · Survey`，输入 **142**，可以看到筒身在水箱下方展开的斜肩、外侧检修梯和顶圈护栏。模型保留原编号 `QHU_142`，去掉了旧版误加的住宅窗和空调外机。[查看参考角度与估算范围](CREDITS.md#东田径场水塔) · [独立建模脚本](scripts/water_tower.py)

## 从院门走到楼前

| 药学院 · 第 11 帧 | 药学院院名墙 · 第 14 帧 |
| --- | --- |
| ![药学院的折板、玻璃退台与入口花坡](docs/images/faculties/11.jpg) | ![药学院院墙上的立体校名、门卫室与花坡](docs/images/faculties/14.jpg) |
| **机械工程学院 · 第 5 帧** | **智行楼台阶 · 第 12 帧** |
| ![智行楼左侧的六字院名、横向蓝窗和屋顶框架](docs/images/faculties/05.jpg) | ![双侧金属扶手和四柱门廊](docs/images/faculties/12.jpg) |
| **生态环境工程学院 · 第 8 帧** | **雨化楼门廊 · 第 13 帧** |
| ![五层雨化楼与转角的庭院](docs/images/faculties/08.jpg) | ![雨化楼的浅色分缝墙面、深色门廊和右侧金色院牌](docs/images/faculties/13.jpg) |

能源与电气工程学院和地质工程学院共用智慧大厦（求实楼）一景，农牧学院和林草学院共用逸夫楼一景。其余学院的帧号见[学院取景表](docs/gallery.md#学院写真)。

**11 张 4K 主图均附院名版和无字版**。下载图集，解压后打开 `index.html`，即可查看两个版本。包内还收录了 3 张 2560 × 1440 近景和 18 张校园静帧。Blender 直接输出无字版，重新渲染后可用[离线排版工具](scripts/faculty_titles.html)添加院名。

## 四套机位，一座校园

打开文件后默认用 CPU 输出 960 × 540 的预览。在「输出属性 → 格式」里将比例调到 100%，学院写真即可输出 3840 × 2160。四个场景共用建筑和植被，在任何一处修改窗格，航拍和地面机位都能看到变化。

| 右上角选择场景 | 时间轴 | 取景建议 |
| --- | --- | --- |
| `04 · 学院写真` | 1–14 | 第 6 帧看封面。第 1–11 帧是楼组主图，第 12–14 帧是近景。 |
| `01 · Film` | 1–1296，24 fps | 查看 54 秒无声运镜。第 22 帧看南门，第 623 帧到八角亭。 |
| `02 · Prints` | 1–20 | 第 17 帧看南门广场，第 19 帧看校名，第 20 帧看雕塑的校徽。 |
| `03 · Survey` | 1–231 | 按[模型编号](docs/index.md)定位。第 45 帧是智行楼，第 46 帧是训练中心，第 56 帧看药学院，第 142 帧看水塔。 |

## 南门和校徽

![从南门广场看双塔、钢桁架和红石门碑。Prints 第 17 帧](docs/images/south.jpg)

| 南门题字 · Prints 19 | 雕塑上的校徽 · Prints 20 |
| --- | --- |
| ![花坛后方红石门碑上的银色青海大学题字](docs/images/inscription.jpg) | ![金属雕塑托起的蓝、红、白色青海大学校徽](docs/images/emblem.jpg) |

南门、北门、东门与药学院的校名，以及四枚校徽，按[青海大学标识图稿](https://www.qhu.edu.cn/xxgk/qdbz/index.htm)制作。它们都是可编辑网格，在集合 `62 · 校名与校徽` 里可以统一隐藏，也能逐字选择。[查看八处安装位置与来源](CREDITS.md#校名与校徽)

| 图书馆 · Survey 26 | 卫星中心 · Survey 145 |
| --- | --- |
| ![从台阶一侧看图书馆立面和长廊](docs/images/library.jpg) | ![花田尽头的卫星中心接收站](docs/images/station.jpg) |

想近看八角亭的折板屋顶，先按 **小键盘 0** 离开相机，在大纲里搜索 `QHU_126` 并选中它。将鼠标移入视口，用「视图 → 框显所选」。还可以用[独立示例](scripts/pavilion_roof.py)检查屋面、檐口和封板怎样闭合。

## 从一枝花飞到校园上空

![金黄花田里的木栈道向前转弯，通往卫星中心的白色球顶。Film 第 766 帧](docs/images/field.jpg)

在 `Film` 的 **第 726 帧**，镜头从一枝油菜花起步，沿栈道升高，越过卫星中心与体育馆，穿过科技园连廊，最后回望校园。直到第 1296 帧结束，571 帧由同一台相机连续拍摄。

| 花序 · Film 726 | 科技园连廊 · Prints 18 |
| --- | --- |
| ![近景中的花瓣、花苞与分枝](docs/images/flower.jpg) | ![从玻璃连廊望向林荫道与远山](docs/images/skywalk.jpg) |

花田里的 **45,364 株油菜**由 22 个原型实例化。近景保留花药、花苞与叶脉，远处逐级简化。只想研究单株，可以下载 [rapeseed.py](scripts/rapeseed.py)，在空场景里生成一株。

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/rapeseed.py -- --level 0 --variant 3 --out flower.blend
```

![从空中辨认两座田径场、中间的花田和白色球顶。Film 第 1243 帧](docs/images/campus.jpg)

**第 1243 帧**，在两座田径场之间找到那片金黄，旁边的白点就是刚才经过的卫星中心。

## 下载与复用

- [模型附件](https://github.com/Wtrwx/QHU-Campus-3D/releases/tag/v1.2.1)内嵌 31 张图像，包含环境光贴图。可离线打开，无需插件、外部字体或脚本自动执行。GitHub 的 **Code → Download ZIP** 只含文档、配图和工具。
- [渲染图集](docs/gallery.md)列出 32 处取景的场景、帧号和分辨率。[使用手册](docs/guide.md)介绍相机、集合、命令行渲染和文件校验。
- [231 个模型编号](docs/index.md)包含 37 个附属体量。多数建筑以外观为主，楼高、窗格和道路有推测与简化。欢迎在 [Issues](https://github.com/Wtrwx/QHU-Campus-3D/issues) 附上编号和帧号指出差异。

这是个人制作的校园可视化作品，未经校方发布或背书。原创模型、文档和渲染图中的原创部分采用 [CC BY 4.0](LICENSE.md)，脚本采用 [MIT](LICENSES/MIT.txt)。**校名题字和校徽不在项目的开放许可范围内**，详见[来源与署名](CREDITS.md)。复用时可复制下行并注明修改。

> [QHU Campus 3D](https://github.com/Wtrwx/QHU-Campus-3D) · Wtrwx · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
