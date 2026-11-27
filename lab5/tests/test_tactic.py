from unittest.mock import Mock

import pytest

from ..combat.battle import Battle
from ..combat.combatant import Combatant
from ..combat.event_type import EventType
from ..enemy.goblin import Goblin
from ..tactic.action import Action
from ..tactic.cautious_tactic import CautiousTactic
from ..tactic.tactic import Tactic


class TestTactic:
    @pytest.mark.parametrize(
        ("health", "round_number", "expected_action"),
        [
            (39, 2, Action.DEFEND),
            (39, 3, Action.ATTACK),
            (40, 2, Action.ATTACK),
        ],
    )
    def test_cautious_tactic_chooses_action(
        self,
        health: int,
        round_number: int,
        expected_action: Action,
    ) -> None:
        
        # arrange
        hero = Mock(spec=Combatant)
        hero.health = health
        hero.max_health = 100
        enemy = Goblin()
        tactic = CautiousTactic()

        # act
        action = tactic.choose_action(round_number, hero, enemy)

        # assert
        assert action is expected_action

    def test_battle_uses_supplied_tactic(self) -> None:
        # arrange
        hero = Goblin()
        enemy = Goblin()
        tactic = Mock(spec=Tactic)
        tactic.choose_action.return_value = Action.DEFEND
        battle = Battle(hero, enemy, tactic)
        # act
        report = battle.run()
        # asset
        tactic.choose_action.assert_any_call(1, hero, enemy)
        assert report.events[0].type is EventType.DEFEND