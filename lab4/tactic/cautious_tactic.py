from ..combat.combatant import Combatant
from .action import Action
from .tactic import Tactic


class CautiousTactic(Tactic):
    @property
    def code(self) -> str:
        return "cautious"

    @property
    def display_name(self) -> str:
        return "Осторожность"

    @property
    def description(self) -> str:
        return "уходить в оборону в чётных раундах при здоровье ниже 40%"

    def choose_action(self, round: int, hero: Combatant, enemy: Combatant) -> Action:
        if hero.health < hero.max_health * 0.4 and round % 2 == 0:
            return Action.DEFEND
        return Action.ATTACK
