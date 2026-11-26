import json

from .catalog import Catalog
from .errors import (
    CorruptedFileError,
    DuplicateIdError,
    InvalidEntityError,
    UnsupportedFormatVersionError,
)
from .models import Classroom


def save_catalog(catalog, file_path):
    """Сохраняет каталог аудиторий в JSON-файл.

    Записывает версию формата и данные каждой аудитории.
    """
    data = {"format_version": 1, "classrooms": []}

    for classroom in catalog:
        classroom_data = {
            "id": classroom.id,
            "name": classroom.name,
            "category": classroom.category,
            "year": classroom.year,
            "capacity": classroom.capacity,
            "has_projector": classroom.has_projector,
        }

        data["classrooms"].append(classroom_data)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_catalog(catalog, file_path):
    """Загружает данные из JSON-файла в существующий каталог

    Сначала проверяет данные во временном каталоге и только после
    успешной загрузки заменяет содержимое исходного каталога
    """
    with open(file_path, "r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            raise CorruptedFileError("The JSON file is corrupted.")

    if not isinstance(data, dict):
        raise CorruptedFileError("Invalid JSON structure.")

    if "format_version" not in data or "classrooms" not in data:
        raise CorruptedFileError("Required keys are missing.")

    if type(data["format_version"]) is not int:
        raise CorruptedFileError("Invalid format version value.")

    if data["format_version"] != 1:
        raise UnsupportedFormatVersionError("Unsupported format version.")

    if not isinstance(data["classrooms"], list):
        raise CorruptedFileError("Classrooms must be a list.")

    temp_catalog = Catalog()

    try:
        for item in data["classrooms"]:
            if not isinstance(item, dict):
                raise CorruptedFileError("Classroom data must be a dictionary.")

            classroom = Classroom(
                item["id"],
                item["name"],
                item["category"],
                item["year"],
                item["capacity"],
                item["has_projector"],
            )

            temp_catalog.add(classroom)

    except KeyError, TypeError, InvalidEntityError, DuplicateIdError:
        raise CorruptedFileError("Invalid classroom data in JSON file.")

    catalog._items = temp_catalog._items
