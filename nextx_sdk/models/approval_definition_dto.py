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

if TYPE_CHECKING:
  from ..models.approval_step_dto import ApprovalStepDto





T = TypeVar("T", bound="ApprovalDefinitionDto")



@_attrs_define
class ApprovalDefinitionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    execution_mode: None | str | Unset = UNSET
    """ Cách chạy quy trình """
    steps: list[ApprovalStepDto] | None | Unset = UNSET
    """ Các bước """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    code: None | str | Unset = UNSET
    """ Mã """
    allow_self_approval: bool | Unset = UNSET
    """ Cho người gửi tự duyệt """





    def to_dict(self) -> dict[str, Any]:
        from ..models.approval_step_dto import ApprovalStepDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        execution_mode: None | str | Unset
        if isinstance(self.execution_mode, Unset):
            execution_mode = UNSET
        else:
            execution_mode = self.execution_mode

        steps: list[dict[str, Any]] | None | Unset
        if isinstance(self.steps, Unset):
            steps = UNSET
        elif isinstance(self.steps, list):
            steps = []
            for steps_type_0_item_data in self.steps:
                steps_type_0_item = steps_type_0_item_data.to_dict()
                steps.append(steps_type_0_item)


        else:
            steps = self.steps

        is_active = self.is_active

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        allow_self_approval = self.allow_self_approval


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if execution_mode is not UNSET:
            field_dict["executionMode"] = execution_mode
        if steps is not UNSET:
            field_dict["steps"] = steps
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if code is not UNSET:
            field_dict["code"] = code
        if allow_self_approval is not UNSET:
            field_dict["allowSelfApproval"] = allow_self_approval

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval_step_dto import ApprovalStepDto # noqa: PLC0415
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


        def _parse_execution_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_mode = _parse_execution_mode(d.pop("executionMode", UNSET))


        def _parse_steps(data: object) -> list[ApprovalStepDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                steps_type_0 = []
                _steps_type_0 = data
                for steps_type_0_item_data in (_steps_type_0):
                    steps_type_0_item = ApprovalStepDto.from_dict(steps_type_0_item_data)



                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ApprovalStepDto] | None | Unset, data)

        steps = _parse_steps(d.pop("steps", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        allow_self_approval = d.pop("allowSelfApproval", UNSET)

        approval_definition_dto = cls(
            id=id,
            name=name,
            execution_mode=execution_mode,
            steps=steps,
            is_active=is_active,
            updated_at=updated_at,
            code=code,
            allow_self_approval=allow_self_approval,
        )

        return approval_definition_dto

