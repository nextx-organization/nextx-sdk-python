from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BranchListDto")



@_attrs_define
class BranchListDto:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    cost_method: None | str | Unset = UNSET
    allow_negative_stock: bool | Unset = UNSET
    is_defect_warehouse: bool | Unset = UNSET
    enforce_non_negative_stock: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        is_active = self.is_active

        cost_method: None | str | Unset
        if isinstance(self.cost_method, Unset):
            cost_method = UNSET
        else:
            cost_method = self.cost_method

        allow_negative_stock = self.allow_negative_stock

        is_defect_warehouse = self.is_defect_warehouse

        enforce_non_negative_stock = self.enforce_non_negative_stock


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if cost_method is not UNSET:
            field_dict["costMethod"] = cost_method
        if allow_negative_stock is not UNSET:
            field_dict["allowNegativeStock"] = allow_negative_stock
        if is_defect_warehouse is not UNSET:
            field_dict["isDefectWarehouse"] = is_defect_warehouse
        if enforce_non_negative_stock is not UNSET:
            field_dict["enforceNonNegativeStock"] = enforce_non_negative_stock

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




        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_cost_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_method = _parse_cost_method(d.pop("costMethod", UNSET))


        allow_negative_stock = d.pop("allowNegativeStock", UNSET)

        is_defect_warehouse = d.pop("isDefectWarehouse", UNSET)

        enforce_non_negative_stock = d.pop("enforceNonNegativeStock", UNSET)

        branch_list_dto = cls(
            branch_id=branch_id,
            branch_name=branch_name,
            branch_code=branch_code,
            is_active=is_active,
            cost_method=cost_method,
            allow_negative_stock=allow_negative_stock,
            is_defect_warehouse=is_defect_warehouse,
            enforce_non_negative_stock=enforce_non_negative_stock,
        )

        return branch_list_dto

