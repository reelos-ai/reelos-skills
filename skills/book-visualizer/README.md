# 拆书成图 Book Visualizer

把一本书、一篇长文或一场演讲，提炼成一条主线，再做成“一条道理一张图、一段话、一句金句”的网页和长图。

![示例：一条道理一张大图，两张小图，配一段话和一句金句](assets/readme-sample.png)

## 你会得到什么

| 成品 | 用途 |
| --- | --- |
| `名字.html` | 图文网页，字体已内嵌，单个文件可以直接发给别人 |
| `名字-poster.svg` 和 `.png` | 可转发的长图 |
| `名字-svg/` | 每条道理一张 SVG，可在 Figma、Illustrator 里改 |

## 怎么用

一句话就够：

```text
拆这本书：【文件路径】，给【谁】看。
```

想先把关：

```text
拆这本书：【文件路径】。先给我主线、标题的三个备选，和每步打算画什么，我确认后再画。
```

只要一张图：

```text
用线网风格画一张图，说明【一句道理】。
```

支持 epub、有文字层的 pdf、html 和 md。更多说法见 [`references/prompts.md`](references/prompts.md)。

## 需要什么

- Python 3、Node.js、Chrome（装在别处时，用环境变量 `CHROME` 指定路径）
- 第一次运行要联网一次，会把字体工具装进 `~/.cache/book-visualizer/`

先试一下能不能跑：

```bash
bash scripts/make.sh examples/agent_ambition.py /tmp/book-visualizer-demo
```

最后一行出现 `PASS` 就好了。

## 它怎么保证质量

- 每次构建都会在电脑、平板、手机三种宽度下检查：漏画、重图、字太小、文字相碰、出界、被线压住。
- 自动检查只能说明没画坏，好不好懂还要看截图，这一步写在流程里。
- 交付时会说明哪些是推断、舍掉了什么、哪些数字没在书外核实。

## 使用时请注意

- 内容文件（`.py`）是程序，构建时会直接运行。别人发来的，先看过再构建。
- 请只拆你有权使用的材料。成品用自己的话写，不要整段搬原文；公开发布前，自己再判断一次版权。
- 金句是提炼，不是作者原话，页脚会注明。
- `assets/fonts/` 里的三个字体用 SIL Open Font License 1.1，全文见 [`LICENSE.txt`](assets/fonts/LICENSE.txt)。
