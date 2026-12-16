# SweerItTer

I&#x27;m MouJ. I work on embedded Linux in C and C++. Lately I&#x27;ve been writing grep from scratch to learn Rust.

[![Play the console](./docs/assets/console-en.svg)](https://sweeritter.github.io/console/?lang=en)

[Play](https://sweeritter.github.io/console/?lang=en) · [中文](./README.md)　<sub>Use the rim to move and the center to select. Notes and language are on the bottom row.</sub>

<details>
<summary><strong>Projects</strong>　<sub>Browse projects here</sub></summary>

<details>
<summary>EdgeVision　Capture, inference and display on RK356x</summary>

## EdgeVision

On one board I wired up camera capture, inference, recording and HDMI output. Unplug the monitor while recording, then plug it back in. Only the display needs to restart.

I timed 28 runs at 4K, 30 fps. Camera-to-screen latency ranged from 80 to 170 ms.

| Delay (ms) | 80 | 90 | 160 | 170 |
| --- | ---: | ---: | ---: | ---: |
| Runs | 18 | 3 | 3 | 4 |

[Open GitHub](https://github.com/SweerItTer/EdgeVision-app)

[Test log　Latency measurements](https://github.com/SweerItTer/EdgeVision-app#当前性能指标)

</details>

<details>
<summary>utilsCore　A library for getting frames from capture to display</summary>

## utilsCore

Capture, format conversion, encoding and display are separate modules. I pass frames between them using `DMA-BUF`.

The display and the encoder can both be reading the same frame. I need to know when each one is done before I give the buffer back to the camera.

[Open GitHub](https://github.com/SweerItTer/utilsCore)

</details>

<details>
<summary>IMX415　Camera porting notes and files for the Taishan Pi</summary>

## IMX415

The camera driver, device tree and IQ file I used to bring up an IMX415 on the Taishan Pi.

I kept the three files together because I had to keep checking them against each other. If you have the same board and sensor, start here.

[Open GitHub](https://github.com/SweerItTer/imx415_about)

</details>

<details>
<summary>MVS　Live industrial camera feeds in Qt</summary>

## MVS_Subdevelop

One interface for cameras from different vendors. Find a device, adjust capture settings and preview its feed.

I started with the desktop app. Then I followed the picture in that window all the way back to the capture and display code.

[Open GitHub](https://github.com/SweerItTer/MVS_Subdevelop)

</details>

<details>
<summary>grep　Learning Rust by writing grep</summary>

## rust-grep-demo

As soon as I highlighted the first match, all the offsets after it were wrong.

I had inserted color codes into the string, then kept using the original offsets. Sorting the matches and editing **from the end** left the earlier offsets intact.

[Open GitHub](https://github.com/SweerItTer/rust-grep-demo)

</details>

<details>
<summary>RustNFS　Writing an NFS tool for Windows in Rust</summary>

## RustNFS

The NFS tool I used was old and unmaintained. I tried writing my own in Rust so I could mount a Windows directory on a development board.

I also worked on config validation and handling port conflicts.

</details>

<details>
<summary>Archive　Watchlists, downloads, a desktop app and cursor trails</summary>

## The old drive

Watchlists, a downloader, a camera app and a cursor trail.

[Bilibili to Bangumi　Move a Bilibili watchlist to Bangumi.](https://github.com/SweerItTer/Bilibili2Bangumi)

[OxideTerm #915　My suggestion for a terminal cursor trail.](https://github.com/AnalyseDeCircuit/oxideterm/issues/915)

[FaceRecognition　A Qt desktop app for face recognition.](https://github.com/SweerItTer/facerecognition)

[Anime Downloader　A Rust CLI that merges audio and video and saves subtitles and on-screen comments.](https://github.com/SweerItTer/BilibiliAnimeDownloader)

</details>

<details>
<summary>Lamp　A story with two endings</summary>

## The light bulb

> Got a spare bulb? The one at my stall blew again.
>
> — The wonton stall on West Street

There's one in my bag. I was going to put it in the stairwell at home tonight.

- Take a detour to West Street
- Go home and change the bulb in the stairwell

<details>
<summary>West street　Take a detour to West Street</summary>

![The lights come on at the wonton stall on West Street.](./docs/assets/west.svg)

After closing time, you help the vendor push the cart back into the courtyard. Halfway up the dark stairs, the steps light up.

Downstairs, the vendor has one hand on the cart and a flashlight in the other.

“Go on up. I'll wait till I see your light.”

</details>

<details>
<summary>Go home　Change the bulb in the stairwell</summary>

![The wonton cart by the brightly lit stairwell.](./docs/assets/home.svg)

It's nearly eleven. The smell of chopped scallions drifts up the stairs.

You lean out. The vendor is setting up a folding table at the entrance.

“Too dark on West Street. Mind if I borrow your light tonight? No cilantro, right?”

</details>

<details>
<summary>Notes　Author&#x27;s notes</summary>

## Notes

I've always admired the people who made games on pagers back in the '90s. I wanted to try something like that in a README.

I'm also working on a text sandbox, Dual World Sandbox. Years from now, I want the neighbors to remember where you put that light bulb.

</details>

</details>

</details>

I like chasing a frame all the way from the camera to the screen. If I can cut out one memory copy along the way, it was worth the trouble.

AI can finish a piece of code before I've even read it through. The work ships with my name on the commit. What still bothers me is that the part I most wanted to understand is often the part I never got time to look at.
