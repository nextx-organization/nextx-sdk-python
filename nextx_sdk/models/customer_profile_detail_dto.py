from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CustomerProfileDetailDto")



@_attrs_define
class CustomerProfileDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    workspace_id: UUID | Unset = UNSET
    """ Id công ty trên NextX """
    converting_lead_profile_id: None | Unset | UUID = UNSET
    """ Id hồ sơ tiềm năng đã chuyển thành khách này """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    customer_status: None | str | Unset = UNSET
    """ Trạng thái khách hàng """
    tier: None | str | Unset = UNSET
    """ Hạng """
    lifetime_value: float | Unset = UNSET
    """ Tổng giá trị đã mua, VND """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        workspace_id: str | Unset = UNSET
        if not isinstance(self.workspace_id, Unset):
            workspace_id = str(self.workspace_id)

        converting_lead_profile_id: None | str | Unset
        if isinstance(self.converting_lead_profile_id, Unset):
            converting_lead_profile_id = UNSET
        elif isinstance(self.converting_lead_profile_id, UUID):
            converting_lead_profile_id = str(self.converting_lead_profile_id)
        else:
            converting_lead_profile_id = self.converting_lead_profile_id

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        customer_status: None | str | Unset
        if isinstance(self.customer_status, Unset):
            customer_status = UNSET
        else:
            customer_status = self.customer_status

        tier: None | str | Unset
        if isinstance(self.tier, Unset):
            tier = UNSET
        else:
            tier = self.tier

        lifetime_value = self.lifetime_value

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id
        if converting_lead_profile_id is not UNSET:
            field_dict["convertingLeadProfileId"] = converting_lead_profile_id
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if customer_status is not UNSET:
            field_dict["customerStatus"] = customer_status
        if tier is not UNSET:
            field_dict["tier"] = tier
        if lifetime_value is not UNSET:
            field_dict["lifetimeValue"] = lifetime_value
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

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




        _workspace_id = d.pop("workspaceId", UNSET)
        workspace_id: UUID | Unset
        if isinstance(_workspace_id,  Unset):
            workspace_id = UNSET
        else:
            workspace_id = UUID(_workspace_id)




        def _parse_converting_lead_profile_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                converting_lead_profile_id_type_0 = UUID(data)



                return converting_lead_profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        converting_lead_profile_id = _parse_converting_lead_profile_id(d.pop("convertingLeadProfileId", UNSET))


        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_customer_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_status = _parse_customer_status(d.pop("customerStatus", UNSET))


        def _parse_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier = _parse_tier(d.pop("tier", UNSET))


        lifetime_value = d.pop("lifetimeValue", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        customer_profile_detail_dto = cls(
            id=id,
            workspace_id=workspace_id,
            converting_lead_profile_id=converting_lead_profile_id,
            contact_id=contact_id,
            customer_status=customer_status,
            tier=tier,
            lifetime_value=lifetime_value,
            created_at=created_at,
            updated_at=updated_at,
        )

        return customer_profile_detail_dto

