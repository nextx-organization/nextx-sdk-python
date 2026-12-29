from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OpenApiSyncItemResultDto")



@_attrs_define
class OpenApiSyncItemResultDto:
    

    code: None | str | Unset = UNSET
    """ Mã """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    error_code: None | str | Unset = UNSET
    """ Mã lỗi """
    message: None | str | Unset = UNSET
    """ Nội dung """
    quantity_before: float | None | Unset = UNSET
    """ Tồn trước khi đổi """
    quantity_after: float | None | Unset = UNSET
    """ Tồn sau khi đổi """





    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        quantity_before: float | None | Unset
        if isinstance(self.quantity_before, Unset):
            quantity_before = UNSET
        else:
            quantity_before = self.quantity_before

        quantity_after: float | None | Unset
        if isinstance(self.quantity_after, Unset):
            quantity_after = UNSET
        else:
            quantity_after = self.quantity_after


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if status is not UNSET:
            field_dict["status"] = status
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if message is not UNSET:
            field_dict["message"] = message
        if quantity_before is not UNSET:
            field_dict["quantityBefore"] = quantity_before
        if quantity_after is not UNSET:
            field_dict["quantityAfter"] = quantity_after

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_id_type_0 = UUID(data)



                return product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        def _parse_quantity_before(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity_before = _parse_quantity_before(d.pop("quantityBefore", UNSET))


        def _parse_quantity_after(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity_after = _parse_quantity_after(d.pop("quantityAfter", UNSET))


        open_api_sync_item_result_dto = cls(
            code=code,
            status=status,
            product_id=product_id,
            error_code=error_code,
            message=message,
            quantity_before=quantity_before,
            quantity_after=quantity_after,
        )

        return open_api_sync_item_result_dto

