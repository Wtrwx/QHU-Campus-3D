# 使用手册

[首页](../README.md)　·　[模型索引](index.md)　·　[下载场景](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.2.1/QHU-Campus.blend)

## 第一次打开

本版用 Blender 5.3.1 和 Cycles 制作、验证。场景单位是米，南门附近为局部原点，+X 向东，+Y 向北，+Z 向上。默认使用实体视图和 CPU 渲染。打开时停在 `04 · 学院写真` 第 6 帧。按 F12 即可查看智慧大厦前的校徽雕塑。先另存一份工作副本。

1. 在窗口右上角选择 `03 · Survey`，在当前帧输入 `126`，按 F12 查看八角亭。要回到主镜头，切到 `01 · Film` 并输入 `623`。
2. 离开相机后，在大纲里选中 `QHU_126`，将鼠标移到 3D 视图，打开「视图 → 框显所选」。用「视图 → 漫游 → 行走导航」进入步行视角。W、A、S、D 移动，Q、E 调整高度。
3. 四个场景的默认输出都是 960 × 540。学院写真为 3840 × 2160 的 25%，其他三个场景为 1920 × 1080 的 50%。若要出完整分辨率的图，请把「输出属性 → 格式」下的百分比调为 100%。GPU 渲染需先在「偏好设置 → 系统 → Cycles 渲染设备」启用相应设备，再将渲染属性的设备切至 GPU 计算。

镜头运动、植被和阴影会增加预览负担。帧率跟不上时，请用实体视图跳帧取景。画面中看不到植物时，检查集合 `99` 和花田下的单株原型是否被移除。

## 学院写真

在 `04 · 学院写真` 输入 **5、8、11** 分别查看智行楼、雨化楼和药学院。第 12–14 帧展示各自的入口细节。时间轴标记同时切换相机与相应的日照角度，主光在 `94 · 学院写真` 集合。每个相机都有 `subject`、`school` 和 `frame` 属性，可对应到[模型索引](index.md)和[学院取景表](gallery.md#学院写真)。

- 机械工程学院的东侧入口是 `QHU_045`，西侧训练中心是 `QHU_046`。两者沿用原来的组团编号。
- 药学院后方实验楼是 `QHU_055`，折板立面是 `QHU_056`。在大纲搜索 `QHU_056` 可定位门庭与草坡收边。院墙前四字在集合 62，后三字在集合 61。
- 雨化楼的五层主楼和转角侧翼归入 `QHU_139`。入口竖牌文字和单色校徽为独立网格。

## 找到老操场旁的水塔

切换到 `03 · Survey` 第 **142** 帧，或在大纲搜索 `QHU_142`。这个对象位于集合 23，四个场景共用同一份网格。编辑模式下，可以用五个顶点组选取筒身与水箱、通风格栅、顶圈护栏、检修梯、顶部检修口与细杆。

要在空场景中研究建模方法，可在 Blender 文本编辑器中打开 [water_tower.py](../scripts/water_tower.py) 并运行。脚本在 3D 游标处添加独立示例，保留场景内已有物体。无需导入照片或下载贴图。也可使用系统 Python 运行该脚本，仅检查网格的边是否成对。

## 改模型

| 在大纲中查找 | 内容与编辑方法 |
| --- | --- |
| `21`、`22`、`23` | 31 个地标、19 个教学科研与餐饮模型、181 个居住与配套模型。编号是定位键，部分模型另有 `part_of` 表示所属组团。 |
| `24`、`41`、`42`、`43` | 重复的窗、幕墙、设备和阳台。很多细部由其他对象实例化，单独追加楼体不会自动带上这些细部。 |
| `25`、`26` | 图书馆局部室内。公开版保留了展架，移除了历史照片和印刷图面。 |
| `36` | 花田、栈道和花株原型。`株型` 和 `株向` 为点域向量属性，阵风由几何节点驱动。 |
| `62` | 三个校门与药学院的 16 个校名汉字和四枚校徽。每个物体的 `site`、`source` 和 `artboard` 属性分别记录所在位置的模型编号、图稿来源和画板序号。 |
| `90`、`91`、`92`、`94` | 分别是 Film、Prints、Survey 和学院写真机位。编辑某一台相机不会改变其他机位的构图。 |
| `99` | 可复用的几何节点原型。编辑一个原型会改变引用它的所有实例。 |

原始网格合计约 1027 万三角面，统计时没有展开实例。建议保留实例，在需要导出单个资产时再按需转换。不要一次性把整座校园的实例转成独立网格。

**八角亭**的八个屋脊和八个谷点决定折板起伏。檐口向内折返，沿每个立面的承托线落到圈梁，形成有厚度的封闭屋顶。走廊留在窗墙和外柱之间。[独立示例](../scripts/pavilion_roof.py)用标准 Python 即可运行，`folded_roof()` 返回局部坐标和带材质名的三角面。执行 `python3 scripts/pavilion_roof.py` 可检查每条边是否恰好由两个反向面共享。

## 校名与校徽

切换到 `02 · Prints`，第 19 帧看南门校名，第 20 帧看雕塑上的校徽。要查看门碑与校门的关系，可以回到第 17 帧。化工学院的校徽位于 `QHU_033`，可在 `01 · Film` 第 430 帧看到。[图集](gallery.md)列出了全部配图的机位。

如需导出不带校名题字与校徽的版本，在大纲的筛选菜单里显示「在视图中禁用」和「在渲染中禁用」两列，关闭集合 `62 · 校名与校徽` 的显示器与相机图标。四套场景共用这个集合。只关闭眼睛图标会影响视口，最终渲染仍可能显示标识。普通楼名与指路文字在集合 `61`、`54` 中单独管理。

## 从命令行渲染

下载仓库及发布附件，将 `QHU-Campus.blend` 放在与本文件夹的上级 `README.md` 相同的目录里。在仓库根目录运行。以下命令中的 `blender` 指 Blender 可执行程序，macOS 上通常为 `/Applications/Blender.app/Contents/MacOS/Blender`。

```sh
blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- \
  --scene Faculties --frames 5 6 8 11 --width 1440 --samples 54 --jpg

blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- \
  --scene Film --frames 22 623 766 1243 --width 1440 --samples 54 --jpg

blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- \
  --scene Survey --frames 26 126 145 158 --width 960 --out renders/survey
```

默认输出 PNG，加 `--jpg` 输出 JPEG。文件名包含场景和帧号，已有文件不会被覆盖。默认用 CPU，可按本机设备选择 `--device METAL`、`OPTIX`、`CUDA`、`HIP` 或 `ONEAPI`。本版实测了 CPU 和 Metal。发布包里没有音乐、字幕或影片后期调色。

## 生成独立花株

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/rapeseed.py -- --level 1 --variant 5 --out plant.blend
```

`--level` 可选 0 至 3，从特写到远景逐渐简化。`--variant` 可选 0 至 99，决定植株姿态。脚本仅在后台空场景运行，生成一个可编辑网格。用「文件 → 追加」进入 `plant.blend → Object`，选择生成的花株即可带入其他场景。

## 校验下载

```sh
shasum -a 256 -c SHA256SUMS
blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/verify.py
```

第一条命令核对模型指纹。第二条检查四套机位、13 个学院、模型编号、八处校名与校徽、水塔轮廓与窗户归属、花田实例数及 [31 张内嵌图的指纹](textures.json)。校验脚本面向原版文件。另存、改材质或增减对象之后，校验结果可能改变。
