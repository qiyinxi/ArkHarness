# 账本记着召唤物，但那格已经空了，点开没反应后停机

- 21:28:25 第 6 回合领完招募奖励，整备区标脏，需要重读。
- 21:28:27.609 扫描整备区，第 7 格（编号 6）读成空格，识别得分 0.91，采用线 0.80。
- 账本认为这一格放着召唤物 `token_10037_mitm_trshrb`，所以不采用空格的结果，点开确认。
- 21:28:32 点开后没有任何详情，停机：`Hand slot 6 could not be read`。
- 画面上这个召唤物（樱桃三号）在第 10 格（编号 9）。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 第 5 回合部署渡桥到停机的 MaaFramework 日志 |
| `game07/` | 整局的 `decisions.jsonl` 和 `state.json`。`state.json` 是续打后的存档 |
| `images/2026.12.25-21.28.32.12_Hand.Pick.png` | 停机截图 |
| `repro/vacant_replay.py` | 离线回放脚本，第一个参数是停机截图 |

昵称和 Windows 用户名已替换。

## 新增的回放

`repro/summon_replay.py` 是二次读取的用例，包括「小召唤物初扫误读为空、点击没生效」。参数依次是停机截图和 `images/drawn-no-summon.png`。

`drawn-no-summon.png` 是画出来的，不是实机画面：用 `repro/draw.py` 把第 7 格的空冰砖贴到第 10 格上。
