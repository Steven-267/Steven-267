<a href="https://steven-267.github.io/My_Blog/"><img src="./assets/horizon.svg" width="100%" alt="Steven · Backend Engineer · Think Different. Code Better."></a>

<p align="center">
  <a href="https://steven-267.github.io/My_Blog/featured/"><strong>Selected writing</strong></a> ·
  <a href="https://steven-267.github.io/My_Blog/star/"><strong>中文精选</strong></a> ·
  <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267+is%3Amerged&amp;type=pullrequests">Merged PRs</a> ·
  <a href="https://github.com/Steven-267?tab=repositories&amp;type=source">Repositories</a>
</p>

Hi, I’m **Steven**. I build backend services with Java and Spring Boot. When I find a bug, I try to shrink it to a few lines of code that anyone can run. I write up the experiments in [English](https://steven-267.github.io/My_Blog/) and [中文](https://steven-267.github.io/My_Blog/zh/).

## Open source · 开源贡献

[![Merged pull requests and repositories with merges](./assets/activity.svg)](https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASteven-267+-user%3ASteven-267+is%3Amerged&type=pullrequests)

| Merged work | Reproduce the bug · 复现与修复 |
| --- | --- |
| [<img src="./assets/empty-range.svg" width="190" alt="An empty range between the first two elements of a three-element array">](https://steven-267.github.io/My_Blog/posts/open-source-2026.html) | **[Jolt Physics #2344](https://github.com/jrouwe/JoltPhysics/pull/2344)**<br>Erasing an empty range before the second of three elements triggered two destructor calls. Move the gap to see which objects the old code touched.<br>[2026 in open source](https://steven-267.github.io/My_Blog/posts/open-source-2026.html) · [年度开源复盘](https://steven-267.github.io/My_Blog/tech/实践/open-source-2026.html) |
| [<img src="./assets/webvtt-hour-boundary.svg" width="190" alt="WebVTT cue crossing 01:00:00">](https://steven-267.github.io/My_Blog/posts/webvtt-hour-boundary.html) | **[ByteDance xgplayer #1990](https://github.com/bytedance/xgplayer/pull/1990)**<br>A subtitle started at `59:59.750` and ended at `01:00:00.250`. The parser expected the two timestamps to use the same format.<br>[Scrub the timeline](https://steven-267.github.io/My_Blog/posts/webvtt-hour-boundary.html) · [消失的半秒字幕](https://steven-267.github.io/My_Blog/tech/实践/webvtt-hour-boundary.html) |
| [<img src="./assets/redis.svg" width="190" alt="Redis and a command line">](https://steven-267.github.io/My_Blog/posts/ioredis-callbuffer.html) | **[Redis ioredis #2354](https://github.com/redis/ioredis/pull/2354)** · [v6.2.0](https://github.com/redis/ioredis/releases/tag/v6.2.0)<br>Auto-pipelining dropped `GET` from a `callBuffer` request. Redis tried to run the key as a command.<br>[Run the Node.js example](https://steven-267.github.io/My_Blog/posts/ioredis-callbuffer.html) · [丢失的命令名](https://steven-267.github.io/My_Blog/tech/实践/ioredis-callbuffer.html) |
| [<img src="./assets/percentile-boundary.en.svg" width="190" alt="Bucket bounds before and after the fix">](https://steven-267.github.io/My_Blog/posts/percentile-bucket-boundary.html) | **[Netflix Spectator #1363](https://github.com/Netflix/spectator/pull/1363)**<br>A histogram sent `15` to the bucket ending at `21`, skipping the one ending at `16`. The regression test checks both ends of every bucket.<br>[Trace the lookup](https://steven-267.github.io/My_Blog/posts/percentile-bucket-boundary.html) · [直方图的边界](https://steven-267.github.io/My_Blog/tech/实践/percentile-bucket-boundary.html) |

**Also in the [year in review](https://steven-267.github.io/My_Blog/posts/open-source-2026.html)** · [中文版](https://steven-267.github.io/My_Blog/tech/实践/open-source-2026.html)

- [Taro #19798](https://github.com/NervJS/taro/pull/19798) restores the missing `onChange` event when a carousel returns to the first slide mid-transition.
- [Kettu #14201](https://github.com/KettuAI/Kettu/pull/14201) rolls back a failed move by removing the new copy, leaving the original and any same-named entry intact.
- [RAGFlow #24486](https://github.com/infiniflow/ragflow/pull/24486) updates the Python SDK guide to show why a failed parse reads `FAILED` on the document and `FAIL` in the synchronous result.

**Google Jimfs** · When a channel stopped accepting bytes, `transferTo` could spin while holding a read lock. The maintainers adapted [my patch #553](https://github.com/google/jimfs/pull/553) and merged [the resulting commit](https://github.com/google/jimfs/commit/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13) via [#554](https://github.com/google/jimfs/pull/554). My original PR is excluded from the merged count.

<details>
<summary>More merged fixes · 其他已合并的修复</summary>

- [Alibaba ahooks #3059](https://github.com/alibaba/hooks/pull/3059) updates a drag preview when its image or pointer offset changes.
- [Radix UI #4364](https://github.com/radix-ui/primitives/pull/4364) closes a hovered tooltip and cancels its timer when the window loses focus.
- [AntV G2 #8614](https://github.com/antvis/G2/pull/8614) lets a gauge display a literal label such as `Ready` or hide it with an empty string.
- [Google Chrome Labs · browser-fs-access #176](https://github.com/GoogleChromeLabs/browser-fs-access/pull/176) lets callers reuse file picker options across saves. Released in [v0.40.0](https://github.com/GoogleChromeLabs/browser-fs-access/releases/tag/v0.40.0).
- [Semi Design #4130](https://github.com/DouyinFE/semi-design/pull/4130) preserves decimal amounts in currencies formatted with a decimal comma. [#4135](https://github.com/DouyinFE/semi-design/pull/4135) keeps duplicate values when filtering arrays.
- [AntV G6 #7722](https://github.com/antvis/G6/pull/7722) clears shortcuts even when you release Shift before the letter key.
- [AntV L7 #3016](https://github.com/antvis/L7/pull/3016) explains why a tile layer won’t appear on a Cartesian map.
- [Tencent TDesign #7168](https://github.com/Tencent/tdesign-vue-next/pull/7168) lets you press Enter to select the option highlighted with the arrow keys.
- [Tencent Cherry Markdown #2028](https://github.com/Tencent/cherry-markdown/pull/2028) loads MathJax extensions before rendering the first formula.

</details>

## More experiments · 工程笔记

| English | 中文 |
| --- | --- |
| [How Qlib lost the zeros in 000001](https://steven-267.github.io/My_Blog/posts/qlib-leading-zeros.html) | [股票代码 000001 变成了 1，补回五个零就行吗？](https://steven-267.github.io/My_Blog/tech/实践/qlib-leading-zeros.html) |
| [What keeps running after a Java timeout?](https://steven-267.github.io/My_Blog/posts/java-timeout.html) | [接口已经超时，为什么 CompletableFuture 里的任务还在跑？](https://steven-267.github.io/My_Blog/tech/实践/java-timeout.html) |
| [Reading UTF-8 across server-sent event chunks](https://steven-267.github.io/My_Blog/posts/sse-utf8.html) | [用 fetch 读 SSE，为什么中文偶尔会乱码？](https://steven-267.github.io/My_Blog/tech/实践/sse-utf8.html) |

[AI Monthly](https://steven-267.github.io/My_Blog/topics/ai-monthly/) · [AI 月刊](https://steven-267.github.io/My_Blog/tag/月度手记/) · [All articles](https://steven-267.github.io/My_Blog/articles/) · [全部文章](https://steven-267.github.io/My_Blog/article/)

## Projects · 个人项目

<img src="https://skillicons.dev/icons?i=java,spring,mysql,redis,ts,vue,docker,git&amp;theme=dark" alt="Java, Spring, MySQL, Redis, TypeScript, Vue, Docker, Git" width="336">

- **[AIHub](https://github.com/Steven-267/Steven267_AIHub)** · A Spring AI service that answers questions about PDFs and uses Amap to plan trips, check the weather and find nearby places.
- **[Chat Portal](https://github.com/Steven-267/spring-ai-protal)** · A Vue 3 client for AIHub. You can read a PDF alongside a conversation and watch answers stream in.
- **[Engineering blog](https://github.com/Steven-267/My_Blog)** · My English and Chinese notes on debugging, backend development and algorithms, built with VuePress and published on GitHub Pages.

<img src="https://komarev.com/ghpvc/?username=Steven-267&amp;label=Profile%20views&amp;color=286373&amp;style=flat" alt="Profile views">
