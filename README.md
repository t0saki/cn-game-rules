# 国内二游服务器域名规则集（事实清单，非推测）

目标：海外游玩国服（原神 / 崩坏:星穹铁道 / 绝区零 / 鸣潮）时用于代理工具回国加速。
原则：仅收录可在公开来源中核实的域名，并把"游玩用"和"下载/补丁/启动器"分文件，便于把后者排除走直连。

## 文件清单

| 文件 | 内容 |
|---|---|
| `genshin.list` | 原神 国服 + 国际服客户端门户 |
| `star-rail.list` | 崩坏:星穹铁道 国服 + 国际服 |
| `zenless.list` | 绝区零 国服 + 国际服 |
| `wuthering.list` | 鸣潮 全部已知服务器域名 |
| `mihoyo-shared.list` | 米哈游/HoYoverse 跨游戏共用域名（SDK / 米游社 / HoYoLab / HoYoPlay 启动器） |
| `download-cdn-exclude.list` | 下载/补丁/启动器静态资源子域，建议走直连排除 |
| `tracking-exclude.list` | 日志上传、广告埋点子域，可选排除（@ads 标记） |
| `clash-rule-provider.yaml` | 直接给 Clash/Mihomo 用的整合规则集 |
| `sources.md` | 每条域名的核实来源 |

## 来源（按权威度）

1. **v2fly/domain-list-community** — 社区维护的标准域名分类库，下游有 `v2fly/v2ray-rules-dat`、`Loyalsoldier/v2ray-rules-dat`、众多 geosite 衍生品。已抓取：
   - `data/mihoyo-cn` — 米哈游国服各游戏域名（含逐项注释）
   - `data/hoyoverse` — HoYoverse 海外
   - `data/kurogames` — 库洛 / 鸣潮
2. **blackmatrix7/ios_rule_script** `rule/Clash/HoYoverse/HoYoverse.yaml`（更新于 2025-06-06）
3. **LM-Firefly/Rules** `Game/HoYoverse.list`（blackmatrix7 上游之一，逐条带中文注释）
4. **Thoseyearsbrian/Aegis** `rules/GamePlatforms.list`（手动抓包 + 校验，更新于 2026-04-12，原神部分极详尽）
5. **Zulfatok/Rule_provider** `rule_provider/SANZ-WutheringWaves.yaml`（流量抓包导出，含端口规则）
6. **UIGF-org/mihoyo-api-collect** `other/launcher.md`（社区维护的米哈游官方启动器 API 文档，权威标注哪些子域是 launcher/download）

详细 URL 与每条规则归属见 `sources.md`。

## 使用方式（Clash / Mihomo）

把 `clash-rule-provider.yaml` 引入到你的配置文件 `rule-providers` 块，给"游玩"组指向你的回国节点，然后在 `rules` 里：

```yaml
rule-providers:
  cn-games:
    type: http
    behavior: classical
    url: file:///Users/tosaki/Dev/cn-game-rules/clash-rule-provider.yaml
    interval: 86400
    path: ./rule-providers/cn-games.yaml
  cn-games-download:
    type: http
    behavior: classical
    url: file:///Users/tosaki/Dev/cn-game-rules/download-cdn-exclude.list
    interval: 86400
    path: ./rule-providers/cn-games-download.yaml

rules:
  # 先排除下载（走直连或专门的下载出口）
  - RULE-SET,cn-games-download,DIRECT
  # 再走回国加速
  - RULE-SET,cn-games,回国加速
```

## 已知缺口与诚实说明

- **米哈游国服 SDK 兜底**：dispatch/login/支付/账号 子域散落在 `mihoyo.com` 与 `yuanshen.com`/`bhsr.com`/`juequling.com` 下，本表用 DOMAIN-SUFFIX 一括子（与 v2fly、Aegis 一致）。代价是把 `*.mihoyo.com` 全揽进来，含企业官网静态页等非游戏流量——但延迟敏感的游玩链接是子集，性能上无副作用。
- **鸣潮**：游玩-下载 子域之间的精确分界目前没有官方文档；通过交叉比对 wicked-waifus-rs（私服项目复制的官方 config）、Wuthery/kuro.py（API 客户端）、TomyJan/Kuro-API-Collection（库街区 API 文档）与多个抽卡导出工具，本表已把 12 个根域纳入游玩组、9 个具体 CDN 子域剔除到下载组。仍可能漏的是动态 dispatch / 区域数据接收子域，需自行抓包补充。
- **历史教训**：v2fly/data/kurogames 只列了 `kurogames.com` 与 `aki-game.com` 两条，明显不全；SANZ 抓包列表也漏了 `aki-game2.com` / `aki-game2.net` / `kurobbs.com`。要可靠覆盖鸣潮，必须像本表一样从 *实际客户端 config + API 客户端代码* 反推，而非依赖任何单一规则仓库。
- **崩坏3 国服 (`bh3.com`)、未定事件簿 (`themisweeps.com`)** 未纳入，因为不在你点名的四款里。如需可自行加入。
