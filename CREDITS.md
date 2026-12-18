# 来源与制作说明

[返回首页](README.md)　·　[许可范围](LICENSE.md)　·　[内嵌贴图清单](docs/textures.json)

**Wtrwx · QHU Campus 3D** 是个人制作的青海大学主校区三维重建。项目使用 Blender 和 Python 建模，制作过程中使用了 Codex 等工具辅助编写几何生成、场景装配与检查脚本。仓库配图均为公开版场景渲染。

## 取景与重建

- 校园布局、道路与建筑关系参考[青海大学校园 GIS](https://gis.qhu.edu.cn/)。外观参考校方发布的院系照片和[校园全景导览](https://www.720yun.com/t/79vktbdm0f9)。地理坐标原点、原始轮廓字段、地图瓦片、下载图集、现场照片和全景切片未随模型分发。
- [八角亭](https://www.720yun.com/t/79vktbdm0f9?scene_id=77377861)的折板、外柱、窗框和暖水瓶，以及[花田](https://www.720yun.com/t/79vktbdm0f9?scene_id=127129168)的栈道、田埂和花序均为生成的几何。朝向、尺寸、台阶和植被密度根据可见资料估计。
- 校徽、机构图形、原题字、照片展板、门牌实景图面、配乐与影片均未发布。公开版用[思源宋体](https://github.com/adobe-fonts/source-han-serif)重新排字并转成几何，未打包字库。Source Han Serif CN Bold © 2017–2022 Adobe，见 [SIL Open Font License 1.1](LICENSES/OFL-1.1.txt)。
- 机位与制作流程曾参考 [Edinburgh Through the Lens](https://github.com/w1379/Edinburgh-Through-the-Lens) 的介绍。场景、机位和路径按本项目重新制作。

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
