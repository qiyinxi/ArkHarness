# 道具说明盖住装备槽，穿戴高亮认不出

规程 15 第 12 回合，把「寻呼模块」拖给手牌第一格的干员时停机。

- `maafw.log`：21:02:30 至 21:06:24。21:02:34 到 21:02:37 是停机前的 3 秒，21:06:22 是重启后同一个动作成功。
- `game06/`：整局逐步决策和存档。停机在 `decisions.jsonl` 第 230 行。
- `images/covered-slot.png`：停机画面的局部放大，红框是要认的装备槽。
- `repro/drag_replay.py`：用真实的 `equip_to_hand` 流程离线拖一遍，看在哪里松手。
- `repro/unlit.py`：合成「槽没亮、背后是青色地面」的画面，确认不会提前松手。
- `repro/margins.py`：统计本机留存的 1280x720 截图里每个手牌格位的得分，路径要按自己的目录改。

脚本放到仓库的 `.local/` 里，在仓库根目录运行。需要私有测试集里的 `ADB/Official_CN/preparation/equipment-target-highlight-missed.png` 和 `equipment-hover.png`。停机原图只在测试集里，这里不附。

21:02 停机时跑的是 af5d410，还没有暗格判断。21:06 的本机分支带了 #57 里的暗格判断，并把阈值放宽到 0.70 和 350：槽框得分 0.773，高亮 708 像素。
