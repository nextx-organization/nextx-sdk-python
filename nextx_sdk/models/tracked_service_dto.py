from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TrackedServiceDto")



@_attrs_define
class TrackedServiceDto:
    

    service_product_id: UUID | Unset = UNSET
    """ Id dịch vụ """
    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ """
    total: int | Unset = UNSET
    """ Tổng số buổi """
    done: int | Unset = UNSET
    """ Số buổi đã làm """
    forfeited: int | Unset = UNSET
    """ Số buổi bị mất """
    remaining: int | Unset = UNSET
    """ Số buổi còn lại """
    unlimited: bool | Unset = UNSET
    """ `true` khi không giới hạn số buổi """





    def to_dict(self) -> dict[str, Any]:
        service_product_id: str | Unset = UNSET
        if not isinstance(self.service_product_id, Unset):
            service_product_id = str(self.service_product_id)

        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        total = self.total

        done = self.done

        forfeited = self.forfeited

        remaining = self.remaining

        unlimited = self.unlimited


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if service_product_id is not UNSET:
            field_dict["serviceProductId"] = service_product_id
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if total is not UNSET:
            field_dict["total"] = total
        if done is not UNSET:
            field_dict["done"] = done
        if forfeited is not UNSET:
            field_dict["forfeited"] = forfeited
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if unlimited is not UNSET:
            field_dict["unlimited"] = unlimited

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _service_product_id = d.pop("serviceProductId", UNSET)
        service_product_id: UUID | Unset
        if isinstance(_service_product_id,  Unset):
            service_product_id = UNSET
        else:
            service_product_id = UUID(_service_product_id)




        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))


        total = d.pop("total", UNSET)

        done = d.pop("done", UNSET)

        forfeited = d.pop("forfeited", UNSET)

        remaining = d.pop("remaining", UNSET)

        unlimited = d.pop("unlimited", UNSET)

        tracked_service_dto = cls(
            service_product_id=service_product_id,
            service_name=service_name,
            total=total,
            done=done,
            forfeited=forfeited,
            remaining=remaining,
            unlimited=unlimited,
        )

        return tracked_service_dto

