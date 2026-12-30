from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.doc_node_share_grant_dto_grant_kind import check_doc_node_share_grant_dto_grant_kind
from ..models.doc_node_share_grant_dto_grant_kind import DocNodeShareGrantDtoGrantKind
from ..models.doc_node_share_grant_dto_level import check_doc_node_share_grant_dto_level
from ..models.doc_node_share_grant_dto_level import DocNodeShareGrantDtoLevel
from ..models.doc_node_share_grant_dto_principal_type import check_doc_node_share_grant_dto_principal_type
from ..models.doc_node_share_grant_dto_principal_type import DocNodeShareGrantDtoPrincipalType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DocNodeShareGrantDto")



@_attrs_define
class DocNodeShareGrantDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    principal_type: DocNodeShareGrantDtoPrincipalType | Unset = UNSET
    """ Cấp cho ai: `User` một người, `Group` nhóm, `Department` phòng ban, `Guest` khách, `Workspace` cả công ty
    """
    principal_id: None | str | Unset = UNSET
    """ Id người, nhóm hoặc phòng ban được cấp """
    level: DocNodeShareGrantDtoLevel | Unset = UNSET
    """ Mức quyền: `View`, `Comment`, `Edit`, `Manage` """
    grant_kind: DocNodeShareGrantDtoGrantKind | Unset = UNSET
    """ Nguồn quyền: `InheritedRule` kế thừa, `DirectInvite` mời trực tiếp, `ShareLink` qua link """
    principal_name: None | str | Unset = UNSET
    """ Tên người, nhóm hoặc phòng ban được cấp """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        principal_type: str | Unset = UNSET
        if not isinstance(self.principal_type, Unset):
            principal_type = self.principal_type


        principal_id: None | str | Unset
        if isinstance(self.principal_id, Unset):
            principal_id = UNSET
        else:
            principal_id = self.principal_id

        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level


        grant_kind: str | Unset = UNSET
        if not isinstance(self.grant_kind, Unset):
            grant_kind = self.grant_kind


        principal_name: None | str | Unset
        if isinstance(self.principal_name, Unset):
            principal_name = UNSET
        else:
            principal_name = self.principal_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if principal_type is not UNSET:
            field_dict["principalType"] = principal_type
        if principal_id is not UNSET:
            field_dict["principalId"] = principal_id
        if level is not UNSET:
            field_dict["level"] = level
        if grant_kind is not UNSET:
            field_dict["grantKind"] = grant_kind
        if principal_name is not UNSET:
            field_dict["principalName"] = principal_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _principal_type = d.pop("principalType", UNSET)
        principal_type: DocNodeShareGrantDtoPrincipalType | Unset
        if isinstance(_principal_type,  Unset):
            principal_type = UNSET
        else:
            principal_type = check_doc_node_share_grant_dto_principal_type(_principal_type)




        def _parse_principal_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        principal_id = _parse_principal_id(d.pop("principalId", UNSET))


        _level = d.pop("level", UNSET)
        level: DocNodeShareGrantDtoLevel | Unset
        if isinstance(_level,  Unset):
            level = UNSET
        else:
            level = check_doc_node_share_grant_dto_level(_level)




        _grant_kind = d.pop("grantKind", UNSET)
        grant_kind: DocNodeShareGrantDtoGrantKind | Unset
        if isinstance(_grant_kind,  Unset):
            grant_kind = UNSET
        else:
            grant_kind = check_doc_node_share_grant_dto_grant_kind(_grant_kind)




        def _parse_principal_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        principal_name = _parse_principal_name(d.pop("principalName", UNSET))


        doc_node_share_grant_dto = cls(
            id=id,
            principal_type=principal_type,
            principal_id=principal_id,
            level=level,
            grant_kind=grant_kind,
            principal_name=principal_name,
        )

        return doc_node_share_grant_dto

