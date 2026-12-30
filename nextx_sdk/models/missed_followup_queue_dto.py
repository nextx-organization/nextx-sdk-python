from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MissedFollowupQueueDto")



@_attrs_define
class MissedFollowupQueueDto:
    

    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    episodes: int | Unset = UNSET
    """ Số lượt gọi nhỡ, gộp theo khách """
    within_sla: int | Unset = UNSET
    """ Số lượt đúng hạn """
    open_: int | Unset = UNSET
    """ Số đang mở """





    def to_dict(self) -> dict[str, Any]:
        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        episodes = self.episodes

        within_sla = self.within_sla

        open_ = self.open_


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if episodes is not UNSET:
            field_dict["episodes"] = episodes
        if within_sla is not UNSET:
            field_dict["withinSla"] = within_sla
        if open_ is not UNSET:
            field_dict["open"] = open_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_queue_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_id_type_0 = UUID(data)



                return queue_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        queue_id = _parse_queue_id(d.pop("queueId", UNSET))


        episodes = d.pop("episodes", UNSET)

        within_sla = d.pop("withinSla", UNSET)

        open_ = d.pop("open", UNSET)

        missed_followup_queue_dto = cls(
            queue_id=queue_id,
            episodes=episodes,
            within_sla=within_sla,
            open_=open_,
        )

        return missed_followup_queue_dto

