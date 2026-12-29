from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="JournalLineDetail")



@_attrs_define
class JournalLineDetail:
    

    pair_no: int | None | Unset = UNSET
    item_id: None | Unset | UUID = UNSET
    """ Id hàng """
    item_code: None | str | Unset = UNSET
    """ Mã hàng """
    item_name: None | str | Unset = UNSET
    """ Tên hàng """
    quantity: float | None | Unset = UNSET
    """ Số lượng """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    warehouse_id: None | Unset | UUID = UNSET
    """ Id kho """
    reason_code: None | str | Unset = UNSET
    """ Mã lý do """
    cost_object_id: None | Unset | UUID = UNSET
    """ Id đối tượng tính giá thành """
    source_line_ref: None | str | Unset = UNSET
    is_empty: bool | Unset = UNSET
    """ Không có dữ liệu """





    def to_dict(self) -> dict[str, Any]:
        pair_no: int | None | Unset
        if isinstance(self.pair_no, Unset):
            pair_no = UNSET
        else:
            pair_no = self.pair_no

        item_id: None | str | Unset
        if isinstance(self.item_id, Unset):
            item_id = UNSET
        elif isinstance(self.item_id, UUID):
            item_id = str(self.item_id)
        else:
            item_id = self.item_id

        item_code: None | str | Unset
        if isinstance(self.item_code, Unset):
            item_code = UNSET
        else:
            item_code = self.item_code

        item_name: None | str | Unset
        if isinstance(self.item_name, Unset):
            item_name = UNSET
        else:
            item_name = self.item_name

        quantity: float | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        warehouse_id: None | str | Unset
        if isinstance(self.warehouse_id, Unset):
            warehouse_id = UNSET
        elif isinstance(self.warehouse_id, UUID):
            warehouse_id = str(self.warehouse_id)
        else:
            warehouse_id = self.warehouse_id

        reason_code: None | str | Unset
        if isinstance(self.reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = self.reason_code

        cost_object_id: None | str | Unset
        if isinstance(self.cost_object_id, Unset):
            cost_object_id = UNSET
        elif isinstance(self.cost_object_id, UUID):
            cost_object_id = str(self.cost_object_id)
        else:
            cost_object_id = self.cost_object_id

        source_line_ref: None | str | Unset
        if isinstance(self.source_line_ref, Unset):
            source_line_ref = UNSET
        else:
            source_line_ref = self.source_line_ref

        is_empty = self.is_empty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if pair_no is not UNSET:
            field_dict["pairNo"] = pair_no
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if item_code is not UNSET:
            field_dict["itemCode"] = item_code
        if item_name is not UNSET:
            field_dict["itemName"] = item_name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if cost_object_id is not UNSET:
            field_dict["costObjectId"] = cost_object_id
        if source_line_ref is not UNSET:
            field_dict["sourceLineRef"] = source_line_ref
        if is_empty is not UNSET:
            field_dict["isEmpty"] = is_empty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_pair_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pair_no = _parse_pair_no(d.pop("pairNo", UNSET))


        def _parse_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                item_id_type_0 = UUID(data)



                return item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        item_id = _parse_item_id(d.pop("itemId", UNSET))


        def _parse_item_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_code = _parse_item_code(d.pop("itemCode", UNSET))


        def _parse_item_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_name = _parse_item_name(d.pop("itemName", UNSET))


        def _parse_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        def _parse_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warehouse_id_type_0 = UUID(data)



                return warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        warehouse_id = _parse_warehouse_id(d.pop("warehouseId", UNSET))


        def _parse_reason_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason_code = _parse_reason_code(d.pop("reasonCode", UNSET))


        def _parse_cost_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cost_object_id_type_0 = UUID(data)



                return cost_object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cost_object_id = _parse_cost_object_id(d.pop("costObjectId", UNSET))


        def _parse_source_line_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_line_ref = _parse_source_line_ref(d.pop("sourceLineRef", UNSET))


        is_empty = d.pop("isEmpty", UNSET)

        journal_line_detail = cls(
            pair_no=pair_no,
            item_id=item_id,
            item_code=item_code,
            item_name=item_name,
            quantity=quantity,
            unit_code=unit_code,
            warehouse_id=warehouse_id,
            reason_code=reason_code,
            cost_object_id=cost_object_id,
            source_line_ref=source_line_ref,
            is_empty=is_empty,
        )

        return journal_line_detail

