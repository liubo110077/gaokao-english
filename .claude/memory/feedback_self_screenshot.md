---
name: feedback-self-screenshot
description: 每次改完UI后，必须自己截图检查，不能直接报告完成；用无头 Chrome 截图，不操作用户正在用的浏览器
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3ccc967e-34e7-495b-8016-b919cafa9a7d
  modified: 2026-11-12T06:17:03.934Z
---

每次修改HTML/CSS/JS之后，必须自己截图检查效果，不能只说"改好了"就等用户反馈。

**Why:** 用户明确说"你每次改完，自己截图看看"——视觉效果不截图根本不知道有没有问题（文字重叠、错位、太密等）。另外用 osascript 操作用户的 Chrome 时，曾误刷新了用户别的标签页（AI Cockpit、火山引擎），用户还在用浏览器。

**How to apply:** 把页面复制到 /tmp，注入一段 DOMContentLoaded 脚本切到要看的状态（如点注解按钮），再用
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir=/tmp/chrome-hl --hide-scrollbars --window-size=1700,<高> --screenshot=<png> file:///tmp/...`
截图后 Read 查看，长页面别依赖 sips 裁剪（偏移常不准）：改为注入脚本 `document.querySelector(...).scrollIntoView()` 或 `scrollTo()` 后再截，或截超高窗口后缩略查看。注意 headless 截图可能在 setTimeout 之前完成，滚动要在 DOMContentLoaded 里同步执行。不要用 osascript 控制用户的 Chrome；需要给用户看时才用 `open -a "Google Chrome" <file>` 新开标签页（子任务里不要用）。
