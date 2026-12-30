from typing import Literal

DocNodeShareDtoMyPermission = Literal['Comment', 'Edit', 'Manage', 'View']

DOC_NODE_SHARE_DTO_MY_PERMISSION_VALUES: set[DocNodeShareDtoMyPermission] = { 'Comment', 'Edit', 'Manage', 'View',  }

def check_doc_node_share_dto_my_permission(value: str) -> DocNodeShareDtoMyPermission:
    if value in DOC_NODE_SHARE_DTO_MY_PERMISSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_SHARE_DTO_MY_PERMISSION_VALUES!r}")
