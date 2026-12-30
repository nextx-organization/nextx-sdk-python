from typing import Literal

DocNodeShareGrantDtoLevel = Literal['Comment', 'Edit', 'Manage', 'View']

DOC_NODE_SHARE_GRANT_DTO_LEVEL_VALUES: set[DocNodeShareGrantDtoLevel] = { 'Comment', 'Edit', 'Manage', 'View',  }

def check_doc_node_share_grant_dto_level(value: str) -> DocNodeShareGrantDtoLevel:
    if value in DOC_NODE_SHARE_GRANT_DTO_LEVEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_SHARE_GRANT_DTO_LEVEL_VALUES!r}")
