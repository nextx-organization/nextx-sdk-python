from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.office_create_task_request_priority import check_office_create_task_request_priority
from ..models.office_create_task_request_priority import OfficeCreateTaskRequestPriority
from ..models.office_create_task_request_workload_unit import check_office_create_task_request_workload_unit
from ..models.office_create_task_request_workload_unit import OfficeCreateTaskRequestWorkloadUnit
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.task_doc_link_input import TaskDocLinkInput
  from ..models.task_link_input import TaskLinkInput





T = TypeVar("T", bound="OfficeCreateTaskRequest")



@_attrs_define
class OfficeCreateTaskRequest:
    

    title: None | str
    """ Tiêu đề """
    description: None | str | Unset = UNSET
    """ Mô tả """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    watcher_ids: list[UUID] | None | Unset = UNSET
    """ Id những người theo dõi """
    start_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành. Bắt buộc khi `allDay` là `true`; không được trước `startAt`. """
    workload: float | None | Unset = UNSET
    """ Khối lượng việc """
    workload_unit: OfficeCreateTaskRequestWorkloadUnit | Unset = UNSET
    """ Đơn vị của khối lượng việc. Bắt buộc khi `workload` lớn hơn 0. """
    priority: OfficeCreateTaskRequestPriority | Unset = UNSET
    """ Mức ưu tiên """
    source_type: None | str | Unset = UNSET
    """ Việc sinh ra từ đâu: `manual` nhập tay, `automation` tự động """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn. Bắt buộc khi `sourceType` là `crm_ticket`. """
    remind_before_minutes: int | None | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    auto_remind_overdue: bool | Unset = UNSET
    """ Tự nhắc khi việc quá hạn """
    task_list_id: None | Unset | UUID = UNSET
    """ Id danh sách việc """
    parent_task_id: None | Unset | UUID = UNSET
    """ Id việc cha """
    task_group_id: None | Unset | UUID = UNSET
    """ Id nhóm việc """
    tags: list[str] | None | Unset = UNSET
    """ Các nhãn """
    progress: int | None | Unset = UNSET
    """ Tiến độ, % """
    completes_source: bool | Unset = UNSET
    """ Xong việc thì đóng luôn phiếu hỗ trợ nguồn; chỉ dùng với việc sinh từ phiếu hỗ trợ CRM """
    requires_review: bool | Unset = UNSET
    """ Xong việc phải có người duyệt """
    reviewer_id: None | Unset | UUID = UNSET
    """ Id người duyệt """
    links: list[TaskLinkInput] | None | Unset = UNSET
    """ Các liên kết """
    doc_links: list[TaskDocLinkInput] | None | Unset = UNSET
    """ Tài liệu đính vào việc """
    all_day: bool | Unset = UNSET
    """ Việc hoặc lịch cả ngày, không có giờ """
    remind_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm nhắc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.task_doc_link_input import TaskDocLinkInput # noqa: PLC0415
        from ..models.task_link_input import TaskLinkInput # noqa: PLC0415
        title: None | str
        title = self.title

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        watcher_ids: list[str] | None | Unset
        if isinstance(self.watcher_ids, Unset):
            watcher_ids = UNSET
        elif isinstance(self.watcher_ids, list):
            watcher_ids = []
            for watcher_ids_type_0_item_data in self.watcher_ids:
                watcher_ids_type_0_item = str(watcher_ids_type_0_item_data)
                watcher_ids.append(watcher_ids_type_0_item)


        else:
            watcher_ids = self.watcher_ids

        start_at: None | str | Unset
        if isinstance(self.start_at, Unset):
            start_at = UNSET
        elif isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        workload: float | None | Unset
        if isinstance(self.workload, Unset):
            workload = UNSET
        else:
            workload = self.workload

        workload_unit: str | Unset = UNSET
        if not isinstance(self.workload_unit, Unset):
            workload_unit = self.workload_unit


        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority


        source_type: None | str | Unset
        if isinstance(self.source_type, Unset):
            source_type = UNSET
        else:
            source_type = self.source_type

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        remind_before_minutes: int | None | Unset
        if isinstance(self.remind_before_minutes, Unset):
            remind_before_minutes = UNSET
        else:
            remind_before_minutes = self.remind_before_minutes

        auto_remind_overdue = self.auto_remind_overdue

        task_list_id: None | str | Unset
        if isinstance(self.task_list_id, Unset):
            task_list_id = UNSET
        elif isinstance(self.task_list_id, UUID):
            task_list_id = str(self.task_list_id)
        else:
            task_list_id = self.task_list_id

        parent_task_id: None | str | Unset
        if isinstance(self.parent_task_id, Unset):
            parent_task_id = UNSET
        elif isinstance(self.parent_task_id, UUID):
            parent_task_id = str(self.parent_task_id)
        else:
            parent_task_id = self.parent_task_id

        task_group_id: None | str | Unset
        if isinstance(self.task_group_id, Unset):
            task_group_id = UNSET
        elif isinstance(self.task_group_id, UUID):
            task_group_id = str(self.task_group_id)
        else:
            task_group_id = self.task_group_id

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags


        else:
            tags = self.tags

        progress: int | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        completes_source = self.completes_source

        requires_review = self.requires_review

        reviewer_id: None | str | Unset
        if isinstance(self.reviewer_id, Unset):
            reviewer_id = UNSET
        elif isinstance(self.reviewer_id, UUID):
            reviewer_id = str(self.reviewer_id)
        else:
            reviewer_id = self.reviewer_id

        links: list[dict[str, Any]] | None | Unset
        if isinstance(self.links, Unset):
            links = UNSET
        elif isinstance(self.links, list):
            links = []
            for links_type_0_item_data in self.links:
                links_type_0_item = links_type_0_item_data.to_dict()
                links.append(links_type_0_item)


        else:
            links = self.links

        doc_links: list[dict[str, Any]] | None | Unset
        if isinstance(self.doc_links, Unset):
            doc_links = UNSET
        elif isinstance(self.doc_links, list):
            doc_links = []
            for doc_links_type_0_item_data in self.doc_links:
                doc_links_type_0_item = doc_links_type_0_item_data.to_dict()
                doc_links.append(doc_links_type_0_item)


        else:
            doc_links = self.doc_links

        all_day = self.all_day

        remind_at: None | str | Unset
        if isinstance(self.remind_at, Unset):
            remind_at = UNSET
        elif isinstance(self.remind_at, datetime.datetime):
            remind_at = self.remind_at.isoformat()
        else:
            remind_at = self.remind_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if watcher_ids is not UNSET:
            field_dict["watcherIds"] = watcher_ids
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if workload is not UNSET:
            field_dict["workload"] = workload
        if workload_unit is not UNSET:
            field_dict["workloadUnit"] = workload_unit
        if priority is not UNSET:
            field_dict["priority"] = priority
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if remind_before_minutes is not UNSET:
            field_dict["remindBeforeMinutes"] = remind_before_minutes
        if auto_remind_overdue is not UNSET:
            field_dict["autoRemindOverdue"] = auto_remind_overdue
        if task_list_id is not UNSET:
            field_dict["taskListId"] = task_list_id
        if parent_task_id is not UNSET:
            field_dict["parentTaskId"] = parent_task_id
        if task_group_id is not UNSET:
            field_dict["taskGroupId"] = task_group_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if progress is not UNSET:
            field_dict["progress"] = progress
        if completes_source is not UNSET:
            field_dict["completesSource"] = completes_source
        if requires_review is not UNSET:
            field_dict["requiresReview"] = requires_review
        if reviewer_id is not UNSET:
            field_dict["reviewerId"] = reviewer_id
        if links is not UNSET:
            field_dict["links"] = links
        if doc_links is not UNSET:
            field_dict["docLinks"] = doc_links
        if all_day is not UNSET:
            field_dict["allDay"] = all_day
        if remind_at is not UNSET:
            field_dict["remindAt"] = remind_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_doc_link_input import TaskDocLinkInput # noqa: PLC0415
        from ..models.task_link_input import TaskLinkInput # noqa: PLC0415
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_id_type_0 = UUID(data)



                return assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_id = _parse_assignee_id(d.pop("assigneeId", UNSET))


        def _parse_watcher_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                watcher_ids_type_0 = []
                _watcher_ids_type_0 = data
                for watcher_ids_type_0_item_data in (_watcher_ids_type_0):
                    watcher_ids_type_0_item = UUID(watcher_ids_type_0_item_data)



                    watcher_ids_type_0.append(watcher_ids_type_0_item)

                return watcher_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        watcher_ids = _parse_watcher_ids(d.pop("watcherIds", UNSET))


        def _parse_start_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_at = _parse_start_at(d.pop("startAt", UNSET))


        def _parse_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)



                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_at = _parse_due_at(d.pop("dueAt", UNSET))


        def _parse_workload(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        workload = _parse_workload(d.pop("workload", UNSET))


        _workload_unit = d.pop("workloadUnit", UNSET)
        workload_unit: OfficeCreateTaskRequestWorkloadUnit | Unset
        if isinstance(_workload_unit,  Unset):
            workload_unit = UNSET
        else:
            workload_unit = check_office_create_task_request_workload_unit(_workload_unit)




        _priority = d.pop("priority", UNSET)
        priority: OfficeCreateTaskRequestPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_office_create_task_request_priority(_priority)




        def _parse_source_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_type = _parse_source_type(d.pop("sourceType", UNSET))


        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)



                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("sourceId", UNSET))


        def _parse_remind_before_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remind_before_minutes = _parse_remind_before_minutes(d.pop("remindBeforeMinutes", UNSET))


        auto_remind_overdue = d.pop("autoRemindOverdue", UNSET)

        def _parse_task_list_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                task_list_id_type_0 = UUID(data)



                return task_list_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        task_list_id = _parse_task_list_id(d.pop("taskListId", UNSET))


        def _parse_parent_task_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_task_id_type_0 = UUID(data)



                return parent_task_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_task_id = _parse_parent_task_id(d.pop("parentTaskId", UNSET))


        def _parse_task_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                task_group_id_type_0 = UUID(data)



                return task_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        task_group_id = _parse_task_group_id(d.pop("taskGroupId", UNSET))


        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        def _parse_progress(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))


        completes_source = d.pop("completesSource", UNSET)

        requires_review = d.pop("requiresReview", UNSET)

        def _parse_reviewer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reviewer_id_type_0 = UUID(data)



                return reviewer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reviewer_id = _parse_reviewer_id(d.pop("reviewerId", UNSET))


        def _parse_links(data: object) -> list[TaskLinkInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                links_type_0 = []
                _links_type_0 = data
                for links_type_0_item_data in (_links_type_0):
                    links_type_0_item = TaskLinkInput.from_dict(links_type_0_item_data)



                    links_type_0.append(links_type_0_item)

                return links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaskLinkInput] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))


        def _parse_doc_links(data: object) -> list[TaskDocLinkInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                doc_links_type_0 = []
                _doc_links_type_0 = data
                for doc_links_type_0_item_data in (_doc_links_type_0):
                    doc_links_type_0_item = TaskDocLinkInput.from_dict(doc_links_type_0_item_data)



                    doc_links_type_0.append(doc_links_type_0_item)

                return doc_links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaskDocLinkInput] | None | Unset, data)

        doc_links = _parse_doc_links(d.pop("docLinks", UNSET))


        all_day = d.pop("allDay", UNSET)

        def _parse_remind_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                remind_at_type_0 = datetime.datetime.fromisoformat(data)



                return remind_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        remind_at = _parse_remind_at(d.pop("remindAt", UNSET))


        office_create_task_request = cls(
            title=title,
            description=description,
            assignee_id=assignee_id,
            watcher_ids=watcher_ids,
            start_at=start_at,
            due_at=due_at,
            workload=workload,
            workload_unit=workload_unit,
            priority=priority,
            source_type=source_type,
            source_id=source_id,
            remind_before_minutes=remind_before_minutes,
            auto_remind_overdue=auto_remind_overdue,
            task_list_id=task_list_id,
            parent_task_id=parent_task_id,
            task_group_id=task_group_id,
            tags=tags,
            progress=progress,
            completes_source=completes_source,
            requires_review=requires_review,
            reviewer_id=reviewer_id,
            links=links,
            doc_links=doc_links,
            all_day=all_day,
            remind_at=remind_at,
        )

        return office_create_task_request

