from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="VisitReportRowDto")



@_attrs_define
class VisitReportRowDto:
    

    key: None | str | Unset = UNSET
    """ Khoá của dòng, tuỳ `groupBy` """
    label: None | str | Unset = UNSET
    """ Tên bác sĩ khi gộp theo bác sĩ """
    visits: int | Unset = UNSET
    """ Số lượt khám, không tính lượt huỷ """
    people: int | Unset = UNSET
    """ Số người """
    new_people: int | Unset = UNSET
    """ Số người đến lần đầu """
    booked: int | Unset = UNSET
    """ Số lượt có đặt trước """
    cancelled: int | Unset = UNSET
    """ Số đã huỷ """
    left_early: int | Unset = UNSET
    """ Số lượt bỏ về """
    average_wait: int | None | Unset = UNSET
    """ Thời gian chờ trung bình, phút """
    top_reason: None | str | Unset = UNSET
    """ Lý do huỷ hoặc bỏ về nhiều nhất """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        visits = self.visits

        people = self.people

        new_people = self.new_people

        booked = self.booked

        cancelled = self.cancelled

        left_early = self.left_early

        average_wait: int | None | Unset
        if isinstance(self.average_wait, Unset):
            average_wait = UNSET
        else:
            average_wait = self.average_wait

        top_reason: None | str | Unset
        if isinstance(self.top_reason, Unset):
            top_reason = UNSET
        else:
            top_reason = self.top_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if visits is not UNSET:
            field_dict["visits"] = visits
        if people is not UNSET:
            field_dict["people"] = people
        if new_people is not UNSET:
            field_dict["newPeople"] = new_people
        if booked is not UNSET:
            field_dict["booked"] = booked
        if cancelled is not UNSET:
            field_dict["cancelled"] = cancelled
        if left_early is not UNSET:
            field_dict["leftEarly"] = left_early
        if average_wait is not UNSET:
            field_dict["averageWait"] = average_wait
        if top_reason is not UNSET:
            field_dict["topReason"] = top_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        visits = d.pop("visits", UNSET)

        people = d.pop("people", UNSET)

        new_people = d.pop("newPeople", UNSET)

        booked = d.pop("booked", UNSET)

        cancelled = d.pop("cancelled", UNSET)

        left_early = d.pop("leftEarly", UNSET)

        def _parse_average_wait(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        average_wait = _parse_average_wait(d.pop("averageWait", UNSET))


        def _parse_top_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        top_reason = _parse_top_reason(d.pop("topReason", UNSET))


        visit_report_row_dto = cls(
            key=key,
            label=label,
            visits=visits,
            people=people,
            new_people=new_people,
            booked=booked,
            cancelled=cancelled,
            left_early=left_early,
            average_wait=average_wait,
            top_reason=top_reason,
        )

        return visit_report_row_dto

