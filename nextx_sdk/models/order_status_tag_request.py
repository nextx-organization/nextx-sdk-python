from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_status_tag_request_blocks_type_0_item import check_order_status_tag_request_blocks_type_0_item
from ..models.order_status_tag_request_blocks_type_0_item import OrderStatusTagRequestBlocksType0Item
from ..models.order_status_tag_request_within import check_order_status_tag_request_within
from ..models.order_status_tag_request_within import OrderStatusTagRequestWithin
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderStatusTagRequest")



@_attrs_define
class OrderStatusTagRequest:
    

    name: None | str
    """ Tên """
    within: OrderStatusTagRequestWithin | Unset = UNSET
    """ Thuộc bước của lệnh sản xuất: `DRAFT`, `RELEASED`, `IN_PROGRESS`, `TO_CLOSE`, `CLOSED` hoặc `CANCELLED` """
    blocks: list[OrderStatusTagRequestBlocksType0Item] | None | Unset = UNSET
    """ Các việc bị khoá: `RELEASE` phát lệnh, `ISSUE` xuất kho, `CONFIRM` báo công đoạn, `RECEIVE` nhập kho,
    `CLOSE` đóng lệnh """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        within: str | Unset = UNSET
        if not isinstance(self.within, Unset):
            within = self.within


        blocks: list[str] | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        elif isinstance(self.blocks, list):
            blocks = []
            for blocks_type_0_item_data in self.blocks:
                blocks_type_0_item: str = blocks_type_0_item_data
                blocks.append(blocks_type_0_item)


        else:
            blocks = self.blocks

        sort_order = self.sort_order

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
        })
        if within is not UNSET:
            field_dict["within"] = within
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        _within = d.pop("within", UNSET)
        within: OrderStatusTagRequestWithin | Unset
        if isinstance(_within,  Unset):
            within = UNSET
        else:
            within = check_order_status_tag_request_within(_within)




        def _parse_blocks(data: object) -> list[OrderStatusTagRequestBlocksType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocks_type_0 = []
                _blocks_type_0 = data
                for blocks_type_0_item_data in (_blocks_type_0):
                    blocks_type_0_item = check_order_status_tag_request_blocks_type_0_item(blocks_type_0_item_data)



                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderStatusTagRequestBlocksType0Item] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        order_status_tag_request = cls(
            name=name,
            within=within,
            blocks=blocks,
            sort_order=sort_order,
            is_active=is_active,
        )

        return order_status_tag_request

