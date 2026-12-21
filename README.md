<div align="center">
  <img src="assets/logo.svg" alt="打击感实验室 Game Feel Lab Logo" width="96" height="96">
  <h1>打击感实验室 · Game Feel Lab</h1>
  <p>把动作游戏里说不清的“打击感”，拆成可滑动、可对比、可导出的参数。</p>
  <p>
    <a href="https://yuezehan49-dot.github.io/game-feel-lab/">在线试玩</a>
    ·
    <a href="#4-安装方式">本地运行</a>
    ·
    <a href="打击感实验室-V1.0-MVP需求文档.md">V1.0 PRD</a>
    ·
    <a href="打击感实验室-V2.0-自然语言转打击感参数.md">V2.0 PRD</a>
    ·
    <a href="CHANGELOG.md">更新日志</a>
  </p>
  <p>
    <img alt="HTML5" src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white">
    <img alt="Canvas 2D" src="https://img.shields.io/badge/Canvas_2D-0F172A?style=flat-square">
    <img alt="Web Audio API" src="https://img.shields.io/badge/Web_Audio_API-F59E0B?style=flat-square">
    <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black">
    <img alt="Tailwind CSS CDN" src="https://img.shields.io/badge/Tailwind_CSS-CDN-38BDF8?style=flat-square&logo=tailwindcss&logoColor=white">
    <img alt="PRD V1.0 Done" src="https://img.shields.io/badge/PRD-V1.0_Done-22C55E?style=flat-square">
    <img alt="PRD V2.0 Planned" src="https://img.shields.io/badge/PRD-V2.0_Planned-64748B?style=flat-square">
    <img alt="No backend" src="https://img.shields.io/badge/Backend-None-0EA5E9?style=flat-square">
    <img alt="GitHub Pages" src="https://img.shields.io/badge/Play-GitHub_Pages-181717?style=flat-square&logo=github">
  </p>
</div>

打击感实验室是一个单页可玩原型。左侧 Canvas 演练场里，青色几何角色攻击木桩；右侧面板实时调节顿帧、震屏、闪白、击退形变、粒子和 Web Audio 程序化打击音。调好的手感可以存进 A/B 槽位对照，也可以导出成 JSON 配方交给开发。

当前仓库交付的是 **V1.0 滑块沙盒**。V2.0“自然语言转打击感参数”仍是需求方案，页面上还没有模型输入框。下文所有功能描述都对照 [`index.html`](index.html) 的真实实现，不把规划项写成已上线能力。

## 目录

1. [Logo](#1-logo)
2. [项目截图](#2-项目截图)
3. [技术标签](#3-技术标签)
4. [安装方式](#4-安装方式)
5. [功能排期](#5-功能排期)
6. [生成结果示例](#6-生成结果示例)
7. [核心流程](#7-核心流程)
8. [技术栈](#8-技术栈)
9. [项目结构](#9-项目结构)
10. [接口方式](#10-接口方式)
11. [测试方式](#11-测试方式)

---

## 1. Logo

顶部居中展示的 [`assets/logo.svg`](assets/logo.svg) 是为本仓库绘制的矢量标志：深色圆角底板同时适配 GitHub 浅色与深色页面，青色方块对应演练场攻击者，右侧靶心木桩与琥珀色冲击火花对应命中反馈。页面内标题旁目前仍使用原型自带的闪电图标，README 标志独立存放，不改动可玩原型。

## 2. 项目截图

以下图片均来自本地静态服务器打开的真实页面，使用无头 Chrome 截取，不是示意图。

**默认工作台：槽位 A「轻快割草」与完整调参面板**

![默认工作台，槽位 A 轻快割草与右侧参数面板](assets/screenshot-lab-default.png)

**实时打击演示：载入「魂系重锤」后触发攻击，可见 HIT-STOP、闪白、冲击波与粒子**

![魂系重锤命中瞬间，HIT-STOP 徽章与粒子反馈](assets/screenshot-hit-demo.png)

**A/B 槽位对比：按 `2` 切到槽位 B「魂系重锤」后再次攻击**

![槽位 B 激活后的魂系重锤参数与攻击反馈](assets/screenshot-ab-slots.png)

**配方导出界面：「查看 / 导入 JSON」弹窗中的真实导出结果**

![JSON 配方查看与导入弹窗](assets/screenshot-json-modal.png)

## 3. 技术标签

README 顶部徽章对应当前仓库事实：

| 徽章 | 含义 |
|---|---|
| HTML5 / Canvas 2D | 演练场由单个 `<canvas>` 与 2D 上下文绘制 |
| Web Audio API | 打击音由振荡器 + 白噪声实时合成，不加载音频文件 |
| JavaScript | 全部逻辑写在单页内联脚本中 |
| Tailwind CSS CDN | 布局与配色依赖 `https://cdn.tailwindcss.com` |
| PRD V1.0 Done | 滑块沙盒、预设、A/B、JSON 往返已可玩 |
| PRD V2.0 Planned | 自然语言转参数尚未接入 |
| Backend None | 无账号、无业务 API、无数据库 |
| GitHub Pages | 公开试玩地址已可打开 |

页面首次渲染需要能访问 Tailwind CDN。它不是零网络依赖的离线包；核心攻击循环本身不请求业务后端。

## 4. 安装方式

本项目没有 `package.json`，也不需要 `npm install`。准备 Git、现代浏览器，以及可选的 Python 3。

### 4.1 在线访问

直接打开 GitHub Pages：

[https://yuezehan49-dot.github.io/game-feel-lab/](https://yuezehan49-dot.github.io/game-feel-lab/)

### 4.2 直接打开本地文件

```sh
git clone https://github.com/yuezehan49-dot/game-feel-lab.git
cd game-feel-lab
```

然后用浏览器打开仓库根目录的 `index.html` 或 `game_feel_lab.html`。两份文件内容相同。若浏览器拦截本地文件的部分能力，改用下面的静态服务器。

### 4.3 本地静态服务器

```sh
git clone https://github.com/yuezehan49-dot/game-feel-lab.git
cd game-feel-lab
python3 -m http.server 8080 --bind 127.0.0.1
```

浏览器访问 [http://127.0.0.1:8080/](http://127.0.0.1:8080/)。结束时在终端按 `Ctrl+C`。

也可以使用 Node：

```sh
npx --yes serve -l 8080
```

### 4.4 GitHub Pages 部署

仓库已是纯静态站点，Pages 入口就是根目录 `index.html`。

1. 把本仓库推送到 GitHub。
2. 打开 **Settings → Pages**。
3. Source 选择 **Deploy from a branch**。
4. Branch 选择 `main`，目录选择 **/ (root)**，保存。
5. 等待发布完成后访问 `https://<user>.github.io/game-feel-lab/`。

若 fork 后路径不同，把上面的用户名和仓库名换成自己的即可。无需构建步骤。

### 4.5 首次打开注意

- 需要能访问 Tailwind CDN，否则布局会失去现有面板样式。
- 浏览器自动播放策略要求先有点击或按键，第一次攻击时才会创建并解锁 `AudioContext`。
- 刷新页面后，未导出的调参会丢失。当前版本不写 `localStorage`。

## 5. 功能排期

对照代码与两份 PRD 后的排期如下。V1.0 以仓库里已经能玩到的行为为准；旧版 PRD 草稿中的“闪白按帧、击退按像素、基频 60–600 Hz、零 CDN”等条目，已被当前实现取代，并已回写到更新后的 PRD。

### V1.0 已完成（Done）

| 能力 | 实现要点 |
|---|---|
| 单页演练场 | Canvas 绘制攻击者、木桩、网格、挥砍弧光、冲击波、粒子、伤害飘字 |
| 普通攻击 / 重击 | `Space` `J` / 画布点击为普通攻击；`K` 为 1.35x 重击 |
| 7 项视觉参数 | `hitStop` `shakeAmp` `shakeDecay` `hitFlash` `knockback` `particleCount` `particleSpeed` |
| 5 项音效控制 | `audioEnabled` `waveform` `baseFreq` `noiseMix` `pitchVar` |
| 四套预设 | 棉花感、轻快割草、魂系重锤、街机连打 |
| A/B 槽位 | 默认 A=轻快割草、B=魂系重锤；`1` / `2` 切换；可存入当前槽 |
| 连击测试 | 420 ms 循环 3 次普通攻击 + 1 次重击 |
| JSON 复制 / 导入 | 导出当前 `params`；导入时合并并钳位已知数值字段 |
| HUD | Combo、FPS、HIT-STOP 徽章、当前配方名 |
| 高分屏适配 | `resize` 时按容器重算画布，DPR 上限 2 |

### V1.0 明确未做

| 项目 | 现状 |
|---|---|
| 账号与云端存档 | 未实现 |
| `localStorage` / URL 参数 | 未实现，刷新即回到默认槽位 |
| 自定义贴图或音频上传 | 未实现 |
| 骨骼动画或真实角色 | 未实现，保持几何体沙盒 |
| 导入时的波形枚举校验 | 未实现，非法 `waveform` 会被原样写入 |
| 粒子数量硬上限、动态压缩器 | 未实现 |

### V2.0 规划中 / 未实现（Todo）

| 规划项 | 说明 |
|---|---|
| 自然语言生成参数 | 输入“重锤砸铁”一类描述，得到约 70 分的起点配方 |
| 相对微调 | 支持“再沉重一点”这类基于当前槽位的改写 |
| 快捷灵感标签 | 拳拳到肉、棉花感、玻璃碎裂、泰坦重击 |
| 生成中不阻塞试玩 | Loading 期间仍可攻击木桩 |
| 一键撤销 | 防止生成结果覆盖手工调参 |
| Edge / API 代理 | 隐藏模型 Key，开启 JSON Mode |
| 四层校验流水线 | 清洗、拒识、补全、枚举与钳位 |
| AI Eval | 可用率、P90 延迟、盲测区分度、Schema 对齐率 |

完整指标与 Prompt 草案见 [V2.0 需求方案](打击感实验室-V2.0-自然语言转打击感参数.md)。

## 6. 生成结果示例

下列 JSON 都从页面 `PRESETS` 与真实导出结果复制，`JSON.stringify` 会把 `0.90` 写成 `0.9`。

### 6.1 魂系重锤导出

文件：[`assets/recipes/souls.json`](assets/recipes/souls.json)、[`docs/hammer.json`](docs/hammer.json)

```json
{
  "name": "魂系重锤",
  "hitStop": 115,
  "shakeAmp": 22,
  "shakeDecay": 0.9,
  "hitFlash": 85,
  "knockback": 90,
  "particleCount": 40,
  "particleSpeed": 11,
  "audioEnabled": true,
  "waveform": "sine",
  "baseFreq": 85,
  "noiseMix": 75,
  "pitchVar": 8
}
```

### 6.2 四套预设对照

| 字段 | 棉花感 | 轻快割草 | 魂系重锤 | 街机连打 |
|---|---:|---:|---:|---:|
| `hitStop` | 0 | 35 | 115 | 65 |
| `shakeAmp` | 0 | 7 | 22 | 12 |
| `shakeDecay` | 0.80 | 0.82 | 0.90 | 0.78 |
| `hitFlash` | 0 | 45 | 85 | 65 |
| `knockback` | 5 | 42 | 90 | 58 |
| `particleCount` | 2 | 26 | 40 | 32 |
| `particleSpeed` | 4 | 15 | 11 | 17 |
| `waveform` | sine | triangle | sine | square |
| `baseFreq` | 260 | 190 | 85 | 150 |
| `noiseMix` | 5 | 65 | 75 | 50 |
| `pitchVar` | 0 | 18 | 8 | 14 |

对应文件：

- [`assets/recipes/cotton.json`](assets/recipes/cotton.json)
- [`assets/recipes/musou.json`](assets/recipes/musou.json)
- [`assets/recipes/souls.json`](assets/recipes/souls.json)
- [`assets/recipes/arcade.json`](assets/recipes/arcade.json)

读表时可以抓住三条体感轴：棉花感几乎不停顿、不震屏、高频低噪声；轻快割草是开箱默认的中短顿帧与偏亮三角波；魂系重锤把顿帧拉到 115 ms、基频降到 85 Hz，用来对照“卡肉”。

## 7. 核心流程

### 7.1 V1.0 已实现流程

```mermaid
flowchart TD
  A[打开 index.html] --> B[默认槽位 A: 轻快割草]
  B --> C{用户动作}
  C -->|拖动滑块 / 切换波形| D[写入内存 params]
  C -->|点击预设| E[覆盖为预设并试砍一次]
  C -->|Space / J / 点击画布| F[普通攻击]
  C -->|K| G[重击 1.35x]
  C -->|1 或 2| H[从槽位 A/B 重新载入]
  C -->|存入A / 存入B| I[把当前 params 拷进槽位]
  D --> F
  E --> F
  F --> J[解锁 Web Audio]
  G --> J
  J --> K[合成打击音]
  F --> L[顿帧 / 震屏 / 闪白 / 粒子 / 击退]
  G --> L
  C -->|复制 JSON 配方| M[导出当前 params]
  C -->|查看 / 导入 JSON| N{JSON 能否解析}
  N -->|否| O[提示格式错误, 保持原参数]
  N -->|是| P[合并字段并钳位数值]
  P --> D
```

分步说明：

1. 打开页面后先看右侧面板，确认槽位 A 为轻快割草：顿帧 35 ms，基频 190 Hz，波形 triangle。
2. 按空格攻击，听中频打击音，观察短暂停顿和青色粒子。
3. 按 `2` 切到槽位 B，再攻击。此时应看到 115 ms 顿帧、更明显震屏和更低的正弦闷响。
4. 若只想比较顿帧，回到槽位 A，只改 `hitStop`，再交替切换。改完后如需留在槽位里，先点“存入A”。
5. 打开“查看 / 导入 JSON”核对字段，或复制配方发给同事。对方粘贴后点“应用配方”，下一次攻击即使用新参数。

### 7.2 V2.0 规划流程（未实现）

```mermaid
flowchart TD
  A[用户输入自然语言或点灵感标签] --> B[前端打包当前槽位 JSON]
  B --> C[Edge 代理拼接 System Prompt]
  C --> D[模型 JSON Mode 返回 isValid / message / params]
  D --> E[清洗并解析 JSON]
  E --> F{isValid?}
  F -->|否| G[Toast 提示, 不改槽位]
  F -->|是| H[按 V1 字段补全 / 钳位 / 校验波形]
  H --> I[写入当前槽位并刷新滑块]
  I --> J[用户继续用 V1 滑块微调]
  I --> K[必要时一键撤销]
```

该流程依赖尚未接入的模型代理。在 V2 落地前，请继续使用第 7.1 节的滑块与 JSON 路径。

## 8. 技术栈

| 模块 | 技术 | 选型理由 |
|---|---|---|
| 页面结构 | HTML5 单文件 | 作品集演示可直接打开，无需打包 |
| 布局与主题 | Tailwind CSS CDN + 少量自定义 CSS | 快速搭出深色 DAW 风格面板；代价是首次打开依赖 CDN |
| 演练场渲染 | Canvas 2D + `requestAnimationFrame` | 足够绘制几何角色、粒子、冲击波和震屏，不必引入游戏引擎 |
| 打击物理 | 自定义弹簧、阻尼、挤压拉伸 | 用少量状态就能表现击退回弹，方便把参数暴露给策划 |
| 打击音效 | Web Audio API：`OscillatorNode`、`AudioBuffer` 白噪声、`BiquadFilterNode`、`GainNode` | 音色随滑块即时变化，仓库里不用放音频素材 |
| 交互 | 原生 DOM 事件、键盘快捷键、Pointer 事件 | 保持零框架，逻辑集中在同一份 HTML |
| 配方交换 | JSON 文本 | 策划与程序可以直接粘贴，不需要后端 |
| 托管 | 任意静态服务器 / GitHub Pages | 与单页架构匹配 |
| 文档校验 | Python 3 标准库脚本 | 不增加前端依赖，也能锁住预设与文件一致性 |

没有使用 React、打包器、游戏引擎或音频中间件。V2.0 若接入模型，才会新增代理层；那一层目前不存在。

## 9. 项目结构

```text
game-feel-lab/
├── index.html                                 # GitHub Pages 入口，与原型文件内容相同
├── game_feel_lab.html                         # 单页可玩原型原文件
├── README.md                                  # 本说明
├── CHANGELOG.md                               # 版本与文档变更记录
├── 打击感实验室-V1.0-MVP需求文档.md            # 已按当前实现校正的 V1 需求
├── 打击感实验室-V2.0-自然语言转打击感参数.md    # 未实现的 V2 方案，Schema 已与 V1 对齐
├── assets/
│   ├── logo.svg                               # README 矢量标志
│   ├── screenshot-lab-default.png             # 默认工作台截图
│   ├── screenshot-hit-demo.png                # 魂系重锤命中截图
│   ├── screenshot-ab-slots.png                # 槽位 B 对比截图
│   ├── screenshot-json-modal.png              # JSON 弹窗截图
│   └── recipes/
│       ├── cotton.json                        # 棉花感预设
│       ├── musou.json                         # 轻快割草预设
│       ├── souls.json                         # 魂系重锤预设
│       └── arcade.json                        # 街机连打预设
├── docs/
│   ├── hammer.json                            # 与魂系重锤导出一致的配方副本
│   ├── lab.png                                # 早期文档截图，README 已改用 assets/
│   └── logo.svg                               # 早期标志，README 已改用 assets/logo.svg
└── scripts/
    └── verify_lab.py                          # 无第三方依赖的静态验收脚本
```

`index.html` 与 `game_feel_lab.html` 必须保持同步。修改原型后请同时更新两份文件，并重新运行校验脚本。

## 10. 接口方式

本项目没有 HTTP 业务接口。对外交换的数据就是一份配方 JSON；对内接口是页面控件、快捷键和内存状态。

### 10.1 导出 JSON Schema（V1 已实现）

| 字段 | 类型 | 合法范围 | 说明 |
|---|---|---|---|
| `name` | string | 任意文本 | 预设名，或“自定义配方” |
| `hitStop` | number | 0–200 | 顿帧毫秒 |
| `shakeAmp` | number | 0–30 | 震屏像素 |
| `shakeDecay` | number | 0.70–0.96 | 震屏衰减系数 |
| `hitFlash` | number | 0–120 | 闪白毫秒 |
| `knockback` | number | 0–100 | 击退与形变百分比 |
| `particleCount` | number | 0–60 | 粒子数量 |
| `particleSpeed` | number | 2–20 | 粒子初速度 |
| `audioEnabled` | boolean | true / false | 是否播放程序化音效 |
| `waveform` | string | `sine` `triangle` `sawtooth` `square` | 振荡器波形 |
| `baseFreq` | number | 40–300 | 起始频率，单位 Hz |
| `noiseMix` | number | 0–100 | 噪声混合百分比 |
| `pitchVar` | number | 0–30 | 随机音高百分比 |

导入示例：只改顿帧时可以提交部分对象。缺失字段保留当前值，`250` 会被钳到 `200`。

```json
{ "hitStop": 250 }
```

### 10.2 URL 参数与本地存储

| 接口 | V1 现状 |
|---|---|
| URL 查询参数 | 未读取。打开 `index.html?hitStop=115` 不会改变面板 |
| `localStorage` / `sessionStorage` | 未使用 |
| 内存状态 | `params` 为当前值；`slots.A` / `slots.B` 为两个槽位；`activeSlot` 为 `A` 或 `B` |
| 刷新后 | 回到 A=轻快割草、B=魂系重锤 |

若要把一次实验结果交给别人，请导出 JSON，不要依赖链接或浏览器缓存。

### 10.3 快捷键与指针

| 输入 | 行为 |
|---|---|
| `Space` / `J` / `j` | 普通攻击 |
| `K` / `k` | 重击 |
| `1` | 切换到槽位 A |
| `2` | 切换到槽位 B |
| 点击画布 | 普通攻击 |
| 焦点位于输入框或 JSON 文本域 | 不触发攻击快捷键 |
| `Escape`（弹窗打开且焦点在文本域） | 关闭 JSON 弹窗 |

页面没有单独的静音快捷键，静音请关闭面板上的“启用”开关。

### 10.4 V2.0 规划中的 LLM JSON Schema（未实现）

V2 计划让模型返回：

```json
{
  "isValid": true,
  "message": "加重顿帧并降低基频",
  "params": {
    "name": "自定义配方",
    "hitStop": 115,
    "shakeAmp": 22,
    "shakeDecay": 0.9,
    "hitFlash": 85,
    "knockback": 90,
    "particleCount": 40,
    "particleSpeed": 11,
    "audioEnabled": true,
    "waveform": "sine",
    "baseFreq": 85,
    "noiseMix": 75,
    "pitchVar": 8
  }
}
```

`params` 必须能直接交给 V1 引擎。`isValid: false` 时只展示 `message`。该接口目前没有可调用的 URL。

## 11. 测试方式

### 11.1 自动化静态校验

在仓库根目录执行：

```sh
python3 scripts/verify_lab.py
```

脚本会检查：

- `index.html` 与 `game_feel_lab.html` 完全一致
- 关键 DOM、快捷键、音效与导入导出函数存在
- 页面未使用 `localStorage`、`URLSearchParams` 或 `fetch`
- 四套预设与 `assets/recipes/*.json`、`docs/hammer.json` 一致，且数值落在合法区间
- Logo、四张实机截图、README 与两份 PRD 文件存在

期望输出包含 `All static checks passed.`

### 11.2 手动验收清单

先按 [4.3](#43-本地静态服务器) 启动本地服务，用耳机打开页面，再逐项确认：

1. **开箱默认值**  
   槽位 A 高亮。面板显示顿帧 35 ms、震屏 7 px、衰减 0.82、闪白 45 ms、击退 42%、粒子 26 / 15、波形 triangle、基频 190 Hz、噪声 65%、音高随机 18%。HUD 显示“当前: 轻快割草”。

2. **普通攻击与音效**  
   点击“触发普通攻击”或按空格。应听到打击音，看到挥砍弧光、粒子和伤害数字。若浏览器拦截音频，先再点一次按钮。

3. **重击倍率**  
   按 `K`。弧光变为琥珀色，伤害数字带 `!`，顿帧和震屏强于普通攻击。

4. **预设对照**  
   依次点击四套预设。每次都应立刻试砍，且右侧数值与第 6.2 节表格一致。棉花感应几乎无顿帧、无震屏，声音更轻。

5. **A/B 对比**  
   刷新页面。按 `2` 进入槽位 B，确认数值变为魂系重锤。再按 `1` 回到轻快割草。交替攻击，应能分辨轻快与沉重。

6. **单变量实验**  
   在槽位 A 只把顿帧改为 115 ms，点“存入A”。再与槽位 B 对比时，可单独听顿帧，而不是整套预设差异。

7. **滑块即时生效**  
   把粒子数量拉到 0 后攻击，不应再喷出粒子。把音效“启用”关掉后攻击，应只剩视觉反馈。

8. **连击测试**  
   点“连击测试”，按钮变为“停止连击”。观察 Combo 上升，并确认连续攻击不会把画面永久冻住。再点一次停止。

9. **导出**  
   载入魂系重锤，打开“查看 / 导入 JSON”。文本应与第 6.1 节一致。点“复制 JSON 配方”后，应出现“JSON 配方已复制到剪贴板”。

10. **合法导入与钳位**  
    在弹窗中粘贴 `{"hitStop":250}` 并应用。顿帧应变为 200 ms，其他字段保持导入前的当前值。

11. **非法导入**  
    粘贴缺少右括号的 `{ "hitStop": 80` 并应用。应出现“JSON 格式解析失败，请检查语法是否正确。”，原参数不被破坏。

12. **重置与刷新**  
    点面板“重置”，参数回到轻快割草。刷新页面后，槽位重新变为 A=轻快割草、B=魂系重锤，说明当前没有本地持久化。

13. **窄屏与缩放**  
    拉宽或缩窄窗口，画布应跟着容器变化，角色与木桩不被拉伸模糊到不可辨认。

### 11.3 建议记录的结果

验收时至少记下三件事：默认 A/B 是否可分辨、魂系重锤 JSON 能否原样导回、越界顿帧是否被钳到 200 ms。这三项覆盖了 V1 的对比、配方往返和边界钳位。

## PRD 导航

| 文档 | 状态 | 用途 |
|---|---|---|
| [V1.0 MVP 需求文档](打击感实验室-V1.0-MVP需求文档.md) | 已按当前原型校正 | 范围、参数表、流程、边界与验收 |
| [V2.0 自然语言转打击感参数](打击感实验室-V2.0-自然语言转打击感参数.md) | 规划中 / 未实现 | 生成流程、对齐后的 LLM Schema、校验与 Eval |
| [CHANGELOG.md](CHANGELOG.md) | 持续更新 | 记录原型公开与文档校正 |

阅读顺序建议：先玩 V1 沙盒，再看 V1 PRD 核对参数，最后把 V2 PRD 当作下一阶段方案，而不是已上线功能说明。
