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






T = TypeVar("T", bound="LaborLogDto")



@_attrs_define
class LaborLogDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    order_id: UUID | Unset = UNSET
    """ Id lệnh sản xuất """
    employee_id: None | Unset | UUID = UNSET
    """ Id nhân viên """
    workcenter_id: None | Unset | UUID = UNSET
    """ Id tổ sản xuất """
    work_date: datetime.date | Unset = UNSET
    """ Ngày làm """
    start_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    end_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kết thúc """
    minutes: float | Unset = UNSET
    """ Số phút """
    machine_minutes: float | Unset = UNSET
    """ Số phút máy chạy """
    quantity: float | None | Unset = UNSET
    """ Số lượng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    operation_id: None | Unset | UUID = UNSET
    """ Id công đoạn """
    output_report_id: None | Unset | UUID = UNSET
    """ Id phiếu báo sản lượng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        employee_id: None | str | Unset
        if isinstance(self.employee_id, Unset):
            employee_id = UNSET
        elif isinstance(self.employee_id, UUID):
            employee_id = str(self.employee_id)
        else:
            employee_id = self.employee_id

        workcenter_id: None | str | Unset
        if isinstance(self.workcenter_id, Unset):
            workcenter_id = UNSET
        elif isinstance(self.workcenter_id, UUID):
            workcenter_id = str(self.workcenter_id)
        else:
            workcenter_id = self.workcenter_id

        work_date: str | Unset = UNSET
        if not isinstance(self.work_date, Unset):
            work_date = self.work_date.isoformat()

        start_at: None | str | Unset
        if isinstance(self.start_at, Unset):
            start_at = UNSET
        elif isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        end_at: None | str | Unset
        if isinstance(self.end_at, Unset):
            end_at = UNSET
        elif isinstance(self.end_at, datetime.datetime):
            end_at = self.end_at.isoformat()
        else:
            end_at = self.end_at

        minutes = self.minutes

        machine_minutes = self.machine_minutes

        quantity: float | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        operation_id: None | str | Unset
        if isinstance(self.operation_id, Unset):
            operation_id = UNSET
        elif isinstance(self.operation_id, UUID):
            operation_id = str(self.operation_id)
        else:
            operation_id = self.operation_id

        output_report_id: None | str | Unset
        if isinstance(self.output_report_id, Unset):
            output_report_id = UNSET
        elif isinstance(self.output_report_id, UUID):
            output_report_id = str(self.output_report_id)
        else:
            output_report_id = self.output_report_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if workcenter_id is not UNSET:
            field_dict["workcenterId"] = workcenter_id
        if work_date is not UNSET:
            field_dict["workDate"] = work_date
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if end_at is not UNSET:
            field_dict["endAt"] = end_at
        if minutes is not UNSET:
            field_dict["minutes"] = minutes
        if machine_minutes is not UNSET:
            field_dict["machineMinutes"] = machine_minutes
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if note is not UNSET:
            field_dict["note"] = note
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if output_report_id is not UNSET:
            field_dict["outputReportId"] = output_report_id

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




        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_employee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employee_id_type_0 = UUID(data)



                return employee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        employee_id = _parse_employee_id(d.pop("employeeId", UNSET))


        def _parse_workcenter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workcenter_id_type_0 = UUID(data)



                return workcenter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        workcenter_id = _parse_workcenter_id(d.pop("workcenterId", UNSET))


        _work_date = d.pop("workDate", UNSET)
        work_date: datetime.date | Unset
        if isinstance(_work_date,  Unset):
            work_date = UNSET
        else:
            work_date = datetime.date.fromisoformat(_work_date)




        def _parse_start_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_at = _parse_start_at(d.pop("startAt", UNSET))


        def _parse_end_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_at_type_0 = datetime.datetime.fromisoformat(data)



                return end_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_at = _parse_end_at(d.pop("endAt", UNSET))


        minutes = d.pop("minutes", UNSET)

        machine_minutes = d.pop("machineMinutes", UNSET)

        def _parse_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_operation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                operation_id_type_0 = UUID(data)



                return operation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        operation_id = _parse_operation_id(d.pop("operationId", UNSET))


        def _parse_output_report_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                output_report_id_type_0 = UUID(data)



                return output_report_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        output_report_id = _parse_output_report_id(d.pop("outputReportId", UNSET))


        labor_log_dto = cls(
            id=id,
            order_id=order_id,
            employee_id=employee_id,
            workcenter_id=workcenter_id,
            work_date=work_date,
            start_at=start_at,
            end_at=end_at,
            minutes=minutes,
            machine_minutes=machine_minutes,
            quantity=quantity,
            note=note,
            created_at=created_at,
            operation_id=operation_id,
            output_report_id=output_report_id,
        )

        return labor_log_dto

