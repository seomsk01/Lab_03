import pytest

from classroom_catalog.catalog import Catalog
from classroom_catalog.errors import (
    DuplicateIdError,
    ItemNotFoundError,
)
from classroom_catalog.models import Classroom


def test_add_classroom():
    """Проверяет добавление аудитории в каталог"""
    catalog = Catalog()
    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)

    catalog.add(classroom)

    assert len(catalog) == 1
    assert "101" in catalog


def test_get_classroom():
    """Проверяет получение аудитории по ID"""
    catalog = Catalog()
    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)

    catalog.add(classroom)
    result = catalog.get("101")

    assert result is classroom


def test_remove_classroom():
    """Проверяет удаление аудитории из каталога"""
    catalog = Catalog()
    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)

    catalog.add(classroom)
    catalog.remove("101")

    assert len(catalog) == 0
    assert "101" not in catalog


def test_add_duplicate_id():
    """Проверяет запрет добавления аудиторий с одинаковым ID"""
    catalog = Catalog()

    classroom1 = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)
    classroom2 = Classroom("101", "Компьютерная", "Практика", 2022, 30, False)

    catalog.add(classroom1)

    with pytest.raises(DuplicateIdError):
        catalog.add(classroom2)


def test_get_missing_classroom():
    """Проверяет исключение при получении отсутствующей аудитории"""
    catalog = Catalog()

    with pytest.raises(ItemNotFoundError):
        catalog.get("999")


def test_remove_missing_classroom():
    """Проверяет исключение при удалении отсутствующей аудитории"""
    catalog = Catalog()

    with pytest.raises(ItemNotFoundError):
        catalog.remove("999")


def test_find_by_category():
    """Проверяет поиск аудиторий по категории"""
    catalog = Catalog()

    classroom1 = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)
    classroom2 = Classroom("102", "Большая лекционная", "Лекция", 2021, 100, True)
    classroom3 = Classroom("103", "Компьютерная", "Практика", 2022, 30, False)

    catalog.add(classroom1)
    catalog.add(classroom2)
    catalog.add(classroom3)

    result = catalog.find_by_category("Лекция")

    assert len(result) == 2
    assert classroom1 in result
    assert classroom2 in result
    assert classroom3 not in result


def test_find_by_name():
    """Проверяет поиск аудитории по полному имени без учёта регистра"""
    catalog = Catalog()

    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)

    catalog.add(classroom)

    result = catalog.find_by_name("ЛЕКЦИОННАЯ")

    assert len(result) == 1
    assert result[0] is classroom


def test_iteration_order():
    """Проверяет сохранение порядка добавления аудиторий при итерации"""
    catalog = Catalog()

    classroom1 = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)
    classroom2 = Classroom("102", "Компьютерная", "Практика", 2021, 30, False)
    classroom3 = Classroom("103", "Семинарская", "Семинар", 2022, 25, False)

    catalog.add(classroom1)
    catalog.add(classroom2)
    catalog.add(classroom3)

    result = list(catalog)

    assert result == [classroom1, classroom2, classroom3]
