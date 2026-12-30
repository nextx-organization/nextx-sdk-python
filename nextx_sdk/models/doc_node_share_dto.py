from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.doc_node_share_dto_general_access import check_doc_node_share_dto_general_access
from ..models.doc_node_share_dto_general_access import DocNodeShareDtoGeneralAccess
from ..models.doc_node_share_dto_my_permission import check_doc_node_share_dto_my_permission
from ..models.doc_node_share_dto_my_permission import DocNodeShareDtoMyPermission
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.doc_node_share_grant_dto import DocNodeShareGrantDto





T = TypeVar("T", bound="DocNodeShareDto")



@_attrs_define
class DocNodeShareDto:
    

    node_id: UUID | Unset = UNSET
    """ Id thư mục hoặc tài liệu """
    is_restricted: bool | Unset = UNSET
    """ Bị giới hạn quyền xem """
    restricted_here: bool | Unset = UNSET
    """ `true` khi giới hạn đặt ngay ở mục này """
    restricted_by_name: None | str | Unset = UNSET
    """ Tên thư mục cha đang giới hạn """
    owner_id: UUID | Unset = UNSET
    """ Id chủ sở hữu """
    my_permission: DocNodeShareDtoMyPermission | Unset = UNSET
    """ Quyền của bạn: `View`, `Comment`, `Edit`, `Manage` """
    grants: list[DocNodeShareGrantDto] | None | Unset = UNSET
    """ Các quyền đã cấp """
    general_access: DocNodeShareDtoGeneralAccess | Unset = UNSET
    """ Quyền chung của mọi người trong công ty: `View` xem, `Comment` bình luận, `Edit` sửa, `Manage` quản lý """
    download_restricted: bool | Unset = UNSET
    """ `true` khi không cho tải về """





    def to_dict(self) -> dict[str, Any]:
        from ..models.doc_node_share_grant_dto import DocNodeShareGrantDto # noqa: PLC0415
        node_id: str | Unset = UNSET
        if not isinstance(self.node_id, Unset):
            node_id = str(self.node_id)

        is_restricted = self.is_restricted

        restricted_here = self.restricted_here

        restricted_by_name: None | str | Unset
        if isinstance(self.restricted_by_name, Unset):
            restricted_by_name = UNSET
        else:
            restricted_by_name = self.restricted_by_name

        owner_id: str | Unset = UNSET
        if not isinstance(self.owner_id, Unset):
            owner_id = str(self.owner_id)

        my_permission: str | Unset = UNSET
        if not isinstance(self.my_permission, Unset):
            my_permission = self.my_permission


        grants: list[dict[str, Any]] | None | Unset
        if isinstance(self.grants, Unset):
            grants = UNSET
        elif isinstance(self.grants, list):
            grants = []
            for grants_type_0_item_data in self.grants:
                grants_type_0_item = grants_type_0_item_data.to_dict()
                grants.append(grants_type_0_item)


        else:
            grants = self.grants

        general_access: str | Unset = UNSET
        if not isinstance(self.general_access, Unset):
            general_access = self.general_access


        download_restricted = self.download_restricted


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if node_id is not UNSET:
            field_dict["nodeId"] = node_id
        if is_restricted is not UNSET:
            field_dict["isRestricted"] = is_restricted
        if restricted_here is not UNSET:
            field_dict["restrictedHere"] = restricted_here
        if restricted_by_name is not UNSET:
            field_dict["restrictedByName"] = restricted_by_name
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if my_permission is not UNSET:
            field_dict["myPermission"] = my_permission
        if grants is not UNSET:
            field_dict["grants"] = grants
        if general_access is not UNSET:
            field_dict["generalAccess"] = general_access
        if download_restricted is not UNSET:
            field_dict["downloadRestricted"] = download_restricted

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.doc_node_share_grant_dto import DocNodeShareGrantDto # noqa: PLC0415
        d = dict(src_dict)
        _node_id = d.pop("nodeId", UNSET)
        node_id: UUID | Unset
        if isinstance(_node_id,  Unset):
            node_id = UNSET
        else:
            node_id = UUID(_node_id)




        is_restricted = d.pop("isRestricted", UNSET)

        restricted_here = d.pop("restrictedHere", UNSET)

        def _parse_restricted_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        restricted_by_name = _parse_restricted_by_name(d.pop("restrictedByName", UNSET))


        _owner_id = d.pop("ownerId", UNSET)
        owner_id: UUID | Unset
        if isinstance(_owner_id,  Unset):
            owner_id = UNSET
        else:
            owner_id = UUID(_owner_id)




        _my_permission = d.pop("myPermission", UNSET)
        my_permission: DocNodeShareDtoMyPermission | Unset
        if isinstance(_my_permission,  Unset):
            my_permission = UNSET
        else:
            my_permission = check_doc_node_share_dto_my_permission(_my_permission)




        def _parse_grants(data: object) -> list[DocNodeShareGrantDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                grants_type_0 = []
                _grants_type_0 = data
                for grants_type_0_item_data in (_grants_type_0):
                    grants_type_0_item = DocNodeShareGrantDto.from_dict(grants_type_0_item_data)



                    grants_type_0.append(grants_type_0_item)

                return grants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DocNodeShareGrantDto] | None | Unset, data)

        grants = _parse_grants(d.pop("grants", UNSET))


        _general_access = d.pop("generalAccess", UNSET)
        general_access: DocNodeShareDtoGeneralAccess | Unset
        if isinstance(_general_access,  Unset):
            general_access = UNSET
        else:
            general_access = check_doc_node_share_dto_general_access(_general_access)




        download_restricted = d.pop("downloadRestricted", UNSET)

        doc_node_share_dto = cls(
            node_id=node_id,
            is_restricted=is_restricted,
            restricted_here=restricted_here,
            restricted_by_name=restricted_by_name,
            owner_id=owner_id,
            my_permission=my_permission,
            grants=grants,
            general_access=general_access,
            download_restricted=download_restricted,
        )

        return doc_node_share_dto

