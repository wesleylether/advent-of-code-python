import heapq
from dataclasses import dataclass, replace
from itertools import count

from modules import ints
from modules.advent_of_code import solve

SPELLS = {
    "magic_missile": 53,
    "drain": 73,
    "shield": 113,
    "poison": 173,
    "recharge": 229,
}
EFFECT_TIMERS = {
    "shield": "shield_timer",
    "poison": "poison_timer",
    "recharge": "recharge_timer",
}


@dataclass(frozen=True)
class GameState:
    boss_hp: int
    boss_damage: int
    player_hp: int = 50
    player_mana: int = 500
    shield_timer: int = 0
    poison_timer: int = 0
    recharge_timer: int = 0
    mana_spent: int = 0

    @property
    def key(self) -> tuple[int, ...]:
        return (
            self.player_hp,
            self.player_mana,
            self.boss_hp,
            self.shield_timer,
            self.poison_timer,
            self.recharge_timer,
        )

    @property
    def boss_dead(self) -> bool:
        return self.boss_hp <= 0

    @property
    def player_dead(self) -> bool:
        return self.player_hp <= 0

    def apply_effects(self) -> "GameState":
        return replace(
            self,
            boss_hp=self.boss_hp - (3 if self.poison_timer else 0),
            player_mana=self.player_mana + (101 if self.recharge_timer else 0),
            shield_timer=max(0, self.shield_timer - 1),
            poison_timer=max(0, self.poison_timer - 1),
            recharge_timer=max(0, self.recharge_timer - 1),
        )

    def can_cast(self, spell: str) -> bool:
        timer = EFFECT_TIMERS.get(spell)
        return self.player_mana >= SPELLS[spell] and (
            timer is None or getattr(self, timer) == 0
        )

    def cast(self, spell: str) -> "GameState":
        state = replace(
            self,
            player_mana=self.player_mana - SPELLS[spell],
            mana_spent=self.mana_spent + SPELLS[spell],
        )
        match spell:
            case "magic_missile":
                return replace(state, boss_hp=state.boss_hp - 4)
            case "drain":
                return replace(
                    state, boss_hp=state.boss_hp - 2, player_hp=state.player_hp + 2
                )
            case "shield":
                return replace(state, shield_timer=6)
            case "poison":
                return replace(state, poison_timer=6)
            case "recharge":
                return replace(state, recharge_timer=5)

    def boss_attack(self) -> "GameState":
        armor = 7 if self.shield_timer > 0 else 0
        return replace(
            self, player_hp=self.player_hp - max(1, self.boss_damage - armor)
        )


ParsedData = GameState


# Start coding here
# ==========================================================================
def parse(data) -> ParsedData:
    boss_hp, boss_damage = ints(data)
    return GameState(boss_hp=boss_hp, boss_damage=boss_damage)


def find_min_mana(initial: GameState, hard_mode: bool = False) -> int | float:
    tie_breaker = count()
    queue = [(0, next(tie_breaker), initial)]
    visited = set()

    while queue:
        _, _, state = heapq.heappop(queue)
        if state.key in visited:
            continue
        visited.add(state.key)

        if hard_mode:
            state = replace(state, player_hp=state.player_hp - 1)
            if state.player_dead:
                continue

        state = state.apply_effects()
        if state.boss_dead:
            return state.mana_spent

        for spell in filter(state.can_cast, SPELLS):
            after_spell = state.cast(spell)
            if after_spell.boss_dead:
                return after_spell.mana_spent

            boss_turn = after_spell.apply_effects()
            if boss_turn.boss_dead:
                return boss_turn.mana_spent

            boss_turn = boss_turn.boss_attack()
            if not boss_turn.player_dead:
                heapq.heappush(
                    queue, (boss_turn.mana_spent, next(tie_breaker), boss_turn)
                )

    return float("inf")


def part_one(data: ParsedData):
    return find_min_mana(data)


def part_two(data: ParsedData):
    return find_min_mana(data, hard_mode=True)


# Answers
# ==========================================================================
solve(part_one, parse)
solve(part_two, parse)
