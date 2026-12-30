from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.outlet_route_assignment_dto import OutletRouteAssignmentDto





T = TypeVar("T", bound="OutletRouteDto")



@_attrs_define
class OutletRouteDto:
    

    route_id: UUID | Unset = UNSET
    """ Id tuyến """
    route_code: None | str | Unset = UNSET
    """ Mã tuyến """
    name: None | str | Unset = UNSET
    """ Tên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    visit_order: int | Unset = UNSET
    """ Thứ tự ghé """
    assigned_rep_id: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách """
    assigned_rep_code: None | str | Unset = UNSET
    """ Mã nhân viên phụ trách """
    assigned_rep_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách """
    role_type: None | str | Unset = UNSET
    """ Vai trò """
    assignments: list[OutletRouteAssignmentDto] | None | Unset = UNSET
    """ Các lượt phân công """
    visit_days: list[int] | None | Unset = UNSET
    """ Các ngày ghé """





    def to_dict(self) -> dict[str, Any]:
        from ..models.outlet_route_assignment_dto import OutletRouteAssignmentDto # noqa: PLC0415
        route_id: str | Unset = UNSET
        if not isinstance(self.route_id, Unset):
            route_id = str(self.route_id)

        route_code: None | str | Unset
        if isinstance(self.route_code, Unset):
            route_code = UNSET
        else:
            route_code = self.route_code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        visit_order = self.visit_order

        assigned_rep_id: None | str | Unset
        if isinstance(self.assigned_rep_id, Unset):
            assigned_rep_id = UNSET
        elif isinstance(self.assigned_rep_id, UUID):
            assigned_rep_id = str(self.assigned_rep_id)
        else:
            assigned_rep_id = self.assigned_rep_id

        assigned_rep_code: None | str | Unset
        if isinstance(self.assigned_rep_code, Unset):
            assigned_rep_code = UNSET
        else:
            assigned_rep_code = self.assigned_rep_code

        assigned_rep_name: None | str | Unset
        if isinstance(self.assigned_rep_name, Unset):
            assigned_rep_name = UNSET
        else:
            assigned_rep_name = self.assigned_rep_name

        role_type: None | str | Unset
        if isinstance(self.role_type, Unset):
            role_type = UNSET
        else:
            role_type = self.role_type

        assignments: list[dict[str, Any]] | None | Unset
        if isinstance(self.assignments, Unset):
            assignments = UNSET
        elif isinstance(self.assignments, list):
            assignments = []
            for assignments_type_0_item_data in self.assignments:
                assignments_type_0_item = assignments_type_0_item_data.to_dict()
                assignments.append(assignments_type_0_item)


        else:
            assignments = self.assignments

        visit_days: list[int] | None | Unset
        if isinstance(self.visit_days, Unset):
            visit_days = UNSET
        elif isinstance(self.visit_days, list):
            visit_days = self.visit_days


        else:
            visit_days = self.visit_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if route_id is not UNSET:
            field_dict["routeId"] = route_id
        if route_code is not UNSET:
            field_dict["routeCode"] = route_code
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if visit_order is not UNSET:
            field_dict["visitOrder"] = visit_order
        if assigned_rep_id is not UNSET:
            field_dict["assignedRepId"] = assigned_rep_id
        if assigned_rep_code is not UNSET:
            field_dict["assignedRepCode"] = assigned_rep_code
        if assigned_rep_name is not UNSET:
            field_dict["assignedRepName"] = assigned_rep_name
        if role_type is not UNSET:
            field_dict["roleType"] = role_type
        if assignments is not UNSET:
            field_dict["assignments"] = assignments
        if visit_days is not UNSET:
            field_dict["visitDays"] = visit_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outlet_route_assignment_dto import OutletRouteAssignmentDto # noqa: PLC0415
        d = dict(src_dict)
        _route_id = d.pop("routeId", UNSET)
        route_id: UUID | Unset
        if isinstance(_route_id,  Unset):
            route_id = UNSET
        else:
            route_id = UUID(_route_id)




        def _parse_route_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_code = _parse_route_code(d.pop("routeCode", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        visit_order = d.pop("visitOrder", UNSET)

        def _parse_assigned_rep_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_rep_id_type_0 = UUID(data)



                return assigned_rep_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_rep_id = _parse_assigned_rep_id(d.pop("assignedRepId", UNSET))


        def _parse_assigned_rep_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_rep_code = _parse_assigned_rep_code(d.pop("assignedRepCode", UNSET))


        def _parse_assigned_rep_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_rep_name = _parse_assigned_rep_name(d.pop("assignedRepName", UNSET))


        def _parse_role_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_type = _parse_role_type(d.pop("roleType", UNSET))


        def _parse_assignments(data: object) -> list[OutletRouteAssignmentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assignments_type_0 = []
                _assignments_type_0 = data
                for assignments_type_0_item_data in (_assignments_type_0):
                    assignments_type_0_item = OutletRouteAssignmentDto.from_dict(assignments_type_0_item_data)



                    assignments_type_0.append(assignments_type_0_item)

                return assignments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OutletRouteAssignmentDto] | None | Unset, data)

        assignments = _parse_assignments(d.pop("assignments", UNSET))


        def _parse_visit_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                visit_days_type_0 = cast(list[int], data)

                return visit_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        visit_days = _parse_visit_days(d.pop("visitDays", UNSET))


        outlet_route_dto = cls(
            route_id=route_id,
            route_code=route_code,
            name=name,
            status=status,
            visit_order=visit_order,
            assigned_rep_id=assigned_rep_id,
            assigned_rep_code=assigned_rep_code,
            assigned_rep_name=assigned_rep_name,
            role_type=role_type,
            assignments=assignments,
            visit_days=visit_days,
        )

        return outlet_route_dto

