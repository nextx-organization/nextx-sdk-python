from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_product_request_item import OpenApiProductRequestItem





T = TypeVar("T", bound="CreateOpenApiProductsRequest")



@_attrs_define
class CreateOpenApiProductsRequest:
    

    items: list[OpenApiProductRequestItem] | None
    """ Các dòng hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_product_request_item import OpenApiProductRequestItem # noqa: PLC0415
        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_product_request_item import OpenApiProductRequestItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[OpenApiProductRequestItem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OpenApiProductRequestItem.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiProductRequestItem] | None, data)

        items = _parse_items(d.pop("items"))


        create_open_api_products_request = cls(
            items=items,
        )

        return create_open_api_products_request

