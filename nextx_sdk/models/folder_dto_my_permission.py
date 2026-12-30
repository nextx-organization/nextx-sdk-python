from typing import Literal

FolderDtoMyPermission = Literal['Comment', 'Edit', 'Manage', 'View']

FOLDER_DTO_MY_PERMISSION_VALUES: set[FolderDtoMyPermission] = { 'Comment', 'Edit', 'Manage', 'View',  }

def check_folder_dto_my_permission(value: str) -> FolderDtoMyPermission:
    if value in FOLDER_DTO_MY_PERMISSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FOLDER_DTO_MY_PERMISSION_VALUES!r}")
