from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RecognitionSessionsDto")



@_attrs_define
class RecognitionSessionsDto:
    

    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ """
    done: int | Unset = UNSET
    """ Số buổi đã làm """
    forfeited: int | Unset = UNSET
    """ Số buổi bị mất """
    total: int | Unset = UNSET
    """ Tổng số buổi """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """





    def to_dict(self) -> dict[str, Any]:
        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        done = self.done

        forfeited = self.forfeited

        total = self.total

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if done is not UNSET:
            field_dict["done"] = done
        if forfeited is not UNSET:
            field_dict["forfeited"] = forfeited
        if total is not UNSET:
            field_dict["total"] = total
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))


        done = d.pop("done", UNSET)

        forfeited = d.pop("forfeited", UNSET)

        total = d.pop("total", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        recognition_sessions_dto = cls(
            service_name=service_name,
            done=done,
            forfeited=forfeited,
            total=total,
            unit=unit,
        )

        return recognition_sessions_dto

