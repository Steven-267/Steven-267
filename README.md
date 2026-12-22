<a href="https://steven-267.github.io/My_Blog/"><img src="./assets/horizon.svg" width="100%" alt="Steven · Backend Engineer · Think Different. Code Better."></a>

<p align="center">
  <a href="https://steven-267.github.io/My_Blog/"><strong>技术博客</strong></a>　·　
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267+is%3Amerged&amp;type=pullrequests">已合并的 PR</a>　·　
  <a href="https://github.com/Steven-267?tab=repositories&amp;type=source">个人仓库</a>
</p>

你好，我是 **Steven**。我用 Java 写后端，用 Vue 做界面。遇到有意思的 bug，我喜欢把它缩成一个能跑的例子，给上游补一条回归测试，再把排查过程写进博客。

<img src="https://skillicons.dev/icons?i=java,spring,mysql,redis,ts,vue,docker,git&amp;theme=dark" alt="Java, Spring, MySQL, Redis, TypeScript, Vue, Docker, Git" width="336">

## Open source · 开源贡献

[![外部公开 PR 总数、已合并数量和过去一年的每周 GitHub 贡献](./assets/activity.svg)](https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267&type=pullrequests)

### 后端与基础库

- **[Google Jimfs #553](https://github.com/google/jimfs/pull/553)** · 目标通道写入 0 字节时，让 `transferTo` 返回已传输的字节数，避免持锁空转。Google 调整实现后通过 [#554](https://github.com/google/jimfs/pull/554) 采纳了[这次提交](https://github.com/google/jimfs/commit/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13)，因此它不计入上图的 Merged。
- **[Netflix Spectator #1363](https://github.com/Netflix/spectator/pull/1363)** · 修正百分位直方图的分桶边界。输入 15 现在会落到上界 16 的桶里。[为什么原来会落到 21？](https://steven-267.github.io/My_Blog/tech/实践/percentile-bucket-boundary.html)
- **[Redis ioredis #2354](https://github.com/redis/ioredis/pull/2354)** · 修复自动管线里 `callBuffer` 把键名当成命令发送的问题，已随 [v6.2.0](https://github.com/redis/ioredis/releases/tag/v6.2.0) 发布。[调试记录](https://steven-267.github.io/My_Blog/tech/实践/ioredis-callbuffer.html)

### 前端与可视化 · 已合并

| 项目 | 修复内容 |
| --- | --- |
| [字节跳动 xgplayer #1990](https://github.com/bytedance/xgplayer/pull/1990) | 让 WebVTT 字幕的起止时间分别识别小时字段，修复跨小时字幕丢失。[拖动时间轴看效果](https://steven-267.github.io/My_Blog/tech/实践/webvtt-hour-boundary.html) |
| [Google Chrome Labs · browser-fs-access #176](https://github.com/GoogleChromeLabs/browser-fs-access/pull/176) | 让两次 `fileSave()` 复用同一份配置时，各自保留正确的文件类型。[v0.40.0](https://github.com/GoogleChromeLabs/browser-fs-access/releases/tag/v0.40.0) 已发布。 |
| [Radix UI #4364](https://github.com/radix-ui/primitives/pull/4364) | 窗口失焦时关闭悬停触发的提示框。 |
| [AntV G6 #7722](https://github.com/antvis/G6/pull/7722) | 统一按键记录的大小写，避免先松开 Shift 时快捷键状态残留。 |
| [AntV L7 #3016](https://github.com/antvis/L7/pull/3016) | 笛卡尔坐标视图遇到不兼容的瓦片图层时，提示图层类型、ID 和可用视图。 |
| [腾讯 TDesign #7168](https://github.com/Tencent/tdesign-vue-next/pull/7168) | 修复用方向键导航后按回车无法选中选项的问题。 |
| [腾讯 Cherry Markdown #2028](https://github.com/Tencent/cherry-markdown/pull/2028) | 在渲染首个公式前预加载 MathJax 扩展。 |

### 还在讨论的改动

[AntV util #141](https://github.com/antvis/util/pull/141) 里有一组很有意思的多边形。边界明明相交四次，程序却判断它们分离。[这张对照图](https://github.com/antvis/util/pull/141#issuecomment-7900743184)展示了同一组坐标在修改前后的结果。[查看更多评审中的 PR →](https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267+is%3Aopen&type=pullrequests)

## Projects · 个人项目

| 项目 | 我做了什么 |
| --- | --- |
| [AIHub](https://github.com/Steven-267/Steven267_AIHub) | 用 Spring AI 搭建旅行助手，接入高德地图，支持查天气、找周边地点和规划路线。 |
| [Chat Portal](https://github.com/Steven-267/spring-ai-protal) | 用 Vue 3 实现流式聊天界面，支持在预览 PDF 的同时针对文档提问。 |
| [Tech Blog](https://steven-267.github.io/My_Blog/) | 用 VuePress 整理后端开发笔记和算法题解，通过 GitHub Pages 发布。[查看源码](https://github.com/Steven-267/My_Blog) |

## Writing · 文章精选

- [视频播到一小时，为什么少了半秒字幕？](https://steven-267.github.io/My_Blog/tech/实践/webvtt-hour-boundary.html)
- [用 fetch 读 SSE，为什么中文偶尔会乱码？](https://steven-267.github.io/My_Blog/tech/实践/sse-utf8.html)
- [夹角只有 1.15°，为什么四个交点全漏了？](https://steven-267.github.io/My_Blog/tech/实践/shallow-crossings.html)
- [输入 15，为什么进了上界为 21 的直方图桶？](https://steven-267.github.io/My_Blog/tech/实践/percentile-bucket-boundary.html)
- [流式输出怎么选？SSE、WebSocket、gRPC 和 HTTP 分块传输](https://steven-267.github.io/My_Blog/tech/教程/流式输出模式怎么选：SSE、WebSocket、gRPC和Chunked一次讲清楚.html)
- [RAG 里的文档该怎么切？从固定长度到父子分块](https://steven-267.github.io/My_Blog/tech/教程/RAG分块策略怎么选：从固定长度到父子分块.html)
- [消息队列的消费者该等推送，还是主动拉取？](https://steven-267.github.io/My_Blog/tech/场景/mq消费方式.html)

[阅读更多文章 →](https://steven-267.github.io/My_Blog/)

<img src="https://komarev.com/ghpvc/?username=Steven-267&amp;label=Profile%20views&amp;color=286373&amp;style=flat" alt="Profile views">
