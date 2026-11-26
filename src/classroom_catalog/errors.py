class CatalogError(Exception):
    """Базовое исключение для ошибок каталога"""



class InvalidEntityError(CatalogError):
    """Возникает при создании или добавлении некорректного объекта"""



class DuplicateIdError(CatalogError):
    """Возникает при добавлении объекта с уже существующим ID"""



class ItemNotFoundError(CatalogError):
    """Возникает при обращении к объекту, отсутствующему в каталоге"""



class UnsupportedFormatVersionError(CatalogError):
    """Возникает при загрузке файла с неподдерживаемой версией формата"""



class CorruptedFileError(CatalogError):
    """Возникает при загрузке повреждённого или некорректного JSON-файла"""

