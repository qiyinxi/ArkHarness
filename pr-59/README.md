# 升级价「11」读成「1」，反复点击升级

对应 PR：https://github.com/ArkStrongholdRL/ArkHarness/pull/59

- 20:18:59 第 6 回合用 `--attach --attach-stage M03` 接管，II 级，资金 9。
- 20:19:12 升到 III 级，资金剩 1，升级价实际是 11。
- 20:19:12.110 `Screen.UpgradePrice.1` 读成「1」，得分 0.834858。
- 20:19:13 起一直点击升级，约 1.4 秒一次，记录到 25 次。游戏提示「资金不足」，最后由人工结束进程。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 从接管到结束进程的 MaaFramework 日志 |
| `game03/decisions.jsonl` | 每次点击的观测、决策和执行结果 |
| `images/loop.png` | 反复点击时的画面，能看到「11」和「资金不足」 |
| `images/r4-*`、`images/r5-*` | 上一段运行里 I 级升级价的截图，用于对比新旧识别框 |
| `repro/price_check.py` | 新旧识别框对比和升级被拒绝的离线模拟。路径按本机写死，使用前要改 |

昵称和 Windows 用户名已替换。
