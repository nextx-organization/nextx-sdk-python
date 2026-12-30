from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lead_interaction_contact_dto import LeadInteractionContactDto
  from ..models.lead_interaction_item_dto import LeadInteractionItemDto
  from ..models.lead_interaction_project_dto import LeadInteractionProjectDto
  from ..models.lead_interaction_staff_dto import LeadInteractionStaffDto
  from ..models.lead_interaction_stage_dto import LeadInteractionStageDto
  from ..models.lead_interaction_status_dto import LeadInteractionStatusDto
  from ..models.lead_interaction_summary_dto import LeadInteractionSummaryDto





T = TypeVar("T", bound="LeadInteractionsDto")



@_attrs_define
class LeadInteractionsDto:
    

    summary: LeadInteractionSummaryDto | Unset = UNSET
    staff: list[LeadInteractionStaffDto] | None | Unset = UNSET
    """ Nhân viên """
    stages: list[LeadInteractionStageDto] | None | Unset = UNSET
    """ Các bước """
    statuses: list[LeadInteractionStatusDto] | None | Unset = UNSET
    """ Các trạng thái """
    view: None | str | Unset = UNSET
    """ Cách trình bày danh sách: timeline theo thời gian, contact theo khách """
    items: list[LeadInteractionItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    contacts: list[LeadInteractionContactDto] | None | Unset = UNSET
    """ Các khách hàng """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    projects: list[LeadInteractionProjectDto] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_interaction_contact_dto import LeadInteractionContactDto # noqa: PLC0415
        from ..models.lead_interaction_item_dto import LeadInteractionItemDto # noqa: PLC0415
        from ..models.lead_interaction_project_dto import LeadInteractionProjectDto # noqa: PLC0415
        from ..models.lead_interaction_staff_dto import LeadInteractionStaffDto # noqa: PLC0415
        from ..models.lead_interaction_stage_dto import LeadInteractionStageDto # noqa: PLC0415
        from ..models.lead_interaction_status_dto import LeadInteractionStatusDto # noqa: PLC0415
        from ..models.lead_interaction_summary_dto import LeadInteractionSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        staff: list[dict[str, Any]] | None | Unset
        if isinstance(self.staff, Unset):
            staff = UNSET
        elif isinstance(self.staff, list):
            staff = []
            for staff_type_0_item_data in self.staff:
                staff_type_0_item = staff_type_0_item_data.to_dict()
                staff.append(staff_type_0_item)


        else:
            staff = self.staff

        stages: list[dict[str, Any]] | None | Unset
        if isinstance(self.stages, Unset):
            stages = UNSET
        elif isinstance(self.stages, list):
            stages = []
            for stages_type_0_item_data in self.stages:
                stages_type_0_item = stages_type_0_item_data.to_dict()
                stages.append(stages_type_0_item)


        else:
            stages = self.stages

        statuses: list[dict[str, Any]] | None | Unset
        if isinstance(self.statuses, Unset):
            statuses = UNSET
        elif isinstance(self.statuses, list):
            statuses = []
            for statuses_type_0_item_data in self.statuses:
                statuses_type_0_item = statuses_type_0_item_data.to_dict()
                statuses.append(statuses_type_0_item)


        else:
            statuses = self.statuses

        view: None | str | Unset
        if isinstance(self.view, Unset):
            view = UNSET
        else:
            view = self.view

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        contacts: list[dict[str, Any]] | None | Unset
        if isinstance(self.contacts, Unset):
            contacts = UNSET
        elif isinstance(self.contacts, list):
            contacts = []
            for contacts_type_0_item_data in self.contacts:
                contacts_type_0_item = contacts_type_0_item_data.to_dict()
                contacts.append(contacts_type_0_item)


        else:
            contacts = self.contacts

        total_count = self.total_count

        page = self.page

        page_size = self.page_size

        projects: list[dict[str, Any]] | None | Unset
        if isinstance(self.projects, Unset):
            projects = UNSET
        elif isinstance(self.projects, list):
            projects = []
            for projects_type_0_item_data in self.projects:
                projects_type_0_item = projects_type_0_item_data.to_dict()
                projects.append(projects_type_0_item)


        else:
            projects = self.projects


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if summary is not UNSET:
            field_dict["summary"] = summary
        if staff is not UNSET:
            field_dict["staff"] = staff
        if stages is not UNSET:
            field_dict["stages"] = stages
        if statuses is not UNSET:
            field_dict["statuses"] = statuses
        if view is not UNSET:
            field_dict["view"] = view
        if items is not UNSET:
            field_dict["items"] = items
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if projects is not UNSET:
            field_dict["projects"] = projects

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_interaction_contact_dto import LeadInteractionContactDto # noqa: PLC0415
        from ..models.lead_interaction_item_dto import LeadInteractionItemDto # noqa: PLC0415
        from ..models.lead_interaction_project_dto import LeadInteractionProjectDto # noqa: PLC0415
        from ..models.lead_interaction_staff_dto import LeadInteractionStaffDto # noqa: PLC0415
        from ..models.lead_interaction_stage_dto import LeadInteractionStageDto # noqa: PLC0415
        from ..models.lead_interaction_status_dto import LeadInteractionStatusDto # noqa: PLC0415
        from ..models.lead_interaction_summary_dto import LeadInteractionSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: LeadInteractionSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = LeadInteractionSummaryDto.from_dict(_summary)




        def _parse_staff(data: object) -> list[LeadInteractionStaffDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                staff_type_0 = []
                _staff_type_0 = data
                for staff_type_0_item_data in (_staff_type_0):
                    staff_type_0_item = LeadInteractionStaffDto.from_dict(staff_type_0_item_data)



                    staff_type_0.append(staff_type_0_item)

                return staff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionStaffDto] | None | Unset, data)

        staff = _parse_staff(d.pop("staff", UNSET))


        def _parse_stages(data: object) -> list[LeadInteractionStageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stages_type_0 = []
                _stages_type_0 = data
                for stages_type_0_item_data in (_stages_type_0):
                    stages_type_0_item = LeadInteractionStageDto.from_dict(stages_type_0_item_data)



                    stages_type_0.append(stages_type_0_item)

                return stages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionStageDto] | None | Unset, data)

        stages = _parse_stages(d.pop("stages", UNSET))


        def _parse_statuses(data: object) -> list[LeadInteractionStatusDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                statuses_type_0 = []
                _statuses_type_0 = data
                for statuses_type_0_item_data in (_statuses_type_0):
                    statuses_type_0_item = LeadInteractionStatusDto.from_dict(statuses_type_0_item_data)



                    statuses_type_0.append(statuses_type_0_item)

                return statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionStatusDto] | None | Unset, data)

        statuses = _parse_statuses(d.pop("statuses", UNSET))


        def _parse_view(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        view = _parse_view(d.pop("view", UNSET))


        def _parse_items(data: object) -> list[LeadInteractionItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = LeadInteractionItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_contacts(data: object) -> list[LeadInteractionContactDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contacts_type_0 = []
                _contacts_type_0 = data
                for contacts_type_0_item_data in (_contacts_type_0):
                    contacts_type_0_item = LeadInteractionContactDto.from_dict(contacts_type_0_item_data)



                    contacts_type_0.append(contacts_type_0_item)

                return contacts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionContactDto] | None | Unset, data)

        contacts = _parse_contacts(d.pop("contacts", UNSET))


        total_count = d.pop("totalCount", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        def _parse_projects(data: object) -> list[LeadInteractionProjectDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                projects_type_0 = []
                _projects_type_0 = data
                for projects_type_0_item_data in (_projects_type_0):
                    projects_type_0_item = LeadInteractionProjectDto.from_dict(projects_type_0_item_data)



                    projects_type_0.append(projects_type_0_item)

                return projects_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadInteractionProjectDto] | None | Unset, data)

        projects = _parse_projects(d.pop("projects", UNSET))


        lead_interactions_dto = cls(
            summary=summary,
            staff=staff,
            stages=stages,
            statuses=statuses,
            view=view,
            items=items,
            contacts=contacts,
            total_count=total_count,
            page=page,
            page_size=page_size,
            projects=projects,
        )

        return lead_interactions_dto

