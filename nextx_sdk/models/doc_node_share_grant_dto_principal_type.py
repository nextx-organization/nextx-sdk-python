from typing import Literal

DocNodeShareGrantDtoPrincipalType = Literal['Department', 'Group', 'Guest', 'User', 'Workspace']

DOC_NODE_SHARE_GRANT_DTO_PRINCIPAL_TYPE_VALUES: set[DocNodeShareGrantDtoPrincipalType] = { 'Department', 'Group', 'Guest', 'User', 'Workspace',  }

def check_doc_node_share_grant_dto_principal_type(value: str) -> DocNodeShareGrantDtoPrincipalType:
    if value in DOC_NODE_SHARE_GRANT_DTO_PRINCIPAL_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_SHARE_GRANT_DTO_PRINCIPAL_TYPE_VALUES!r}")
