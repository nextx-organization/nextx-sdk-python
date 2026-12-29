from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.crm_tasks_list_column_filters import CrmTasksListColumnFilters
from ...models.paged_result_of_task_summary_dto import PagedResultOfTaskSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    ticket_id: UUID | Unset = UNSET,
    q: str | Unset = UNSET,
    start_date_from: datetime.date | Unset = UNSET,
    start_date_to: datetime.date | Unset = UNSET,
    due_date_from: datetime.date | Unset = UNSET,
    due_date_to: datetime.date | Unset = UNSET,
    f: str | Unset = UNSET,
    overdue: bool | Unset = False,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: CrmTasksListColumnFilters | Unset = UNSET,
    lead_id: UUID | Unset = UNSET,
    task_kind: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["status"] = status

    params["priority"] = priority

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_opportunity_id: str | Unset = UNSET
    if not isinstance(opportunity_id, Unset):
        json_opportunity_id = str(opportunity_id)
    params["opportunityId"] = json_opportunity_id

    json_ticket_id: str | Unset = UNSET
    if not isinstance(ticket_id, Unset):
        json_ticket_id = str(ticket_id)
    params["ticketId"] = json_ticket_id

    params["q"] = q

    json_start_date_from: str | Unset = UNSET
    if not isinstance(start_date_from, Unset):
        json_start_date_from = start_date_from.isoformat()
    params["startDateFrom"] = json_start_date_from

    json_start_date_to: str | Unset = UNSET
    if not isinstance(start_date_to, Unset):
        json_start_date_to = start_date_to.isoformat()
    params["startDateTo"] = json_start_date_to

    json_due_date_from: str | Unset = UNSET
    if not isinstance(due_date_from, Unset):
        json_due_date_from = due_date_from.isoformat()
    params["dueDateFrom"] = json_due_date_from

    json_due_date_to: str | Unset = UNSET
    if not isinstance(due_date_to, Unset):
        json_due_date_to = due_date_to.isoformat()
    params["dueDateTo"] = json_due_date_to

    params["f"] = f

    params["overdue"] = overdue

    params["sortBy"] = sort_by

    params["sortDescending"] = sort_descending

    json_column_filters: dict[str, Any] | Unset = UNSET
    if not isinstance(column_filters, Unset):
        json_column_filters = column_filters.to_dict()
    if not isinstance(json_column_filters, Unset):
        params.update(json_column_filters)


    json_lead_id: str | Unset = UNSET
    if not isinstance(lead_id, Unset):
        json_lead_id = str(lead_id)
    params["leadId"] = json_lead_id

    params["taskKind"] = task_kind


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/tasks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTaskSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTaskSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTaskSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    ticket_id: UUID | Unset = UNSET,
    q: str | Unset = UNSET,
    start_date_from: datetime.date | Unset = UNSET,
    start_date_to: datetime.date | Unset = UNSET,
    due_date_from: datetime.date | Unset = UNSET,
    due_date_to: datetime.date | Unset = UNSET,
    f: str | Unset = UNSET,
    overdue: bool | Unset = False,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: CrmTasksListColumnFilters | Unset = UNSET,
    lead_id: UUID | Unset = UNSET,
    task_kind: str | Unset = UNSET,

) -> Response[PagedResultOfTaskSummaryDto]:
    """ Danh sách công việc, lọc theo trạng thái, ưu tiên, người làm, khách, cơ hội, phiếu hỗ trợ và thời
    hạn.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        priority (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        ticket_id (UUID | Unset):
        q (str | Unset):
        start_date_from (datetime.date | Unset):
        start_date_to (datetime.date | Unset):
        due_date_from (datetime.date | Unset):
        due_date_to (datetime.date | Unset):
        f (str | Unset):
        overdue (bool | Unset):  Default: False.
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (CrmTasksListColumnFilters | Unset):
        lead_id (UUID | Unset):
        task_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTaskSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
priority=priority,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
ticket_id=ticket_id,
q=q,
start_date_from=start_date_from,
start_date_to=start_date_to,
due_date_from=due_date_from,
due_date_to=due_date_to,
f=f,
overdue=overdue,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,
lead_id=lead_id,
task_kind=task_kind,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    ticket_id: UUID | Unset = UNSET,
    q: str | Unset = UNSET,
    start_date_from: datetime.date | Unset = UNSET,
    start_date_to: datetime.date | Unset = UNSET,
    due_date_from: datetime.date | Unset = UNSET,
    due_date_to: datetime.date | Unset = UNSET,
    f: str | Unset = UNSET,
    overdue: bool | Unset = False,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: CrmTasksListColumnFilters | Unset = UNSET,
    lead_id: UUID | Unset = UNSET,
    task_kind: str | Unset = UNSET,

) -> PagedResultOfTaskSummaryDto | None:
    """ Danh sách công việc, lọc theo trạng thái, ưu tiên, người làm, khách, cơ hội, phiếu hỗ trợ và thời
    hạn.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        priority (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        ticket_id (UUID | Unset):
        q (str | Unset):
        start_date_from (datetime.date | Unset):
        start_date_to (datetime.date | Unset):
        due_date_from (datetime.date | Unset):
        due_date_to (datetime.date | Unset):
        f (str | Unset):
        overdue (bool | Unset):  Default: False.
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (CrmTasksListColumnFilters | Unset):
        lead_id (UUID | Unset):
        task_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTaskSummaryDto
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
priority=priority,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
ticket_id=ticket_id,
q=q,
start_date_from=start_date_from,
start_date_to=start_date_to,
due_date_from=due_date_from,
due_date_to=due_date_to,
f=f,
overdue=overdue,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,
lead_id=lead_id,
task_kind=task_kind,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    ticket_id: UUID | Unset = UNSET,
    q: str | Unset = UNSET,
    start_date_from: datetime.date | Unset = UNSET,
    start_date_to: datetime.date | Unset = UNSET,
    due_date_from: datetime.date | Unset = UNSET,
    due_date_to: datetime.date | Unset = UNSET,
    f: str | Unset = UNSET,
    overdue: bool | Unset = False,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: CrmTasksListColumnFilters | Unset = UNSET,
    lead_id: UUID | Unset = UNSET,
    task_kind: str | Unset = UNSET,

) -> Response[PagedResultOfTaskSummaryDto]:
    """ Danh sách công việc, lọc theo trạng thái, ưu tiên, người làm, khách, cơ hội, phiếu hỗ trợ và thời
    hạn.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        priority (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        ticket_id (UUID | Unset):
        q (str | Unset):
        start_date_from (datetime.date | Unset):
        start_date_to (datetime.date | Unset):
        due_date_from (datetime.date | Unset):
        due_date_to (datetime.date | Unset):
        f (str | Unset):
        overdue (bool | Unset):  Default: False.
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (CrmTasksListColumnFilters | Unset):
        lead_id (UUID | Unset):
        task_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTaskSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
priority=priority,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
ticket_id=ticket_id,
q=q,
start_date_from=start_date_from,
start_date_to=start_date_to,
due_date_from=due_date_from,
due_date_to=due_date_to,
f=f,
overdue=overdue,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,
lead_id=lead_id,
task_kind=task_kind,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    ticket_id: UUID | Unset = UNSET,
    q: str | Unset = UNSET,
    start_date_from: datetime.date | Unset = UNSET,
    start_date_to: datetime.date | Unset = UNSET,
    due_date_from: datetime.date | Unset = UNSET,
    due_date_to: datetime.date | Unset = UNSET,
    f: str | Unset = UNSET,
    overdue: bool | Unset = False,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: CrmTasksListColumnFilters | Unset = UNSET,
    lead_id: UUID | Unset = UNSET,
    task_kind: str | Unset = UNSET,

) -> PagedResultOfTaskSummaryDto | None:
    """ Danh sách công việc, lọc theo trạng thái, ưu tiên, người làm, khách, cơ hội, phiếu hỗ trợ và thời
    hạn.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        priority (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        ticket_id (UUID | Unset):
        q (str | Unset):
        start_date_from (datetime.date | Unset):
        start_date_to (datetime.date | Unset):
        due_date_from (datetime.date | Unset):
        due_date_to (datetime.date | Unset):
        f (str | Unset):
        overdue (bool | Unset):  Default: False.
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (CrmTasksListColumnFilters | Unset):
        lead_id (UUID | Unset):
        task_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTaskSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
priority=priority,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
ticket_id=ticket_id,
q=q,
start_date_from=start_date_from,
start_date_to=start_date_to,
due_date_from=due_date_from,
due_date_to=due_date_to,
f=f,
overdue=overdue,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,
lead_id=lead_id,
task_kind=task_kind,

    )).parsed
