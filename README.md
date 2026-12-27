# 人间 · 二十四节气

**[在线观看《人间》](https://mangooding.github.io/RENJIAN/)　·　[三界连映](https://mangooding.github.io/RENJIAN/#cycle)　·　[人间守岁录](https://mangooding.github.io/RENJIAN/registry/)**

[下载 1080p 原片](https://github.com/mangooding/RENJIAN/releases/download/v1.0.0/RENJIAN_HD.mp4)　·　[下载 4K 原片](https://github.com/mangooding/RENJIAN/releases/download/v1.0.0/RENJIAN_4K.mp4)

90 秒　·　28 镜　·　2,160 帧　·　24 fps　·　SDR BT.709　·　48 kHz 立体声

> 一粒谷，要走多远？

![白露，挑着新谷回村](art/16.png)

一滴雨落在掌心，挨着一粒稻种。春分，孩子把纸鸢放上天。清明，一家人提着食篮去看故人。到了冬至，那孩子又站在窗前，举着一盏灯，等河上的船靠岸。

年夜饭时，一家人坐齐了。镜头转到另一张桌子上，那里也摆着一碗饭。

## 人间守岁录

**[翻阅二十四张神卡](https://mangooding.github.io/RENJIAN/registry/)　·　[四季总图](registry/registry.jpg)　·　[单张卡面](registry/cards/)　·　[无字肖像](registry/plates/)**

春分，鲁班替孩子修一只木燕。清明，城隍替故人补上小名。大寒，灶王爷从架上取下那只旧碗。二十四位守岁人依次照看正片第 02 至 25 镜。人物取意于神话和民俗，节气配神、职司、信物与故事均为本片创作。

放映时点「神卡」可查看当前节气的人物，逐镜图录也有入口。卡册支持按季节筛选，按神名、别称、节气或信物搜索。用左右键或在卡面横滑换人，点击放大，可切换无字原画。本地打开卡图后右键或长按即可保存。「回看此镜」会停在对应节气的画面上。

[人物小传](registry/roll.js)、[信物纹章](registry/marks.js) 与 [ImageGen 原画提示词](registry/portraits.json) 随工程保存。每幅肖像都由内置 ImageGen 独立生成。用 Node.js、Playwright 和 Chrome 运行 `node registry/export.cjs` 可重新排印神卡与总图。观看无需安装这些工具。

## 三界连映

打开[人间放映室](https://mangooding.github.io/RENJIAN/)，点画面中央的播放键看《人间》。点「三界连映」可从《地府》开始看完三界，共 4 分 30 秒。播放器在每部结束后自动切换。下方的三个片名可以选片，顶部时钟计入前面影片的时长，视频进度条显示当前一部的进度。连映采用进入时所选的清晰度。直接打开连映链接时，浏览器可能需要点一次播放。

| 连映起点 | 片名 | 时长 | 线索 |
| --- | --- | --- | --- |
| 00:00 | [地府 · 十八层](https://mangooding.github.io/DIFU/) | 84 秒 | 瓦当下的一滴雨，落在掌心 |
| 01:24 | [人间 · 二十四节气](https://mangooding.github.io/RENJIAN/) | 90 秒 | 掌心里的一粒谷，盛进饭碗 |
| 02:54 | [天宫 · 三十三天](https://mangooding.github.io/TIANGONG/) | 96 秒 | 碗里的一炷香，升到天上 |

三部各有独立的 GitHub Pages 站点。网页播放使用适合拖动进度的 H.264 / AAC 版本，片尾的下载链接提供原片。离线观看请按 [output 说明](output/) 放好成片后打开 [index.html](index.html)。离线连映时，`RENJIAN`、`TIANGONG` 和 `DIFU` 目录应放在同一级，并保留各自的 `output` 和原版成片文件名。

## 看片与选镜

「逐镜图录」可看 28 张原画和对应的无字 4K 静帧。点「从此镜播放」可直接跳到所选画面。放映中按空格暂停或继续，左右方向键切镜，F 全屏，Esc 关闭图录或退出全屏。切换 1080p 与 4K 保留播放位置。

| 单片起点 | 镜号 | 章节 | 镜头 |
| --- | --- | --- | --- |
| 00:00 | 01 | 序 | 掌心 |
| 00:04.5 | 02–07 | 春耕 · 立春至谷雨 | 开田、檐雨、初雷、纸鸢、扫墓、浸种 |
| 00:22.5 | 08–13 | 夏耘 · 立夏至大暑 | 出芽、水车、插秧、长昼、萤火、骤雨 |
| 00:40.5 | 14–19 | 秋收 · 立秋至霜降 | 扬花、垂穗、归担、开镰、晒谷、风谷 |
| 00:58.5 | 20–25 | 冬藏 · 立冬至大寒 | 入仓、初雪、归舟、一盏、取米、开甑 |
| 01:16.5 | 26–28 | 尾声 | 团圆、一炷香、片名 |

画面左侧的小序号从立春开始，数到大寒为止。图录把序章和尾声也算在内，所以立春是第 02 镜。片中村落取意于江南山水，人物和故事为虚构。农事、风雪与团聚依剧情安排，各地物候和农时会有差异。

## 画与声

- [28 张原画](art/) 由内置 ImageGen 分镜生成，尺寸为 1672 × 941，附[完整提示词](art/prompts.md)。人物和建筑保留原画姿态，镜头、环境光、水纹、雨雪、飞花、流萤、米粒、热气和香烟在渲染时逐帧计算。
- [无字静帧](web/stills/) 取自各镜中点。原画先经 Lanczos 插值与细节增强，再于 3840 × 2160 合成光效、粒子和[透明字版](type/)。原画的细节精度低于 4K。高清版由 4K 母版缩小，共用同一条 AAC 音轨。
- 《一粒》由 Sound 为本片生成[原创器乐](audio/grain.wav)。[混音脚本](src/mix.py) 根据镜头时间合成水声、雷声、风声、扬谷、灶火等拟音，写出 [24 位立体声混音](audio/score.wav)。
- 影片沿用《天宫》的 Python 与 OpenGL 渲染框架，保留[原许可](LICENSE)。[时间表与运镜](src/edit.py)、[光影与转场](src/camera.frag)、[粒子](src/flight.vert)、[节气字版](src/typeplates.py) 和放映页为本片编排。

## 本地重建

观看无需安装依赖。重建需要 Python、OpenGL 3.3、FFmpeg 和 ffprobe。原画、噪声纹理、字版和混音已随工程保存，重建不需要调用生成模型。以下命令在本目录运行。

```powershell
python -m pip install --target .lib -r requirements.txt
python -B src/render.py proof --only 1 3 12 16 23 26 27 28
python -B src/render.py master
python -B src/finish.py
python -B src/finish.py --check
```

已有成片受保护。确需覆盖时，在对应命令加 `--replace`。渲染中断时可用 `python -B src/render.py master --resume` 复用同版镜头。素材或参数改变后请完整重建。修改镜头时长后请运行 `python -B src/edit.py` 更新播放器时间表，同步调整混音与片长校验。只改配音或音效时，可运行 `python -B src/mix.py` 后再运行 `python -B src/finish.py --rescore` 替换成片声音。重排字版需要华文中宋与 Times New Roman，运行 `python -B src/typeplates.py`。
