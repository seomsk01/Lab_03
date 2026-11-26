import json

import pytest

from classroom_catalog.catalog import Catalog
from classroom_catalog.errors import (
    CorruptedFileError,
    UnsupportedFormatVersionError,
)
from classroom_catalog.models import Classroom
from classroom_catalog.storage import load_catalog, save_catalog


def test_json_round_trip(tmp_path):
    """Проверяет сохранение каталога и последующую загрузку данных"""
    catalog = Catalog()

    classroom1 = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)
    classroom2 = Classroom("102", "Компьютерная", "Практика", 2021, 30, False)

    catalog.add(classroom1)
    catalog.add(classroom2)

    file_path = tmp_path / "catalog.json"

    save_catalog(catalog, file_path)

    new_catalog = Catalog()
    load_catalog(new_catalog, file_path)

    assert len(new_catalog) == 2
    assert new_catalog.get("101").name == "Лекционная"
    assert new_catalog.get("102").name == "Компьютерная"
    assert new_catalog.get("101").capacity == 60
    assert new_catalog.get("102").has_projector is False


def test_corrupted_json(tmp_path):
    """Проверяет исключение при загрузке повреждённого JSON"""
    file_path = tmp_path / "catalog.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    catalog = Catalog()

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, file_path)


def test_unsupported_format_version(tmp_path):
    """Проверяет исключение при загрузке JSON с неизвестной версией формата"""
    file_path = tmp_path / "catalog.json"

    data = {
        "format_version": 2,
        "classrooms": [],
    }

    file_path.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    catalog = Catalog()

    with pytest.raises(UnsupportedFormatVersionError):
        load_catalog(catalog, file_path)


def test_no_partial_change_after_load_error(tmp_path):
    """Проверяет, что ошибка загрузки не изменяет существующий каталог"""
    catalog = Catalog()

    classroom = Classroom("101", "Лекционная", "Лекция", 2020, 60, True)
    catalog.add(classroom)

    file_path = tmp_path / "catalog.json"

    data = {
        "format_version": 1,
        "classrooms": [
            {
                "id": "102",
                "name": "Компьютерная",
                "category": "Практика",
                "year": 2021,
                "capacity": 30,
                "has_projector": False,
            },
            {
                "id": "",
                "name": "Некорректная",
                "category": "Практика",
                "year": 2022,
                "capacity": 20,
                "has_projector": False,
            },
        ],
    }

    file_path.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    with pytest.raises(CorruptedFileError):
        load_catalog(catalog, file_path)

    assert len(catalog) == 1
    assert "101" in catalog
    assert "102" not in catalog
    assert catalog.get("101") is classroom
