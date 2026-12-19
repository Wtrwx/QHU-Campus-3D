# 青大之夏 · 青海大学主校区三维模型

**QHU Campus 3D**　西宁，青海　/　Blender 5.3.1　/　Cycles　/　[v1.1.0](https://github.com/Wtrwx/QHU-Campus-3D/releases/tag/v1.1.0)

[**下载可编辑模型 · 312 MiB**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.1.0/QHU-Campus.blend)　｜　[**下载 17 张渲染图**](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.1.0/QHU-Campus-Gallery.zip)　｜　[模型索引](docs/index.md)　｜　[使用手册](docs/guide.md)　｜　[English](docs/english.md)

![从南门广场看双塔、钢桁架和红石门碑。Prints 第 17 帧](docs/images/south.jpg)

穿过南门，沿路可以找到八角亭窗下的暖水瓶、图书馆的长廊，还有油菜花田里通往卫星中心的木栈道。这座校园是为短片《青大之夏》搭建的。现在你可以打开 Blender，沿原来的镜头走一遍，也可以自己选机位。

## 从南门开始

用 **Blender 5.3.1** 打开上方的 `QHU-Campus.blend`。在右上角切换到 **02 · Prints**，在时间轴输入 **19**，按 **F12** 渲染。再前进一帧，就能看清智慧大厦前雕塑上的校徽。

| 南门题字 · Prints 19 | 雕塑上的校徽 · Prints 20 |
| --- | --- |
| ![花坛后方红石门碑上的银色青海大学题字](docs/images/inscription.jpg) | ![金属雕塑托起的蓝、红、白色青海大学校徽](docs/images/emblem.jpg) |

**v1.1.0** 按青海大学[公开的标识图稿](https://www.qhu.edu.cn/xxgk/qdbz/index.htm)重建了南门、北门、东门的校名，以及智慧大厦前和化工学院南立面的两枚校徽。它们都是可编辑网格，集中在 `62 · 校名与校徽`。每个字都能单独选中，校徽上的文字、日轮和水纹也有实际厚度。[查看五处安装位置与原图来源](CREDITS.md#校名与校徽)

| 北门 · Film 101 | 东门 · Film 112 |
| --- | --- |
| ![北门浅色斜面门碑与门房](docs/images/north.jpg) | ![东门的阶梯形石墙与行车入口](docs/images/east.jpg) |
| **智慧大厦 · Film 394** | **化工学院 · Film 430** |
| ![智慧大厦前草坪上的手形雕塑](docs/images/sculpture.jpg) | ![校徽位于化工学院的院名与玻璃雨棚上方](docs/images/chemistry.jpg) |

## 找到你熟悉的楼

三个场景共用同一套建筑、植被和材质。改动一扇窗，地面和航拍机位都会看到变化。

| 场景 | 时间轴 | 适合做什么 |
| --- | --- | --- |
| `01 · Film` | 1–1296 帧，24 fps | 查看 54 秒无声运镜。第 22 帧看南门，第 623 帧到八角亭。 |
| `02 · Prints` | 20 个构图 | 选一张静帧出图。第 17 帧是页首的南门，第 18 帧从科技园连廊向外看。 |
| `03 · Survey` | 1–231 帧 | 按[编号](docs/index.md)定位。输入 `46` 到智行楼，`139` 到雨化楼，`158` 回到南门。 |

| 图书馆 · Survey 26 | 八角亭 · Film 623 |
| --- | --- |
| ![从台阶一侧看图书馆立面和长廊](docs/images/library.jpg) | ![八角亭折板、外廊与窗下的暖水瓶](docs/images/pavilion.jpg) |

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

- [模型附件](https://github.com/Wtrwx/QHU-Campus-3D/releases/tag/v1.1.0)内嵌 31 张图像，包含环境光贴图。可离线打开，无需插件、外部字体或脚本自动执行。GitHub 的 **Code → Download ZIP** 只含文档、配图和工具。
- [渲染图集](docs/gallery.md)列出全部 17 张图的场景、帧号和分辨率。[使用手册](docs/guide.md)介绍相机、集合、命令行渲染和文件校验。
- [231 个模型编号](docs/index.md)包含 37 个附属体量。多数建筑以外观为主，楼高、窗格和道路有推测与简化。欢迎在 [Issues](https://github.com/Wtrwx/QHU-Campus-3D/issues) 附上编号和帧号指出差异。

这是个人制作的校园可视化作品，未经校方发布或背书。原创模型、文档和渲染图中的原创部分采用 [CC BY 4.0](LICENSE.md)，脚本采用 [MIT](LICENSES/MIT.txt)。**校名题字和校徽不在项目的开放许可范围内**，详见[来源与署名](CREDITS.md)。复用时可复制下行并注明修改。

> [QHU Campus 3D](https://github.com/Wtrwx/QHU-Campus-3D) · Wtrwx · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
