from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="VenueRulesDto")



@_attrs_define
class VenueRulesDto:
    

    custom_package_product_id: None | Unset | UUID = UNSET
    custom_package_sku: None | str | Unset = UNSET
    low_sessions: int | Unset = UNSET
    session_edit_hours: int | Unset = UNSET
    require_shift: bool | Unset = UNSET
    warranty_limit: int | Unset = UNSET
    late_cancel_hours: int | Unset = UNSET
    deposit_amount: int | Unset = UNSET
    """ Tiền đặt cọc, VND """
    max_discount_percent: int | Unset = UNSET
    require_signature: bool | Unset = UNSET
    photo_mode: None | str | Unset = UNSET
    sells_through_sales: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        custom_package_product_id: None | str | Unset
        if isinstance(self.custom_package_product_id, Unset):
            custom_package_product_id = UNSET
        elif isinstance(self.custom_package_product_id, UUID):
            custom_package_product_id = str(self.custom_package_product_id)
        else:
            custom_package_product_id = self.custom_package_product_id

        custom_package_sku: None | str | Unset
        if isinstance(self.custom_package_sku, Unset):
            custom_package_sku = UNSET
        else:
            custom_package_sku = self.custom_package_sku

        low_sessions = self.low_sessions

        session_edit_hours = self.session_edit_hours

        require_shift = self.require_shift

        warranty_limit = self.warranty_limit

        late_cancel_hours = self.late_cancel_hours

        deposit_amount = self.deposit_amount

        max_discount_percent = self.max_discount_percent

        require_signature = self.require_signature

        photo_mode: None | str | Unset
        if isinstance(self.photo_mode, Unset):
            photo_mode = UNSET
        else:
            photo_mode = self.photo_mode

        sells_through_sales = self.sells_through_sales


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if custom_package_product_id is not UNSET:
            field_dict["customPackageProductId"] = custom_package_product_id
        if custom_package_sku is not UNSET:
            field_dict["customPackageSku"] = custom_package_sku
        if low_sessions is not UNSET:
            field_dict["lowSessions"] = low_sessions
        if session_edit_hours is not UNSET:
            field_dict["sessionEditHours"] = session_edit_hours
        if require_shift is not UNSET:
            field_dict["requireShift"] = require_shift
        if warranty_limit is not UNSET:
            field_dict["warrantyLimit"] = warranty_limit
        if late_cancel_hours is not UNSET:
            field_dict["lateCancelHours"] = late_cancel_hours
        if deposit_amount is not UNSET:
            field_dict["depositAmount"] = deposit_amount
        if max_discount_percent is not UNSET:
            field_dict["maxDiscountPercent"] = max_discount_percent
        if require_signature is not UNSET:
            field_dict["requireSignature"] = require_signature
        if photo_mode is not UNSET:
            field_dict["photoMode"] = photo_mode
        if sells_through_sales is not UNSET:
            field_dict["sellsThroughSales"] = sells_through_sales

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_custom_package_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                custom_package_product_id_type_0 = UUID(data)



                return custom_package_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        custom_package_product_id = _parse_custom_package_product_id(d.pop("customPackageProductId", UNSET))


        def _parse_custom_package_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_package_sku = _parse_custom_package_sku(d.pop("customPackageSku", UNSET))


        low_sessions = d.pop("lowSessions", UNSET)

        session_edit_hours = d.pop("sessionEditHours", UNSET)

        require_shift = d.pop("requireShift", UNSET)

        warranty_limit = d.pop("warrantyLimit", UNSET)

        late_cancel_hours = d.pop("lateCancelHours", UNSET)

        deposit_amount = d.pop("depositAmount", UNSET)

        max_discount_percent = d.pop("maxDiscountPercent", UNSET)

        require_signature = d.pop("requireSignature", UNSET)

        def _parse_photo_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_mode = _parse_photo_mode(d.pop("photoMode", UNSET))


        sells_through_sales = d.pop("sellsThroughSales", UNSET)

        venue_rules_dto = cls(
            custom_package_product_id=custom_package_product_id,
            custom_package_sku=custom_package_sku,
            low_sessions=low_sessions,
            session_edit_hours=session_edit_hours,
            require_shift=require_shift,
            warranty_limit=warranty_limit,
            late_cancel_hours=late_cancel_hours,
            deposit_amount=deposit_amount,
            max_discount_percent=max_discount_percent,
            require_signature=require_signature,
            photo_mode=photo_mode,
            sells_through_sales=sells_through_sales,
        )

        return venue_rules_dto

