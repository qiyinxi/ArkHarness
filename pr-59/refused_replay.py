"""Offline: the refused-upgrade guard, including a price that really drops in the same round.

Run with the worktree under test as the working directory and PYTHONPATH=.
"""
from types import SimpleNamespace

from harness.core.checkpoint import GameState
from harness.live import Live

live = Live.__new__(Live)
live.state = GameState(game=3, round=6, shop_level=3)
live.reader = SimpleNamespace(shop_level_hint=None, stage_hint=None)
STAGE = "act3autochess_m03"


def click(level, funds, price, *, seen_level=None, seen_funds=None):
    """One upgrade click at this quote, then the shop observation that follows it."""
    live._record_level({"before": {"round": live.state.round, "level": level, "funds": funds}, "after": {}}, price)
    seen = {"level": level if seen_level is None else seen_level, "slots": [{}]}
    live.apply_observation({"match": {"round": live.state.round, "stageId": STAGE},
                            "self": {"funds": funds if seen_funds is None else seen_funds, "shop": seen}})


def shown(level, funds, price):
    """The upgrade price the policy gets for a quote read from the screen."""
    refused = live.refused_upgrade_price(live.state.round, level, funds, price)
    return max(price, refused) if refused else price


def check(label, got, want):
    print("ok  " if got == want else "FAIL", label, "->", got)
    if got != want:
        raise SystemExit(1)


click(3, 1, 1)
check("11 read as 1, refused once: still 1", shown(3, 1, 1), 1)
click(3, 1, 1)
check("refused twice: above the 1 fund held", shown(3, 1, 1), 2)
check("same quote, funds went up to 5: may try again", shown(3, 5, 1), 1)
check("correct quote 11 now read", shown(3, 1, 11), 11)

live.state = GameState(game=3, round=7, shop_level=3)
live._upgrade_refused = None, 0
click(3, 10, 1)
click(3, 10, 1)
check("10 funds, 11 read as 1, refused twice", shown(3, 10, 1), 11)
check("passive lowers the price to 8, 8 funds left: upgrade offered", shown(3, 8, 8), 8)
check("price drops while the misread stays 1", shown(3, 8, 1), 11)
click(3, 8, 8, seen_level=4, seen_funds=0)
check("upgrade accepted, counter cleared", (live.state.shop_level, live._upgrade_refused), (4, (None, 0)))

live.state = GameState(game=3, round=8, shop_level=3)
click(3, 9, 4, seen_funds=5)
check("balance changed: not a refusal", live._upgrade_refused, (None, 0))
