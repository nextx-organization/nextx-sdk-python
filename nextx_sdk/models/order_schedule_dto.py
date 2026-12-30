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
  from ..models.schedule_line_dto import ScheduleLineDto





T = TypeVar("T", bound="OrderScheduleDto")



@_attrs_define
class OrderScheduleDto:
    

    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    total: float | Unset = UNSET
    """ Tổng tiền đơn, VND """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    debt_amount: float | Unset = UNSET
    """ Số tiền còn nợ, VND """
    remind_before_days: int | Unset = UNSET
    """ Nhắc trước hạn thu, ngày """
    outdated: bool | Unset = UNSET
    """ `true` khi tổng tiền đơn đã đổi sau khi chia đợt """
    package_expires_on: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn gói """
    lines: list[ScheduleLineDto] | None | Unset = UNSET
    """ Các đợt thu, rỗng khi chưa chia đợt """





    def to_dict(self) -> dict[str, Any]:
        from ..models.schedule_line_dto import ScheduleLineDto # noqa: PLC0415
        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        total = self.total

        paid_amount = self.paid_amount

        debt_amount = self.debt_amount

        remind_before_days = self.remind_before_days

        outdated = self.outdated

        package_expires_on: None | str | Unset
        if isinstance(self.package_expires_on, Unset):
            package_expires_on = UNSET
        elif isinstance(self.package_expires_on, datetime.date):
            package_expires_on = self.package_expires_on.isoformat()
        else:
            package_expires_on = self.package_expires_on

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
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if total is not UNSET:
            field_dict["total"] = total
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if debt_amount is not UNSET:
            field_dict["debtAmount"] = debt_amount
        if remind_before_days is not UNSET:
            field_dict["remindBeforeDays"] = remind_before_days
        if outdated is not UNSET:
            field_dict["outdated"] = outdated
        if package_expires_on is not UNSET:
            field_dict["packageExpiresOn"] = package_expires_on
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schedule_line_dto import ScheduleLineDto # noqa: PLC0415
        d = dict(src_dict)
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


        total = d.pop("total", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        debt_amount = d.pop("debtAmount", UNSET)

        remind_before_days = d.pop("remindBeforeDays", UNSET)

        outdated = d.pop("outdated", UNSET)

        def _parse_package_expires_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                package_expires_on_type_0 = datetime.date.fromisoformat(data)



                return package_expires_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        package_expires_on = _parse_package_expires_on(d.pop("packageExpiresOn", UNSET))


        def _parse_lines(data: object) -> list[ScheduleLineDto] | None | Unset:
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
                    lines_type_0_item = ScheduleLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScheduleLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        order_schedule_dto = cls(
            order_id=order_id,
            order_code=order_code,
            total=total,
            paid_amount=paid_amount,
            debt_amount=debt_amount,
            remind_before_days=remind_before_days,
            outdated=outdated,
            package_expires_on=package_expires_on,
            lines=lines,
        )

        return order_schedule_dto

