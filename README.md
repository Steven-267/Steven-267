<a href="https://steven-267.github.io/My_Blog/"><img src="./assets/horizon.svg" width="100%" alt="Steven · Backend Engineer · Think Different. Code Better."></a>

<p align="center">
  <a href="https://steven-267.github.io/My_Blog/"><strong>技术博客</strong></a>　·　
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267+is%3Amerged&amp;type=pullrequests">已合并的 PR</a>　·　
  <a href="https://github.com/Steven-267?tab=repositories&amp;type=source">个人仓库</a>
</p>

你好，我是 **Steven**。平时用 Java 写后端，用 Vue 做界面。我喜欢拆解日常开发里的问题，比如聊天回复怎样逐字显示、消息队列该用推还是拉，再把答案写进博客。

<img src="https://skillicons.dev/icons?i=java,spring,mysql,redis,ts,vue,docker,git&amp;theme=dark" alt="Java, Spring, MySQL, Redis, TypeScript, Vue, Docker, Git" width="336">

## Open source · 开源贡献

[![外部公开 PR 总数、已合并数量和过去一年的每周 GitHub 贡献](./assets/activity.svg)](https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267&type=pullrequests)

### 已合并的贡献

- [Radix UI #4364](https://github.com/radix-ui/primitives/pull/4364) · 窗口失焦时关闭悬停触发的提示框。
- [腾讯 TDesign #7168](https://github.com/Tencent/tdesign-vue-next/pull/7168) · 修复用方向键导航后按回车无法选中选项的问题。
- [腾讯 Cherry Markdown #2028](https://github.com/Tencent/cherry-markdown/pull/2028) · 在渲染首个公式前预加载 MathJax 扩展。

**[AntV L7 #3016](https://github.com/antvis/L7/pull/3016) · 为不兼容的瓦片图层添加警告**

在笛卡尔坐标视图中添加瓦片图层时，[图层是空的，控制台也没有提示](https://github.com/antvis/L7/issues/3011)。现在 L7 会指出图层类型和 ID，并提示改用经纬度视图。我为栅格、矢量和地形瓦片分别补了回归测试，改动已合入 `v3` 分支。

**[ioredis #2354](https://github.com/redis/ioredis/pull/2354) · 修复 `callBuffer` 丢失命令名的问题**

开启自动管线后，调用 `callBuffer('get', 'wizard')` 会把键名 `wizard` 当成命令发给 Redis。我修复了这个问题，并补上回归测试。修复已随 [ioredis v6.2.0](https://github.com/redis/ioredis/releases/tag/v6.2.0) 发布。

### 近期贡献 · 审核中

- [AntV G6 #7722](https://github.com/antvis/G6/pull/7722) · 修复 Shift 按下和松开顺序不同导致快捷键状态残留的问题。12 项相关单测通过。
- [Google Fonts gftools #1259](https://github.com/googlefonts/gftools/pull/1259) · 修正可变字体 `ital` 轴映射，使斜体实例使用正确坐标。228 项测试通过，排除了 4 项 GitHub API 测试。
- [Netflix Spectator #1363](https://github.com/Netflix/spectator/pull/1363) · 修复输入值 15 被归入上界 21 的直方图边界问题。分桶专项测试通过。

以上 PR 目前均为开放状态，等待维护者审核。

## Projects · 个人项目

| 项目 | 我做了什么 |
| --- | --- |
| [AIHub](https://github.com/Steven-267/Steven267_AIHub) | 用 Spring AI 搭建旅行助手，接入高德地图，支持查天气、找周边地点和规划路线。 |
| [Chat Portal](https://github.com/Steven-267/spring-ai-protal) | 用 Vue 3 实现流式聊天界面，支持在预览 PDF 的同时针对文档提问。 |
| [Tech Blog](https://steven-267.github.io/My_Blog/) | 用 VuePress 整理后端开发笔记和算法题解，通过 GitHub Pages 发布。[查看源码](https://github.com/Steven-267/My_Blog) |

## Writing · 文章精选

- [输入 15，为什么进了上界为 21 的直方图桶？](https://steven-267.github.io/My_Blog/tech/实践/percentile-bucket-boundary.html)

- [流式输出怎么选？SSE、WebSocket、gRPC 和 HTTP 分块传输](https://steven-267.github.io/My_Blog/tech/教程/流式输出模式怎么选：SSE、WebSocket、gRPC和Chunked一次讲清楚.html)
- [RAG 里的文档该怎么切？从固定长度到父子分块](https://steven-267.github.io/My_Blog/tech/教程/RAG分块策略怎么选：从固定长度到父子分块.html)
- [消息队列的消费者该等推送，还是主动拉取？](https://steven-267.github.io/My_Blog/tech/场景/mq消费方式.html)

[阅读更多文章 →](https://steven-267.github.io/My_Blog/)

<img src="https://komarev.com/ghpvc/?username=Steven-267&amp;label=Profile%20views&amp;color=286373&amp;style=flat" alt="Profile views">
