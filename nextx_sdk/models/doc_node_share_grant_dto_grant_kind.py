from typing import Literal

DocNodeShareGrantDtoGrantKind = Literal['DirectInvite', 'InheritedRule', 'ShareLink']

DOC_NODE_SHARE_GRANT_DTO_GRANT_KIND_VALUES: set[DocNodeShareGrantDtoGrantKind] = { 'DirectInvite', 'InheritedRule', 'ShareLink',  }

def check_doc_node_share_grant_dto_grant_kind(value: str) -> DocNodeShareGrantDtoGrantKind:
    if value in DOC_NODE_SHARE_GRANT_DTO_GRANT_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOC_NODE_SHARE_GRANT_DTO_GRANT_KIND_VALUES!r}")
