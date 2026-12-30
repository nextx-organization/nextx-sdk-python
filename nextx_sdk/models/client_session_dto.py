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






T = TypeVar("T", bound="ClientSessionDto")



@_attrs_define
class ClientSessionDto:
    

    appointment_id: UUID | Unset = UNSET
    """ Id lịch hẹn """
    booking_item_id: UUID | Unset = UNSET
    """ Id dịch vụ trong lịch hẹn """
    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ """
    plan_name: None | str | Unset = UNSET
    """ Tên gói """
    number: int | None | Unset = UNSET
    """ Buổi thứ mấy trong gói """
    total: int | None | Unset = UNSET
    """ Tổng số buổi của gói, `null` là không giới hạn """
    at: datetime.datetime | Unset = UNSET
    """ Thời điểm """
    done: bool | Unset = UNSET
    """ `true` khi đã làm """





    def to_dict(self) -> dict[str, Any]:
        appointment_id: str | Unset = UNSET
        if not isinstance(self.appointment_id, Unset):
            appointment_id = str(self.appointment_id)

        booking_item_id: str | Unset = UNSET
        if not isinstance(self.booking_item_id, Unset):
            booking_item_id = str(self.booking_item_id)

        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        plan_name: None | str | Unset
        if isinstance(self.plan_name, Unset):
            plan_name = UNSET
        else:
            plan_name = self.plan_name

        number: int | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        total: int | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        done = self.done


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if booking_item_id is not UNSET:
            field_dict["bookingItemId"] = booking_item_id
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if plan_name is not UNSET:
            field_dict["planName"] = plan_name
        if number is not UNSET:
            field_dict["number"] = number
        if total is not UNSET:
            field_dict["total"] = total
        if at is not UNSET:
            field_dict["at"] = at
        if done is not UNSET:
            field_dict["done"] = done

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _appointment_id = d.pop("appointmentId", UNSET)
        appointment_id: UUID | Unset
        if isinstance(_appointment_id,  Unset):
            appointment_id = UNSET
        else:
            appointment_id = UUID(_appointment_id)




        _booking_item_id = d.pop("bookingItemId", UNSET)
        booking_item_id: UUID | Unset
        if isinstance(_booking_item_id,  Unset):
            booking_item_id = UNSET
        else:
            booking_item_id = UUID(_booking_item_id)




        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))


        def _parse_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_name = _parse_plan_name(d.pop("planName", UNSET))


        def _parse_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        def _parse_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))


        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at,  Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)




        done = d.pop("done", UNSET)

        client_session_dto = cls(
            appointment_id=appointment_id,
            booking_item_id=booking_item_id,
            service_name=service_name,
            plan_name=plan_name,
            number=number,
            total=total,
            at=at,
            done=done,
        )

        return client_session_dto

