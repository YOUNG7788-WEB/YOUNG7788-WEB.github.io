# 网站访问恢复预案

## 域名打不开时

1. 直接打开[备用公开站](https://zhangyoung-notes.pages.dev/)。它与正式域名共用 Cloudflare Pages 生产部署，可以独立接收访问。测试过[首页](https://zhangyoung-notes.pages.dev/)、[旧文章和章节链接](https://zhangyoung-notes.pages.dev/posts/vps-review.html#section-14)以及页面图片。
2. 在个人简介或新的分享里使用备用地址。已有链接可以把网址里的 `zhangyoung.kz.ci` 换成 `zhangyoung-notes.pages.dev`，保留文章路径和章节锚点。
3. 到 [FreeDNS](https://freedns.my/)「我的域名」看账号是否仍持有该域名。仍持有时先检查是否需要免费续期，再查 [Cloudflare Pages](https://dash.cloudflare.com/) 项目的自定义域名状态。确认已经失去控制后，停用原地址的公开分享和推广。

2026 年 12 月 8 日，备用首页的大陆 HTTPS 探测成功数为电信 11/30、联通 6/26、移动 11/27。向大陆读者切换地址时，同时按下文恢复 GitHub Pages 旧网址，分别复测两个入口后再公布。 [17CE 检测报告](https://www.17ce.com/site/http/20261208_8ee91e10f30e11f18095f54397826e03%3A1.html)

## 确认失去原域名后

1. 在 Cloudflare 的 `zhangyoung-notes` 项目里解除已失去控制的 `zhangyoung.kz.ci` 和 `www.zhangyoung.kz.ci` 自定义域名绑定。只在仍有权限管理对应 DNS 区域时，清理失效的记录。保留 Pages 生产项目，备用网址随该项目提供。 [Cloudflare 自定义域名文档](https://developers.cloudflare.com/pages/configuration/custom-domains/#delete-a-custom-domain)
2. 在 [GitHub 仓库的 Pages 设置](https://github.com/YOUNG7788-WEB/YOUNG7788-WEB.github.io/settings/pages)移除 Custom domain 里的 `zhangyoung.kz.ci`，保留当前发布分支。部署完成后，用无痕窗口确认 [GitHub Pages 旧网址](https://young7788-web.github.io/)直接打开网站，再测试一篇旧文章。当前旧网址会跳转到正式域名，取消绑定后才可作为独立入口。 [GitHub 解除自定义域名文档](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site#removing-a-custom-domain)
3. 更新 `content.json` 中的 `site.origin` 和仍指向原域名的站内资料链接。Cloudflare Pages 可用时选 `https://zhangyoung-notes.pages.dev`，需要长期改用 GitHub Pages 时选 `https://young7788-web.github.io`。重新构建可以更新 RSS 文章地址和供搜索引擎使用的规范网址，RSS 的文章标识保持不变。

在仓库根目录运行以下 PowerShell 命令，再按 [发布步骤](README.md#发布到-cloudflare-pages)上传生产包。把源文件和生成页面一并提交到 GitHub，方便从另一端恢复。

```powershell
$env:PYTHONUTF8 = "1"
python scripts/sync_site.py
python scripts/build_cloudflare_pages.py
```

## 两个云端入口都打不开时

本地的 `zhangyoung-notes-public.zip` 包含已生成的首页、文章和图片。可上传到另一个支持静态文件的托管项目，也可以在本机先阅读。在 ZIP 所在目录执行以下命令，再打开 `http://127.0.0.1:8765/`。

```powershell
python -m zipfile -e zhangyoung-notes-public.zip website-recovery
python -m http.server 8765 --bind 127.0.0.1 --directory website-recovery
```

每次发布后保留对应的 ZIP，并重新打开备用首页和一篇文章。切换公开入口后，复核 HTTPS、首页、旧文章、图片、站内搜索和 RSS。如果面向大陆访客，分别从电信、联通和移动节点测试新入口。

原域名被其他人使用时，写着原域名的书签和外部链接仍需更新。重新绑定一个可控的地址后，再把新的入口发给读者。
