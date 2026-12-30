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






T = TypeVar("T", bound="PriceListDto")



@_attrs_define
class PriceListDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    currency: None | str | Unset = UNSET
    """ Loại tiền """
    is_tax_inclusive: bool | Unset = UNSET
    """ Giá đã gồm thuế chưa """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    valid_from: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực từ """
    valid_to: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực đến """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    rounding_unit: int | None | Unset = UNSET
    """ Làm tròn đến, VND """
    allow_out_of_list_products: bool | Unset = UNSET
    """ Cho bán sản phẩm không có trong bảng giá """
    warn_out_of_list_products: bool | Unset = UNSET
    """ Cảnh báo khi bán sản phẩm không có trong bảng giá """
    base_price_list_id: None | Unset | UUID = UNSET
    """ Id bảng giá gốc """
    base_adjust_type: None | str | Unset = UNSET
    """ Cách tính từ bảng giá gốc """
    base_adjust_value: float | None | Unset = UNSET
    """ Mức tăng giảm so với bảng giá gốc """
    auto_update_from_base: bool | Unset = UNSET
    """ Tự cập nhật khi bảng giá gốc đổi """
    customer_group_scope: None | str | Unset = UNSET
    """ Áp dụng cho nhóm khách: `all` tất cả, `specific` chỉ các nhóm đã chọn """
    allowed_customer_group_ids: None | str | Unset = UNSET
    """ Id nhóm khách được áp dụng, dạng chuỗi JSON """
    branch_scope: None | str | Unset = UNSET
    """ Phạm vi chi nhánh """
    allowed_branch_ids: None | str | Unset = UNSET
    """ Id chi nhánh được áp dụng, dạng chuỗi JSON """
    seller_scope: None | str | Unset = UNSET
    """ Áp dụng cho nhân viên bán: `all` tất cả, `specific` chỉ người đã chọn """
    allowed_seller_ids: None | str | Unset = UNSET
    """ Id nhân viên bán được áp dụng, dạng chuỗi JSON """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        is_tax_inclusive = self.is_tax_inclusive

        is_default = self.is_default

        valid_from: None | str | Unset
        if isinstance(self.valid_from, Unset):
            valid_from = UNSET
        elif isinstance(self.valid_from, datetime.datetime):
            valid_from = self.valid_from.isoformat()
        else:
            valid_from = self.valid_from

        valid_to: None | str | Unset
        if isinstance(self.valid_to, Unset):
            valid_to = UNSET
        elif isinstance(self.valid_to, datetime.datetime):
            valid_to = self.valid_to.isoformat()
        else:
            valid_to = self.valid_to

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        rounding_unit: int | None | Unset
        if isinstance(self.rounding_unit, Unset):
            rounding_unit = UNSET
        else:
            rounding_unit = self.rounding_unit

        allow_out_of_list_products = self.allow_out_of_list_products

        warn_out_of_list_products = self.warn_out_of_list_products

        base_price_list_id: None | str | Unset
        if isinstance(self.base_price_list_id, Unset):
            base_price_list_id = UNSET
        elif isinstance(self.base_price_list_id, UUID):
            base_price_list_id = str(self.base_price_list_id)
        else:
            base_price_list_id = self.base_price_list_id

        base_adjust_type: None | str | Unset
        if isinstance(self.base_adjust_type, Unset):
            base_adjust_type = UNSET
        else:
            base_adjust_type = self.base_adjust_type

        base_adjust_value: float | None | Unset
        if isinstance(self.base_adjust_value, Unset):
            base_adjust_value = UNSET
        else:
            base_adjust_value = self.base_adjust_value

        auto_update_from_base = self.auto_update_from_base

        customer_group_scope: None | str | Unset
        if isinstance(self.customer_group_scope, Unset):
            customer_group_scope = UNSET
        else:
            customer_group_scope = self.customer_group_scope

        allowed_customer_group_ids: None | str | Unset
        if isinstance(self.allowed_customer_group_ids, Unset):
            allowed_customer_group_ids = UNSET
        else:
            allowed_customer_group_ids = self.allowed_customer_group_ids

        branch_scope: None | str | Unset
        if isinstance(self.branch_scope, Unset):
            branch_scope = UNSET
        else:
            branch_scope = self.branch_scope

        allowed_branch_ids: None | str | Unset
        if isinstance(self.allowed_branch_ids, Unset):
            allowed_branch_ids = UNSET
        else:
            allowed_branch_ids = self.allowed_branch_ids

        seller_scope: None | str | Unset
        if isinstance(self.seller_scope, Unset):
            seller_scope = UNSET
        else:
            seller_scope = self.seller_scope

        allowed_seller_ids: None | str | Unset
        if isinstance(self.allowed_seller_ids, Unset):
            allowed_seller_ids = UNSET
        else:
            allowed_seller_ids = self.allowed_seller_ids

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
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if is_tax_inclusive is not UNSET:
            field_dict["isTaxInclusive"] = is_tax_inclusive
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_to is not UNSET:
            field_dict["validTo"] = valid_to
        if status is not UNSET:
            field_dict["status"] = status
        if note is not UNSET:
            field_dict["note"] = note
        if rounding_unit is not UNSET:
            field_dict["roundingUnit"] = rounding_unit
        if allow_out_of_list_products is not UNSET:
            field_dict["allowOutOfListProducts"] = allow_out_of_list_products
        if warn_out_of_list_products is not UNSET:
            field_dict["warnOutOfListProducts"] = warn_out_of_list_products
        if base_price_list_id is not UNSET:
            field_dict["basePriceListId"] = base_price_list_id
        if base_adjust_type is not UNSET:
            field_dict["baseAdjustType"] = base_adjust_type
        if base_adjust_value is not UNSET:
            field_dict["baseAdjustValue"] = base_adjust_value
        if auto_update_from_base is not UNSET:
            field_dict["autoUpdateFromBase"] = auto_update_from_base
        if customer_group_scope is not UNSET:
            field_dict["customerGroupScope"] = customer_group_scope
        if allowed_customer_group_ids is not UNSET:
            field_dict["allowedCustomerGroupIds"] = allowed_customer_group_ids
        if branch_scope is not UNSET:
            field_dict["branchScope"] = branch_scope
        if allowed_branch_ids is not UNSET:
            field_dict["allowedBranchIds"] = allowed_branch_ids
        if seller_scope is not UNSET:
            field_dict["sellerScope"] = seller_scope
        if allowed_seller_ids is not UNSET:
            field_dict["allowedSellerIds"] = allowed_seller_ids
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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        is_tax_inclusive = d.pop("isTaxInclusive", UNSET)

        is_default = d.pop("isDefault", UNSET)

        def _parse_valid_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_from_type_0 = datetime.datetime.fromisoformat(data)



                return valid_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        valid_from = _parse_valid_from(d.pop("validFrom", UNSET))


        def _parse_valid_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_to_type_0 = datetime.datetime.fromisoformat(data)



                return valid_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        valid_to = _parse_valid_to(d.pop("validTo", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_rounding_unit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rounding_unit = _parse_rounding_unit(d.pop("roundingUnit", UNSET))


        allow_out_of_list_products = d.pop("allowOutOfListProducts", UNSET)

        warn_out_of_list_products = d.pop("warnOutOfListProducts", UNSET)

        def _parse_base_price_list_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                base_price_list_id_type_0 = UUID(data)



                return base_price_list_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        base_price_list_id = _parse_base_price_list_id(d.pop("basePriceListId", UNSET))


        def _parse_base_adjust_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_adjust_type = _parse_base_adjust_type(d.pop("baseAdjustType", UNSET))


        def _parse_base_adjust_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        base_adjust_value = _parse_base_adjust_value(d.pop("baseAdjustValue", UNSET))


        auto_update_from_base = d.pop("autoUpdateFromBase", UNSET)

        def _parse_customer_group_scope(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_group_scope = _parse_customer_group_scope(d.pop("customerGroupScope", UNSET))


        def _parse_allowed_customer_group_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        allowed_customer_group_ids = _parse_allowed_customer_group_ids(d.pop("allowedCustomerGroupIds", UNSET))


        def _parse_branch_scope(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_scope = _parse_branch_scope(d.pop("branchScope", UNSET))


        def _parse_allowed_branch_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        allowed_branch_ids = _parse_allowed_branch_ids(d.pop("allowedBranchIds", UNSET))


        def _parse_seller_scope(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_scope = _parse_seller_scope(d.pop("sellerScope", UNSET))


        def _parse_allowed_seller_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        allowed_seller_ids = _parse_allowed_seller_ids(d.pop("allowedSellerIds", UNSET))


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




        price_list_dto = cls(
            id=id,
            code=code,
            name=name,
            currency=currency,
            is_tax_inclusive=is_tax_inclusive,
            is_default=is_default,
            valid_from=valid_from,
            valid_to=valid_to,
            status=status,
            note=note,
            rounding_unit=rounding_unit,
            allow_out_of_list_products=allow_out_of_list_products,
            warn_out_of_list_products=warn_out_of_list_products,
            base_price_list_id=base_price_list_id,
            base_adjust_type=base_adjust_type,
            base_adjust_value=base_adjust_value,
            auto_update_from_base=auto_update_from_base,
            customer_group_scope=customer_group_scope,
            allowed_customer_group_ids=allowed_customer_group_ids,
            branch_scope=branch_scope,
            allowed_branch_ids=allowed_branch_ids,
            seller_scope=seller_scope,
            allowed_seller_ids=allowed_seller_ids,
            created_at=created_at,
            updated_at=updated_at,
        )

        return price_list_dto

