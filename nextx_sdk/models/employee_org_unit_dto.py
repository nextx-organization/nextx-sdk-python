from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EmployeeOrgUnitDto")



@_attrs_define
class EmployeeOrgUnitDto:
    

    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    division_name: None | str | Unset = UNSET
    """ Tên khối """
    group_name: None | str | Unset = UNSET
    """ Tên nhóm """
    team_name: None | str | Unset = UNSET
    """ Tên đội """
    department_name: None | str | Unset = UNSET
    """ Tên phòng ban """
    cost_center: None | str | Unset = UNSET
    """ Trung tâm chi phí """





    def to_dict(self) -> dict[str, Any]:
        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        division_name: None | str | Unset
        if isinstance(self.division_name, Unset):
            division_name = UNSET
        else:
            division_name = self.division_name

        group_name: None | str | Unset
        if isinstance(self.group_name, Unset):
            group_name = UNSET
        else:
            group_name = self.group_name

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        department_name: None | str | Unset
        if isinstance(self.department_name, Unset):
            department_name = UNSET
        else:
            department_name = self.department_name

        cost_center: None | str | Unset
        if isinstance(self.cost_center, Unset):
            cost_center = UNSET
        else:
            cost_center = self.cost_center


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if division_name is not UNSET:
            field_dict["divisionName"] = division_name
        if group_name is not UNSET:
            field_dict["groupName"] = group_name
        if team_name is not UNSET:
            field_dict["teamName"] = team_name
        if department_name is not UNSET:
            field_dict["departmentName"] = department_name
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_division_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        division_name = _parse_division_name(d.pop("divisionName", UNSET))


        def _parse_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_name = _parse_group_name(d.pop("groupName", UNSET))


        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("teamName", UNSET))


        def _parse_department_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department_name = _parse_department_name(d.pop("departmentName", UNSET))


        def _parse_cost_center(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_center = _parse_cost_center(d.pop("costCenter", UNSET))


        employee_org_unit_dto = cls(
            branch_name=branch_name,
            division_name=division_name,
            group_name=group_name,
            team_name=team_name,
            department_name=department_name,
            cost_center=cost_center,
        )

        return employee_org_unit_dto

