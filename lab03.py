# pyright: strict

from __future__ import annotations
from dataclasses import dataclass
from enum import StrEnum, auto
from random import Random
from typing import Protocol

class MoleState(StrEnum):
    INACTIVE = 'inactive'
    ACTIVE = 'active'
    HIT = 'hit'

class Mole(Protocol):
    def __init__(self):
        self._active_turns: int
        self._hit_points: int
        self._base_turns_active: int
        self._base_hit_points: int
        self.points: int
        self.state: MoleState
        
    @property
    def base_hit_points(self) -> int:
        ...

    @property
    def base_turns_active(self) -> int:
        ...

    def spawn(self) -> None:
        ...
    
    def pop_up(self) -> None:
        ...

    def hide(self) -> None:
        ...
    
    def receive_hit(self) -> int:
        ...

    def update_next_turn_state(self):
        ...
    

class Hammer(Protocol):
    def __init__(self):
        self.power: int
        self.width: int

class WhacAMoleConfig:
    def __init__(self, mole_counts: dict[Mole, int], turns: int, rng: Random):
        self.mole_counts = mole_counts
        self.turns = turns
        self.rng = rng
        if len(self.mole_counts) < 6:
            assert ValueError

class SimpleHammer:
    def __init__(self):
        self.power = 1
        self.width = 1

class SimpleMole:
    def __init__(self):
        self._active_turns: int = 2
        self._hit_points: int = 1
        self._base_turns_active: int = 2
        self._base_hit_points: int = 1
        self.points: int = 1
        self.state: MoleState = MoleState.INACTIVE

    @property
    def base_hit_points(self) -> int:
        return self._base_hit_points

    @property
    def base_turns_active(self) -> int:
        return self._base_turns_active
        
    def spawn(self) -> None:
        self.state = MoleState.ACTIVE
        self._hit_points = self._base_hit_points
        self._active_turns = self.base_turns_active
    
    def pop_up(self) -> None:
        self._state = MoleState.ACTIVE

    def hide(self) -> None:
        self._state = MoleState.INACTIVE
    
    def receive_hit(self) -> int:
        self._state = MoleState.HIT
        return self.points

    def update_next_turn_state(self):
        if self._hit_points == 0:
            self.hide()


class WhacAMoleModel:
    def __init__(self, config: WhacAMoleConfig, hammer: Hammer):
        self._config = config
        self._hammer = hammer
        self._turn = 1
        self._moles: list[Mole] = mole
        self._total_points = 0
        self._is_game_over = False

    @property
    def moles(self) -> list[Mole]:
        return self._moles
    
    @property
    def current_turn(self) -> int:
        return self._turn
    
    @property
    def total_points(self) -> int:
        return self._total_points

    @property
    def is_game_over(self) -> bool:
        return self._is_game_over

    def process_hit(self, i: int) -> None:
        ...

    def start_turn(self) -> None:
        ...

    def finish_turn(self) -> None:
        self._turn += 1

class WhacAMoleView:
    def ask_for_hole_to_hit(self):
        return int(input('Enter the hole you want to whack'
                         ' (0-indexed): '))

    def display_turn(self, model: WhacAMoleModel):
        print(f'Turn {model.current_turn}')
        print(f'Points: {model.total_points}')
        print(' '.join([self._display_mole(mole) for mole in model.moles]))
        # print(' '.join([str(i) for i in range(len(model.moles))]))

    def _display_mole(self, mole: Mole) -> str:
        match mole.state:
            case MoleState.INACTIVE:
                return '_'
            case MoleState.HIT:
                return 'x'
            case MoleState.ACTIVE:
                return '🟤'
            case _:
                raise ValueError

class WhacAMoleController:
    def __init__(self, model: WhacAMoleModel, view: WhacAMoleView):
        self._model = model
        self._view = view

    def start(self):
        model = self._model
        view = self._view

        while not model.is_game_over:
            model.start_turn()
            view.display_turn(model)
            idx = view.ask_for_hole_to_hit()
            model.process_hit(idx)
            view.display_turn(model)
            model.finish_turn()