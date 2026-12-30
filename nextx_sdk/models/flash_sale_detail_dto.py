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

if TYPE_CHECKING:
  from ..models.flash_sale_product_dto import FlashSaleProductDto





T = TypeVar("T", bound="FlashSaleDetailDto")



@_attrs_define
class FlashSaleDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    start_time: datetime.datetime | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: datetime.datetime | Unset = UNSET
    """ Giờ kết thúc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    products: list[FlashSaleProductDto] | None | Unset = UNSET
    """ Các sản phẩm """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    description: None | str | Unset = UNSET
    """ Mô tả """
    scope_branch_ids: list[UUID] | None | Unset = UNSET
    """ Id các chi nhánh áp dụng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.flash_sale_product_dto import FlashSaleProductDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        products: list[dict[str, Any]] | None | Unset
        if isinstance(self.products, Unset):
            products = UNSET
        elif isinstance(self.products, list):
            products = []
            for products_type_0_item_data in self.products:
                products_type_0_item = products_type_0_item_data.to_dict()
                products.append(products_type_0_item)


        else:
            products = self.products

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        scope_branch_ids: list[str] | None | Unset
        if isinstance(self.scope_branch_ids, Unset):
            scope_branch_ids = UNSET
        elif isinstance(self.scope_branch_ids, list):
            scope_branch_ids = []
            for scope_branch_ids_type_0_item_data in self.scope_branch_ids:
                scope_branch_ids_type_0_item = str(scope_branch_ids_type_0_item_data)
                scope_branch_ids.append(scope_branch_ids_type_0_item)


        else:
            scope_branch_ids = self.scope_branch_ids


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if status is not UNSET:
            field_dict["status"] = status
        if products is not UNSET:
            field_dict["products"] = products
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if description is not UNSET:
            field_dict["description"] = description
        if scope_branch_ids is not UNSET:
            field_dict["scopeBranchIds"] = scope_branch_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.flash_sale_product_dto import FlashSaleProductDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _start_time = d.pop("startTime", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time,  Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)




        _end_time = d.pop("endTime", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time,  Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_products(data: object) -> list[FlashSaleProductDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                products_type_0 = []
                _products_type_0 = data
                for products_type_0_item_data in (_products_type_0):
                    products_type_0_item = FlashSaleProductDto.from_dict(products_type_0_item_data)



                    products_type_0.append(products_type_0_item)

                return products_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FlashSaleProductDto] | None | Unset, data)

        products = _parse_products(d.pop("products", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_scope_branch_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scope_branch_ids_type_0 = []
                _scope_branch_ids_type_0 = data
                for scope_branch_ids_type_0_item_data in (_scope_branch_ids_type_0):
                    scope_branch_ids_type_0_item = UUID(scope_branch_ids_type_0_item_data)



                    scope_branch_ids_type_0.append(scope_branch_ids_type_0_item)

                return scope_branch_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        scope_branch_ids = _parse_scope_branch_ids(d.pop("scopeBranchIds", UNSET))


        flash_sale_detail_dto = cls(
            id=id,
            name=name,
            start_time=start_time,
            end_time=end_time,
            status=status,
            products=products,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            scope_branch_ids=scope_branch_ids,
        )

        return flash_sale_detail_dto

