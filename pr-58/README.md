# 升级闪光把 II 级误读成 III 级后停机

对应 PR：https://github.com/ArkStrongholdRL/ArkHarness/pull/58

- 20:13:56.45 第 6 回合点击升级，I 级升 II 级。
- 20:13:56.605 读到闪白的一帧：`Screen.ShopLevelStroke` 左 460、右 454、中 110，全部超过阈值，返回 III 级。
- 20:13:56.93 停机：`Unexpected shop level 3 after an interrupted upgrade from 1`。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 整局的 MaaFramework 日志，从接管到停机 |
| `game01/decisions.jsonl` | 整局的观测、决策和执行结果 |
| `images/2026.12.25-20.13.56.889850_DeviceCache.png` | 停机截图，升级卡正在闪白 |
| `images/stop-r6.png` | 稳定后的画面，显示 LEVEL II |
| `images/r4-*`、`images/r5-*` | 同一局里商店读取告警的截图 |
| `repro/flash_replay.py` | 离线回放脚本，不连设备。路径按本机写死，使用前要改 |

昵称和 Windows 用户名已替换。
