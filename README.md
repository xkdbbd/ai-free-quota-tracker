# AI Free Quota Tracker · AI 免费额度追踪器

追踪主流 AI 平台（视频 / 生图 / API）的免费额度规则：每天给多少、怎么领、什么时候清零、能不能攒。
Tracks free-tier rules of major AI platforms (video / image / API): daily quota, how to claim, when it expires, whether it accumulates.

**核心发现（2026-12-14 核实）：没有一家能靠每日领取攒余额——每日额度全部当天清零。**
**Key finding (verified 2026-12-14): no platform lets daily claims accumulate — every daily quota expires the same day.**

正确用法：要用那天先登录触发当日额度；每月一次的（如可灵体验包）设日历提醒。每天打卡囤分是白费功夫。

## 规则一览（2026-12-14 核实）

| 平台 | 公司 | 免费额度 | 重置 | 领取方式 | 过期 |
|---|---|---|---|---|---|
| 即梦 Jimeng | 字节跳动 | 每日登录赠送积分（官方不公布数量） | 每日 | 登录触发 | 当日24:00清零 |
| PixVerse | 爱诗科技 | 30 credits/天 | 每日 | 登录触发（北京时间08:00后） | 当天过期 |
| 哩布哩布 LiblibAI | LiblibAI | 20积分/天（约40图/2视频） | 每日 | 登录触发 | 当天23:59到期 |
| 魔搭 ModelScope | 阿里巴巴 | 200魔粒/天（绑阿里云+50） | 每日 | 登录触发 | 当日有效 |
| Leonardo | Leonardo.Ai | 150 Fast Tokens/天 | 每日 | 自动重置 | 不结转 |
| Krea | Krea | 100 units/天（官方口径，待实测） | 每日 | 自动refill | 不结转 |
| 可灵 Kling | 快手 | 无每日免费；每月手动领体验包 | 每月 | 手动领取 | 领取后1个月有效 |
| 海螺 Hailuo | MiniMax | 仅新用户一次性试用包 | 一次性 | 注册发放 | 3天过期 |
| 火山方舟 | 字节跳动 | 每模型一次性50万token | 一次性 | 手动开通 | 以控制台为准 |
| Vidu | 生数科技 | 签到规则官方不公布（待实测） | 待核实 | 待核实 | 待核实 |
| 通义万相 | 阿里巴巴 | 签到规则官方不公布（待实测） | 待核实 | 待核实 | 待核实 |

机器可读数据：`data/platforms.json`（含登录方式、地区、官网链接）。

## 查询 / Query
```bash
python3 query.py          # 全部 / all
python3 query.py daily    # 每日重置 / daily-reset only
python3 query.py login    # 登录触发发放 / login-triggered
python3 query.py 可灵      # 按名称/公司/类别搜索
```

## 维护 / Maintenance
- 每周复核官方规则，变更记入 [CHANGELOG](CHANGELOG.md)，数据 `updated` 字段为核实日期。
- 免费政策变得很快，数字以各平台账户页为准。
- 欢迎 PR 补充平台或纠正规则，请附官方来源链接，见 [CONTRIBUTING](CONTRIBUTING.md)。

## License
MIT
