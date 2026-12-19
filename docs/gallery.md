# 青大之夏 · 渲染图集

[首页](../README.md)　·　[下载全部 17 张 JPG](https://github.com/Wtrwx/QHU-Campus-3D/releases/download/v1.1.0/QHU-Campus-Gallery.zip)　·　[使用手册](guide.md)

全部图像由 v1.1.0 发布模型直接渲染。点下表的取景位置查看大图，或在 Blender 中切换到对应场景，输入帧号后按 F12。仓库和压缩包内的图片分辨率相同。

![从南门广场向校内看，双塔与桁架完整入画](images/gate.jpg)

| 机械工程学院 · 智行楼 | 生态环境工程学院 · 雨化楼 |
| --- | --- |
| ![智行楼与楼前的行道树](images/mechanical.jpg) | ![高处看雨化楼及校园北侧的山地](images/ecology.jpg) |
| **卫星中心 · Survey 145** | **木栈道 · Film 766** |
| ![卫星中心白色球顶与接收站入口](images/station.jpg) | ![栈道在金黄的花田里转弯](images/field.jpg) |

## 机位与原图

| 取景位置 | 场景 | 帧号 | 像素 |
| --- | --- | ---: | ---: |
| [南门双塔与桁架](images/south.jpg) | Prints | 17 | 1920 × 1080 |
| [南门红石上的金属校名](images/inscription.jpg) | Prints | 19 | 1920 × 1080 |
| [智慧大厦前雕塑上的校徽](images/emblem.jpg) | Prints | 20 | 1920 × 1080 |
| [从广场看南门](images/gate.jpg) | Film | 22 | 1600 × 900 |
| [北门门碑与门房](images/north.jpg) | Film | 101 | 1600 × 900 |
| [东门石墙](images/east.jpg) | Film | 112 | 1600 × 900 |
| [智慧大厦与草坪上的雕塑](images/sculpture.jpg) | Film | 394 | 1600 × 900 |
| [化工学院南侧立面](images/chemistry.jpg) | Film | 430 | 1600 × 900 |
| [机械工程学院 · 智行楼](images/mechanical.jpg) | Film | 131 | 1600 × 900 |
| [生态环境工程学院 · 雨化楼](images/ecology.jpg) | Film | 152 | 1600 × 900 |
| [图书馆与长廊](images/library.jpg) | Survey | 26 | 1344 × 756 |
| [八角亭与暖水瓶](images/pavilion.jpg) | Film | 623 | 1600 × 900 |
| [一枝油菜花](images/flower.jpg) | Film | 726 | 1600 × 900 |
| [花田中的木栈道](images/field.jpg) | Film | 766 | 1600 × 900 |
| [卫星中心](images/station.jpg) | Survey | 145 | 1344 × 756 |
| [科技园玻璃连廊](images/skywalk.jpg) | Prints | 18 | 1920 × 1080 |
| [两座田径场之间的花田](images/campus.jpg) | Film | 1243 | 1600 × 900 |

## 用命令行复现

在仓库根目录放好 `QHU-Campus.blend` 后运行以下命令。示例使用 Apple Metal，纯 CPU 渲染时去掉 `--device METAL`。设备与降噪实现不同，像素可能略有差异。

```sh
blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- --scene Prints \
  --frames 17 18 19 20 --width 1920 --samples 96 --device METAL --jpg

blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- --scene Film \
  --frames 22 101 112 131 152 394 430 623 726 766 1243 \
  --width 1600 --samples 72 --device METAL --jpg

blender -b --factory-startup --disable-autoexec QHU-Campus.blend \
  --python-exit-code 1 -P scripts/render.py -- --scene Survey \
  --frames 26 145 --width 1344 --samples 72 --device METAL --jpg
```

图片中原创部分适用 [CC BY 4.0](../LICENSE.md)。青海大学校名题字和校徽另见[标识来源](../CREDITS.md#校名与校徽)。
