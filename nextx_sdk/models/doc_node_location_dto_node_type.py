from typing import Literal

DocNodeLocationDtoNodeType = Literal['Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space']

DOC_NODE_LOCATION_DTO_NODE_TYPE_VALUES: set[DocNodeLocationDtoNodeType] = { 'Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space',  }

def check_doc_node_location_dto_node_type(value: str) -> DocNodeLocationDtoNodeType:
    if value in DOC_NODE_LOCATION_DTO_NODE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_LOCATION_DTO_NODE_TYPE_VALUES!r}")
