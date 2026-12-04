import pytest

from ..item.default_catalog import (
    ELVEN_BOW,
    EMBER_STAFF,
    IRON_SWORD,
    PLATE_ARMOR,
    create_default_catalog,
)


@pytest.mark.parametrize(
    "item_code",
    [IRON_SWORD, ELVEN_BOW, EMBER_STAFF, PLATE_ARMOR]
)

class TestPrototype:

    def test_copy_creates_distinct_object(self, item_code: str) -> None:
        # arrange
        original = create_default_catalog().create(item_code)

        # act
        clone = original.copy()

        # assert
        assert clone is not original
        assert type(clone) is type(original)
        assert clone.code == original.code
        assert clone.name == original.name
        assert clone.price == original.price

    
    def test_copy_preserves_enchantments(self, item_code: str) -> None:

        # arrange
        original = create_default_catalog().create(item_code)

        # act
        enchantment = original.possible_enchantments[0]
        original.enchant(enchantment)
        clone = original.copy()

        # assert
        assert clone.enchantments == (enchantment, )


    def test_enchanting_copy_leaves_original_unchanged(self, item_code: str) -> None:
        original = create_default_catalog().create(item_code)
        clone = original.copy()
        enchantment = clone.possible_enchantments[0]

        clone.enchant(enchantment)

        assert clone.enchantments == (enchantment,)
        assert original.enchantments == ()