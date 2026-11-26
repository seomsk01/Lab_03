import pytest

from classroom_catalog.errors import InvalidEntityError
from classroom_catalog.models import Classroom


def test_create_valid_classroom():
    """Проверяет создание аудитории с корректными данными"""
    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)

    assert classroom.id == "101"
    assert classroom.name == "Лекционная"
    assert classroom.category == "Лекция"
    assert classroom.year == 2020
    assert classroom.capacity == 60
    assert classroom.has_projector is True


def test_create_invalid_classroom():
    """Проверяет возникновение исключения при создании аудитории с пустым ID"""
    with pytest.raises(InvalidEntityError):
        Classroom("", "Лекционная", "Лекция", 2020, 60, True)
