from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ContractTimelineEntryDto")



@_attrs_define
class ContractTimelineEntryDto:
    

    occurred_at: datetime.datetime | Unset = UNSET
    """ Thời điểm xảy ra """
    source: None | str | Unset = UNSET
    """ Nguồn """
    action: None | str | Unset = UNSET
    actor: None | str | Unset = UNSET
    """ Người thực hiện """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    also_on_provider: bool | Unset = UNSET
    """ Có cả bên nhà cung cấp """





    def to_dict(self) -> dict[str, Any]:
        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        action: None | str | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        else:
            action = self.action

        actor: None | str | Unset
        if isinstance(self.actor, Unset):
            actor = UNSET
        else:
            actor = self.actor

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        also_on_provider = self.also_on_provider


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at
        if source is not UNSET:
            field_dict["source"] = source
        if action is not UNSET:
            field_dict["action"] = action
        if actor is not UNSET:
            field_dict["actor"] = actor
        if note is not UNSET:
            field_dict["note"] = note
        if also_on_provider is not UNSET:
            field_dict["alsoOnProvider"] = also_on_provider

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _occurred_at = d.pop("occurredAt", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at,  Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)




        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        action = _parse_action(d.pop("action", UNSET))


        def _parse_actor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        actor = _parse_actor(d.pop("actor", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        also_on_provider = d.pop("alsoOnProvider", UNSET)

        contract_timeline_entry_dto = cls(
            occurred_at=occurred_at,
            source=source,
            action=action,
            actor=actor,
            note=note,
            also_on_provider=also_on_provider,
        )

        return contract_timeline_entry_dto

