# Young 的工作手记 · 光色版

2026-12-24 重设计：纸白、墨色与赭红；大字标题和有序留白，首页左侧介绍、右侧电影胶片渐变工作台，接续三篇精选、文章索引、图版及联系。文章页保留相同版心和双语稳定路径。正文避免动效干扰。

- [第一篇参考](https://x.com/lwssfxhj/status/2135750501463663019)；[原始渐变片](https://x.com/guanmo_ai/status/2135587451095912524)；[第二篇参考](https://x.com/lwssfxhj/status/2133180949789876479)；[第三篇参考](https://x.com/0xjackkk/status/2135705301579899037)。
- 胶片组件由 `assets/film/film.css` 与 `assets/film/film.js` 实现，生成时内联并计算 CSP 哈希。十套配色与动态曲线、连映、自选连续运动、暂停、键盘控制、宽幅显示、跨刷新记忆、系统减少动态。浏览器按设备像素渲染，WebGL 不可用时改用可缩放矢量实现；所有运行资源在站内，不下载参考影片。
- 18 篇中英文稿均保留原意及正文链接，旧谷歌云笔记中英路径继续跳转合并文章，已有 QQ 联系方式与《追夜》播放器保留；公开助理邮箱待用户明确再次确认。
- 19 套新画板为手绘几何构图与纸面纹理的自包含 SVG，不依赖远程图片、字体或素材库。原有 960/1536 WebP 网址兼容；SVG 为默认显示与完整封面链接。
- 设计规范、来源与实际测试方法见 `scripts/design-review-20261224.md`；封面见 `scripts/print-edition-covers.md`。
- 公开路径由 `python scripts/sync_site.py` 从模板、内容和组件生成，提交前再运行 `python scripts/sync_site.py --check` 和 `node scripts/test_secure_runtime.mjs`。保持 noindex 和 CSP、匿名学校信息、不在公开仓库存入私人信息。

### Portrait in light
The opening uses the previously selected scarf illustration, rather than a new
face. The desktop copy-to-picture columns are 1:1.618034; the picture stage
uses the same golden rectangle, with the portrait centred at 61.8%. Narrow
screens recompose the image so the entire hairstyle and scarf stay legible.
The first 2.9 seconds assemble deterministic, colour-sampled particles along
curved paths, settling into the original illustration. A separate portrait
toggle and replay preserve the ten existing film studies; motion preferences,
pause, visibility and offscreen handling prevent unnecessary rendering. The
source is a metadata-free WebP at its native dimensions, served locally.

The portrait now loops: 2.9 seconds gather, 4.4 seconds settled, then 2.2 seconds dissolve. The colour-swatch row is omitted, retaining background transport and sequence.
