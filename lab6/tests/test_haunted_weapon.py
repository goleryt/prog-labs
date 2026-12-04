from ..enemy.haunted_weapon import HauntedWeapon
from ..item.default_catalog import IRON_SWORD, create_default_catalog
from unittest.mock import Mock

from ..combat.hit import Hit
from ..item.weapon import Weapon

class TestAdapter:

    def test_initial_health_matches_weapon_damage(self) -> None:
        # arrange
        catalog = create_default_catalog()
        weapon = catalog.create_weapon(IRON_SWORD)

        expected_health = weapon.damage * 5

        # act
        enemy = HauntedWeapon(weapon)

        # assert
        assert enemy.max_health == expected_health
        assert enemy.health == expected_health

    def test_recieve_hit_reduce_health(self) -> None:

        # arrange
        catalog = create_default_catalog()
        weapon = catalog.create_weapon(IRON_SWORD)

        enemy = HauntedWeapon(weapon)
        health_before_strike = enemy.health

        # act
        enemy.receive_hit(10)

        # assert
        assert health_before_strike == enemy.health + 10

    def test_roll_damage_delegates_to_weapon(self) -> None:
        # arrange
        weapon = Mock(spec=Weapon)
        weapon.damage = 10
        expected_hit = Hit(12, True)
        weapon.roll_damage.return_value = expected_hit
        
        # act
        enemy = HauntedWeapon(weapon)
        actual_hit = enemy.roll_damage()

        # assert
        weapon.roll_damage.assert_called_once_with()
        assert actual_hit is expected_hit
