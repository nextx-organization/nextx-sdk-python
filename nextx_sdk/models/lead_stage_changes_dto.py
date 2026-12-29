from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lead_stage_change_item_dto import LeadStageChangeItemDto





T = TypeVar("T", bound="LeadStageChangesDto")



@_attrs_define
class LeadStageChangesDto:
    

    changes: int | Unset = UNSET
    """ Số thay đổi """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    recent: list[LeadStageChangeItemDto] | None | Unset = UNSET
    """ Các mục gần đây """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_stage_change_item_dto import LeadStageChangeItemDto # noqa: PLC0415
        changes = self.changes

        contacts = self.contacts

        recent: list[dict[str, Any]] | None | Unset
        if isinstance(self.recent, Unset):
            recent = UNSET
        elif isinstance(self.recent, list):
            recent = []
            for recent_type_0_item_data in self.recent:
                recent_type_0_item = recent_type_0_item_data.to_dict()
                recent.append(recent_type_0_item)


        else:
            recent = self.recent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if changes is not UNSET:
            field_dict["changes"] = changes
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if recent is not UNSET:
            field_dict["recent"] = recent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_stage_change_item_dto import LeadStageChangeItemDto # noqa: PLC0415
        d = dict(src_dict)
        changes = d.pop("changes", UNSET)

        contacts = d.pop("contacts", UNSET)

        def _parse_recent(data: object) -> list[LeadStageChangeItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recent_type_0 = []
                _recent_type_0 = data
                for recent_type_0_item_data in (_recent_type_0):
                    recent_type_0_item = LeadStageChangeItemDto.from_dict(recent_type_0_item_data)



                    recent_type_0.append(recent_type_0_item)

                return recent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadStageChangeItemDto] | None | Unset, data)

        recent = _parse_recent(d.pop("recent", UNSET))


        lead_stage_changes_dto = cls(
            changes=changes,
            contacts=contacts,
            recent=recent,
        )

        return lead_stage_changes_dto

