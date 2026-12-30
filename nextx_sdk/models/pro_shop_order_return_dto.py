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
  from ..models.pro_shop_order_return_line_dto import ProShopOrderReturnLineDto





T = TypeVar("T", bound="ProShopOrderReturnDto")



@_attrs_define
class ProShopOrderReturnDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    return_date: datetime.date | Unset = UNSET
    """ Ngày trả """
    reason: None | str | Unset = UNSET
    """ Lý do """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    debt_reduced_amount: int | Unset = UNSET
    """ Phần tiền trả lại trừ vào công nợ, VND """
    refund_amount: int | Unset = UNSET
    """ Số tiền hoàn, VND """
    sales_sync_status: None | str | Unset = UNSET
    """ Tình trạng chuyển sang Bán hàng: `None`, `Pending`, `Synced`, `Failed` """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    lines: list[ProShopOrderReturnLineDto] | None | Unset = UNSET
    """ Các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.pro_shop_order_return_line_dto import ProShopOrderReturnLineDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        return_date: str | Unset = UNSET
        if not isinstance(self.return_date, Unset):
            return_date = self.return_date.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        total_amount = self.total_amount

        debt_reduced_amount = self.debt_reduced_amount

        refund_amount = self.refund_amount

        sales_sync_status: None | str | Unset
        if isinstance(self.sales_sync_status, Unset):
            sales_sync_status = UNSET
        else:
            sales_sync_status = self.sales_sync_status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)


        else:
            lines = self.lines


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if return_date is not UNSET:
            field_dict["returnDate"] = return_date
        if reason is not UNSET:
            field_dict["reason"] = reason
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if debt_reduced_amount is not UNSET:
            field_dict["debtReducedAmount"] = debt_reduced_amount
        if refund_amount is not UNSET:
            field_dict["refundAmount"] = refund_amount
        if sales_sync_status is not UNSET:
            field_dict["salesSyncStatus"] = sales_sync_status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pro_shop_order_return_line_dto import ProShopOrderReturnLineDto # noqa: PLC0415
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


        _return_date = d.pop("returnDate", UNSET)
        return_date: datetime.date | Unset
        if isinstance(_return_date,  Unset):
            return_date = UNSET
        else:
            return_date = datetime.date.fromisoformat(_return_date)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        total_amount = d.pop("totalAmount", UNSET)

        debt_reduced_amount = d.pop("debtReducedAmount", UNSET)

        refund_amount = d.pop("refundAmount", UNSET)

        def _parse_sales_sync_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_sync_status = _parse_sales_sync_status(d.pop("salesSyncStatus", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_lines(data: object) -> list[ProShopOrderReturnLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in (_lines_type_0):
                    lines_type_0_item = ProShopOrderReturnLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProShopOrderReturnLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        pro_shop_order_return_dto = cls(
            id=id,
            code=code,
            return_date=return_date,
            reason=reason,
            total_amount=total_amount,
            debt_reduced_amount=debt_reduced_amount,
            refund_amount=refund_amount,
            sales_sync_status=sales_sync_status,
            created_at=created_at,
            created_by_name=created_by_name,
            lines=lines,
        )

        return pro_shop_order_return_dto

