from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateOutletResult")



@_attrs_define
class CreateOutletResult:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    outlet_code: None | str | Unset = UNSET
    """ Mã điểm bán """
    outlet_name: None | str | Unset = UNSET
    """ Tên điểm bán """
    tier: None | str | Unset = UNSET
    """ Hạng """
    rank: None | str | Unset = UNSET
    """ Xếp loại điểm bán: `Standard` hoặc `VIP` """
    sales_customer_id: None | Unset | UUID = UNSET
    """ Id khách trong Bán hàng """
    sales_promote_status: None | str | Unset = UNSET
    """ Trạng thái chuyển sang khách hàng """
    linked_existing_contact_id: None | Unset | UUID = UNSET
    """ Id khách có sẵn đã gắn """
    linked_existing_contact_name: None | str | Unset = UNSET
    """ Khách có sẵn đã gắn """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        outlet_code: None | str | Unset
        if isinstance(self.outlet_code, Unset):
            outlet_code = UNSET
        else:
            outlet_code = self.outlet_code

        outlet_name: None | str | Unset
        if isinstance(self.outlet_name, Unset):
            outlet_name = UNSET
        else:
            outlet_name = self.outlet_name

        tier: None | str | Unset
        if isinstance(self.tier, Unset):
            tier = UNSET
        else:
            tier = self.tier

        rank: None | str | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        sales_customer_id: None | str | Unset
        if isinstance(self.sales_customer_id, Unset):
            sales_customer_id = UNSET
        elif isinstance(self.sales_customer_id, UUID):
            sales_customer_id = str(self.sales_customer_id)
        else:
            sales_customer_id = self.sales_customer_id

        sales_promote_status: None | str | Unset
        if isinstance(self.sales_promote_status, Unset):
            sales_promote_status = UNSET
        else:
            sales_promote_status = self.sales_promote_status

        linked_existing_contact_id: None | str | Unset
        if isinstance(self.linked_existing_contact_id, Unset):
            linked_existing_contact_id = UNSET
        elif isinstance(self.linked_existing_contact_id, UUID):
            linked_existing_contact_id = str(self.linked_existing_contact_id)
        else:
            linked_existing_contact_id = self.linked_existing_contact_id

        linked_existing_contact_name: None | str | Unset
        if isinstance(self.linked_existing_contact_name, Unset):
            linked_existing_contact_name = UNSET
        else:
            linked_existing_contact_name = self.linked_existing_contact_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if outlet_code is not UNSET:
            field_dict["outletCode"] = outlet_code
        if outlet_name is not UNSET:
            field_dict["outletName"] = outlet_name
        if tier is not UNSET:
            field_dict["tier"] = tier
        if rank is not UNSET:
            field_dict["rank"] = rank
        if sales_customer_id is not UNSET:
            field_dict["salesCustomerId"] = sales_customer_id
        if sales_promote_status is not UNSET:
            field_dict["salesPromoteStatus"] = sales_promote_status
        if linked_existing_contact_id is not UNSET:
            field_dict["linkedExistingContactId"] = linked_existing_contact_id
        if linked_existing_contact_name is not UNSET:
            field_dict["linkedExistingContactName"] = linked_existing_contact_name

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




        def _parse_outlet_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_code = _parse_outlet_code(d.pop("outletCode", UNSET))


        def _parse_outlet_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_name = _parse_outlet_name(d.pop("outletName", UNSET))


        def _parse_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier = _parse_tier(d.pop("tier", UNSET))


        def _parse_rank(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))


        def _parse_sales_customer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sales_customer_id_type_0 = UUID(data)



                return sales_customer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sales_customer_id = _parse_sales_customer_id(d.pop("salesCustomerId", UNSET))


        def _parse_sales_promote_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_promote_status = _parse_sales_promote_status(d.pop("salesPromoteStatus", UNSET))


        def _parse_linked_existing_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_existing_contact_id_type_0 = UUID(data)



                return linked_existing_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_existing_contact_id = _parse_linked_existing_contact_id(d.pop("linkedExistingContactId", UNSET))


        def _parse_linked_existing_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_existing_contact_name = _parse_linked_existing_contact_name(d.pop("linkedExistingContactName", UNSET))


        create_outlet_result = cls(
            id=id,
            outlet_code=outlet_code,
            outlet_name=outlet_name,
            tier=tier,
            rank=rank,
            sales_customer_id=sales_customer_id,
            sales_promote_status=sales_promote_status,
            linked_existing_contact_id=linked_existing_contact_id,
            linked_existing_contact_name=linked_existing_contact_name,
        )

        return create_outlet_result

