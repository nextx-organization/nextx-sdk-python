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

if TYPE_CHECKING:
  from ..models.open_api_return_item_dto import OpenApiReturnItemDto





T = TypeVar("T", bound="OpenApiReturnDto")



@_attrs_define
class OpenApiReturnDto:
    

    return_id: UUID | Unset = UNSET
    """ Id phiếu trả """
    return_code: None | str | Unset = UNSET
    """ Mã phiếu trả """
    external_return_id: None | str | Unset = UNSET
    """ Mã phiếu trả bên hệ thống của bạn; dùng để tránh tạo trùng """
    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    external_order_id: None | str | Unset = UNSET
    """ Mã đơn bên hệ thống của bạn; gửi lại cùng mã thì không tạo đơn mới """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    status_text: None | str | Unset = UNSET
    """ Tên trạng thái """
    reason: None | str | Unset = UNSET
    """ Lý do """
    refund_amount: float | Unset = UNSET
    """ Số tiền hoàn, VND """
    refund_method: None | str | Unset = UNSET
    """ Cách hoàn tiền """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    items: list[OpenApiReturnItemDto] | None | Unset = UNSET
    """ Các dòng hàng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    approved_at: datetime.datetime | None | Unset = UNSET
    """ Duyệt lúc """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    idempotent_replay: bool | Unset = UNSET
    """ Đơn đã có từ lần gửi trước, không tạo mới """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_return_item_dto import OpenApiReturnItemDto # noqa: PLC0415
        return_id: str | Unset = UNSET
        if not isinstance(self.return_id, Unset):
            return_id = str(self.return_id)

        return_code: None | str | Unset
        if isinstance(self.return_code, Unset):
            return_code = UNSET
        else:
            return_code = self.return_code

        external_return_id: None | str | Unset
        if isinstance(self.external_return_id, Unset):
            external_return_id = UNSET
        else:
            external_return_id = self.external_return_id

        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        external_order_id: None | str | Unset
        if isinstance(self.external_order_id, Unset):
            external_order_id = UNSET
        else:
            external_order_id = self.external_order_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        status_text: None | str | Unset
        if isinstance(self.status_text, Unset):
            status_text = UNSET
        else:
            status_text = self.status_text

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        refund_amount = self.refund_amount

        refund_method: None | str | Unset
        if isinstance(self.refund_method, Unset):
            refund_method = UNSET
        else:
            refund_method = self.refund_method

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        idempotent_replay = self.idempotent_replay


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if return_id is not UNSET:
            field_dict["returnId"] = return_id
        if return_code is not UNSET:
            field_dict["returnCode"] = return_code
        if external_return_id is not UNSET:
            field_dict["externalReturnId"] = external_return_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if external_order_id is not UNSET:
            field_dict["externalOrderId"] = external_order_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_text is not UNSET:
            field_dict["statusText"] = status_text
        if reason is not UNSET:
            field_dict["reason"] = reason
        if refund_amount is not UNSET:
            field_dict["refundAmount"] = refund_amount
        if refund_method is not UNSET:
            field_dict["refundMethod"] = refund_method
        if note is not UNSET:
            field_dict["note"] = note
        if items is not UNSET:
            field_dict["items"] = items
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if idempotent_replay is not UNSET:
            field_dict["idempotentReplay"] = idempotent_replay

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_return_item_dto import OpenApiReturnItemDto # noqa: PLC0415
        d = dict(src_dict)
        _return_id = d.pop("returnId", UNSET)
        return_id: UUID | Unset
        if isinstance(_return_id,  Unset):
            return_id = UNSET
        else:
            return_id = UUID(_return_id)




        def _parse_return_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_code = _parse_return_code(d.pop("returnCode", UNSET))


        def _parse_external_return_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_return_id = _parse_external_return_id(d.pop("externalReturnId", UNSET))


        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_external_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_order_id = _parse_external_order_id(d.pop("externalOrderId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_status_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_text = _parse_status_text(d.pop("statusText", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        refund_amount = d.pop("refundAmount", UNSET)

        def _parse_refund_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refund_method = _parse_refund_method(d.pop("refundMethod", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_items(data: object) -> list[OpenApiReturnItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OpenApiReturnItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiReturnItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approvedAt", UNSET))


        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        idempotent_replay = d.pop("idempotentReplay", UNSET)

        open_api_return_dto = cls(
            return_id=return_id,
            return_code=return_code,
            external_return_id=external_return_id,
            order_id=order_id,
            order_code=order_code,
            external_order_id=external_order_id,
            status=status,
            status_text=status_text,
            reason=reason,
            refund_amount=refund_amount,
            refund_method=refund_method,
            note=note,
            items=items,
            created_at=created_at,
            approved_at=approved_at,
            completed_at=completed_at,
            idempotent_replay=idempotent_replay,
        )

        return open_api_return_dto

