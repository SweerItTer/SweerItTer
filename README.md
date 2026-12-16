# SweerItTer

我是 MouJ。平时用 C 和 C++ 折腾嵌入式 Linux，最近在用 Rust 手写一个 grep。

[![点击打开掌机](./docs/assets/console.svg)](https://sweeritter.github.io/console/)

[打开掌机](https://sweeritter.github.io/console/)　<sub>四向移动，中心确认。长按中心可切换明暗。</sub>

<details>
<summary><strong>Projects</strong>　<sub>在这里展开目录</sub></summary>

<details>
<summary>EdgeVision　RK356x 上的采集、推理和显示</summary>

## EdgeVision

在板子上把摄像头、推理、录像和 HDMI 显示接起来。录像中途拔掉显示器，再插上，显示这一路可以单独恢复。

4K、30 fps 下测了 28 次，从镜头到屏幕，最快 80 ms，最慢 170 ms。

| 延迟 (ms) | 80 | 90 | 160 | 170 |
| --- | ---: | ---: | ---: | ---: |
| 次数 | 18 | 3 | 3 | 4 |

[Open GitHub](https://github.com/SweerItTer/EdgeVision-app)

[Test log　测试记录](https://github.com/SweerItTer/EdgeVision-app#当前性能指标)

</details>

<details>
<summary>utilsCore　一帧图像从采集到显示的底层库</summary>

## utilsCore

我把采集、格式转换、编码和显示拆成几个能单独用的模块，用 `DMA-BUF` 传递图像。

同一帧交给显示和编码两边用，谁还在读、什么时候才能交还给相机，这些事都得说清楚。

[Open GitHub](https://github.com/SweerItTer/utilsCore)

</details>

<details>
<summary>IMX415　泰山派摄像头移植笔记和配套文件</summary>

## IMX415

给泰山派接 IMX415 时用到的相机驱动、设备树和 IQ 文件。

把移植时要一起对照的三个文件留在一处。碰上相同的板子和传感器，可以从这里开始看。

[Open GitHub](https://github.com/SweerItTer/imx415_about)

</details>

<details>
<summary>MVS　在 Qt 窗口里看工业相机的实时画面</summary>

## MVS_Subdevelop

把不同厂商的工业相机接到同一套界面里，找设备、调采集参数、实时预览。

这是我写上位机时做的东西。后来我顺着窗口里的那幅画面，一路往采集和显示的底层摸。

[Open GitHub](https://github.com/SweerItTer/MVS_Subdevelop)

</details>

<details>
<summary>grep　手写一个 grep，拿它学 Rust</summary>

## rust-grep-demo

给第一个命中的词加上颜色，后面几个词的下标就全偏了。

我给字符串插入了颜色控制码，却还拿原来的下标改下一处。把匹配区间排好序，**倒过来改**，前面的下标就不用跟着变了。

[Open GitHub](https://github.com/SweerItTer/rust-grep-demo)

</details>

<details>
<summary>RustNFS　给 Windows 重写一个 NFS 工具</summary>

## RustNFS

原来用的 NFS 工具年头太久，已经没人维护了。索性试着用 Rust 写一个，方便开发板挂载 Windows 上的目录。

折腾过配置校验，也改过端口冲突时的处理。

</details>

<details>
<summary>Archive　追番、下载器、上位机和光标拖尾</summary>

## 旧硬盘

追番、下载器、上位机和光标拖尾。

[Bilibili to Bangumi　把 B 站追番列表迁到 Bangumi](https://github.com/SweerItTer/Bilibili2Bangumi)

[OxideTerm #915　我给终端提的光标拖尾建议](https://github.com/AnalyseDeCircuit/oxideterm/issues/915)

[FaceRecognition　用 Qt 做的人脸识别上位机](https://github.com/SweerItTer/facerecognition)

[Anime Downloader　Rust 命令行下载器，支持合并音视频、保存字幕和弹幕](https://github.com/SweerItTer/BilibiliAnimeDownloader)

</details>

<details>
<summary>Lamp　灯泡</summary>

## 灯泡

> 你那儿还有灯泡吗？我摊上这只又烧了。
>
> —— 西街馄饨摊

包里倒是有一只。本来打算今晚把自家楼道的灯换了。

- 拐去西街
- 回家，换上楼道的灯泡

<details>
<summary>West street　拐去西街</summary>

![西街的馄饨摊亮起了灯。](./docs/assets/west.svg)

收摊后，你帮摊主把车推回院子。摸黑上了半层楼，脚下的台阶忽然亮了。

楼下，摊主一手扶着车把，一手举着手电。

“你上去吧。等你家灯亮了我再走。”

</details>

<details>
<summary>Go home　回家，换上楼道的灯泡</summary>

![馄饨车停在亮着灯的楼道口。](./docs/assets/home.svg)

快到十一点，楼道里飘进来一股葱花味。

你探头往下看，摊主正往门口支折叠桌。

“西街太黑，借你们这盏灯用一晚。还是不放香菜？”

</details>

<details>
<summary>Notes　创作手记</summary>

## 创作手记

一直很羡慕九十年代在 BB 机上搓游戏的那群大佬，先在 README 里过把瘾。

我还在做一个文字沙盒 Dual World Sandbox。希望过了很久，街坊们还记得你把灯泡装在了哪儿。

</details>

</details>

</details>

我喜欢在一帧画面上较劲。从摄像头一路追到屏幕，能省掉一次内存拷贝，我就觉得这工夫没白花。

AI 写完一段代码的工夫，可能还不够我把它读一遍。活儿交了，提交记录里是我的名字。偶尔也会有点不甘心，我最想弄懂的那部分，反倒没来得及看。
