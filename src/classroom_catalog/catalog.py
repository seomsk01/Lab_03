from .errors import (
    DuplicateIdError,
    InvalidEntityError,
    ItemNotFoundError,
)
from .models import Classroom


class Catalog:
    """Каталог для хранения и поиска учебных аудиторий"""

    def __init__(self):
        """Создаёт пустой каталог аудиторий"""
        self._items = {}

    def add(self, item) -> None:
        """Добавляет аудиторию в каталог

        Raises:
            InvalidEntityError: Если объект не является экземпляром Classroom
            DuplicateIdError: Если аудитория с таким ID уже существует
        """
        if not isinstance(item, Classroom):
            raise InvalidEntityError("Item must be an instance of Classroom.")

        if item.id in self:
            raise DuplicateIdError(
                f"Item with ID '{item.id}' already exists in the catalog."
            )

        self._items[item.id] = item

    def get(self, item_id):
        """Возвращает аудиторию по её ID

        Raises:
            ItemNotFoundError: Если аудитория с указанным ID не найдена
        """
        if item_id not in self._items:
            raise ItemNotFoundError(
                f"Item with ID '{item_id}' not found in the catalog."
            )

        return self._items[item_id]

    def remove(self, item_id):
        """Удаляет аудиторию из каталога по её ID

        Raises:
            ItemNotFoundError: Если аудитория с указанным ID не найден
        """
        if item_id not in self._items:
            raise ItemNotFoundError(
                f"Item with ID '{item_id}' not found in the catalog."
            )

        del self._items[item_id]

    def find_by_category(self, category):
        """Возвращает список аудиторий указанной категории"""
        result = []

        for item in self._items.values():
            if category == item.category:
                result.append(item)

        return result

    def find_by_name(self, query):
        """Ищет аудитории по полному имени без учёта регистра"""
        result = []

        for item in self._items.values():
            if query.lower() == item.name.lower():
                result.append(item)

        return result

    def __len__(self):
        """Возвращает количество аудиторий в каталоге"""
        return len(self._items)

    def __iter__(self):
        """Перебирает аудитории в порядке их добавления в каталог"""
        yield from self._items.values()

    def __contains__(self, item_id):
        """Проверяет наличие аудитории с указанным ID в каталоге"""
        return item_id in self._items
