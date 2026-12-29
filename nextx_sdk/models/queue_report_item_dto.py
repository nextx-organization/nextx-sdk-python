from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="QueueReportItemDto")



@_attrs_define
class QueueReportItemDto:
    

    queue_id: UUID | Unset = UNSET
    """ Id nhóm trực tổng đài """
    queue_name: None | str | Unset = UNSET
    """ Tên nhóm trực """
    total_calls: int | Unset = UNSET
    """ Tổng số cuộc gọi """
    answered_calls: int | Unset = UNSET
    """ Số cuộc đã nghe """
    abandoned_calls: int | Unset = UNSET
    """ Số cuộc khách bỏ """
    avg_wait_sec: int | Unset = UNSET
    """ Thời gian chờ trung bình, giây """
    service_level_percent: float | Unset = UNSET
    """ Tỷ lệ nghe máy đúng hạn, % """





    def to_dict(self) -> dict[str, Any]:
        queue_id: str | Unset = UNSET
        if not isinstance(self.queue_id, Unset):
            queue_id = str(self.queue_id)

        queue_name: None | str | Unset
        if isinstance(self.queue_name, Unset):
            queue_name = UNSET
        else:
            queue_name = self.queue_name

        total_calls = self.total_calls

        answered_calls = self.answered_calls

        abandoned_calls = self.abandoned_calls

        avg_wait_sec = self.avg_wait_sec

        service_level_percent = self.service_level_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if queue_name is not UNSET:
            field_dict["queueName"] = queue_name
        if total_calls is not UNSET:
            field_dict["totalCalls"] = total_calls
        if answered_calls is not UNSET:
            field_dict["answeredCalls"] = answered_calls
        if abandoned_calls is not UNSET:
            field_dict["abandonedCalls"] = abandoned_calls
        if avg_wait_sec is not UNSET:
            field_dict["avgWaitSec"] = avg_wait_sec
        if service_level_percent is not UNSET:
            field_dict["serviceLevelPercent"] = service_level_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _queue_id = d.pop("queueId", UNSET)
        queue_id: UUID | Unset
        if isinstance(_queue_id,  Unset):
            queue_id = UNSET
        else:
            queue_id = UUID(_queue_id)




        def _parse_queue_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        queue_name = _parse_queue_name(d.pop("queueName", UNSET))


        total_calls = d.pop("totalCalls", UNSET)

        answered_calls = d.pop("answeredCalls", UNSET)

        abandoned_calls = d.pop("abandonedCalls", UNSET)

        avg_wait_sec = d.pop("avgWaitSec", UNSET)

        service_level_percent = d.pop("serviceLevelPercent", UNSET)

        queue_report_item_dto = cls(
            queue_id=queue_id,
            queue_name=queue_name,
            total_calls=total_calls,
            answered_calls=answered_calls,
            abandoned_calls=abandoned_calls,
            avg_wait_sec=avg_wait_sec,
            service_level_percent=service_level_percent,
        )

        return queue_report_item_dto

