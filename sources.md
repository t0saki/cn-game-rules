# 来源与核实路径

下方每条都给出可直接 `curl` / 浏览器访问验证的位置；归档时间是抓取时上游文件的最近修改/校对日期。

## 1. v2fly/domain-list-community（社区域名分类标准）

仓库：https://github.com/v2fly/domain-list-community

| 文件 | 内容（已抓取） |
|---|---|
| `data/mihoyo-cn` | 米哈游国服各游戏域名，含逐项中文注释 |
| `data/hoyoverse` | HoYoverse 海外通用 + 各游戏 |
| `data/kurogames` | 库洛 / 鸣潮 |

`gh api` 抓取命令：
```
gh api repos/v2fly/domain-list-community/contents/data/mihoyo-cn
gh api repos/v2fly/domain-list-community/contents/data/hoyoverse
gh api repos/v2fly/domain-list-community/contents/data/kurogames
```

抓到的实际内容（节选关键行）：
- `mihoyo-cn` → `mihoyo.com / miyoushe.com / mhystatic.com / mhyurl.cn / mihayo.com / mihayou.com / mihoyocg.com / mihoyogift.com / mihoyomall.com / yuanshen.com / bhsr.com / juequling.com / bh3.com / themisweeps.com / log-upload.mihoyo.com @ads`
- `hoyoverse` → `hoyoverse.com / hoyolab.com / hoyo.link / n0vadesktop.com / genshinimpact.com / honkaistarrail.com / honkaiimpact3.com / zenlesszonezero.com / themisweeps.com / log-upload-os.hoyoverse.com @ads`
- `kurogames` → `kurogames.com / aki-game.com  # Wuthering Waves`

## 2. blackmatrix7/ios_rule_script

仓库：https://github.com/blackmatrix7/ios_rule_script

文件：`rule/Clash/HoYoverse/HoYoverse.yaml`（最近更新 2025-06-06）

抓取：
```
curl -sL https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Clash/HoYoverse/HoYoverse.yaml
```

实际内容：11 条 DOMAIN-SUFFIX，与上面 v2fly hoyoverse 高度重合，额外含 `starrails.com` 和 `yuanshen.com`（v2fly 把后者放在 mihoyo-cn 而非 hoyoverse）。

## 3. LM-Firefly/Rules

仓库：https://github.com/LM-Firefly/Rules

文件：`Game/HoYoverse.list`（blackmatrix7 上游引用之一，含中文注释）

抓取：
```
curl -sL https://raw.githubusercontent.com/LM-Firefly/Rules/master/Game/HoYoverse.list
```

抓到的注释正好把"哪个域名属于哪个游戏"明确标出（崩坏3 / 短网址 / HoYoLab / 绝区零 / n0va / 未定事件簿 / 星穹铁道 / 原神）。

## 4. Thoseyearsbrian/Aegis

仓库：https://github.com/Thoseyearsbrian/Aegis

文件：`rules/GamePlatforms.list`（"Genshin Impact Services" 章节校对时间 2026-04-12）

抓取：
```
gh api repos/Thoseyearsbrian/Aegis/contents/rules/GamePlatforms.list
```

实际给出的逐条注释（部分），是验证"哪些是下载/日志、哪些是 SDK 服务"的关键依据：
- `autopatchcn.yuanshen.com` # 原神国服自动更新服务域名
- `sdk-static.mihoyo.com` # 米哈游 SDK 静态资源域名
- `webstatic.mihoyo.com` # 米哈游网页静态资源域名
- `hk4e-sdk-s.mihoyo.com` # 原神 SDK 服务域名
- `hk4e-ann-api.mihoyo.com` # 原神公告与活动接口服务域名
- `ys-log-upload.mihoyo.com` # 原神日志上传服务域名
- `ad-log-upload.mihoyo.com` # 广告日志上传域名
- `sdk-log-upload.mihoyo.com` # SDK 日志上传域名
- `apm-log-upload-v6.mihoyo.com` # 性能日志上传
- `log-upload-v6.mihoyo.com` # 通用日志上传
- `h5log-api-dualstack.mihoyo.com` # H5 日志接口

注：Aegis 仅独立列出 Genshin，星铁/绝区零/鸣潮没有专门 Section。

## 5. Zulfatok/Rule_provider · SANZ-WutheringWaves

仓库：https://github.com/Zulfatok/Rule_provider

文件：`rule_provider/SANZ-WutheringWaves.yaml`（"Last Edited By Qyubisanz14 2025"）

抓取：
```
gh api repos/Zulfatok/Rule_provider/contents/rule_provider/SANZ-WutheringWaves.yaml
```

实际内容（去重后）：
```
# DST-PORT
9090, 10012, 10301, 11003-21909

# DOMAIN-SUFFIX
kurogame-service.com
sdk-prod-cdn-aws.kurogame-service.com
us-datareceiver.aki-game.net
pus-datareceiver.aki-game.net
prod-volcdn-gamestarter.kurogame.net
qcloud-sg-datareceiver.kurogame.xyz
sdkapi.kurogame-service.com
svr.d.carystudio.com
aki-game.net
kurogame.xyz
carystudio.com
kurogame.net
kurogame.com
```

具体子域可以反推服务用途：
- `*-datareceiver.aki-game.net` 实时数据/上报
- `prod-volcdn-gamestarter.kurogame.net` 启动器（VolcEngine CDN）
- `qcloud-sg-datareceiver.kurogame.xyz` 腾讯云新加坡数据接收
- `sdkapi.kurogame-service.com` SDK API
- `sdk-prod-cdn-aws.kurogame-service.com` AWS CDN（识别为下载，已纳入 download-cdn-exclude.list）

镜像仓库 heruhendri/CONFIG-VPN 与 heruhendri/OpenWrt 内容一致，互为副本。

## 6. UIGF-org/mihoyo-api-collect

仓库：https://github.com/UIGF-org/mihoyo-api-collect（米哈游 API 文档汇总）

文件：`other/launcher.md`

抓取：
```
gh api repos/UIGF-org/mihoyo-api-collect/contents/other/launcher.md
```

抽取出的全部官方启动器/资源相关 host：
```
api-launcher.mihoyo.com
autopatchcn.yuanshen.com
bbs.mihoyo.com
bh3-launcher-static.mihoyo.com
hk4e-launcher-static.hoyoverse.com
hkrpg-launcher-static.hoyoverse.com
launcher-webstatic.mihoyo.com
sdk-os-static.mihoyo.com
sdk-static.mihoyo.com
webstatic.mihoyo.com
www.miyoushe.com
ys.mihoyo.com
```

这 12 条是文档明示的"启动器/版本资源/网页静态"接口。已据此构造 `download-cdn-exclude.list` 中的精确 DOMAIN 例外。

## 7. DevilProMT/wicked-waifus-rs（鸣潮真实官方配置副本）

仓库：https://github.com/DevilProMT/wicked-waifus-rs

文件：`assets/config/index.json`（私服项目复制的真实官方客户端 config，含完整 CDN 与资源端点列表）

抓取：
```
gh api repos/DevilProMT/wicked-waifus-rs/contents/assets/config/index.json
```

抽取的所有官方 host：
```
https://aki-gm-resources-back-beta.aki-game2.com
https://aki-gm-resources-back-qiniu.aki-game.com
https://aki-gm-resources-back.aki-game.com
https://aki-gm-resources-beta.aki-game2.com
https://cdn-aliyun-cn-mc.aki-game.com
https://cdn-huoshan-cn-mc.aki-game.com
https://cdn-qcloud-cn-mc.aki-game.com
```

## 8. Wuthery/kuro.py（鸣潮 Python 客户端）

仓库：https://github.com/Wuthery/kuro.py（Wuthery 维护的 Kuro/鸣潮 API 客户端）

文件：`kuro/client/routes.py`

抓取：
```
gh api repos/Wuthery/kuro.py/contents/kuro/client/routes.py
```

唯一 host 列表（GET/POST 路由的 base）：
```
aki-gm-resources-back.aki-game.com
aki-gm-resources-back.aki-game.net
api.kurobbs.com
gar-service.aki-game.net
gmserver-api.aki-game2.net
hw-media-cdn-mingchao.kurogame.com
pc-launcher-sdk-api.kurogame.net
prod-alicdn-gamestarter.kurogame.com
prod-cn-alicdn-gamestarter.kurogame.com
sdkapi.kurogame-service.com
```

注释明确：
```
aki-game.net  → Global server → gmserver-api.aki-game2.net
aki-game.com  → CN server     → gmserver-api.aki-game2.com
```

## 9. TomyJan/Kuro-API-Collection（库街区 API 文档）

仓库：https://github.com/TomyJan/Kuro-API-Collection

`api.kurobbs.com` 是库街区/账号系统的根域；多个用户/玩家/活动 API 均挂在此。

## 10. 多个鸣潮抽卡导出工具一致引用

横向核实 `aki-game2.com` / `aki-game2.net`：
- `leck995/WutheringWavesTool/src/main/java/com/kuro/kujiequ/ApiConfig.java`
- `Loping151/XutheringWavesUID/.../api.py`
- `CM-Edelweiss/WutheringWavesUID/.../api.py`
- `tyql688/ams-plugin/lib/api/consts.js`
- `bingxl/wwtool/wuwa/card/constant.go`
- `erzaozi/waves-plugin/apps/Help.js`（教用户在 Stream 抓包里找 `gmserver-api.aki-game2.com`）
- `Ikram001/wuwa-pull-tracker-local/server/src/urlFinder.ts`（明确写 CN/Global 区分）

## 11. trip14nm/pic2 · wuwa_domain.yaml

文件 payload：
```
+.aki-game.net
+.aki-game2.net
+.kurogames.net
+.kurogames.xyz
+.kurogame-service.net
```

注：本表只采纳 DNS 已解析或 GitHub 抓包/官方配置中明确出现的域；`kurogames.xyz`、`kurogame-service.net` DNS 未解析（无 A 记录），暂不收录。`kurogames.net` 已解析至 8.219.159.5（阿里云海外），收录但标注用途待查。

## 12. archive.org 公开下载 URL

`autopatchcn.yuanshen.com` 实际下载链接示例：
- https://autopatchcn.yuanshen.com/client_app/download/pc_zip/20240412191759_M9P2jcmDvFitX55A/YuanShen_4.6.0.zip.004
- https://autopatchcn.yuanshen.com/client_app/download/launcher/20250904181150_i1GoRziLz9pCtFhs/pcbackup316/yuanshen_setup_20250902.exe

均直指客户端 zip / 安装包，证明 `autopatch*` 子域是下载 CDN 而非游玩。
