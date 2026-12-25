# 接管时本局信息面板没关上，认不出指挥官后停机

- 20:39:58.344 接管时打开本局信息面板读取首领。
- 20:39:59.513 点击关闭。
- 20:39:59.848 开始认指挥官头像，最多等 100 ms，这时面板还在。
- 20:39:59.974 停机：`No commander portrait matched on the preparation HUD`。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 接管到停机的 MaaFramework 日志 |
| `game05/decisions.jsonl` | 这次接管的记录，接管不写存档 |
| `images/final-ready.png` | 面板关上之后的第 15 回合准备界面 |
| `repro/attach_replay.py` | 离线回放脚本。路径按本机写死，使用前要改 |

昵称和 Windows 用户名已替换。
