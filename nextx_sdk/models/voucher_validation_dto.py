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






T = TypeVar("T", bound="VoucherValidationDto")



@_attrs_define
class VoucherValidationDto:
    

    is_valid: bool | Unset = UNSET
    """ Lượt hợp lệ """
    error_code: None | str | Unset = UNSET
    """ Mã lỗi """
    voucher_code_id: None | Unset | UUID = UNSET
    """ Id mã giảm giá """
    code: None | str | Unset = UNSET
    """ Mã """
    denomination: float | None | Unset = UNSET
    """ Mệnh giá, VND """
    min_purchase_amount: float | None | Unset = UNSET
    """ Đơn tối thiểu, VND """
    expires_at: datetime.datetime | None | Unset = UNSET
    """ Hết hạn lúc """
    allow_with_promotions: bool | Unset = UNSET
    """ Dùng chung được với khuyến mãi """
    allow_with_points: bool | Unset = UNSET
    """ Dùng chung được với điểm """
    error_message: None | str | Unset = UNSET
    """ Nội dung lỗi """
    effect: None | str | Unset = UNSET
    """ Tác dụng của phiếu """
    discount_kind: None | str | Unset = UNSET
    """ Kiểu giảm """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    max_discount_amount: float | None | Unset = UNSET
    """ Giảm tối đa, VND """
    code_mode: None | str | Unset = UNSET
    """ Kiểu mã: dùng chung hay riêng từng khách """
    usage_count: int | Unset = UNSET
    """ Số lần đã dùng """
    usage_limit: int | None | Unset = UNSET
    """ Số lần dùng tối đa """
    estimated_discount: float | None | Unset = UNSET
    """ Tiền giảm ước tính, VND """
    estimated_shipping_discount: float | None | Unset = UNSET
    """ Giảm phí giao ước tính, VND """
    requires_lines: bool | Unset = UNSET
    """ Phải gửi các dòng hàng để tính """





    def to_dict(self) -> dict[str, Any]:
        is_valid = self.is_valid

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        voucher_code_id: None | str | Unset
        if isinstance(self.voucher_code_id, Unset):
            voucher_code_id = UNSET
        elif isinstance(self.voucher_code_id, UUID):
            voucher_code_id = str(self.voucher_code_id)
        else:
            voucher_code_id = self.voucher_code_id

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        denomination: float | None | Unset
        if isinstance(self.denomination, Unset):
            denomination = UNSET
        else:
            denomination = self.denomination

        min_purchase_amount: float | None | Unset
        if isinstance(self.min_purchase_amount, Unset):
            min_purchase_amount = UNSET
        else:
            min_purchase_amount = self.min_purchase_amount

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        allow_with_promotions = self.allow_with_promotions

        allow_with_points = self.allow_with_points

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        effect: None | str | Unset
        if isinstance(self.effect, Unset):
            effect = UNSET
        else:
            effect = self.effect

        discount_kind: None | str | Unset
        if isinstance(self.discount_kind, Unset):
            discount_kind = UNSET
        else:
            discount_kind = self.discount_kind

        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        max_discount_amount: float | None | Unset
        if isinstance(self.max_discount_amount, Unset):
            max_discount_amount = UNSET
        else:
            max_discount_amount = self.max_discount_amount

        code_mode: None | str | Unset
        if isinstance(self.code_mode, Unset):
            code_mode = UNSET
        else:
            code_mode = self.code_mode

        usage_count = self.usage_count

        usage_limit: int | None | Unset
        if isinstance(self.usage_limit, Unset):
            usage_limit = UNSET
        else:
            usage_limit = self.usage_limit

        estimated_discount: float | None | Unset
        if isinstance(self.estimated_discount, Unset):
            estimated_discount = UNSET
        else:
            estimated_discount = self.estimated_discount

        estimated_shipping_discount: float | None | Unset
        if isinstance(self.estimated_shipping_discount, Unset):
            estimated_shipping_discount = UNSET
        else:
            estimated_shipping_discount = self.estimated_shipping_discount

        requires_lines = self.requires_lines


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if is_valid is not UNSET:
            field_dict["isValid"] = is_valid
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if voucher_code_id is not UNSET:
            field_dict["voucherCodeId"] = voucher_code_id
        if code is not UNSET:
            field_dict["code"] = code
        if denomination is not UNSET:
            field_dict["denomination"] = denomination
        if min_purchase_amount is not UNSET:
            field_dict["minPurchaseAmount"] = min_purchase_amount
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if allow_with_promotions is not UNSET:
            field_dict["allowWithPromotions"] = allow_with_promotions
        if allow_with_points is not UNSET:
            field_dict["allowWithPoints"] = allow_with_points
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if effect is not UNSET:
            field_dict["effect"] = effect
        if discount_kind is not UNSET:
            field_dict["discountKind"] = discount_kind
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if max_discount_amount is not UNSET:
            field_dict["maxDiscountAmount"] = max_discount_amount
        if code_mode is not UNSET:
            field_dict["codeMode"] = code_mode
        if usage_count is not UNSET:
            field_dict["usageCount"] = usage_count
        if usage_limit is not UNSET:
            field_dict["usageLimit"] = usage_limit
        if estimated_discount is not UNSET:
            field_dict["estimatedDiscount"] = estimated_discount
        if estimated_shipping_discount is not UNSET:
            field_dict["estimatedShippingDiscount"] = estimated_shipping_discount
        if requires_lines is not UNSET:
            field_dict["requiresLines"] = requires_lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_valid = d.pop("isValid", UNSET)

        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))


        def _parse_voucher_code_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voucher_code_id_type_0 = UUID(data)



                return voucher_code_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        voucher_code_id = _parse_voucher_code_id(d.pop("voucherCodeId", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_denomination(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        denomination = _parse_denomination(d.pop("denomination", UNSET))


        def _parse_min_purchase_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_purchase_amount = _parse_min_purchase_amount(d.pop("minPurchaseAmount", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        allow_with_promotions = d.pop("allowWithPromotions", UNSET)

        allow_with_points = d.pop("allowWithPoints", UNSET)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        def _parse_effect(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effect = _parse_effect(d.pop("effect", UNSET))


        def _parse_discount_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_kind = _parse_discount_kind(d.pop("discountKind", UNSET))


        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        def _parse_max_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_discount_amount = _parse_max_discount_amount(d.pop("maxDiscountAmount", UNSET))


        def _parse_code_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code_mode = _parse_code_mode(d.pop("codeMode", UNSET))


        usage_count = d.pop("usageCount", UNSET)

        def _parse_usage_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        usage_limit = _parse_usage_limit(d.pop("usageLimit", UNSET))


        def _parse_estimated_discount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_discount = _parse_estimated_discount(d.pop("estimatedDiscount", UNSET))


        def _parse_estimated_shipping_discount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_shipping_discount = _parse_estimated_shipping_discount(d.pop("estimatedShippingDiscount", UNSET))


        requires_lines = d.pop("requiresLines", UNSET)

        voucher_validation_dto = cls(
            is_valid=is_valid,
            error_code=error_code,
            voucher_code_id=voucher_code_id,
            code=code,
            denomination=denomination,
            min_purchase_amount=min_purchase_amount,
            expires_at=expires_at,
            allow_with_promotions=allow_with_promotions,
            allow_with_points=allow_with_points,
            error_message=error_message,
            effect=effect,
            discount_kind=discount_kind,
            discount_value=discount_value,
            max_discount_amount=max_discount_amount,
            code_mode=code_mode,
            usage_count=usage_count,
            usage_limit=usage_limit,
            estimated_discount=estimated_discount,
            estimated_shipping_discount=estimated_shipping_discount,
            requires_lines=requires_lines,
        )

        return voucher_validation_dto

