from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.stay_accounting_dto import StayAccountingDto
  from ..models.stay_desk_dto import StayDeskDto





T = TypeVar("T", bound="StaySettingDto")



@_attrs_define
class StaySettingDto:
    

    check_in_time: None | str | Unset = UNSET
    check_out_time: None | str | Unset = UNSET
    audit_time: None | str | Unset = UNSET
    auto_no_show: bool | Unset = UNSET
    hourly_first_hours: int | Unset = UNSET
    hourly_max_hours: int | Unset = UNSET
    business_date: datetime.date | Unset = UNSET
    send_orders: bool | Unset = UNSET
    shared_shifts: bool | Unset = UNSET
    hourly_grace_minutes: int | Unset = UNSET
    cleaning_minutes: int | Unset = UNSET
    dirty_after_audit: bool | Unset = UNSET
    fee_free_hours: int | Unset = UNSET
    fee_mid_hours: int | Unset = UNSET
    fee_mid_percent: int | Unset = UNSET
    fee_high_percent: int | Unset = UNSET
    desk: StayDeskDto | Unset = UNSET
    accounting: StayAccountingDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.stay_accounting_dto import StayAccountingDto # noqa: PLC0415
        from ..models.stay_desk_dto import StayDeskDto # noqa: PLC0415
        check_in_time: None | str | Unset
        if isinstance(self.check_in_time, Unset):
            check_in_time = UNSET
        else:
            check_in_time = self.check_in_time

        check_out_time: None | str | Unset
        if isinstance(self.check_out_time, Unset):
            check_out_time = UNSET
        else:
            check_out_time = self.check_out_time

        audit_time: None | str | Unset
        if isinstance(self.audit_time, Unset):
            audit_time = UNSET
        else:
            audit_time = self.audit_time

        auto_no_show = self.auto_no_show

        hourly_first_hours = self.hourly_first_hours

        hourly_max_hours = self.hourly_max_hours

        business_date: str | Unset = UNSET
        if not isinstance(self.business_date, Unset):
            business_date = self.business_date.isoformat()

        send_orders = self.send_orders

        shared_shifts = self.shared_shifts

        hourly_grace_minutes = self.hourly_grace_minutes

        cleaning_minutes = self.cleaning_minutes

        dirty_after_audit = self.dirty_after_audit

        fee_free_hours = self.fee_free_hours

        fee_mid_hours = self.fee_mid_hours

        fee_mid_percent = self.fee_mid_percent

        fee_high_percent = self.fee_high_percent

        desk: dict[str, Any] | Unset = UNSET
        if not isinstance(self.desk, Unset):
            desk = self.desk.to_dict()

        accounting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.accounting, Unset):
            accounting = self.accounting.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if check_in_time is not UNSET:
            field_dict["checkInTime"] = check_in_time
        if check_out_time is not UNSET:
            field_dict["checkOutTime"] = check_out_time
        if audit_time is not UNSET:
            field_dict["auditTime"] = audit_time
        if auto_no_show is not UNSET:
            field_dict["autoNoShow"] = auto_no_show
        if hourly_first_hours is not UNSET:
            field_dict["hourlyFirstHours"] = hourly_first_hours
        if hourly_max_hours is not UNSET:
            field_dict["hourlyMaxHours"] = hourly_max_hours
        if business_date is not UNSET:
            field_dict["businessDate"] = business_date
        if send_orders is not UNSET:
            field_dict["sendOrders"] = send_orders
        if shared_shifts is not UNSET:
            field_dict["sharedShifts"] = shared_shifts
        if hourly_grace_minutes is not UNSET:
            field_dict["hourlyGraceMinutes"] = hourly_grace_minutes
        if cleaning_minutes is not UNSET:
            field_dict["cleaningMinutes"] = cleaning_minutes
        if dirty_after_audit is not UNSET:
            field_dict["dirtyAfterAudit"] = dirty_after_audit
        if fee_free_hours is not UNSET:
            field_dict["feeFreeHours"] = fee_free_hours
        if fee_mid_hours is not UNSET:
            field_dict["feeMidHours"] = fee_mid_hours
        if fee_mid_percent is not UNSET:
            field_dict["feeMidPercent"] = fee_mid_percent
        if fee_high_percent is not UNSET:
            field_dict["feeHighPercent"] = fee_high_percent
        if desk is not UNSET:
            field_dict["desk"] = desk
        if accounting is not UNSET:
            field_dict["accounting"] = accounting

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.stay_accounting_dto import StayAccountingDto # noqa: PLC0415
        from ..models.stay_desk_dto import StayDeskDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_check_in_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_in_time = _parse_check_in_time(d.pop("checkInTime", UNSET))


        def _parse_check_out_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_out_time = _parse_check_out_time(d.pop("checkOutTime", UNSET))


        def _parse_audit_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audit_time = _parse_audit_time(d.pop("auditTime", UNSET))


        auto_no_show = d.pop("autoNoShow", UNSET)

        hourly_first_hours = d.pop("hourlyFirstHours", UNSET)

        hourly_max_hours = d.pop("hourlyMaxHours", UNSET)

        _business_date = d.pop("businessDate", UNSET)
        business_date: datetime.date | Unset
        if isinstance(_business_date,  Unset):
            business_date = UNSET
        else:
            business_date = datetime.date.fromisoformat(_business_date)




        send_orders = d.pop("sendOrders", UNSET)

        shared_shifts = d.pop("sharedShifts", UNSET)

        hourly_grace_minutes = d.pop("hourlyGraceMinutes", UNSET)

        cleaning_minutes = d.pop("cleaningMinutes", UNSET)

        dirty_after_audit = d.pop("dirtyAfterAudit", UNSET)

        fee_free_hours = d.pop("feeFreeHours", UNSET)

        fee_mid_hours = d.pop("feeMidHours", UNSET)

        fee_mid_percent = d.pop("feeMidPercent", UNSET)

        fee_high_percent = d.pop("feeHighPercent", UNSET)

        _desk = d.pop("desk", UNSET)
        desk: StayDeskDto | Unset
        if isinstance(_desk,  Unset):
            desk = UNSET
        else:
            desk = StayDeskDto.from_dict(_desk)




        _accounting = d.pop("accounting", UNSET)
        accounting: StayAccountingDto | Unset
        if isinstance(_accounting,  Unset):
            accounting = UNSET
        else:
            accounting = StayAccountingDto.from_dict(_accounting)




        stay_setting_dto = cls(
            check_in_time=check_in_time,
            check_out_time=check_out_time,
            audit_time=audit_time,
            auto_no_show=auto_no_show,
            hourly_first_hours=hourly_first_hours,
            hourly_max_hours=hourly_max_hours,
            business_date=business_date,
            send_orders=send_orders,
            shared_shifts=shared_shifts,
            hourly_grace_minutes=hourly_grace_minutes,
            cleaning_minutes=cleaning_minutes,
            dirty_after_audit=dirty_after_audit,
            fee_free_hours=fee_free_hours,
            fee_mid_hours=fee_mid_hours,
            fee_mid_percent=fee_mid_percent,
            fee_high_percent=fee_high_percent,
            desk=desk,
            accounting=accounting,
        )

        return stay_setting_dto

