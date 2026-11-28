from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_task_dto import PagedResultOfTaskDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    scope: str | Unset = UNSET,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    due_from: datetime.datetime | Unset = UNSET,
    due_to: datetime.datetime | Unset = UNSET,
    task_list_id: UUID | Unset = UNSET,
    unlisted: bool | Unset = UNSET,
    ongoing: bool | Unset = UNSET,
    task_group_id: UUID | Unset = UNSET,
    ungrouped: bool | Unset = UNSET,
    unassigned: bool | Unset = UNSET,
    creator_id: UUID | Unset = UNSET,
    watcher_id: UUID | Unset = UNSET,
    start_from: datetime.datetime | Unset = UNSET,
    start_to: datetime.datetime | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    completed_from: datetime.datetime | Unset = UNSET,
    completed_to: datetime.datetime | Unset = UNSET,
    updated_from: datetime.datetime | Unset = UNSET,
    updated_to: datetime.datetime | Unset = UNSET,
    source_type: str | Unset = UNSET,
    status_not: str | Unset = UNSET,
    priority_not: str | Unset = UNSET,
    assignee_id_not: UUID | Unset = UNSET,
    creator_id_not: UUID | Unset = UNSET,
    source_type_not: str | Unset = UNSET,
    no_due: bool | Unset = UNSET,
    custom_field: list[str] | Unset = UNSET,
    custom_field_cond: list[str] | Unset = UNSET,
    task_status_id: UUID | Unset = UNSET,
    task_group_ids: list[str] | Unset = UNSET,
    assignee_ids: list[str] | Unset = UNSET,
    include_archived_lists: bool | Unset = UNSET,
    rows: str | Unset = UNSET,
    parent_task_id: UUID | Unset = UNSET,
    source_channel_id: UUID | Unset = UNSET,
    link_type: str | Unset = UNSET,
    link_id: UUID | Unset = UNSET,
    link_entity_type: str | Unset = UNSET,
    link_entity_id: UUID | Unset = UNSET,
    crm_only: bool | Unset = UNSET,
    reviewer_id: str | Unset = UNSET,
    has_link: str | Unset = UNSET,
    has_link_not: str | Unset = UNSET,
    list_group_id: UUID | Unset = UNSET,
    link_ids: list[str] | Unset = UNSET,
    progress_from: int | Unset = UNSET,
    progress_to: int | Unset = UNSET,
    remind_from: datetime.datetime | Unset = UNSET,
    remind_to: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["Sort"] = sort

    params["Page"] = page

    params["pageSize"] = page_size

    params["Scope"] = scope

    params["Status"] = status

    params["Priority"] = priority

    params["Overdue"] = overdue

    params["Q"] = q

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    json_due_from: str | Unset = UNSET
    if not isinstance(due_from, Unset):
        json_due_from = due_from.isoformat()
    params["dueFrom"] = json_due_from

    json_due_to: str | Unset = UNSET
    if not isinstance(due_to, Unset):
        json_due_to = due_to.isoformat()
    params["dueTo"] = json_due_to

    json_task_list_id: str | Unset = UNSET
    if not isinstance(task_list_id, Unset):
        json_task_list_id = str(task_list_id)
    params["taskListId"] = json_task_list_id

    params["Unlisted"] = unlisted

    params["Ongoing"] = ongoing

    json_task_group_id: str | Unset = UNSET
    if not isinstance(task_group_id, Unset):
        json_task_group_id = str(task_group_id)
    params["taskGroupId"] = json_task_group_id

    params["Ungrouped"] = ungrouped

    params["Unassigned"] = unassigned

    json_creator_id: str | Unset = UNSET
    if not isinstance(creator_id, Unset):
        json_creator_id = str(creator_id)
    params["CreatorId"] = json_creator_id

    json_watcher_id: str | Unset = UNSET
    if not isinstance(watcher_id, Unset):
        json_watcher_id = str(watcher_id)
    params["WatcherId"] = json_watcher_id

    json_start_from: str | Unset = UNSET
    if not isinstance(start_from, Unset):
        json_start_from = start_from.isoformat()
    params["StartFrom"] = json_start_from

    json_start_to: str | Unset = UNSET
    if not isinstance(start_to, Unset):
        json_start_to = start_to.isoformat()
    params["StartTo"] = json_start_to

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["CreatedFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["CreatedTo"] = json_created_to

    json_completed_from: str | Unset = UNSET
    if not isinstance(completed_from, Unset):
        json_completed_from = completed_from.isoformat()
    params["CompletedFrom"] = json_completed_from

    json_completed_to: str | Unset = UNSET
    if not isinstance(completed_to, Unset):
        json_completed_to = completed_to.isoformat()
    params["CompletedTo"] = json_completed_to

    json_updated_from: str | Unset = UNSET
    if not isinstance(updated_from, Unset):
        json_updated_from = updated_from.isoformat()
    params["UpdatedFrom"] = json_updated_from

    json_updated_to: str | Unset = UNSET
    if not isinstance(updated_to, Unset):
        json_updated_to = updated_to.isoformat()
    params["UpdatedTo"] = json_updated_to

    params["SourceType"] = source_type

    params["StatusNot"] = status_not

    params["PriorityNot"] = priority_not

    json_assignee_id_not: str | Unset = UNSET
    if not isinstance(assignee_id_not, Unset):
        json_assignee_id_not = str(assignee_id_not)
    params["AssigneeIdNot"] = json_assignee_id_not

    json_creator_id_not: str | Unset = UNSET
    if not isinstance(creator_id_not, Unset):
        json_creator_id_not = str(creator_id_not)
    params["CreatorIdNot"] = json_creator_id_not

    params["SourceTypeNot"] = source_type_not

    params["noDue"] = no_due

    json_custom_field: list[str] | Unset = UNSET
    if not isinstance(custom_field, Unset):
        json_custom_field = custom_field


    params["customField"] = json_custom_field

    json_custom_field_cond: list[str] | Unset = UNSET
    if not isinstance(custom_field_cond, Unset):
        json_custom_field_cond = custom_field_cond


    params["customFieldCond"] = json_custom_field_cond

    json_task_status_id: str | Unset = UNSET
    if not isinstance(task_status_id, Unset):
        json_task_status_id = str(task_status_id)
    params["taskStatusId"] = json_task_status_id

    json_task_group_ids: list[str] | Unset = UNSET
    if not isinstance(task_group_ids, Unset):
        json_task_group_ids = task_group_ids


    params["taskGroupIds"] = json_task_group_ids

    json_assignee_ids: list[str] | Unset = UNSET
    if not isinstance(assignee_ids, Unset):
        json_assignee_ids = assignee_ids


    params["assigneeIds"] = json_assignee_ids

    params["includeArchivedLists"] = include_archived_lists

    params["Rows"] = rows

    json_parent_task_id: str | Unset = UNSET
    if not isinstance(parent_task_id, Unset):
        json_parent_task_id = str(parent_task_id)
    params["parentTaskId"] = json_parent_task_id

    json_source_channel_id: str | Unset = UNSET
    if not isinstance(source_channel_id, Unset):
        json_source_channel_id = str(source_channel_id)
    params["sourceChannelId"] = json_source_channel_id

    params["linkType"] = link_type

    json_link_id: str | Unset = UNSET
    if not isinstance(link_id, Unset):
        json_link_id = str(link_id)
    params["linkId"] = json_link_id

    params["linkEntityType"] = link_entity_type

    json_link_entity_id: str | Unset = UNSET
    if not isinstance(link_entity_id, Unset):
        json_link_entity_id = str(link_entity_id)
    params["linkEntityId"] = json_link_entity_id

    params["crmOnly"] = crm_only

    params["reviewerId"] = reviewer_id

    params["hasLink"] = has_link

    params["hasLinkNot"] = has_link_not

    json_list_group_id: str | Unset = UNSET
    if not isinstance(list_group_id, Unset):
        json_list_group_id = str(list_group_id)
    params["listGroupId"] = json_list_group_id

    json_link_ids: list[str] | Unset = UNSET
    if not isinstance(link_ids, Unset):
        json_link_ids = link_ids


    params["linkIds"] = json_link_ids

    params["progressFrom"] = progress_from

    params["progressTo"] = progress_to

    json_remind_from: str | Unset = UNSET
    if not isinstance(remind_from, Unset):
        json_remind_from = remind_from.isoformat()
    params["remindFrom"] = json_remind_from

    json_remind_to: str | Unset = UNSET
    if not isinstance(remind_to, Unset):
        json_remind_to = remind_to.isoformat()
    params["remindTo"] = json_remind_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/tasks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTaskDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTaskDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTaskDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    scope: str | Unset = UNSET,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    due_from: datetime.datetime | Unset = UNSET,
    due_to: datetime.datetime | Unset = UNSET,
    task_list_id: UUID | Unset = UNSET,
    unlisted: bool | Unset = UNSET,
    ongoing: bool | Unset = UNSET,
    task_group_id: UUID | Unset = UNSET,
    ungrouped: bool | Unset = UNSET,
    unassigned: bool | Unset = UNSET,
    creator_id: UUID | Unset = UNSET,
    watcher_id: UUID | Unset = UNSET,
    start_from: datetime.datetime | Unset = UNSET,
    start_to: datetime.datetime | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    completed_from: datetime.datetime | Unset = UNSET,
    completed_to: datetime.datetime | Unset = UNSET,
    updated_from: datetime.datetime | Unset = UNSET,
    updated_to: datetime.datetime | Unset = UNSET,
    source_type: str | Unset = UNSET,
    status_not: str | Unset = UNSET,
    priority_not: str | Unset = UNSET,
    assignee_id_not: UUID | Unset = UNSET,
    creator_id_not: UUID | Unset = UNSET,
    source_type_not: str | Unset = UNSET,
    no_due: bool | Unset = UNSET,
    custom_field: list[str] | Unset = UNSET,
    custom_field_cond: list[str] | Unset = UNSET,
    task_status_id: UUID | Unset = UNSET,
    task_group_ids: list[str] | Unset = UNSET,
    assignee_ids: list[str] | Unset = UNSET,
    include_archived_lists: bool | Unset = UNSET,
    rows: str | Unset = UNSET,
    parent_task_id: UUID | Unset = UNSET,
    source_channel_id: UUID | Unset = UNSET,
    link_type: str | Unset = UNSET,
    link_id: UUID | Unset = UNSET,
    link_entity_type: str | Unset = UNSET,
    link_entity_id: UUID | Unset = UNSET,
    crm_only: bool | Unset = UNSET,
    reviewer_id: str | Unset = UNSET,
    has_link: str | Unset = UNSET,
    has_link_not: str | Unset = UNSET,
    list_group_id: UUID | Unset = UNSET,
    link_ids: list[str] | Unset = UNSET,
    progress_from: int | Unset = UNSET,
    progress_to: int | Unset = UNSET,
    remind_from: datetime.datetime | Unset = UNSET,
    remind_to: datetime.datetime | Unset = UNSET,

) -> Response[PagedResultOfTaskDto | ProblemDetails]:
    """ Danh sách việc theo phạm vi và bộ lọc

     scope: assigned-to-me · created-by-me · watching · all. status và priority nhận nhiều giá trị phân
    cách dấu phẩy. sort dạng {field}:{asc|desc}, mặc định due_at:asc — nhận due_at · start_at ·
    created_at · updated_at · priority · status · title · workload · progress · custom. priority và
    status sắp theo THANG NGHIỆP VỤ (Cao→Thấp, Cần làm→Huỷ), không theo bảng chữ cái; mọi kiểu đều có
    khoá phụ nên thứ tự cố định giữa hai lần gọi. overdue=true lọc việc quá hạn TÍNH THEO NGÀY LÀM VIỆC
    — việc đã xong hoặc đã huỷ không bao giờ tính là quá hạn. Bộ lọc mở rộng: creatorId · watcherId ·
    sourceType · và các cặp khoảng startFrom/startTo · createdFrom/createdTo · completedFrom/completedTo
    · updatedFrom/updatedTo. noDue=true chỉ lấy việc KHÔNG có hạn. assigneeIds lặp khoá
    (assigneeIds=a&assigneeIds=b) = việc của BẤT KỲ người nào trong danh sách; đi cùng unassigned=true
    là phép HOẶC (gồm cả việc chưa giao). assigneeId cũ giữ nguyên nghĩa. pageSize tối đa 200 — xin hơn
    thì kẹp về 200. overdue=true vẫn tôn trọng sort. Không có taskListId thì mặc định BỎ việc của ngăn
    đã lưu trữ (cờ của ngăn hoặc thư mục chứa nó) — includeArchivedLists=true để gồm cả. rows: all (mặc
    định, cha lẫn con) · top (chỉ việc cha) · top-mine (lối cá nhân: việc cha + việc con mà cha KHÔNG
    khớp phạm vi/người làm của bộ lọc — có ongoing thì cha đã đóng cũng tính là không khớp). rows khác
    all thì unassigned=true = việc CHA không người làm VÀ không việc con nào có người làm.
    parentTaskId=X: mọi việc con chưa xoá của X, BỎ QUA mọi lọc khác, xếp theo thứ tự kéo rồi lúc tạo;
    không thấy được X thì rỗng. checklistDone/checklistTotal trên dòng cha = số việc con xong/tổng.

    Args:
        sort (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        scope (str | Unset):
        status (str | Unset):
        priority (str | Unset):
        overdue (bool | Unset):
        q (str | Unset):
        assignee_id (UUID | Unset):
        due_from (datetime.datetime | Unset):
        due_to (datetime.datetime | Unset):
        task_list_id (UUID | Unset):
        unlisted (bool | Unset):
        ongoing (bool | Unset):
        task_group_id (UUID | Unset):
        ungrouped (bool | Unset):
        unassigned (bool | Unset):
        creator_id (UUID | Unset):
        watcher_id (UUID | Unset):
        start_from (datetime.datetime | Unset):
        start_to (datetime.datetime | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        completed_from (datetime.datetime | Unset):
        completed_to (datetime.datetime | Unset):
        updated_from (datetime.datetime | Unset):
        updated_to (datetime.datetime | Unset):
        source_type (str | Unset):
        status_not (str | Unset):
        priority_not (str | Unset):
        assignee_id_not (UUID | Unset):
        creator_id_not (UUID | Unset):
        source_type_not (str | Unset):
        no_due (bool | Unset):
        custom_field (list[str] | Unset):
        custom_field_cond (list[str] | Unset):
        task_status_id (UUID | Unset):
        task_group_ids (list[str] | Unset):
        assignee_ids (list[str] | Unset):
        include_archived_lists (bool | Unset):
        rows (str | Unset):
        parent_task_id (UUID | Unset):
        source_channel_id (UUID | Unset):
        link_type (str | Unset):
        link_id (UUID | Unset):
        link_entity_type (str | Unset):
        link_entity_id (UUID | Unset):
        crm_only (bool | Unset):
        reviewer_id (str | Unset):
        has_link (str | Unset):
        has_link_not (str | Unset):
        list_group_id (UUID | Unset):
        link_ids (list[str] | Unset):
        progress_from (int | Unset):
        progress_to (int | Unset):
        remind_from (datetime.datetime | Unset):
        remind_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTaskDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        sort=sort,
page=page,
page_size=page_size,
scope=scope,
status=status,
priority=priority,
overdue=overdue,
q=q,
assignee_id=assignee_id,
due_from=due_from,
due_to=due_to,
task_list_id=task_list_id,
unlisted=unlisted,
ongoing=ongoing,
task_group_id=task_group_id,
ungrouped=ungrouped,
unassigned=unassigned,
creator_id=creator_id,
watcher_id=watcher_id,
start_from=start_from,
start_to=start_to,
created_from=created_from,
created_to=created_to,
completed_from=completed_from,
completed_to=completed_to,
updated_from=updated_from,
updated_to=updated_to,
source_type=source_type,
status_not=status_not,
priority_not=priority_not,
assignee_id_not=assignee_id_not,
creator_id_not=creator_id_not,
source_type_not=source_type_not,
no_due=no_due,
custom_field=custom_field,
custom_field_cond=custom_field_cond,
task_status_id=task_status_id,
task_group_ids=task_group_ids,
assignee_ids=assignee_ids,
include_archived_lists=include_archived_lists,
rows=rows,
parent_task_id=parent_task_id,
source_channel_id=source_channel_id,
link_type=link_type,
link_id=link_id,
link_entity_type=link_entity_type,
link_entity_id=link_entity_id,
crm_only=crm_only,
reviewer_id=reviewer_id,
has_link=has_link,
has_link_not=has_link_not,
list_group_id=list_group_id,
link_ids=link_ids,
progress_from=progress_from,
progress_to=progress_to,
remind_from=remind_from,
remind_to=remind_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    scope: str | Unset = UNSET,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    due_from: datetime.datetime | Unset = UNSET,
    due_to: datetime.datetime | Unset = UNSET,
    task_list_id: UUID | Unset = UNSET,
    unlisted: bool | Unset = UNSET,
    ongoing: bool | Unset = UNSET,
    task_group_id: UUID | Unset = UNSET,
    ungrouped: bool | Unset = UNSET,
    unassigned: bool | Unset = UNSET,
    creator_id: UUID | Unset = UNSET,
    watcher_id: UUID | Unset = UNSET,
    start_from: datetime.datetime | Unset = UNSET,
    start_to: datetime.datetime | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    completed_from: datetime.datetime | Unset = UNSET,
    completed_to: datetime.datetime | Unset = UNSET,
    updated_from: datetime.datetime | Unset = UNSET,
    updated_to: datetime.datetime | Unset = UNSET,
    source_type: str | Unset = UNSET,
    status_not: str | Unset = UNSET,
    priority_not: str | Unset = UNSET,
    assignee_id_not: UUID | Unset = UNSET,
    creator_id_not: UUID | Unset = UNSET,
    source_type_not: str | Unset = UNSET,
    no_due: bool | Unset = UNSET,
    custom_field: list[str] | Unset = UNSET,
    custom_field_cond: list[str] | Unset = UNSET,
    task_status_id: UUID | Unset = UNSET,
    task_group_ids: list[str] | Unset = UNSET,
    assignee_ids: list[str] | Unset = UNSET,
    include_archived_lists: bool | Unset = UNSET,
    rows: str | Unset = UNSET,
    parent_task_id: UUID | Unset = UNSET,
    source_channel_id: UUID | Unset = UNSET,
    link_type: str | Unset = UNSET,
    link_id: UUID | Unset = UNSET,
    link_entity_type: str | Unset = UNSET,
    link_entity_id: UUID | Unset = UNSET,
    crm_only: bool | Unset = UNSET,
    reviewer_id: str | Unset = UNSET,
    has_link: str | Unset = UNSET,
    has_link_not: str | Unset = UNSET,
    list_group_id: UUID | Unset = UNSET,
    link_ids: list[str] | Unset = UNSET,
    progress_from: int | Unset = UNSET,
    progress_to: int | Unset = UNSET,
    remind_from: datetime.datetime | Unset = UNSET,
    remind_to: datetime.datetime | Unset = UNSET,

) -> PagedResultOfTaskDto | ProblemDetails | None:
    """ Danh sách việc theo phạm vi và bộ lọc

     scope: assigned-to-me · created-by-me · watching · all. status và priority nhận nhiều giá trị phân
    cách dấu phẩy. sort dạng {field}:{asc|desc}, mặc định due_at:asc — nhận due_at · start_at ·
    created_at · updated_at · priority · status · title · workload · progress · custom. priority và
    status sắp theo THANG NGHIỆP VỤ (Cao→Thấp, Cần làm→Huỷ), không theo bảng chữ cái; mọi kiểu đều có
    khoá phụ nên thứ tự cố định giữa hai lần gọi. overdue=true lọc việc quá hạn TÍNH THEO NGÀY LÀM VIỆC
    — việc đã xong hoặc đã huỷ không bao giờ tính là quá hạn. Bộ lọc mở rộng: creatorId · watcherId ·
    sourceType · và các cặp khoảng startFrom/startTo · createdFrom/createdTo · completedFrom/completedTo
    · updatedFrom/updatedTo. noDue=true chỉ lấy việc KHÔNG có hạn. assigneeIds lặp khoá
    (assigneeIds=a&assigneeIds=b) = việc của BẤT KỲ người nào trong danh sách; đi cùng unassigned=true
    là phép HOẶC (gồm cả việc chưa giao). assigneeId cũ giữ nguyên nghĩa. pageSize tối đa 200 — xin hơn
    thì kẹp về 200. overdue=true vẫn tôn trọng sort. Không có taskListId thì mặc định BỎ việc của ngăn
    đã lưu trữ (cờ của ngăn hoặc thư mục chứa nó) — includeArchivedLists=true để gồm cả. rows: all (mặc
    định, cha lẫn con) · top (chỉ việc cha) · top-mine (lối cá nhân: việc cha + việc con mà cha KHÔNG
    khớp phạm vi/người làm của bộ lọc — có ongoing thì cha đã đóng cũng tính là không khớp). rows khác
    all thì unassigned=true = việc CHA không người làm VÀ không việc con nào có người làm.
    parentTaskId=X: mọi việc con chưa xoá của X, BỎ QUA mọi lọc khác, xếp theo thứ tự kéo rồi lúc tạo;
    không thấy được X thì rỗng. checklistDone/checklistTotal trên dòng cha = số việc con xong/tổng.

    Args:
        sort (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        scope (str | Unset):
        status (str | Unset):
        priority (str | Unset):
        overdue (bool | Unset):
        q (str | Unset):
        assignee_id (UUID | Unset):
        due_from (datetime.datetime | Unset):
        due_to (datetime.datetime | Unset):
        task_list_id (UUID | Unset):
        unlisted (bool | Unset):
        ongoing (bool | Unset):
        task_group_id (UUID | Unset):
        ungrouped (bool | Unset):
        unassigned (bool | Unset):
        creator_id (UUID | Unset):
        watcher_id (UUID | Unset):
        start_from (datetime.datetime | Unset):
        start_to (datetime.datetime | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        completed_from (datetime.datetime | Unset):
        completed_to (datetime.datetime | Unset):
        updated_from (datetime.datetime | Unset):
        updated_to (datetime.datetime | Unset):
        source_type (str | Unset):
        status_not (str | Unset):
        priority_not (str | Unset):
        assignee_id_not (UUID | Unset):
        creator_id_not (UUID | Unset):
        source_type_not (str | Unset):
        no_due (bool | Unset):
        custom_field (list[str] | Unset):
        custom_field_cond (list[str] | Unset):
        task_status_id (UUID | Unset):
        task_group_ids (list[str] | Unset):
        assignee_ids (list[str] | Unset):
        include_archived_lists (bool | Unset):
        rows (str | Unset):
        parent_task_id (UUID | Unset):
        source_channel_id (UUID | Unset):
        link_type (str | Unset):
        link_id (UUID | Unset):
        link_entity_type (str | Unset):
        link_entity_id (UUID | Unset):
        crm_only (bool | Unset):
        reviewer_id (str | Unset):
        has_link (str | Unset):
        has_link_not (str | Unset):
        list_group_id (UUID | Unset):
        link_ids (list[str] | Unset):
        progress_from (int | Unset):
        progress_to (int | Unset):
        remind_from (datetime.datetime | Unset):
        remind_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTaskDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
sort=sort,
page=page,
page_size=page_size,
scope=scope,
status=status,
priority=priority,
overdue=overdue,
q=q,
assignee_id=assignee_id,
due_from=due_from,
due_to=due_to,
task_list_id=task_list_id,
unlisted=unlisted,
ongoing=ongoing,
task_group_id=task_group_id,
ungrouped=ungrouped,
unassigned=unassigned,
creator_id=creator_id,
watcher_id=watcher_id,
start_from=start_from,
start_to=start_to,
created_from=created_from,
created_to=created_to,
completed_from=completed_from,
completed_to=completed_to,
updated_from=updated_from,
updated_to=updated_to,
source_type=source_type,
status_not=status_not,
priority_not=priority_not,
assignee_id_not=assignee_id_not,
creator_id_not=creator_id_not,
source_type_not=source_type_not,
no_due=no_due,
custom_field=custom_field,
custom_field_cond=custom_field_cond,
task_status_id=task_status_id,
task_group_ids=task_group_ids,
assignee_ids=assignee_ids,
include_archived_lists=include_archived_lists,
rows=rows,
parent_task_id=parent_task_id,
source_channel_id=source_channel_id,
link_type=link_type,
link_id=link_id,
link_entity_type=link_entity_type,
link_entity_id=link_entity_id,
crm_only=crm_only,
reviewer_id=reviewer_id,
has_link=has_link,
has_link_not=has_link_not,
list_group_id=list_group_id,
link_ids=link_ids,
progress_from=progress_from,
progress_to=progress_to,
remind_from=remind_from,
remind_to=remind_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    scope: str | Unset = UNSET,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    due_from: datetime.datetime | Unset = UNSET,
    due_to: datetime.datetime | Unset = UNSET,
    task_list_id: UUID | Unset = UNSET,
    unlisted: bool | Unset = UNSET,
    ongoing: bool | Unset = UNSET,
    task_group_id: UUID | Unset = UNSET,
    ungrouped: bool | Unset = UNSET,
    unassigned: bool | Unset = UNSET,
    creator_id: UUID | Unset = UNSET,
    watcher_id: UUID | Unset = UNSET,
    start_from: datetime.datetime | Unset = UNSET,
    start_to: datetime.datetime | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    completed_from: datetime.datetime | Unset = UNSET,
    completed_to: datetime.datetime | Unset = UNSET,
    updated_from: datetime.datetime | Unset = UNSET,
    updated_to: datetime.datetime | Unset = UNSET,
    source_type: str | Unset = UNSET,
    status_not: str | Unset = UNSET,
    priority_not: str | Unset = UNSET,
    assignee_id_not: UUID | Unset = UNSET,
    creator_id_not: UUID | Unset = UNSET,
    source_type_not: str | Unset = UNSET,
    no_due: bool | Unset = UNSET,
    custom_field: list[str] | Unset = UNSET,
    custom_field_cond: list[str] | Unset = UNSET,
    task_status_id: UUID | Unset = UNSET,
    task_group_ids: list[str] | Unset = UNSET,
    assignee_ids: list[str] | Unset = UNSET,
    include_archived_lists: bool | Unset = UNSET,
    rows: str | Unset = UNSET,
    parent_task_id: UUID | Unset = UNSET,
    source_channel_id: UUID | Unset = UNSET,
    link_type: str | Unset = UNSET,
    link_id: UUID | Unset = UNSET,
    link_entity_type: str | Unset = UNSET,
    link_entity_id: UUID | Unset = UNSET,
    crm_only: bool | Unset = UNSET,
    reviewer_id: str | Unset = UNSET,
    has_link: str | Unset = UNSET,
    has_link_not: str | Unset = UNSET,
    list_group_id: UUID | Unset = UNSET,
    link_ids: list[str] | Unset = UNSET,
    progress_from: int | Unset = UNSET,
    progress_to: int | Unset = UNSET,
    remind_from: datetime.datetime | Unset = UNSET,
    remind_to: datetime.datetime | Unset = UNSET,

) -> Response[PagedResultOfTaskDto | ProblemDetails]:
    """ Danh sách việc theo phạm vi và bộ lọc

     scope: assigned-to-me · created-by-me · watching · all. status và priority nhận nhiều giá trị phân
    cách dấu phẩy. sort dạng {field}:{asc|desc}, mặc định due_at:asc — nhận due_at · start_at ·
    created_at · updated_at · priority · status · title · workload · progress · custom. priority và
    status sắp theo THANG NGHIỆP VỤ (Cao→Thấp, Cần làm→Huỷ), không theo bảng chữ cái; mọi kiểu đều có
    khoá phụ nên thứ tự cố định giữa hai lần gọi. overdue=true lọc việc quá hạn TÍNH THEO NGÀY LÀM VIỆC
    — việc đã xong hoặc đã huỷ không bao giờ tính là quá hạn. Bộ lọc mở rộng: creatorId · watcherId ·
    sourceType · và các cặp khoảng startFrom/startTo · createdFrom/createdTo · completedFrom/completedTo
    · updatedFrom/updatedTo. noDue=true chỉ lấy việc KHÔNG có hạn. assigneeIds lặp khoá
    (assigneeIds=a&assigneeIds=b) = việc của BẤT KỲ người nào trong danh sách; đi cùng unassigned=true
    là phép HOẶC (gồm cả việc chưa giao). assigneeId cũ giữ nguyên nghĩa. pageSize tối đa 200 — xin hơn
    thì kẹp về 200. overdue=true vẫn tôn trọng sort. Không có taskListId thì mặc định BỎ việc của ngăn
    đã lưu trữ (cờ của ngăn hoặc thư mục chứa nó) — includeArchivedLists=true để gồm cả. rows: all (mặc
    định, cha lẫn con) · top (chỉ việc cha) · top-mine (lối cá nhân: việc cha + việc con mà cha KHÔNG
    khớp phạm vi/người làm của bộ lọc — có ongoing thì cha đã đóng cũng tính là không khớp). rows khác
    all thì unassigned=true = việc CHA không người làm VÀ không việc con nào có người làm.
    parentTaskId=X: mọi việc con chưa xoá của X, BỎ QUA mọi lọc khác, xếp theo thứ tự kéo rồi lúc tạo;
    không thấy được X thì rỗng. checklistDone/checklistTotal trên dòng cha = số việc con xong/tổng.

    Args:
        sort (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        scope (str | Unset):
        status (str | Unset):
        priority (str | Unset):
        overdue (bool | Unset):
        q (str | Unset):
        assignee_id (UUID | Unset):
        due_from (datetime.datetime | Unset):
        due_to (datetime.datetime | Unset):
        task_list_id (UUID | Unset):
        unlisted (bool | Unset):
        ongoing (bool | Unset):
        task_group_id (UUID | Unset):
        ungrouped (bool | Unset):
        unassigned (bool | Unset):
        creator_id (UUID | Unset):
        watcher_id (UUID | Unset):
        start_from (datetime.datetime | Unset):
        start_to (datetime.datetime | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        completed_from (datetime.datetime | Unset):
        completed_to (datetime.datetime | Unset):
        updated_from (datetime.datetime | Unset):
        updated_to (datetime.datetime | Unset):
        source_type (str | Unset):
        status_not (str | Unset):
        priority_not (str | Unset):
        assignee_id_not (UUID | Unset):
        creator_id_not (UUID | Unset):
        source_type_not (str | Unset):
        no_due (bool | Unset):
        custom_field (list[str] | Unset):
        custom_field_cond (list[str] | Unset):
        task_status_id (UUID | Unset):
        task_group_ids (list[str] | Unset):
        assignee_ids (list[str] | Unset):
        include_archived_lists (bool | Unset):
        rows (str | Unset):
        parent_task_id (UUID | Unset):
        source_channel_id (UUID | Unset):
        link_type (str | Unset):
        link_id (UUID | Unset):
        link_entity_type (str | Unset):
        link_entity_id (UUID | Unset):
        crm_only (bool | Unset):
        reviewer_id (str | Unset):
        has_link (str | Unset):
        has_link_not (str | Unset):
        list_group_id (UUID | Unset):
        link_ids (list[str] | Unset):
        progress_from (int | Unset):
        progress_to (int | Unset):
        remind_from (datetime.datetime | Unset):
        remind_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTaskDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        sort=sort,
page=page,
page_size=page_size,
scope=scope,
status=status,
priority=priority,
overdue=overdue,
q=q,
assignee_id=assignee_id,
due_from=due_from,
due_to=due_to,
task_list_id=task_list_id,
unlisted=unlisted,
ongoing=ongoing,
task_group_id=task_group_id,
ungrouped=ungrouped,
unassigned=unassigned,
creator_id=creator_id,
watcher_id=watcher_id,
start_from=start_from,
start_to=start_to,
created_from=created_from,
created_to=created_to,
completed_from=completed_from,
completed_to=completed_to,
updated_from=updated_from,
updated_to=updated_to,
source_type=source_type,
status_not=status_not,
priority_not=priority_not,
assignee_id_not=assignee_id_not,
creator_id_not=creator_id_not,
source_type_not=source_type_not,
no_due=no_due,
custom_field=custom_field,
custom_field_cond=custom_field_cond,
task_status_id=task_status_id,
task_group_ids=task_group_ids,
assignee_ids=assignee_ids,
include_archived_lists=include_archived_lists,
rows=rows,
parent_task_id=parent_task_id,
source_channel_id=source_channel_id,
link_type=link_type,
link_id=link_id,
link_entity_type=link_entity_type,
link_entity_id=link_entity_id,
crm_only=crm_only,
reviewer_id=reviewer_id,
has_link=has_link,
has_link_not=has_link_not,
list_group_id=list_group_id,
link_ids=link_ids,
progress_from=progress_from,
progress_to=progress_to,
remind_from=remind_from,
remind_to=remind_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    scope: str | Unset = UNSET,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    due_from: datetime.datetime | Unset = UNSET,
    due_to: datetime.datetime | Unset = UNSET,
    task_list_id: UUID | Unset = UNSET,
    unlisted: bool | Unset = UNSET,
    ongoing: bool | Unset = UNSET,
    task_group_id: UUID | Unset = UNSET,
    ungrouped: bool | Unset = UNSET,
    unassigned: bool | Unset = UNSET,
    creator_id: UUID | Unset = UNSET,
    watcher_id: UUID | Unset = UNSET,
    start_from: datetime.datetime | Unset = UNSET,
    start_to: datetime.datetime | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    completed_from: datetime.datetime | Unset = UNSET,
    completed_to: datetime.datetime | Unset = UNSET,
    updated_from: datetime.datetime | Unset = UNSET,
    updated_to: datetime.datetime | Unset = UNSET,
    source_type: str | Unset = UNSET,
    status_not: str | Unset = UNSET,
    priority_not: str | Unset = UNSET,
    assignee_id_not: UUID | Unset = UNSET,
    creator_id_not: UUID | Unset = UNSET,
    source_type_not: str | Unset = UNSET,
    no_due: bool | Unset = UNSET,
    custom_field: list[str] | Unset = UNSET,
    custom_field_cond: list[str] | Unset = UNSET,
    task_status_id: UUID | Unset = UNSET,
    task_group_ids: list[str] | Unset = UNSET,
    assignee_ids: list[str] | Unset = UNSET,
    include_archived_lists: bool | Unset = UNSET,
    rows: str | Unset = UNSET,
    parent_task_id: UUID | Unset = UNSET,
    source_channel_id: UUID | Unset = UNSET,
    link_type: str | Unset = UNSET,
    link_id: UUID | Unset = UNSET,
    link_entity_type: str | Unset = UNSET,
    link_entity_id: UUID | Unset = UNSET,
    crm_only: bool | Unset = UNSET,
    reviewer_id: str | Unset = UNSET,
    has_link: str | Unset = UNSET,
    has_link_not: str | Unset = UNSET,
    list_group_id: UUID | Unset = UNSET,
    link_ids: list[str] | Unset = UNSET,
    progress_from: int | Unset = UNSET,
    progress_to: int | Unset = UNSET,
    remind_from: datetime.datetime | Unset = UNSET,
    remind_to: datetime.datetime | Unset = UNSET,

) -> PagedResultOfTaskDto | ProblemDetails | None:
    """ Danh sách việc theo phạm vi và bộ lọc

     scope: assigned-to-me · created-by-me · watching · all. status và priority nhận nhiều giá trị phân
    cách dấu phẩy. sort dạng {field}:{asc|desc}, mặc định due_at:asc — nhận due_at · start_at ·
    created_at · updated_at · priority · status · title · workload · progress · custom. priority và
    status sắp theo THANG NGHIỆP VỤ (Cao→Thấp, Cần làm→Huỷ), không theo bảng chữ cái; mọi kiểu đều có
    khoá phụ nên thứ tự cố định giữa hai lần gọi. overdue=true lọc việc quá hạn TÍNH THEO NGÀY LÀM VIỆC
    — việc đã xong hoặc đã huỷ không bao giờ tính là quá hạn. Bộ lọc mở rộng: creatorId · watcherId ·
    sourceType · và các cặp khoảng startFrom/startTo · createdFrom/createdTo · completedFrom/completedTo
    · updatedFrom/updatedTo. noDue=true chỉ lấy việc KHÔNG có hạn. assigneeIds lặp khoá
    (assigneeIds=a&assigneeIds=b) = việc của BẤT KỲ người nào trong danh sách; đi cùng unassigned=true
    là phép HOẶC (gồm cả việc chưa giao). assigneeId cũ giữ nguyên nghĩa. pageSize tối đa 200 — xin hơn
    thì kẹp về 200. overdue=true vẫn tôn trọng sort. Không có taskListId thì mặc định BỎ việc của ngăn
    đã lưu trữ (cờ của ngăn hoặc thư mục chứa nó) — includeArchivedLists=true để gồm cả. rows: all (mặc
    định, cha lẫn con) · top (chỉ việc cha) · top-mine (lối cá nhân: việc cha + việc con mà cha KHÔNG
    khớp phạm vi/người làm của bộ lọc — có ongoing thì cha đã đóng cũng tính là không khớp). rows khác
    all thì unassigned=true = việc CHA không người làm VÀ không việc con nào có người làm.
    parentTaskId=X: mọi việc con chưa xoá của X, BỎ QUA mọi lọc khác, xếp theo thứ tự kéo rồi lúc tạo;
    không thấy được X thì rỗng. checklistDone/checklistTotal trên dòng cha = số việc con xong/tổng.

    Args:
        sort (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        scope (str | Unset):
        status (str | Unset):
        priority (str | Unset):
        overdue (bool | Unset):
        q (str | Unset):
        assignee_id (UUID | Unset):
        due_from (datetime.datetime | Unset):
        due_to (datetime.datetime | Unset):
        task_list_id (UUID | Unset):
        unlisted (bool | Unset):
        ongoing (bool | Unset):
        task_group_id (UUID | Unset):
        ungrouped (bool | Unset):
        unassigned (bool | Unset):
        creator_id (UUID | Unset):
        watcher_id (UUID | Unset):
        start_from (datetime.datetime | Unset):
        start_to (datetime.datetime | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        completed_from (datetime.datetime | Unset):
        completed_to (datetime.datetime | Unset):
        updated_from (datetime.datetime | Unset):
        updated_to (datetime.datetime | Unset):
        source_type (str | Unset):
        status_not (str | Unset):
        priority_not (str | Unset):
        assignee_id_not (UUID | Unset):
        creator_id_not (UUID | Unset):
        source_type_not (str | Unset):
        no_due (bool | Unset):
        custom_field (list[str] | Unset):
        custom_field_cond (list[str] | Unset):
        task_status_id (UUID | Unset):
        task_group_ids (list[str] | Unset):
        assignee_ids (list[str] | Unset):
        include_archived_lists (bool | Unset):
        rows (str | Unset):
        parent_task_id (UUID | Unset):
        source_channel_id (UUID | Unset):
        link_type (str | Unset):
        link_id (UUID | Unset):
        link_entity_type (str | Unset):
        link_entity_id (UUID | Unset):
        crm_only (bool | Unset):
        reviewer_id (str | Unset):
        has_link (str | Unset):
        has_link_not (str | Unset):
        list_group_id (UUID | Unset):
        link_ids (list[str] | Unset):
        progress_from (int | Unset):
        progress_to (int | Unset):
        remind_from (datetime.datetime | Unset):
        remind_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTaskDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
sort=sort,
page=page,
page_size=page_size,
scope=scope,
status=status,
priority=priority,
overdue=overdue,
q=q,
assignee_id=assignee_id,
due_from=due_from,
due_to=due_to,
task_list_id=task_list_id,
unlisted=unlisted,
ongoing=ongoing,
task_group_id=task_group_id,
ungrouped=ungrouped,
unassigned=unassigned,
creator_id=creator_id,
watcher_id=watcher_id,
start_from=start_from,
start_to=start_to,
created_from=created_from,
created_to=created_to,
completed_from=completed_from,
completed_to=completed_to,
updated_from=updated_from,
updated_to=updated_to,
source_type=source_type,
status_not=status_not,
priority_not=priority_not,
assignee_id_not=assignee_id_not,
creator_id_not=creator_id_not,
source_type_not=source_type_not,
no_due=no_due,
custom_field=custom_field,
custom_field_cond=custom_field_cond,
task_status_id=task_status_id,
task_group_ids=task_group_ids,
assignee_ids=assignee_ids,
include_archived_lists=include_archived_lists,
rows=rows,
parent_task_id=parent_task_id,
source_channel_id=source_channel_id,
link_type=link_type,
link_id=link_id,
link_entity_type=link_entity_type,
link_entity_id=link_entity_id,
crm_only=crm_only,
reviewer_id=reviewer_id,
has_link=has_link,
has_link_not=has_link_not,
list_group_id=list_group_id,
link_ids=link_ids,
progress_from=progress_from,
progress_to=progress_to,
remind_from=remind_from,
remind_to=remind_to,

    )).parsed
