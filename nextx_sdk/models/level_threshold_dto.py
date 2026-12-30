from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LevelThresholdDto")



@_attrs_define
class LevelThresholdDto:
    

    level: int
    """ Cấp """
    xp_required: int
    """ Điểm kinh nghiệm cần đạt """
    label: None | str
    """ Tên cấp độ """





    def to_dict(self) -> dict[str, Any]:
        level = self.level

        xp_required = self.xp_required

        label: None | str
        label = self.label


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "level": level,
            "xpRequired": xp_required,
            "label": label,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = d.pop("level")

        xp_required = d.pop("xpRequired")

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        level_threshold_dto = cls(
            level=level,
            xp_required=xp_required,
            label=label,
        )

        return level_threshold_dto

