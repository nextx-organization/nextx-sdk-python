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






T = TypeVar("T", bound="IntegrationLoyaltyTransactionDto")



@_attrs_define
class IntegrationLoyaltyTransactionDto:
    

    id: UUID
    """ Id bản ghi """
    type_: None | str
    """ Loại """
    action_type: None | str
    """ Tên hành động tích điểm; bỏ trống là `MANUAL` """
    points: int
    """ Số điểm """
    balance_after: int
    """ Số dư sau giao dịch, VND """
    occurred_at: datetime.datetime
    """ Thời điểm xảy ra """
    source_event_id: None | str | Unset = UNSET
    """ Id sự kiện bên hệ thống của bạn; dùng để tránh cộng điểm hai lần """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_: None | str
        type_ = self.type_

        action_type: None | str
        action_type = self.action_type

        points = self.points

        balance_after = self.balance_after

        occurred_at = self.occurred_at.isoformat()

        source_event_id: None | str | Unset
        if isinstance(self.source_event_id, Unset):
            source_event_id = UNSET
        else:
            source_event_id = self.source_event_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "type": type_,
            "actionType": action_type,
            "points": points,
            "balanceAfter": balance_after,
            "occurredAt": occurred_at,
        })
        if source_event_id is not UNSET:
            field_dict["sourceEventId"] = source_event_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        def _parse_action_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        action_type = _parse_action_type(d.pop("actionType"))


        points = d.pop("points")

        balance_after = d.pop("balanceAfter")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        def _parse_source_event_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_event_id = _parse_source_event_id(d.pop("sourceEventId", UNSET))


        integration_loyalty_transaction_dto = cls(
            id=id,
            type_=type_,
            action_type=action_type,
            points=points,
            balance_after=balance_after,
            occurred_at=occurred_at,
            source_event_id=source_event_id,
        )

        return integration_loyalty_transaction_dto

