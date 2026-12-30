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
  from ..models.budget_plan_grid_row_dto import BudgetPlanGridRowDto
  from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto





T = TypeVar("T", bound="BudgetPlanGridDto")



@_attrs_define
class BudgetPlanGridDto:
    

    plan: BudgetPlanListItemDto | Unset = UNSET
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    rows: list[BudgetPlanGridRowDto] | None | Unset = UNSET
    """ Các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_plan_grid_row_dto import BudgetPlanGridRowDto # noqa: PLC0415
        from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto # noqa: PLC0415
        plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.to_dict()

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if plan is not UNSET:
            field_dict["plan"] = plan
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if rows is not UNSET:
            field_dict["rows"] = rows

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_plan_grid_row_dto import BudgetPlanGridRowDto # noqa: PLC0415
        from ..models.budget_plan_list_item_dto import BudgetPlanListItemDto # noqa: PLC0415
        d = dict(src_dict)
        _plan = d.pop("plan", UNSET)
        plan: BudgetPlanListItemDto | Unset
        if isinstance(_plan,  Unset):
            plan = UNSET
        else:
            plan = BudgetPlanListItemDto.from_dict(_plan)




        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_rows(data: object) -> list[BudgetPlanGridRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = BudgetPlanGridRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetPlanGridRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        budget_plan_grid_dto = cls(
            plan=plan,
            branch_id=branch_id,
            rows=rows,
        )

        return budget_plan_grid_dto

