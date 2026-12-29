from typing import Literal

DocNodeDtoNodeType = Literal['Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space']

DOC_NODE_DTO_NODE_TYPE_VALUES: set[DocNodeDtoNodeType] = { 'Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space',  }

def check_doc_node_dto_node_type(value: str) -> DocNodeDtoNodeType:
    if value in DOC_NODE_DTO_NODE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_DTO_NODE_TYPE_VALUES!r}")
