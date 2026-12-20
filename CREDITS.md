# 来源与制作说明

[返回首页](README.md)　·　[许可范围](LICENSE.md)　·　[内嵌贴图清单](docs/textures.json)

**Wtrwx · QHU Campus 3D** 是个人制作的青海大学主校区三维重建。项目使用 Blender 和 Python 建模，制作过程中使用了 Codex 等工具辅助编写几何生成、场景装配与检查脚本。仓库配图均为公开版场景渲染。

## 取景与重建

- 校园布局、道路与建筑关系参考[青海大学校园 GIS](https://gis.qhu.edu.cn/)。外观参考校方发布的院系照片和[校园全景导览](https://www.720yun.com/t/79vktbdm0f9)。地理坐标原点、原始轮廓字段、地图瓦片、下载图集、现场照片和全景切片未随模型分发。
- [八角亭](https://www.720yun.com/t/79vktbdm0f9?scene_id=77377861)的折板、外柱、窗框和暖水瓶，以及[花田](https://www.720yun.com/t/79vktbdm0f9?scene_id=127129168)的栈道、田埂和花序均为生成的几何。朝向、尺寸、台阶和植被密度根据可见资料估计。
- 普通楼名、院系全称和指路牌等用[思源宋体](https://github.com/adobe-fonts/source-han-serif)排字并转为网格。未打包字库、其他机构图形、照片展板、门牌实景照片、配乐或影片。4K 院名版采用同款字体单独排版。Source Han Serif CN Bold © 2017–2024 Adobe，见 [SIL Open Font License 1.1](LICENSES/OFL-1.1.txt)。
- 机位与制作流程曾参考 [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) 的介绍。场景、机位和路径按本项目重新制作。

## 东田径场水塔

[东田径场航拍](https://www.720yun.com/t/79vktbdm0f9?scene_id=130190969)可见水塔在篮球场与看台旁的位置。[油菜花田航拍](https://www.720yun.com/t/79vktbdm0f9?scene_id=130190971)和[祥云楼街景](https://www.720yun.com/t/79vktbdm0f9?scene_id=77377857)用于核对窄筒身、上部水箱、顶圈护栏和檐下小孔。筒壁接缝由几何生成，表面色差和水痕由程序材质生成。

模型按照片比例估算。塔脚受树木遮挡，高度、检修梯、顶部小构件和通风孔的尺寸与数量均有推定。图集中「东田径场水塔」为描述性名称，供查找模型使用。

## 学院建筑

- 学院名称和范围参考[青海大学本科招生网](https://zsw.qhu.edu.cn/xyzy/index.htm)。按楼组取景，13 个学院对应 11 张主图。共用画面用于介绍建筑，不能据此确定院系的实际办公位置。
- [药学院](https://pharm.qhu.edu.cn/xygk/xyjj.htm)按入口实景照片制作蓝玻璃竖肋、悬挑折板、院名墙和门卫室。后方实验楼、退台进深、道路坡度和花坡按照可见比例估算。
- [智行楼](https://www.720yun.com/t/79vktbdm0f9?scene_id=127129140)的三排蓝窗、透空屋顶框架、四柱门廊和台阶参照东立面全景。西侧[基础工业训练中心](https://www.720yun.com/t/79vktbdm0f9?scene_id=77377908)按庭院视角重建，门窗间距、建筑进深和铺地范围为估计。
- [雨化楼全景](https://www.720yun.com/t/79vktbdm0f9?scene_id=77377873)用于判断五层主体及窗列。全景与[生态环境工程学院网站](https://stxy.qhu.edu.cn/xygk/xyjj.htm)所示入口饰面有差异，本版按学院网站照片制作浅色分缝墙面、深色墙脚和右侧竖牌。
- 每个学院机位单独调整日照。原始参考照片、地图数据和字体文件均未收入发布附件。

## 校名与校徽

自 v1.1.0 起采用青海大学官网[青大标识](https://www.qhu.edu.cn/xxgk/qdbz/index.htm)页面所列「青海大学标识.rar」中的《青海大学校标识.ai》。本次建模所用文件与校方下载包中的 AI 文件逐字节一致。原图稿 SHA-256 为 `4a2ace1185bda6dd7808ef2970a8064d575067178803f6eea487a02381c25426`。

| 模型位置 | 图稿与处理 | 查看机位 |
| --- | --- | --- |
| 南门、北门、东门 | 第二画板的中文题字。保留各字轮廓和相对字高，按各处碑面调整间距、朝向和金属厚度。 | Prints 19、Film 101、Film 112 |
| 智慧大厦前雕塑、化工学院南立面 | 第一画板的校徽。中英文、圆环、水纹与日轮共用图稿中心和比例，做成白底蓝红浮雕。 | Prints 20、Film 430 |
| 药学院院名墙 | 前四字复用第二画板的校名轮廓，调整间距和厚度。后三字以思源宋体转为网格。 | 学院写真 11、14 |
| 智行楼与雨化楼 | 第一画板的字环、日轮与水纹按现场的金属效果制作单色浮雕。 | 学院写真 12、13 |

三维安装方式、表面反光和环境光照由本项目制作。学校图形仅用于呈现校园场景，模型中只包含安装后的网格，未附 AI 文件或原始标识包。校名题字与校徽在模型和配图中均不适用本项目的 CC BY 4.0 或 MIT 许可。使用学校标识请参照校方资料并自行确认适用条件。本项目由个人制作，不代表校方。

## 地形与植被

地面和远山参考 [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)，经过局部整平和网格简化。地形数据各自的归属见 [Tilezen 的来源说明](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。

> SRTM and GMTED2010 terrain data courtesy of the U.S. Geological Survey. Global ETOPO1 terrain data courtesy of the U.S. National Oceanic and Atmospheric Administration.

远处树群的分布参考 Sentinel-2 L2A 和 [ESA WorldCover](https://esa-worldcover.org/en/data-access)。公开场景使用程序材质为山坡着色，未内嵌卫星底图或原始分类栅格。

> Contains modified Copernicus Sentinel data 2025. © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium.

Zanaga, D. et al. (2022). [ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 材质与环境光

下列 [Poly Haven 资产使用 CC0](https://polyhaven.com/license)。本版只内嵌实际引用的 31 个图像文件，包括一张 4K 环境贴图。逐文件的 SHA-256 见[清单](docs/textures.json)。

| 用途 | 来源 |
| --- | --- |
| 天空和环境光 | [Kloofendal 48d Partly Cloudy Pure Sky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) |
| 路面与场地 | [Asphalt 02](https://polyhaven.com/a/asphalt_02)、[Concrete Pavement 03](https://polyhaven.com/a/concrete_pavement_03)、[Concrete Tiles 02](https://polyhaven.com/a/concrete_tiles_02)、[Granite Tile 02](https://polyhaven.com/a/granite_tile_02)、[Gravel Concrete 02](https://polyhaven.com/a/gravel_concrete_02)、[Rubberized Track](https://polyhaven.com/a/rubberized_track) |
| 建筑、地面和山坡 | [Brick Wall 07](https://polyhaven.com/a/brick_wall_07)、[Grass Ground](https://polyhaven.com/a/grass_ground)、[Leafy Grass](https://polyhaven.com/a/leafy_grass)、[Aerial Grass Rock](https://polyhaven.com/a/aerial_grass_rock) |
| 枝叶和树皮 | [Bark Willow 02](https://polyhaven.com/a/bark_willow_02)、[Fir Tree 01](https://polyhaven.com/a/fir_tree_01)、[Island Tree 01](https://polyhaven.com/a/island_tree_01)、[Shrub 02](https://polyhaven.com/a/shrub_02) |
