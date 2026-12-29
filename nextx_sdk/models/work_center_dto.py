from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WorkCenterDto")



@_attrs_define
class WorkCenterDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    rm_warehouse_id: None | Unset | UUID = UNSET
    """ Id kho nguyên liệu """
    wip_warehouse_id: None | Unset | UUID = UNSET
    """ Id kho dở dang """
    fg_warehouse_id: None | Unset | UUID = UNSET
    """ Id kho thành phẩm """
    normal_capacity: float | None | Unset = UNSET
    """ Công suất bình thường """
    capacity_uom: None | str | Unset = UNSET
    """ Đơn vị công suất """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        rm_warehouse_id: None | str | Unset
        if isinstance(self.rm_warehouse_id, Unset):
            rm_warehouse_id = UNSET
        elif isinstance(self.rm_warehouse_id, UUID):
            rm_warehouse_id = str(self.rm_warehouse_id)
        else:
            rm_warehouse_id = self.rm_warehouse_id

        wip_warehouse_id: None | str | Unset
        if isinstance(self.wip_warehouse_id, Unset):
            wip_warehouse_id = UNSET
        elif isinstance(self.wip_warehouse_id, UUID):
            wip_warehouse_id = str(self.wip_warehouse_id)
        else:
            wip_warehouse_id = self.wip_warehouse_id

        fg_warehouse_id: None | str | Unset
        if isinstance(self.fg_warehouse_id, Unset):
            fg_warehouse_id = UNSET
        elif isinstance(self.fg_warehouse_id, UUID):
            fg_warehouse_id = str(self.fg_warehouse_id)
        else:
            fg_warehouse_id = self.fg_warehouse_id

        normal_capacity: float | None | Unset
        if isinstance(self.normal_capacity, Unset):
            normal_capacity = UNSET
        else:
            normal_capacity = self.normal_capacity

        capacity_uom: None | str | Unset
        if isinstance(self.capacity_uom, Unset):
            capacity_uom = UNSET
        else:
            capacity_uom = self.capacity_uom

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if rm_warehouse_id is not UNSET:
            field_dict["rmWarehouseId"] = rm_warehouse_id
        if wip_warehouse_id is not UNSET:
            field_dict["wipWarehouseId"] = wip_warehouse_id
        if fg_warehouse_id is not UNSET:
            field_dict["fgWarehouseId"] = fg_warehouse_id
        if normal_capacity is not UNSET:
            field_dict["normalCapacity"] = normal_capacity
        if capacity_uom is not UNSET:
            field_dict["capacityUom"] = capacity_uom
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_rm_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rm_warehouse_id_type_0 = UUID(data)



                return rm_warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rm_warehouse_id = _parse_rm_warehouse_id(d.pop("rmWarehouseId", UNSET))


        def _parse_wip_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                wip_warehouse_id_type_0 = UUID(data)



                return wip_warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        wip_warehouse_id = _parse_wip_warehouse_id(d.pop("wipWarehouseId", UNSET))


        def _parse_fg_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fg_warehouse_id_type_0 = UUID(data)



                return fg_warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        fg_warehouse_id = _parse_fg_warehouse_id(d.pop("fgWarehouseId", UNSET))


        def _parse_normal_capacity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        normal_capacity = _parse_normal_capacity(d.pop("normalCapacity", UNSET))


        def _parse_capacity_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        capacity_uom = _parse_capacity_uom(d.pop("capacityUom", UNSET))


        is_active = d.pop("isActive", UNSET)

        work_center_dto = cls(
            id=id,
            code=code,
            name=name,
            branch_id=branch_id,
            rm_warehouse_id=rm_warehouse_id,
            wip_warehouse_id=wip_warehouse_id,
            fg_warehouse_id=fg_warehouse_id,
            normal_capacity=normal_capacity,
            capacity_uom=capacity_uom,
            is_active=is_active,
        )

        return work_center_dto

