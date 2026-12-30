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






T = TypeVar("T", bound="WarehouseStockRow")



@_attrs_define
class WarehouseStockRow:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    warehouse_id: UUID | Unset = UNSET
    """ Id kho """
    sku_id: UUID | Unset = UNSET
    """ Id mã hàng """
    on_hand: float | Unset = UNSET
    """ Tồn thực tế """
    last_movement_at: datetime.datetime | None | Unset = UNSET
    """ Lần biến động tồn gần nhất """





    def to_dict(self) -> dict[str, Any]:
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        warehouse_id: str | Unset = UNSET
        if not isinstance(self.warehouse_id, Unset):
            warehouse_id = str(self.warehouse_id)

        sku_id: str | Unset = UNSET
        if not isinstance(self.sku_id, Unset):
            sku_id = str(self.sku_id)

        on_hand = self.on_hand

        last_movement_at: None | str | Unset
        if isinstance(self.last_movement_at, Unset):
            last_movement_at = UNSET
        elif isinstance(self.last_movement_at, datetime.datetime):
            last_movement_at = self.last_movement_at.isoformat()
        else:
            last_movement_at = self.last_movement_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if sku_id is not UNSET:
            field_dict["skuId"] = sku_id
        if on_hand is not UNSET:
            field_dict["onHand"] = on_hand
        if last_movement_at is not UNSET:
            field_dict["lastMovementAt"] = last_movement_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        _warehouse_id = d.pop("warehouseId", UNSET)
        warehouse_id: UUID | Unset
        if isinstance(_warehouse_id,  Unset):
            warehouse_id = UNSET
        else:
            warehouse_id = UUID(_warehouse_id)




        _sku_id = d.pop("skuId", UNSET)
        sku_id: UUID | Unset
        if isinstance(_sku_id,  Unset):
            sku_id = UNSET
        else:
            sku_id = UUID(_sku_id)




        on_hand = d.pop("onHand", UNSET)

        def _parse_last_movement_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_movement_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_movement_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_movement_at = _parse_last_movement_at(d.pop("lastMovementAt", UNSET))


        warehouse_stock_row = cls(
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            sku_id=sku_id,
            on_hand=on_hand,
            last_movement_at=last_movement_at,
        )

        return warehouse_stock_row

