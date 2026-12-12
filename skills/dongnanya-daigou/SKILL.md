---
name: dongnanya-daigou
description: 东南亚代购：中国代购的选品、做视频、发 Facebook 广告整套流程。用户说选品、做广告视频、发布/排期 Facebook、推广时使用。
---
# 东南亚代购（你的店名）：选品 → 做视频 → 发布广告

## 定位（用户定的，必须遵守）
- 我们是**代购**，不是物流公司。视频突出：帮客人代购、量多同款直接对接厂家、自己的专属物流通道时效快、本地提货让买家放心、本地公司担保、接受预订。
- 只用主页「你的店名 Your Shop Name」(主页 ID：填你自己的) 发布，绝不用个人号。
- 中文 + 马来文双语；WhatsApp 你的WhatsApp号码；自提 你的提货地址。
- 不写到货日期；不编价格，没定价就写「私信报价」；运费说「货到中国仓后按实际重量和体积报价」。
- 不搬别人账号的视频或素材（侵权、会被下架）；只模仿爆款的结构和爆点。商品画面用 1688 厂家自己的商品视频。
- 成片画面和文案里**不准出现「淘宝」**（客人会自己去淘宝搜）。写「大马网友都在买的中国爆款」「中国爆款」。搜索调研时可以用淘宝做关键词。
- 用户不想被反复问：能做的直接做完，只在真正要拍板时用选项卡片问一次。

## 1. 选品
1. 找在马来西亚火的中国商品：Facebook 视频搜索（如「淘宝好物 马来西亚 爆款」「taobao malaysia viral」）、Mybest.com.my 的「大马网友票选淘宝爆款」之类榜单。
2. 排除：易碎品（镜子、玻璃、陶瓷）、尺码容易退的服装、名牌/仿牌。
3. 在 1688 搜同款（s.1688.com 搜索页加 `charset=utf8`）。打开商品页，看「近30天下游品质退款率」（要 0%–低）、好评人数；还要有主图视频（页面 HTML 里的 `cloud.video.taobao.com/...mp4`）。
4. 选 5 款，记下 offer id、退款率、视频地址。

## 2. 找爆款视频的爆点（代购类）
- Facebook 搜「淘宝代购 开箱 马来西亚」「中国代购 马来西亚」，按点赞、评论、播放挑 5 个。
- 打开视频，跳到几个时间点截图，记录开头钩子、字幕样式、结构和文案。
- 常见爆点：具体数字钩子、先戳痛点再给答案、黄底黑字大字幕、疑问句开场、开箱惊喜、前后反差、「错！」反转、买家聊天好评打消顾虑。

## 3. 做视频
- 工具：OpenMotion 的开源渲染引擎 HyperFrames（`npm i hyperframes gsap`，HTML+GSAP → MP4，1080x1920 竖版）。脚本在 `scripts/`：
  - `build.py`：通用样式和场景函数；`build_daigou.py`：5 支代购视频模板；`build_remake.py`：爆点模板（数字钩子、疑问、满仓、前后反差、反转）。
  - `make_products.py`：用 ffmpeg 把 1688 厂家视频裁成竖版，盖上我们的顶部标题和底栏（挡掉原字幕），再接一段结尾卡。
- 字体用 WenQuanYi Zen Hei + Noto Color Emoji（CSS 里写 @font-face local()）。
- 每支 15–18 秒，结尾卡统一写：接受预订、帮你代购、量多直接对接厂家、专属通道时效快、本地提货、WhatsApp。
- 渲染前用 `npx hyperframes snapshot --at ...` 拼成联系表检查画面，再 `npx hyperframes render`。
- 做好的视频先放到私有 artifact 预览页，**不发布**，等用户挑。

## 4. 发布和排期
- 素材下载：内置浏览器里用 fetch 拿 blob，再用 `<a download>` 存到 C:\Users\你的用户名\Downloads（会弹 Claude 应用的保存窗口，需要用户点一下），然后 device_stage_files 拿进容器。
- 成片用 device_commit_files 放到 C:\Users\你的用户名\Videos\，文件名带序号。
- 图片：在 Facebook 页面里用 JS 画到 canvas 生成 Blob，用 DataTransfer 塞进主页「照片/视频」的 input[type=file] 并触发 change，可以不打开文件窗口。
- 视频：太大，没法注入。用 Business Suite「创建帖子 ▾ → 批量上传 Reels」(business.facebook.com/latest/bulk_upload_composer)，请用户在文件窗口「文件名」框粘贴全部路径（`"路径1" "路径2" ...`）一次选完；描述和定时我来填。定时的时、分是 spinbutton，点中后用方向键调，改完用 JS 读 aria-valuenow 核对。描述框是 contenteditable，用 ClipboardEvent('paste') 塞文字。Facebook 页面的 CSP 会拦截外部 fetch，所以视频不能从网址注入。
- 时间：马来西亚晚上 8:30（你的城市 UTC+8）。Business Suite 用布里斯班时间，就是 22:30。每天一支。
- 发布时的弹窗「添加 WhatsApp 按钮」点「以后再说」。

## 5. 发布后
- 第 1 天和结束时查 Ads Manager（广告账户 填你自己的广告账户ID）：花费、展示、覆盖、私信数。
- 检查 WhatsApp 自动回复（你的 AI 客服助理）；WhatsApp 管理工具里号码如果显示「离线」，请用户打开手机 WhatsApp Business。

## 给朋友用之前
把文中「你的店名」「你的WhatsApp号码」「你的提货地址」「填你自己的广告账户ID」「你的城市」「你的用户名」都换成你自己的信息（scripts/ 里的 Python 文件也要换）。
