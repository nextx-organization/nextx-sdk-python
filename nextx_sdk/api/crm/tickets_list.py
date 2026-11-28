from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_ticket_summary_dto import PagedResultOfTicketSummaryDto
from ...models.tickets_list_column_filters import TicketsListColumnFilters
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    category: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    source: str | Unset = UNSET,
    f: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: TicketsListColumnFilters | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["status"] = status

    params["category"] = category

    params["priority"] = priority

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["search"] = search

    params["source"] = source

    params["f"] = f

    params["sortBy"] = sort_by

    params["sortDescending"] = sort_descending

    json_column_filters: dict[str, Any] | Unset = UNSET
    if not isinstance(column_filters, Unset):
        json_column_filters = column_filters.to_dict()
    if not isinstance(json_column_filters, Unset):
        params.update(json_column_filters)



    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/tickets",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTicketSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTicketSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTicketSummaryDto]:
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
    category: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    source: str | Unset = UNSET,
    f: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: TicketsListColumnFilters | Unset = UNSET,

) -> Response[PagedResultOfTicketSummaryDto]:
    """ Lấy danh sách ticket

     Hỗ trợ lọc theo status, category, priority, source, contact, assignee. Kết quả phân trang.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        category (str | Unset):
        priority (str | Unset):
        contact_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        source (str | Unset):
        f (str | Unset):
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (TicketsListColumnFilters | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTicketSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
category=category,
priority=priority,
contact_id=contact_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
source=source,
f=f,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,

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
    category: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    source: str | Unset = UNSET,
    f: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: TicketsListColumnFilters | Unset = UNSET,

) -> PagedResultOfTicketSummaryDto | None:
    """ Lấy danh sách ticket

     Hỗ trợ lọc theo status, category, priority, source, contact, assignee. Kết quả phân trang.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        category (str | Unset):
        priority (str | Unset):
        contact_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        source (str | Unset):
        f (str | Unset):
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (TicketsListColumnFilters | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTicketSummaryDto
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
category=category,
priority=priority,
contact_id=contact_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
source=source,
f=f,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    category: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    source: str | Unset = UNSET,
    f: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: TicketsListColumnFilters | Unset = UNSET,

) -> Response[PagedResultOfTicketSummaryDto]:
    """ Lấy danh sách ticket

     Hỗ trợ lọc theo status, category, priority, source, contact, assignee. Kết quả phân trang.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        category (str | Unset):
        priority (str | Unset):
        contact_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        source (str | Unset):
        f (str | Unset):
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (TicketsListColumnFilters | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTicketSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
category=category,
priority=priority,
contact_id=contact_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
source=source,
f=f,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,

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
    category: str | Unset = UNSET,
    priority: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    source: str | Unset = UNSET,
    f: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_descending: bool | Unset = True,
    column_filters: TicketsListColumnFilters | Unset = UNSET,

) -> PagedResultOfTicketSummaryDto | None:
    """ Lấy danh sách ticket

     Hỗ trợ lọc theo status, category, priority, source, contact, assignee. Kết quả phân trang.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        category (str | Unset):
        priority (str | Unset):
        contact_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        source (str | Unset):
        f (str | Unset):
        sort_by (str | Unset):
        sort_descending (bool | Unset):  Default: True.
        column_filters (TicketsListColumnFilters | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTicketSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
category=category,
priority=priority,
contact_id=contact_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
source=source,
f=f,
sort_by=sort_by,
sort_descending=sort_descending,
column_filters=column_filters,

    )).parsed
