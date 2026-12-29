from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_color_rule_color import check_record_color_rule_color
from ..models.record_color_rule_color import RecordColorRuleColor
from typing import cast

if TYPE_CHECKING:
  from ..models.record_filter import RecordFilter





T = TypeVar("T", bound="RecordColorRule")



@_attrs_define
class RecordColorRule:
    

    color: RecordColorRuleColor
    """ Màu hiển thị """
    filter_: RecordFilter





    def to_dict(self) -> dict[str, Any]:
        from ..models.record_filter import RecordFilter # noqa: PLC0415
        color: str = self.color

        filter_ = self.filter_.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "color": color,
            "filter": filter_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_filter import RecordFilter # noqa: PLC0415
        d = dict(src_dict)
        color = check_record_color_rule_color(d.pop("color"))




        filter_ = RecordFilter.from_dict(d.pop("filter"))




        record_color_rule = cls(
            color=color,
            filter_=filter_,
        )

        return record_color_rule

