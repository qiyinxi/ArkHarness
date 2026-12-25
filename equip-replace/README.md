# 消耗类道具拖给装备已满的干员，等不到替换弹窗后停机

- 20:39:16 第 15 回合买下「驮兽储蓄罐」，资金 7 变 4。
- 20:39:17.825 到 19.059 拖给已有两件装备的溯光星源。
- 20:39:19.468 到 24.067 等「装备已满」弹窗，读了 43 次都没有。
- 20:39:24 停机：`Equipment choice input did not complete for 替换装备 / 装备替换 / 请选择要替换的装备`。
- 停机截图里道具已经不在装备栏，资金是 6，说明道具当时就消耗掉了。

| 文件 | 内容 |
| --- | --- |
| `maafw.log` | 从购买到停机的 MaaFramework 日志 |
| `game04/` | 整局的 `decisions.jsonl` 和 `state.json` |
| `images/2026.12.25-20.39.24.68_EquipChoice.Start.png` | 停机截图 |
| `images/stop-run5.png` | 停机几秒后的画面 |
| `repro/replay_equip.py` | 离线回放脚本。路径按本机写死，使用前要改 |

昵称和 Windows 用户名已替换。

## 新增的回放

`repro/replay_settle.py` 是没有看到装备结果的用例，`replay_review.py` 是前几轮评审提到的用例，`replay_effects.py` 检查各种消耗效果。

`replay_keep.py` 是未确认记录的用例：停机、存档、继续对局后记录仍在，以及同名金装数量变化。`settle_rows.py` 用手写的读取结果检查结算规则。

路径按本机写死，使用前要改。替换弹窗和整备结束的过渡画面是画出来的，不是实机画面。
