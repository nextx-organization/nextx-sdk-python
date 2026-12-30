from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.entitlement_member_dto import EntitlementMemberDto





T = TypeVar("T", bound="EntitlementSharingDto")



@_attrs_define
class EntitlementSharingDto:
    

    entitlement_id: UUID | Unset = UNSET
    """ Id gói của khách """
    owner_contact_id: UUID | Unset = UNSET
    """ Id khách đứng tên trong CRM """
    allowed: bool | Unset = UNSET
    """ `true` khi gói cho dùng chung """
    owner_used: int | Unset = UNSET
    """ Số buổi người đứng tên đã dùng """
    remaining: int | None | Unset = UNSET
    """ Số buổi còn lại, `null` là không giới hạn """
    members: list[EntitlementMemberDto] | None | Unset = UNSET
    """ Những người dùng chung """





    def to_dict(self) -> dict[str, Any]:
        from ..models.entitlement_member_dto import EntitlementMemberDto # noqa: PLC0415
        entitlement_id: str | Unset = UNSET
        if not isinstance(self.entitlement_id, Unset):
            entitlement_id = str(self.entitlement_id)

        owner_contact_id: str | Unset = UNSET
        if not isinstance(self.owner_contact_id, Unset):
            owner_contact_id = str(self.owner_contact_id)

        allowed = self.allowed

        owner_used = self.owner_used

        remaining: int | None | Unset
        if isinstance(self.remaining, Unset):
            remaining = UNSET
        else:
            remaining = self.remaining

        members: list[dict[str, Any]] | None | Unset
        if isinstance(self.members, Unset):
            members = UNSET
        elif isinstance(self.members, list):
            members = []
            for members_type_0_item_data in self.members:
                members_type_0_item = members_type_0_item_data.to_dict()
                members.append(members_type_0_item)


        else:
            members = self.members


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if entitlement_id is not UNSET:
            field_dict["entitlementId"] = entitlement_id
        if owner_contact_id is not UNSET:
            field_dict["ownerContactId"] = owner_contact_id
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if owner_used is not UNSET:
            field_dict["ownerUsed"] = owner_used
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if members is not UNSET:
            field_dict["members"] = members

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entitlement_member_dto import EntitlementMemberDto # noqa: PLC0415
        d = dict(src_dict)
        _entitlement_id = d.pop("entitlementId", UNSET)
        entitlement_id: UUID | Unset
        if isinstance(_entitlement_id,  Unset):
            entitlement_id = UNSET
        else:
            entitlement_id = UUID(_entitlement_id)




        _owner_contact_id = d.pop("ownerContactId", UNSET)
        owner_contact_id: UUID | Unset
        if isinstance(_owner_contact_id,  Unset):
            owner_contact_id = UNSET
        else:
            owner_contact_id = UUID(_owner_contact_id)




        allowed = d.pop("allowed", UNSET)

        owner_used = d.pop("ownerUsed", UNSET)

        def _parse_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining = _parse_remaining(d.pop("remaining", UNSET))


        def _parse_members(data: object) -> list[EntitlementMemberDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                members_type_0 = []
                _members_type_0 = data
                for members_type_0_item_data in (_members_type_0):
                    members_type_0_item = EntitlementMemberDto.from_dict(members_type_0_item_data)



                    members_type_0.append(members_type_0_item)

                return members_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EntitlementMemberDto] | None | Unset, data)

        members = _parse_members(d.pop("members", UNSET))


        entitlement_sharing_dto = cls(
            entitlement_id=entitlement_id,
            owner_contact_id=owner_contact_id,
            allowed=allowed,
            owner_used=owner_used,
            remaining=remaining,
            members=members,
        )

        return entitlement_sharing_dto

