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
  from ..models.task_capabilities_dto import TaskCapabilitiesDto
  from ..models.task_dto_crm_custom_fields_type_0 import TaskDtoCrmCustomFieldsType0
  from ..models.task_dto_custom_fields_type_0 import TaskDtoCustomFieldsType0
  from ..models.task_link_dto import TaskLinkDto





T = TypeVar("T", bound="TaskDto")



@_attrs_define
class TaskDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    description: None | str | Unset = UNSET
    """ Mô tả """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    assigner_id: UUID | Unset = UNSET
    """ Id người giao """
    watcher_ids: list[UUID] | None | Unset = UNSET
    """ Id những người theo dõi """
    start_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    effective_due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn đang áp dụng """
    is_overdue: bool | Unset = UNSET
    """ Đã quá hạn """
    workload: float | None | Unset = UNSET
    """ Khối lượng việc """
    workload_unit: None | str | Unset = UNSET
    """ Đơn vị của khối lượng việc """
    priority: None | str | Unset = UNSET
    """ Mức ưu tiên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    task_list_id: None | Unset | UUID = UNSET
    """ Id danh sách việc """
    parent_task_id: None | Unset | UUID = UNSET
    """ Id việc cha """
    task_group_id: None | Unset | UUID = UNSET
    """ Id nhóm việc """
    task_status_id: None | Unset | UUID = UNSET
    """ Id trạng thái việc """
    tags: list[str] | None | Unset = UNSET
    """ Các nhãn """
    progress: int | None | Unset = UNSET
    """ Tiến độ, % """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    source_type: None | str | Unset = UNSET
    """ Việc sinh ra từ đâu: `manual` nhập tay, `automation` tự động """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """
    remind_before_minutes: int | None | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    auto_remind_overdue: bool | Unset = UNSET
    """ Tự nhắc khi việc quá hạn """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    started_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    checklist_done: int | Unset = UNSET
    """ Số mục đã xong """
    checklist_total: int | Unset = UNSET
    """ Tổng số mục cần làm """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    subtask_assignee_ids: list[UUID] | None | Unset = UNSET
    """ Id những người được giao việc con """
    custom_fields: None | TaskDtoCustomFieldsType0 | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    attachment_count: int | Unset = UNSET
    """ Số tệp đính kèm """
    task_status_name: None | str | Unset = UNSET
    """ Tên trạng thái việc """
    task_status_color: None | str | Unset = UNSET
    """ Màu trạng thái việc """
    parent_title: None | str | Unset = UNSET
    """ Tên việc cha """
    blocked_by_count: int | Unset = UNSET
    """ Số việc đang chặn việc này """
    source_label: None | str | Unset = UNSET
    """ Tên nguồn """
    completes_source: bool | Unset = UNSET
    """ Xong việc thì đóng luôn phiếu hỗ trợ nguồn; chỉ dùng với việc sinh từ phiếu hỗ trợ CRM """
    result_note: None | str | Unset = UNSET
    """ Ghi chú kết quả """
    code: None | str | Unset = UNSET
    """ Mã """
    requires_review: bool | Unset = UNSET
    """ Xong việc phải có người duyệt """
    reviewer_id: None | Unset | UUID = UNSET
    """ Id người duyệt """
    return_reason: None | str | Unset = UNSET
    """ Lý do trả lại """
    rev: int | Unset = UNSET
    """ Phiên bản lúc bạn đọc; đã có người sửa trước thì trả 409. Bỏ trống thì không kiểm """
    source_channel_id: None | Unset | UUID = UNSET
    """ Id kênh nguồn """
    source_channel_name: None | str | Unset = UNSET
    """ Tên nhóm chat nguồn """
    source_channel_accessible: bool | None | Unset = UNSET
    """ Bạn mở được nhóm chat nguồn """
    source_author_id: None | Unset | UUID = UNSET
    """ Id người viết tin nguồn """
    source_message_at: datetime.datetime | None | Unset = UNSET
    """ Tin nguồn gửi lúc """
    links: list[TaskLinkDto] | None | Unset = UNSET
    """ Các liên kết """
    first_submitted_at: datetime.datetime | None | Unset = UNSET
    """ Nộp lần đầu lúc """
    last_submitted_at: datetime.datetime | None | Unset = UNSET
    """ Nộp lần cuối lúc """
    submit_count: int | Unset = UNSET
    """ Số lượt gửi """
    review_override: bool | None | Unset = UNSET
    review_auto_closed_at: datetime.datetime | None | Unset = UNSET
    """ Tự đóng duyệt lúc """
    due_postpone_count: int | Unset = UNSET
    """ Số lần dời hạn """
    can_edit: bool | None | Unset = UNSET
    """ Bạn được sửa """
    all_day: bool | Unset = UNSET
    """ Việc hoặc lịch cả ngày, không có giờ """
    remind_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm nhắc """
    crm_custom_fields: None | TaskDtoCrmCustomFieldsType0 | Unset = UNSET
    """ Các trường tuỳ chỉnh dùng cho CRM """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    capabilities: TaskCapabilitiesDto | Unset = UNSET
    coordinator_due_change_count: int | None | Unset = UNSET
    """ Số lần người điều phối đổi hạn """
    source_key: None | str | Unset = UNSET
    primary_link_label: None | str | Unset = UNSET
    """ Tên bản ghi gắn chính """
    primary_link_entity_type: None | str | Unset = UNSET
    """ Loại bản ghi gắn chính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.task_capabilities_dto import TaskCapabilitiesDto # noqa: PLC0415
        from ..models.task_dto_crm_custom_fields_type_0 import TaskDtoCrmCustomFieldsType0 # noqa: PLC0415
        from ..models.task_dto_custom_fields_type_0 import TaskDtoCustomFieldsType0 # noqa: PLC0415
        from ..models.task_link_dto import TaskLinkDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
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

        assigner_id: str | Unset = UNSET
        if not isinstance(self.assigner_id, Unset):
            assigner_id = str(self.assigner_id)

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

        effective_due_at: None | str | Unset
        if isinstance(self.effective_due_at, Unset):
            effective_due_at = UNSET
        elif isinstance(self.effective_due_at, datetime.datetime):
            effective_due_at = self.effective_due_at.isoformat()
        else:
            effective_due_at = self.effective_due_at

        is_overdue = self.is_overdue

        workload: float | None | Unset
        if isinstance(self.workload, Unset):
            workload = UNSET
        else:
            workload = self.workload

        workload_unit: None | str | Unset
        if isinstance(self.workload_unit, Unset):
            workload_unit = UNSET
        else:
            workload_unit = self.workload_unit

        priority: None | str | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        task_status_id: None | str | Unset
        if isinstance(self.task_status_id, Unset):
            task_status_id = UNSET
        elif isinstance(self.task_status_id, UUID):
            task_status_id = str(self.task_status_id)
        else:
            task_status_id = self.task_status_id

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

        sort_order = self.sort_order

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

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        checklist_done = self.checklist_done

        checklist_total = self.checklist_total

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        subtask_assignee_ids: list[str] | None | Unset
        if isinstance(self.subtask_assignee_ids, Unset):
            subtask_assignee_ids = UNSET
        elif isinstance(self.subtask_assignee_ids, list):
            subtask_assignee_ids = []
            for subtask_assignee_ids_type_0_item_data in self.subtask_assignee_ids:
                subtask_assignee_ids_type_0_item = str(subtask_assignee_ids_type_0_item_data)
                subtask_assignee_ids.append(subtask_assignee_ids_type_0_item)


        else:
            subtask_assignee_ids = self.subtask_assignee_ids

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, TaskDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        attachment_count = self.attachment_count

        task_status_name: None | str | Unset
        if isinstance(self.task_status_name, Unset):
            task_status_name = UNSET
        else:
            task_status_name = self.task_status_name

        task_status_color: None | str | Unset
        if isinstance(self.task_status_color, Unset):
            task_status_color = UNSET
        else:
            task_status_color = self.task_status_color

        parent_title: None | str | Unset
        if isinstance(self.parent_title, Unset):
            parent_title = UNSET
        else:
            parent_title = self.parent_title

        blocked_by_count = self.blocked_by_count

        source_label: None | str | Unset
        if isinstance(self.source_label, Unset):
            source_label = UNSET
        else:
            source_label = self.source_label

        completes_source = self.completes_source

        result_note: None | str | Unset
        if isinstance(self.result_note, Unset):
            result_note = UNSET
        else:
            result_note = self.result_note

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        requires_review = self.requires_review

        reviewer_id: None | str | Unset
        if isinstance(self.reviewer_id, Unset):
            reviewer_id = UNSET
        elif isinstance(self.reviewer_id, UUID):
            reviewer_id = str(self.reviewer_id)
        else:
            reviewer_id = self.reviewer_id

        return_reason: None | str | Unset
        if isinstance(self.return_reason, Unset):
            return_reason = UNSET
        else:
            return_reason = self.return_reason

        rev = self.rev

        source_channel_id: None | str | Unset
        if isinstance(self.source_channel_id, Unset):
            source_channel_id = UNSET
        elif isinstance(self.source_channel_id, UUID):
            source_channel_id = str(self.source_channel_id)
        else:
            source_channel_id = self.source_channel_id

        source_channel_name: None | str | Unset
        if isinstance(self.source_channel_name, Unset):
            source_channel_name = UNSET
        else:
            source_channel_name = self.source_channel_name

        source_channel_accessible: bool | None | Unset
        if isinstance(self.source_channel_accessible, Unset):
            source_channel_accessible = UNSET
        else:
            source_channel_accessible = self.source_channel_accessible

        source_author_id: None | str | Unset
        if isinstance(self.source_author_id, Unset):
            source_author_id = UNSET
        elif isinstance(self.source_author_id, UUID):
            source_author_id = str(self.source_author_id)
        else:
            source_author_id = self.source_author_id

        source_message_at: None | str | Unset
        if isinstance(self.source_message_at, Unset):
            source_message_at = UNSET
        elif isinstance(self.source_message_at, datetime.datetime):
            source_message_at = self.source_message_at.isoformat()
        else:
            source_message_at = self.source_message_at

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

        first_submitted_at: None | str | Unset
        if isinstance(self.first_submitted_at, Unset):
            first_submitted_at = UNSET
        elif isinstance(self.first_submitted_at, datetime.datetime):
            first_submitted_at = self.first_submitted_at.isoformat()
        else:
            first_submitted_at = self.first_submitted_at

        last_submitted_at: None | str | Unset
        if isinstance(self.last_submitted_at, Unset):
            last_submitted_at = UNSET
        elif isinstance(self.last_submitted_at, datetime.datetime):
            last_submitted_at = self.last_submitted_at.isoformat()
        else:
            last_submitted_at = self.last_submitted_at

        submit_count = self.submit_count

        review_override: bool | None | Unset
        if isinstance(self.review_override, Unset):
            review_override = UNSET
        else:
            review_override = self.review_override

        review_auto_closed_at: None | str | Unset
        if isinstance(self.review_auto_closed_at, Unset):
            review_auto_closed_at = UNSET
        elif isinstance(self.review_auto_closed_at, datetime.datetime):
            review_auto_closed_at = self.review_auto_closed_at.isoformat()
        else:
            review_auto_closed_at = self.review_auto_closed_at

        due_postpone_count = self.due_postpone_count

        can_edit: bool | None | Unset
        if isinstance(self.can_edit, Unset):
            can_edit = UNSET
        else:
            can_edit = self.can_edit

        all_day = self.all_day

        remind_at: None | str | Unset
        if isinstance(self.remind_at, Unset):
            remind_at = UNSET
        elif isinstance(self.remind_at, datetime.datetime):
            remind_at = self.remind_at.isoformat()
        else:
            remind_at = self.remind_at

        crm_custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.crm_custom_fields, Unset):
            crm_custom_fields = UNSET
        elif isinstance(self.crm_custom_fields, TaskDtoCrmCustomFieldsType0):
            crm_custom_fields = self.crm_custom_fields.to_dict()
        else:
            crm_custom_fields = self.crm_custom_fields

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        coordinator_due_change_count: int | None | Unset
        if isinstance(self.coordinator_due_change_count, Unset):
            coordinator_due_change_count = UNSET
        else:
            coordinator_due_change_count = self.coordinator_due_change_count

        source_key: None | str | Unset
        if isinstance(self.source_key, Unset):
            source_key = UNSET
        else:
            source_key = self.source_key

        primary_link_label: None | str | Unset
        if isinstance(self.primary_link_label, Unset):
            primary_link_label = UNSET
        else:
            primary_link_label = self.primary_link_label

        primary_link_entity_type: None | str | Unset
        if isinstance(self.primary_link_entity_type, Unset):
            primary_link_entity_type = UNSET
        else:
            primary_link_entity_type = self.primary_link_entity_type


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assigner_id is not UNSET:
            field_dict["assignerId"] = assigner_id
        if watcher_ids is not UNSET:
            field_dict["watcherIds"] = watcher_ids
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if effective_due_at is not UNSET:
            field_dict["effectiveDueAt"] = effective_due_at
        if is_overdue is not UNSET:
            field_dict["isOverdue"] = is_overdue
        if workload is not UNSET:
            field_dict["workload"] = workload
        if workload_unit is not UNSET:
            field_dict["workloadUnit"] = workload_unit
        if priority is not UNSET:
            field_dict["priority"] = priority
        if status is not UNSET:
            field_dict["status"] = status
        if task_list_id is not UNSET:
            field_dict["taskListId"] = task_list_id
        if parent_task_id is not UNSET:
            field_dict["parentTaskId"] = parent_task_id
        if task_group_id is not UNSET:
            field_dict["taskGroupId"] = task_group_id
        if task_status_id is not UNSET:
            field_dict["taskStatusId"] = task_status_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if progress is not UNSET:
            field_dict["progress"] = progress
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if remind_before_minutes is not UNSET:
            field_dict["remindBeforeMinutes"] = remind_before_minutes
        if auto_remind_overdue is not UNSET:
            field_dict["autoRemindOverdue"] = auto_remind_overdue
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if checklist_done is not UNSET:
            field_dict["checklistDone"] = checklist_done
        if checklist_total is not UNSET:
            field_dict["checklistTotal"] = checklist_total
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if subtask_assignee_ids is not UNSET:
            field_dict["subtaskAssigneeIds"] = subtask_assignee_ids
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if attachment_count is not UNSET:
            field_dict["attachmentCount"] = attachment_count
        if task_status_name is not UNSET:
            field_dict["taskStatusName"] = task_status_name
        if task_status_color is not UNSET:
            field_dict["taskStatusColor"] = task_status_color
        if parent_title is not UNSET:
            field_dict["parentTitle"] = parent_title
        if blocked_by_count is not UNSET:
            field_dict["blockedByCount"] = blocked_by_count
        if source_label is not UNSET:
            field_dict["sourceLabel"] = source_label
        if completes_source is not UNSET:
            field_dict["completesSource"] = completes_source
        if result_note is not UNSET:
            field_dict["resultNote"] = result_note
        if code is not UNSET:
            field_dict["code"] = code
        if requires_review is not UNSET:
            field_dict["requiresReview"] = requires_review
        if reviewer_id is not UNSET:
            field_dict["reviewerId"] = reviewer_id
        if return_reason is not UNSET:
            field_dict["returnReason"] = return_reason
        if rev is not UNSET:
            field_dict["rev"] = rev
        if source_channel_id is not UNSET:
            field_dict["sourceChannelId"] = source_channel_id
        if source_channel_name is not UNSET:
            field_dict["sourceChannelName"] = source_channel_name
        if source_channel_accessible is not UNSET:
            field_dict["sourceChannelAccessible"] = source_channel_accessible
        if source_author_id is not UNSET:
            field_dict["sourceAuthorId"] = source_author_id
        if source_message_at is not UNSET:
            field_dict["sourceMessageAt"] = source_message_at
        if links is not UNSET:
            field_dict["links"] = links
        if first_submitted_at is not UNSET:
            field_dict["firstSubmittedAt"] = first_submitted_at
        if last_submitted_at is not UNSET:
            field_dict["lastSubmittedAt"] = last_submitted_at
        if submit_count is not UNSET:
            field_dict["submitCount"] = submit_count
        if review_override is not UNSET:
            field_dict["reviewOverride"] = review_override
        if review_auto_closed_at is not UNSET:
            field_dict["reviewAutoClosedAt"] = review_auto_closed_at
        if due_postpone_count is not UNSET:
            field_dict["duePostponeCount"] = due_postpone_count
        if can_edit is not UNSET:
            field_dict["canEdit"] = can_edit
        if all_day is not UNSET:
            field_dict["allDay"] = all_day
        if remind_at is not UNSET:
            field_dict["remindAt"] = remind_at
        if crm_custom_fields is not UNSET:
            field_dict["crmCustomFields"] = crm_custom_fields
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if coordinator_due_change_count is not UNSET:
            field_dict["coordinatorDueChangeCount"] = coordinator_due_change_count
        if source_key is not UNSET:
            field_dict["sourceKey"] = source_key
        if primary_link_label is not UNSET:
            field_dict["primaryLinkLabel"] = primary_link_label
        if primary_link_entity_type is not UNSET:
            field_dict["primaryLinkEntityType"] = primary_link_entity_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_capabilities_dto import TaskCapabilitiesDto # noqa: PLC0415
        from ..models.task_dto_crm_custom_fields_type_0 import TaskDtoCrmCustomFieldsType0 # noqa: PLC0415
        from ..models.task_dto_custom_fields_type_0 import TaskDtoCustomFieldsType0 # noqa: PLC0415
        from ..models.task_link_dto import TaskLinkDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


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


        _assigner_id = d.pop("assignerId", UNSET)
        assigner_id: UUID | Unset
        if isinstance(_assigner_id,  Unset):
            assigner_id = UNSET
        else:
            assigner_id = UUID(_assigner_id)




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


        def _parse_effective_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return effective_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        effective_due_at = _parse_effective_due_at(d.pop("effectiveDueAt", UNSET))


        is_overdue = d.pop("isOverdue", UNSET)

        def _parse_workload(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        workload = _parse_workload(d.pop("workload", UNSET))


        def _parse_workload_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workload_unit = _parse_workload_unit(d.pop("workloadUnit", UNSET))


        def _parse_priority(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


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


        def _parse_task_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                task_status_id_type_0 = UUID(data)



                return task_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        task_status_id = _parse_task_status_id(d.pop("taskStatusId", UNSET))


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


        sort_order = d.pop("sortOrder", UNSET)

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

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        checklist_done = d.pop("checklistDone", UNSET)

        checklist_total = d.pop("checklistTotal", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_subtask_assignee_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                subtask_assignee_ids_type_0 = []
                _subtask_assignee_ids_type_0 = data
                for subtask_assignee_ids_type_0_item_data in (_subtask_assignee_ids_type_0):
                    subtask_assignee_ids_type_0_item = UUID(subtask_assignee_ids_type_0_item_data)



                    subtask_assignee_ids_type_0.append(subtask_assignee_ids_type_0_item)

                return subtask_assignee_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        subtask_assignee_ids = _parse_subtask_assignee_ids(d.pop("subtaskAssigneeIds", UNSET))


        def _parse_custom_fields(data: object) -> None | TaskDtoCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = TaskDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaskDtoCustomFieldsType0 | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        attachment_count = d.pop("attachmentCount", UNSET)

        def _parse_task_status_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        task_status_name = _parse_task_status_name(d.pop("taskStatusName", UNSET))


        def _parse_task_status_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        task_status_color = _parse_task_status_color(d.pop("taskStatusColor", UNSET))


        def _parse_parent_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_title = _parse_parent_title(d.pop("parentTitle", UNSET))


        blocked_by_count = d.pop("blockedByCount", UNSET)

        def _parse_source_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_label = _parse_source_label(d.pop("sourceLabel", UNSET))


        completes_source = d.pop("completesSource", UNSET)

        def _parse_result_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_note = _parse_result_note(d.pop("resultNote", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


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


        def _parse_return_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_reason = _parse_return_reason(d.pop("returnReason", UNSET))


        rev = d.pop("rev", UNSET)

        def _parse_source_channel_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_channel_id_type_0 = UUID(data)



                return source_channel_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_channel_id = _parse_source_channel_id(d.pop("sourceChannelId", UNSET))


        def _parse_source_channel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_channel_name = _parse_source_channel_name(d.pop("sourceChannelName", UNSET))


        def _parse_source_channel_accessible(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        source_channel_accessible = _parse_source_channel_accessible(d.pop("sourceChannelAccessible", UNSET))


        def _parse_source_author_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_author_id_type_0 = UUID(data)



                return source_author_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_author_id = _parse_source_author_id(d.pop("sourceAuthorId", UNSET))


        def _parse_source_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_message_at_type_0 = datetime.datetime.fromisoformat(data)



                return source_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        source_message_at = _parse_source_message_at(d.pop("sourceMessageAt", UNSET))


        def _parse_links(data: object) -> list[TaskLinkDto] | None | Unset:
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
                    links_type_0_item = TaskLinkDto.from_dict(links_type_0_item_data)



                    links_type_0.append(links_type_0_item)

                return links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaskLinkDto] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))


        def _parse_first_submitted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_submitted_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_submitted_at = _parse_first_submitted_at(d.pop("firstSubmittedAt", UNSET))


        def _parse_last_submitted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_submitted_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_submitted_at = _parse_last_submitted_at(d.pop("lastSubmittedAt", UNSET))


        submit_count = d.pop("submitCount", UNSET)

        def _parse_review_override(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        review_override = _parse_review_override(d.pop("reviewOverride", UNSET))


        def _parse_review_auto_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_auto_closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return review_auto_closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        review_auto_closed_at = _parse_review_auto_closed_at(d.pop("reviewAutoClosedAt", UNSET))


        due_postpone_count = d.pop("duePostponeCount", UNSET)

        def _parse_can_edit(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_edit = _parse_can_edit(d.pop("canEdit", UNSET))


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


        def _parse_crm_custom_fields(data: object) -> None | TaskDtoCrmCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                crm_custom_fields_type_0 = TaskDtoCrmCustomFieldsType0.from_dict(data)



                return crm_custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaskDtoCrmCustomFieldsType0 | Unset, data)

        crm_custom_fields = _parse_crm_custom_fields(d.pop("crmCustomFields", UNSET))


        def _parse_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_name = _parse_assignee_name(d.pop("assigneeName", UNSET))


        _capabilities = d.pop("capabilities", UNSET)
        capabilities: TaskCapabilitiesDto | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = TaskCapabilitiesDto.from_dict(_capabilities)




        def _parse_coordinator_due_change_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        coordinator_due_change_count = _parse_coordinator_due_change_count(d.pop("coordinatorDueChangeCount", UNSET))


        def _parse_source_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_key = _parse_source_key(d.pop("sourceKey", UNSET))


        def _parse_primary_link_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_link_label = _parse_primary_link_label(d.pop("primaryLinkLabel", UNSET))


        def _parse_primary_link_entity_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_link_entity_type = _parse_primary_link_entity_type(d.pop("primaryLinkEntityType", UNSET))


        task_dto = cls(
            id=id,
            title=title,
            description=description,
            assignee_id=assignee_id,
            assigner_id=assigner_id,
            watcher_ids=watcher_ids,
            start_at=start_at,
            due_at=due_at,
            effective_due_at=effective_due_at,
            is_overdue=is_overdue,
            workload=workload,
            workload_unit=workload_unit,
            priority=priority,
            status=status,
            task_list_id=task_list_id,
            parent_task_id=parent_task_id,
            task_group_id=task_group_id,
            task_status_id=task_status_id,
            tags=tags,
            progress=progress,
            sort_order=sort_order,
            source_type=source_type,
            source_id=source_id,
            remind_before_minutes=remind_before_minutes,
            auto_remind_overdue=auto_remind_overdue,
            completed_at=completed_at,
            started_at=started_at,
            checklist_done=checklist_done,
            checklist_total=checklist_total,
            created_at=created_at,
            updated_at=updated_at,
            subtask_assignee_ids=subtask_assignee_ids,
            custom_fields=custom_fields,
            attachment_count=attachment_count,
            task_status_name=task_status_name,
            task_status_color=task_status_color,
            parent_title=parent_title,
            blocked_by_count=blocked_by_count,
            source_label=source_label,
            completes_source=completes_source,
            result_note=result_note,
            code=code,
            requires_review=requires_review,
            reviewer_id=reviewer_id,
            return_reason=return_reason,
            rev=rev,
            source_channel_id=source_channel_id,
            source_channel_name=source_channel_name,
            source_channel_accessible=source_channel_accessible,
            source_author_id=source_author_id,
            source_message_at=source_message_at,
            links=links,
            first_submitted_at=first_submitted_at,
            last_submitted_at=last_submitted_at,
            submit_count=submit_count,
            review_override=review_override,
            review_auto_closed_at=review_auto_closed_at,
            due_postpone_count=due_postpone_count,
            can_edit=can_edit,
            all_day=all_day,
            remind_at=remind_at,
            crm_custom_fields=crm_custom_fields,
            assignee_name=assignee_name,
            capabilities=capabilities,
            coordinator_due_change_count=coordinator_due_change_count,
            source_key=source_key,
            primary_link_label=primary_link_label,
            primary_link_entity_type=primary_link_entity_type,
        )

        return task_dto

