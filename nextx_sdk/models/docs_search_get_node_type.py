from typing import Literal

DocsSearchGetNodeType = Literal['Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space']

DOCS_SEARCH_GET_NODE_TYPE_VALUES: set[DocsSearchGetNodeType] = { 'Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space',  }

def check_docs_search_get_node_type(value: str) -> DocsSearchGetNodeType:
    if value in DOCS_SEARCH_GET_NODE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOCS_SEARCH_GET_NODE_TYPE_VALUES!r}")
