<h1 align="center">你好，我是 SweerItTer</h1>

<p align="center">嵌入式视觉 · 图像处理 · 多线程调度 · 系统优化</p>

<p align="center">
  <code>C++</code> <code>Rust</code> <code>Python</code> <code>Qt</code> <code>Linux</code> <code>WSL2</code>
</p>

## 最近在折腾

- **[BilibiliAnimeDownloader](https://github.com/SweerItTer/BilibiliAnimeDownloader)**　用 Rust 重写了 [PyQt 版](https://github.com/SweerItTer/BilibiliAnimeDownloader/tree/v1.0)，把搜索、下载和音视频合并抽成了 `bili_core`。[Linux CLI](https://github.com/SweerItTer/BilibiliAnimeDownloader/releases/tag/v2.0.0-alpha.6) 已发布 Alpha 版，[Windows 桌面端](https://github.com/SweerItTer/BilibiliAnimeDownloader/tree/main/gui) 正在用 egui 开发。
- **[rust-grep-demo](https://github.com/SweerItTer/rust-grep-demo)**　拿 `grep` 练 Rust。用 Rayon 并行搜文件，给命中的词上色时[复用匹配位置](https://github.com/SweerItTer/rust-grep-demo/blob/9f4d4dc7652ca64b98272db0f1e6fc96e82e196b/src/grep.rs#L178-L195)，同一行只搜一遍。
- **游戏企划**　在做前期调研，拆解小说和游戏里的人物关系与剧情。用[自己写的 Skill](https://github.com/SweerItTer/claude-config/tree/main/skills/research-cultural-works) 整理资料。

## 嵌入式视觉

**[EdgeVision](https://github.com/SweerItTer/EdgeVision-app)**　跑在 RK356x 上的低延迟视频处理系统。支持 4K 采集与显示、目标检测、拍照、录像和 HDMI 热插拔。

**[utilsCore](https://github.com/SweerItTer/utilsCore)**　EdgeVision 的 C++ 底层库。用 DMA-BUF 共享图像缓冲区，串起 V4L2 采集、RGA 图像处理、DRM 显示和 MPP 编码。

[RGA 示例](https://github.com/SweerItTer/utilsCore/blob/main/examples/rga_dmabuf_demo.cpp) · [线程池](https://github.com/SweerItTer/utilsCore/blob/main/examples/threadpool_scale_demo.cpp) · [视觉管线](https://github.com/SweerItTer/EdgeVision-app/blob/master/src/pipeline/visionPipeline.cpp) · [显示管理](https://github.com/SweerItTer/EdgeVision-app/blob/master/src/pipeline/displayManager.cpp)

<details>
<summary>早期项目 · 相机驱动、Qt 与图像识别</summary>

- [Qt_with_v4l2](https://github.com/SweerItTer/Qt_with_v4l2)　用 Qt 预览 V4L2 采集的画面。
- [MVS_Subdevelop](https://github.com/SweerItTer/MVS_Subdevelop)　工业相机实时预览和参数调节。
- [FaceRecognition](https://github.com/SweerItTer/facerecognition)　用 Qt、YOLOv8 和 FaceNet 做的人脸识别上位机。
- [imx415_about](https://github.com/SweerItTer/imx415_about)　在 RK3566 上移植 IMX415 的记录。

</details>

## 自己用的小工具

| 项目 | 用来干什么 |
| --- | --- |
| [RustNFS](https://github.com/SweerItTer/rustnfs) | 把 Windows 目录共享给 Linux 开发板。另有 [WSL 挂载笔记](https://sweeritter.github.io/article.html?id=wsl_nfs_board_mount_summary)。 |
| [Bilibili2Bangumi](https://github.com/SweerItTer/Bilibili2Bangumi) | 把 B 站的追番列表同步到 Bangumi，省得一部一部手动加。 |
| [claude-config](https://github.com/SweerItTer/claude-config) | 一键迁移 Claude Code 配置、规则和 Skills。 |

---

[个人博客](https://sweeritter.github.io/blog.html) · [全部仓库](https://github.com/SweerItTer?tab=repositories) · 欢迎交流，一起踩坑。
