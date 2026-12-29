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






T = TypeVar("T", bound="TierHistoryEntryDto")



@_attrs_define
class TierHistoryEntryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    from_tier: None | str | Unset = UNSET
    """ Từ hạng """
    to_tier: None | str | Unset = UNSET
    """ Đến hạng """
    changed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đổi """
    changed_by: None | Unset | UUID = UNSET
    """ Id người đổi """
    reason: None | str | Unset = UNSET
    """ Lý do """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        from_tier: None | str | Unset
        if isinstance(self.from_tier, Unset):
            from_tier = UNSET
        else:
            from_tier = self.from_tier

        to_tier: None | str | Unset
        if isinstance(self.to_tier, Unset):
            to_tier = UNSET
        else:
            to_tier = self.to_tier

        changed_at: str | Unset = UNSET
        if not isinstance(self.changed_at, Unset):
            changed_at = self.changed_at.isoformat()

        changed_by: None | str | Unset
        if isinstance(self.changed_by, Unset):
            changed_by = UNSET
        elif isinstance(self.changed_by, UUID):
            changed_by = str(self.changed_by)
        else:
            changed_by = self.changed_by

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if from_tier is not UNSET:
            field_dict["fromTier"] = from_tier
        if to_tier is not UNSET:
            field_dict["toTier"] = to_tier
        if changed_at is not UNSET:
            field_dict["changedAt"] = changed_at
        if changed_by is not UNSET:
            field_dict["changedBy"] = changed_by
        if reason is not UNSET:
            field_dict["reason"] = reason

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




        def _parse_from_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_tier = _parse_from_tier(d.pop("fromTier", UNSET))


        def _parse_to_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to_tier = _parse_to_tier(d.pop("toTier", UNSET))


        _changed_at = d.pop("changedAt", UNSET)
        changed_at: datetime.datetime | Unset
        if isinstance(_changed_at,  Unset):
            changed_at = UNSET
        else:
            changed_at = datetime.datetime.fromisoformat(_changed_at)




        def _parse_changed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                changed_by_type_0 = UUID(data)



                return changed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        changed_by = _parse_changed_by(d.pop("changedBy", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        tier_history_entry_dto = cls(
            id=id,
            from_tier=from_tier,
            to_tier=to_tier,
            changed_at=changed_at,
            changed_by=changed_by,
            reason=reason,
        )

        return tier_history_entry_dto

