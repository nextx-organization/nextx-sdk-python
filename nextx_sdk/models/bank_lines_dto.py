from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.bank_line_dto import BankLineDto





T = TypeVar("T", bound="BankLinesDto")



@_attrs_define
class BankLinesDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    items: list[BankLineDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.bank_line_dto import BankLineDto # noqa: PLC0415
        total = self.total

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bank_line_dto import BankLineDto # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        def _parse_items(data: object) -> list[BankLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = BankLineDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BankLineDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        bank_lines_dto = cls(
            total=total,
            items=items,
        )

        return bank_lines_dto

