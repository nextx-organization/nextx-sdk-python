from typing import Literal

DocNodeDtoMyPermission = Literal['Comment', 'Edit', 'Manage', 'View']

DOC_NODE_DTO_MY_PERMISSION_VALUES: set[DocNodeDtoMyPermission] = { 'Comment', 'Edit', 'Manage', 'View',  }

def check_doc_node_dto_my_permission(value: str) -> DocNodeDtoMyPermission:
    if value in DOC_NODE_DTO_MY_PERMISSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_DTO_MY_PERMISSION_VALUES!r}")
