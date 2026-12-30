from typing import Literal

DocNodeDtoDisplayMode = Literal['List', 'Tree']

DOC_NODE_DTO_DISPLAY_MODE_VALUES: set[DocNodeDtoDisplayMode] = { 'List', 'Tree',  }

def check_doc_node_dto_display_mode(value: str) -> DocNodeDtoDisplayMode:
    if value in DOC_NODE_DTO_DISPLAY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_DTO_DISPLAY_MODE_VALUES!r}")
