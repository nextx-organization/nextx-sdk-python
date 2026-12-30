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






T = TypeVar("T", bound="AutomationReportDto")



@_attrs_define
class AutomationReportDto:
    

    workflow_id: UUID | Unset = UNSET
    """ Id luồng tự động """
    workflow_name: None | str | Unset = UNSET
    """ Tên luồng tự động """
    trigger_type: None | str | Unset = UNSET
    """ Điểm bắt đầu của luồng """
    step_count: int | Unset = UNSET
    """ Số bước """
    enrolled: int | Unset = UNSET
    """ Số đã vào luồng """
    completed: int | Unset = UNSET
    """ Số đã hoàn tất """
    converted: int | Unset = UNSET
    """ Số đã chuyển đổi """
    conversion_rate: float | Unset = UNSET
    """ Tỷ lệ chuyển đổi, % """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        workflow_id: str | Unset = UNSET
        if not isinstance(self.workflow_id, Unset):
            workflow_id = str(self.workflow_id)

        workflow_name: None | str | Unset
        if isinstance(self.workflow_name, Unset):
            workflow_name = UNSET
        else:
            workflow_name = self.workflow_name

        trigger_type: None | str | Unset
        if isinstance(self.trigger_type, Unset):
            trigger_type = UNSET
        else:
            trigger_type = self.trigger_type

        step_count = self.step_count

        enrolled = self.enrolled

        completed = self.completed

        converted = self.converted

        conversion_rate = self.conversion_rate

        revenue = self.revenue

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if workflow_id is not UNSET:
            field_dict["workflowId"] = workflow_id
        if workflow_name is not UNSET:
            field_dict["workflowName"] = workflow_name
        if trigger_type is not UNSET:
            field_dict["triggerType"] = trigger_type
        if step_count is not UNSET:
            field_dict["stepCount"] = step_count
        if enrolled is not UNSET:
            field_dict["enrolled"] = enrolled
        if completed is not UNSET:
            field_dict["completed"] = completed
        if converted is not UNSET:
            field_dict["converted"] = converted
        if conversion_rate is not UNSET:
            field_dict["conversionRate"] = conversion_rate
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _workflow_id = d.pop("workflowId", UNSET)
        workflow_id: UUID | Unset
        if isinstance(_workflow_id,  Unset):
            workflow_id = UNSET
        else:
            workflow_id = UUID(_workflow_id)




        def _parse_workflow_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_name = _parse_workflow_name(d.pop("workflowName", UNSET))


        def _parse_trigger_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_type = _parse_trigger_type(d.pop("triggerType", UNSET))


        step_count = d.pop("stepCount", UNSET)

        enrolled = d.pop("enrolled", UNSET)

        completed = d.pop("completed", UNSET)

        converted = d.pop("converted", UNSET)

        conversion_rate = d.pop("conversionRate", UNSET)

        revenue = d.pop("revenue", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        automation_report_dto = cls(
            workflow_id=workflow_id,
            workflow_name=workflow_name,
            trigger_type=trigger_type,
            step_count=step_count,
            enrolled=enrolled,
            completed=completed,
            converted=converted,
            conversion_rate=conversion_rate,
            revenue=revenue,
            created_at=created_at,
        )

        return automation_report_dto

