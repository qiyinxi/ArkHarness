# M03 场上站人后，`--attach` 认不出地图

- 20:17:48.224 和 .512 第 6 回合接管，`stage-m03-expanded-a` 得分 0.633 和 0.622，阈值 0.90，地图未识别。
- 20:17:48.87 停机：`地图未识别或不属于当前模式，请在接管当前局旁手选地图 (preparation, round None)`。
- 同一局第 1 回合空场时，同一模板得分 0.981，另一处 0.984。
- 回合号其实读到了 6，只是停机信息先于写入，所以显示 None。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 接管到停机的 MaaFramework 日志 |
| `game02/` | 这次接管的 `decisions.jsonl` 和 `state.json` |
| `images/2026.12.25-20.17.48.875641_DeviceCache.png` | 停机截图 |
| `images/reconnect2.png`、`stop-r6.png`、`now3.png`、`loop.png` | 同一回合的其他画面，两处射击台都站了人 |

昵称和 Windows 用户名已替换。
