from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.directive_list_row_dto import DirectiveListRowDto





T = TypeVar("T", bound="DirectiveListDto")



@_attrs_define
class DirectiveListDto:
    

    box: None | str | Unset = UNSET
    """ Hộp văn bản: `sent` đã gửi, `inbox` nhận, `related` liên quan """
    inbox_count: int | Unset = UNSET
    """ Số văn bản nhận """
    items: list[DirectiveListRowDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total: int | Unset = UNSET
    """ Tổng cộng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.directive_list_row_dto import DirectiveListRowDto # noqa: PLC0415
        box: None | str | Unset
        if isinstance(self.box, Unset):
            box = UNSET
        else:
            box = self.box

        inbox_count = self.inbox_count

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

        page = self.page

        page_size = self.page_size

        total = self.total


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if box is not UNSET:
            field_dict["box"] = box
        if inbox_count is not UNSET:
            field_dict["inboxCount"] = inbox_count
        if items is not UNSET:
            field_dict["items"] = items
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.directive_list_row_dto import DirectiveListRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_box(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        box = _parse_box(d.pop("box", UNSET))


        inbox_count = d.pop("inboxCount", UNSET)

        def _parse_items(data: object) -> list[DirectiveListRowDto] | None | Unset:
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
                    items_type_0_item = DirectiveListRowDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectiveListRowDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total = d.pop("total", UNSET)

        directive_list_dto = cls(
            box=box,
            inbox_count=inbox_count,
            items=items,
            page=page,
            page_size=page_size,
            total=total,
        )

        return directive_list_dto

