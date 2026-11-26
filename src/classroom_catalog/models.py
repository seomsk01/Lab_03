from dataclasses import dataclass

from .errors import InvalidEntityError


@dataclass(init=False)
class Classroom:
    id: str
    name: str
    category: str
    year: int
    capacity: int
    has_projector: bool

    def __init__(
        self,
        id: str,
        name: str,
        category: str,
        year: int,
        capacity: int,
        has_projector: bool,
    ) -> None:
        """Создаёт аудиторию и проверяет переданные значения."""
        self._id = id
        self._name = name
        self._category = category
        self._year = year
        self._capacity = capacity
        self._has_projector = has_projector

    @property
    def _id(self) -> str:
        """Возвращает уникальный идентификатор аудитории."""
        return self.id

    @_id.setter
    def _id(self, value: str) -> None:
        """Устанавливает идентификатор после проверки его корректности."""
        if not isinstance(value, str):
            raise InvalidEntityError("ID must be a string.")

        if not value.strip():
            raise InvalidEntityError("ID cannot be empty.")

        self.id = value.strip()

    @property
    def _name(self) -> str:
        """Возвращает название аудитории."""
        return self.name

    @_name.setter
    def _name(self, value: str) -> None:
        """Устанавливает название после проверки его корректности."""
        if not isinstance(value, str):
            raise InvalidEntityError("Name must be a string.")

        if not value.strip():
            raise InvalidEntityError("Name cannot be empty.")

        self.name = value.strip()

    @property
    def _category(self) -> str:
        """Возвращает категорию аудитории."""
        return self.category

    @_category.setter
    def _category(self, value: str) -> None:
        """Устанавливает категорию после проверки её корректности."""
        if not isinstance(value, str):
            raise InvalidEntityError("Category must be a string.")

        if not value.strip():
            raise InvalidEntityError("Category cannot be empty.")

        self.category = value.strip()

    @property
    def _year(self) -> int:
        """Возвращает год создания или основания аудитории."""
        return self.year

    @_year.setter
    def _year(self, value: int) -> None:
        """Устанавливает год после проверки его корректности."""
        if type(value) is not int:
            raise InvalidEntityError("Year must be an integer.")

        if value <= 0:
            raise InvalidEntityError("Year must be a positive integer.")

        self.year = value

    @property
    def _capacity(self) -> int:
        """Возвращает вместимость аудитории."""
        return self.capacity

    @_capacity.setter
    def _capacity(self, value: int) -> None:
        """Устанавливает вместимость после проверки её корректности."""
        if type(value) is not int:
            raise InvalidEntityError("Capacity must be an integer.")

        if value <= 0:
            raise InvalidEntityError("Capacity must be a positive integer.")

        self.capacity = value

    @property
    def _has_projector(self) -> bool:
        """Возвращает информацию о наличии проектора."""
        return self.has_projector

    @_has_projector.setter
    def _has_projector(self, value: bool) -> None:
        """Устанавливает наличие проектора после проверки значения."""
        if type(value) is not bool:
            raise InvalidEntityError("Has_projector must be a boolean value.")

        self.has_projector = value
