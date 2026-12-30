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
  from ..models.approval_step_condition_dto import ApprovalStepConditionDto





T = TypeVar("T", bound="ApprovalStepDto")



@_attrs_define
class ApprovalStepDto:
    

    id: None | str | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    approver_mode: None | str | Unset = UNSET
    """ Cách chọn người duyệt """
    rule: None | str | Unset = UNSET
    """ Luật """
    condition: ApprovalStepConditionDto | Unset = UNSET
    approver_names: list[str] | None | Unset = UNSET
    """ Tên những người duyệt """
    due_hours: int | None | Unset = UNSET
    """ Hạn xử lý, giờ """
    escalate_on_overdue: bool | Unset = UNSET
    """ Quá hạn thì chuyển cấp trên """
    join_mode: None | str | Unset = UNSET
    """ Cần tất cả hay chỉ một người duyệt """
    approver_ids: list[UUID] | None | Unset = UNSET
    """ Id những người duyệt """
    role_code: None | str | Unset = UNSET
    """ Mã vai trò """





    def to_dict(self) -> dict[str, Any]:
        from ..models.approval_step_condition_dto import ApprovalStepConditionDto # noqa: PLC0415
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        approver_mode: None | str | Unset
        if isinstance(self.approver_mode, Unset):
            approver_mode = UNSET
        else:
            approver_mode = self.approver_mode

        rule: None | str | Unset
        if isinstance(self.rule, Unset):
            rule = UNSET
        else:
            rule = self.rule

        condition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.condition, Unset):
            condition = self.condition.to_dict()

        approver_names: list[str] | None | Unset
        if isinstance(self.approver_names, Unset):
            approver_names = UNSET
        elif isinstance(self.approver_names, list):
            approver_names = self.approver_names


        else:
            approver_names = self.approver_names

        due_hours: int | None | Unset
        if isinstance(self.due_hours, Unset):
            due_hours = UNSET
        else:
            due_hours = self.due_hours

        escalate_on_overdue = self.escalate_on_overdue

        join_mode: None | str | Unset
        if isinstance(self.join_mode, Unset):
            join_mode = UNSET
        else:
            join_mode = self.join_mode

        approver_ids: list[str] | None | Unset
        if isinstance(self.approver_ids, Unset):
            approver_ids = UNSET
        elif isinstance(self.approver_ids, list):
            approver_ids = []
            for approver_ids_type_0_item_data in self.approver_ids:
                approver_ids_type_0_item = str(approver_ids_type_0_item_data)
                approver_ids.append(approver_ids_type_0_item)


        else:
            approver_ids = self.approver_ids

        role_code: None | str | Unset
        if isinstance(self.role_code, Unset):
            role_code = UNSET
        else:
            role_code = self.role_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if approver_mode is not UNSET:
            field_dict["approverMode"] = approver_mode
        if rule is not UNSET:
            field_dict["rule"] = rule
        if condition is not UNSET:
            field_dict["condition"] = condition
        if approver_names is not UNSET:
            field_dict["approverNames"] = approver_names
        if due_hours is not UNSET:
            field_dict["dueHours"] = due_hours
        if escalate_on_overdue is not UNSET:
            field_dict["escalateOnOverdue"] = escalate_on_overdue
        if join_mode is not UNSET:
            field_dict["joinMode"] = join_mode
        if approver_ids is not UNSET:
            field_dict["approverIds"] = approver_ids
        if role_code is not UNSET:
            field_dict["roleCode"] = role_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval_step_condition_dto import ApprovalStepConditionDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_approver_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approver_mode = _parse_approver_mode(d.pop("approverMode", UNSET))


        def _parse_rule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rule = _parse_rule(d.pop("rule", UNSET))


        _condition = d.pop("condition", UNSET)
        condition: ApprovalStepConditionDto | Unset
        if isinstance(_condition,  Unset):
            condition = UNSET
        else:
            condition = ApprovalStepConditionDto.from_dict(_condition)




        def _parse_approver_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approver_names_type_0 = cast(list[str], data)

                return approver_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        approver_names = _parse_approver_names(d.pop("approverNames", UNSET))


        def _parse_due_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        due_hours = _parse_due_hours(d.pop("dueHours", UNSET))


        escalate_on_overdue = d.pop("escalateOnOverdue", UNSET)

        def _parse_join_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        join_mode = _parse_join_mode(d.pop("joinMode", UNSET))


        def _parse_approver_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approver_ids_type_0 = []
                _approver_ids_type_0 = data
                for approver_ids_type_0_item_data in (_approver_ids_type_0):
                    approver_ids_type_0_item = UUID(approver_ids_type_0_item_data)



                    approver_ids_type_0.append(approver_ids_type_0_item)

                return approver_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        approver_ids = _parse_approver_ids(d.pop("approverIds", UNSET))


        def _parse_role_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_code = _parse_role_code(d.pop("roleCode", UNSET))


        approval_step_dto = cls(
            id=id,
            name=name,
            approver_mode=approver_mode,
            rule=rule,
            condition=condition,
            approver_names=approver_names,
            due_hours=due_hours,
            escalate_on_overdue=escalate_on_overdue,
            join_mode=join_mode,
            approver_ids=approver_ids,
            role_code=role_code,
        )

        return approval_step_dto

