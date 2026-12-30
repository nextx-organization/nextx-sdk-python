from typing import Literal

DocNodeShareDtoGeneralAccess = Literal['Comment', 'Edit', 'Manage', 'View']

DOC_NODE_SHARE_DTO_GENERAL_ACCESS_VALUES: set[DocNodeShareDtoGeneralAccess] = { 'Comment', 'Edit', 'Manage', 'View',  }

def check_doc_node_share_dto_general_access(value: str) -> DocNodeShareDtoGeneralAccess:
    if value in DOC_NODE_SHARE_DTO_GENERAL_ACCESS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_SHARE_DTO_GENERAL_ACCESS_VALUES!r}")
