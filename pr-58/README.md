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

## 第二次停机（2026-12-25 23:32:54，规程 20，第 3 回合）

第一版修复已经在用，仍把 II 读成 III，报同样的错误。这一帧的闪光正在变暗：`Screen.ShopLevelFlash` 数到 228，低于当时的阈值 232，没有拦住；笔画判断左 425、右 417、中 145，全部命中。

- `regulation20/`：这次停机前后的日志、整局决策和停机时的存档。
- `pictures/`：两次停机的闪光帧和稳定后的画面。
- `repro/flash_fade_replay.py`：回放两次闪光，并按两张真实画面混合出变暗的过程。把脚本放进仓库的 `.local`，环境变量 `REPORT` 设为 `pictures` 目录，在仓库根目录运行。
