from typing import Literal

DocsListNodeType = Literal['Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space']

DOCS_LIST_NODE_TYPE_VALUES: set[DocsListNodeType] = { 'Base', 'Doc', 'File', 'Folder', 'Form', 'Shortcut', 'Space',  }

def check_docs_list_node_type(value: str) -> DocsListNodeType:
    if value in DOCS_LIST_NODE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOCS_LIST_NODE_TYPE_VALUES!r}")
