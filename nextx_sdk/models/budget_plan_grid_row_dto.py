from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BudgetPlanGridRowDto")



@_attrs_define
class BudgetPlanGridRowDto:
    

    budget_item_id: UUID | Unset = UNSET
    """ Id khoản mục ngân sách """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    parent_id: None | Unset | UUID = UNSET
    """ Id mục cha """
    kind: None | str | Unset = UNSET
    """ Loại """
    level: int | Unset = UNSET
    """ Cấp """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    is_leaf: bool | Unset = UNSET
    """ Không có mục con """
    months: list[float] | None | Unset = UNSET
    """ Các tháng """
    q1: float | Unset = UNSET
    """ Quý 1, VND """
    q2: float | Unset = UNSET
    """ Quý 2, VND """
    q3: float | Unset = UNSET
    """ Quý 3, VND """
    q4: float | Unset = UNSET
    """ Quý 4, VND """
    year: float | Unset = UNSET
    """ Năm """
    children: list[BudgetPlanGridRowDto] | None | Unset = UNSET
    """ Các mục con """





    def to_dict(self) -> dict[str, Any]:
        budget_item_id: str | Unset = UNSET
        if not isinstance(self.budget_item_id, Unset):
            budget_item_id = str(self.budget_item_id)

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

        parent_id: None | str | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        elif isinstance(self.parent_id, UUID):
            parent_id = str(self.parent_id)
        else:
            parent_id = self.parent_id

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        level = self.level

        sort_order = self.sort_order

        is_active = self.is_active

        is_leaf = self.is_leaf

        months: list[float] | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        elif isinstance(self.months, list):
            months = self.months


        else:
            months = self.months

        q1 = self.q1

        q2 = self.q2

        q3 = self.q3

        q4 = self.q4

        year = self.year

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
        if budget_item_id is not UNSET:
            field_dict["budgetItemId"] = budget_item_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if level is not UNSET:
            field_dict["level"] = level
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if is_leaf is not UNSET:
            field_dict["isLeaf"] = is_leaf
        if months is not UNSET:
            field_dict["months"] = months
        if q1 is not UNSET:
            field_dict["q1"] = q1
        if q2 is not UNSET:
            field_dict["q2"] = q2
        if q3 is not UNSET:
            field_dict["q3"] = q3
        if q4 is not UNSET:
            field_dict["q4"] = q4
        if year is not UNSET:
            field_dict["year"] = year
        if children is not UNSET:
            field_dict["children"] = children

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _budget_item_id = d.pop("budgetItemId", UNSET)
        budget_item_id: UUID | Unset
        if isinstance(_budget_item_id,  Unset):
            budget_item_id = UNSET
        else:
            budget_item_id = UUID(_budget_item_id)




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


        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        level = d.pop("level", UNSET)

        sort_order = d.pop("sortOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        is_leaf = d.pop("isLeaf", UNSET)

        def _parse_months(data: object) -> list[float] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                months_type_0 = cast(list[float], data)

                return months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))


        q1 = d.pop("q1", UNSET)

        q2 = d.pop("q2", UNSET)

        q3 = d.pop("q3", UNSET)

        q4 = d.pop("q4", UNSET)

        year = d.pop("year", UNSET)

        def _parse_children(data: object) -> list[BudgetPlanGridRowDto] | None | Unset:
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
                    children_type_0_item = BudgetPlanGridRowDto.from_dict(children_type_0_item_data)



                    children_type_0.append(children_type_0_item)

                return children_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetPlanGridRowDto] | None | Unset, data)

        children = _parse_children(d.pop("children", UNSET))


        budget_plan_grid_row_dto = cls(
            budget_item_id=budget_item_id,
            code=code,
            name=name,
            parent_id=parent_id,
            kind=kind,
            level=level,
            sort_order=sort_order,
            is_active=is_active,
            is_leaf=is_leaf,
            months=months,
            q1=q1,
            q2=q2,
            q3=q3,
            q4=q4,
            year=year,
            children=children,
        )

        return budget_plan_grid_row_dto

