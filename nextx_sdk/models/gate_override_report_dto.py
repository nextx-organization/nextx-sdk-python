from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.gate_override_report_dto_by_item_type_0 import GateOverrideReportDtoByItemType0





T = TypeVar("T", bound="GateOverrideReportDto")



@_attrs_define
class GateOverrideReportDto:
    

    total: int | Unset = UNSET
    """ Tổng số lần bỏ qua cổng kiểm """
    by_item: GateOverrideReportDtoByItemType0 | None | Unset = UNSET
    """ Số lần theo từng hạng mục thiếu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_override_report_dto_by_item_type_0 import GateOverrideReportDtoByItemType0 # noqa: PLC0415
        total = self.total

        by_item: dict[str, Any] | None | Unset
        if isinstance(self.by_item, Unset):
            by_item = UNSET
        elif isinstance(self.by_item, GateOverrideReportDtoByItemType0):
            by_item = self.by_item.to_dict()
        else:
            by_item = self.by_item


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if by_item is not UNSET:
            field_dict["byItem"] = by_item

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_override_report_dto_by_item_type_0 import GateOverrideReportDtoByItemType0 # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        def _parse_by_item(data: object) -> GateOverrideReportDtoByItemType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                by_item_type_0 = GateOverrideReportDtoByItemType0.from_dict(data)



                return by_item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateOverrideReportDtoByItemType0 | None | Unset, data)

        by_item = _parse_by_item(d.pop("byItem", UNSET))


        gate_override_report_dto = cls(
            total=total,
            by_item=by_item,
        )

        return gate_override_report_dto

