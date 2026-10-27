from abc import ABC, abstractmethod


class Pet(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_age_in_human_years(self) -> int:
        pass

    @abstractmethod
    def get_age(self) -> int:
        pass

    @abstractmethod
    def express(self) -> None:
        pass


class Animal(Pet):
    def __init__(self, name: str, age: int) -> None:
        self._name = name
        self._age = age

    def get_name(self) -> str:
        return self._name

    def get_age(self) -> int:
        return self._age

    def happy_birthday(self) -> None:
        self._age += 1

class Parrot(Animal):
    def get_age_in_human_years(self) -> int:
        return self.get_age() * 5

    def express(self) -> None:
        print(f'{self.get_name()}: "Привет!"')
        print(r"""
        \
        (o>
        \\_//)
        \_/_)
        _|_
        """)


class Turtle(Animal):
    def get_age_in_human_years(self) -> int:
        age = self.get_age()
        if age <= 0:
            return 0
        return 15 + (age - 1) * 2

    def express(self) -> None:
        print(f'{self.get_name()}: "Я черепаха"')
        print(r"""
        _____     ____
        /     \   |  o |
        |       | / ___\|
        |_______|/
        |_|_| |_|_|
        """)


class Person:
    def __init__(self, name: str, pet: Pet | None = None) -> None:
        self._name = name
        self._pet = pet

    def set_pet(self, pet: Pet) -> None:
        self._pet = pet

    def get_pet_info(self) -> None:
        if self._pet is None:
            print(f"Владелец: {self._name}. Питомца пока нет.")
            return

        print(f"Владелец: {self._name}")
        print(f"Кличка питомца: {self._pet.get_name()}")
        print(f"Возраст (в годах): {self._pet.get_age()}")
        print(
            "Возраст в человеческих годах: "
            f"{self._pet.get_age_in_human_years()}"
        )
        self._pet.express()

    



kesha = Parrot("Кеша", 2)
kesha.happy_birthday()

jack = Person("Иван", kesha)
john = Person("Никита")

jack.get_pet_info()
print()

john.get_pet_info()
print()

john.set_pet(Turtle("Пашка", 4))
john.get_pet_info() 