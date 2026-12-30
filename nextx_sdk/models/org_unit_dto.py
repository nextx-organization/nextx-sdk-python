from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OrgUnitDto")



@_attrs_define
class OrgUnitDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    name_en: None | str | Unset = UNSET
    """ Tên tiếng Anh """
    code: None | str | Unset = UNSET
    """ Mã """
    level: int | Unset = UNSET
    """ Cấp trong cây tổ chức, `1` là cao nhất """
    level_name: None | str | Unset = UNSET
    """ Tên cấp """
    parent_id: None | Unset | UUID = UNSET
    """ Id mục cha """
    cost_center: None | str | Unset = UNSET
    """ Trung tâm chi phí """
    manager_employee_id: None | Unset | UUID = UNSET
    """ Id nhân viên quản lý đơn vị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    is_deleted: bool | Unset = UNSET
    """ Đã xoá """
    employee_count: int | Unset = UNSET
    """ Số nhân viên thuộc trực tiếp """
    total_employee_count: int | Unset = UNSET
    """ Số nhân viên gồm cả đơn vị con """
    children: list[OrgUnitDto] | None | Unset = UNSET
    """ Các mục con """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        level = self.level

        level_name: None | str | Unset
        if isinstance(self.level_name, Unset):
            level_name = UNSET
        else:
            level_name = self.level_name

        parent_id: None | str | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        elif isinstance(self.parent_id, UUID):
            parent_id = str(self.parent_id)
        else:
            parent_id = self.parent_id

        cost_center: None | str | Unset
        if isinstance(self.cost_center, Unset):
            cost_center = UNSET
        else:
            cost_center = self.cost_center

        manager_employee_id: None | str | Unset
        if isinstance(self.manager_employee_id, Unset):
            manager_employee_id = UNSET
        elif isinstance(self.manager_employee_id, UUID):
            manager_employee_id = str(self.manager_employee_id)
        else:
            manager_employee_id = self.manager_employee_id

        is_active = self.is_active

        is_deleted = self.is_deleted

        employee_count = self.employee_count

        total_employee_count = self.total_employee_count

        children: list[dict[str, Any]] | None | Unset
        if isinstance(self.children, Unset):
            children = UNSET
        elif isinstance(self.children, list):
            children = []
            for children_type_0_item_data in self.children:
                children_type_0_item = children_type_0_item_data.to_dict()
                children.append(children_type_0_item)


        else:
            children = self.children


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if name_en is not UNSET:
            field_dict["nameEn"] = name_en
        if code is not UNSET:
            field_dict["code"] = code
        if level is not UNSET:
            field_dict["level"] = level
        if level_name is not UNSET:
            field_dict["levelName"] = level_name
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if manager_employee_id is not UNSET:
            field_dict["managerEmployeeId"] = manager_employee_id
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if is_deleted is not UNSET:
            field_dict["isDeleted"] = is_deleted
        if employee_count is not UNSET:
            field_dict["employeeCount"] = employee_count
        if total_employee_count is not UNSET:
            field_dict["totalEmployeeCount"] = total_employee_count
        if children is not UNSET:
            field_dict["children"] = children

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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("nameEn", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        level = d.pop("level", UNSET)

        def _parse_level_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level_name = _parse_level_name(d.pop("levelName", UNSET))


        def _parse_parent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_id_type_0 = UUID(data)



                return parent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_id = _parse_parent_id(d.pop("parentId", UNSET))


        def _parse_cost_center(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_center = _parse_cost_center(d.pop("costCenter", UNSET))


        def _parse_manager_employee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                manager_employee_id_type_0 = UUID(data)



                return manager_employee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        manager_employee_id = _parse_manager_employee_id(d.pop("managerEmployeeId", UNSET))


        is_active = d.pop("isActive", UNSET)

        is_deleted = d.pop("isDeleted", UNSET)

        employee_count = d.pop("employeeCount", UNSET)

        total_employee_count = d.pop("totalEmployeeCount", UNSET)

        def _parse_children(data: object) -> list[OrgUnitDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                children_type_0 = []
                _children_type_0 = data
                for children_type_0_item_data in (_children_type_0):
                    children_type_0_item = OrgUnitDto.from_dict(children_type_0_item_data)



                    children_type_0.append(children_type_0_item)

                return children_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrgUnitDto] | None | Unset, data)

        children = _parse_children(d.pop("children", UNSET))


        org_unit_dto = cls(
            id=id,
            name=name,
            name_en=name_en,
            code=code,
            level=level,
            level_name=level_name,
            parent_id=parent_id,
            cost_center=cost_center,
            manager_employee_id=manager_employee_id,
            is_active=is_active,
            is_deleted=is_deleted,
            employee_count=employee_count,
            total_employee_count=total_employee_count,
            children=children,
        )

        return org_unit_dto

