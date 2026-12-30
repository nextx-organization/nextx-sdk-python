from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TimeGroupRuleDto")



@_attrs_define
class TimeGroupRuleDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    time_start: None | str | Unset = UNSET
    """ Giờ bắt đầu """
    time_finish: None | str | Unset = UNSET
    """ Giờ kết thúc """
    weekday_start: int | Unset = UNSET
    """ Từ thứ mấy trong tuần """
    weekday_finish: int | Unset = UNSET
    """ Đến thứ mấy trong tuần """
    mday_start: int | None | Unset = UNSET
    """ Từ ngày mấy trong tháng """
    mday_finish: int | None | Unset = UNSET
    """ Đến ngày mấy trong tháng """
    month_start: int | None | Unset = UNSET
    """ Từ tháng """
    month_finish: int | None | Unset = UNSET
    """ Đến tháng """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        time_start: None | str | Unset
        if isinstance(self.time_start, Unset):
            time_start = UNSET
        else:
            time_start = self.time_start

        time_finish: None | str | Unset
        if isinstance(self.time_finish, Unset):
            time_finish = UNSET
        else:
            time_finish = self.time_finish

        weekday_start = self.weekday_start

        weekday_finish = self.weekday_finish

        mday_start: int | None | Unset
        if isinstance(self.mday_start, Unset):
            mday_start = UNSET
        else:
            mday_start = self.mday_start

        mday_finish: int | None | Unset
        if isinstance(self.mday_finish, Unset):
            mday_finish = UNSET
        else:
            mday_finish = self.mday_finish

        month_start: int | None | Unset
        if isinstance(self.month_start, Unset):
            month_start = UNSET
        else:
            month_start = self.month_start

        month_finish: int | None | Unset
        if isinstance(self.month_finish, Unset):
            month_finish = UNSET
        else:
            month_finish = self.month_finish

        sort_order = self.sort_order


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if time_start is not UNSET:
            field_dict["timeStart"] = time_start
        if time_finish is not UNSET:
            field_dict["timeFinish"] = time_finish
        if weekday_start is not UNSET:
            field_dict["weekdayStart"] = weekday_start
        if weekday_finish is not UNSET:
            field_dict["weekdayFinish"] = weekday_finish
        if mday_start is not UNSET:
            field_dict["mdayStart"] = mday_start
        if mday_finish is not UNSET:
            field_dict["mdayFinish"] = mday_finish
        if month_start is not UNSET:
            field_dict["monthStart"] = month_start
        if month_finish is not UNSET:
            field_dict["monthFinish"] = month_finish
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order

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




        def _parse_time_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_start = _parse_time_start(d.pop("timeStart", UNSET))


        def _parse_time_finish(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_finish = _parse_time_finish(d.pop("timeFinish", UNSET))


        weekday_start = d.pop("weekdayStart", UNSET)

        weekday_finish = d.pop("weekdayFinish", UNSET)

        def _parse_mday_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mday_start = _parse_mday_start(d.pop("mdayStart", UNSET))


        def _parse_mday_finish(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mday_finish = _parse_mday_finish(d.pop("mdayFinish", UNSET))


        def _parse_month_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        month_start = _parse_month_start(d.pop("monthStart", UNSET))


        def _parse_month_finish(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        month_finish = _parse_month_finish(d.pop("monthFinish", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        time_group_rule_dto = cls(
            id=id,
            time_start=time_start,
            time_finish=time_finish,
            weekday_start=weekday_start,
            weekday_finish=weekday_finish,
            mday_start=mday_start,
            mday_finish=mday_finish,
            month_start=month_start,
            month_finish=month_finish,
            sort_order=sort_order,
        )

        return time_group_rule_dto

