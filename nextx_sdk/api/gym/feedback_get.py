from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_feedback_queue_item_dto import PagedResultOfFeedbackQueueItemDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["keyword"] = keyword

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/feedback",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfFeedbackQueueItemDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfFeedbackQueueItemDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfFeedbackQueueItemDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfFeedbackQueueItemDto]:
    """ Danh sách góp ý của hội viên và người đang xử lý.

    Args:
        status (str | Unset):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFeedbackQueueItemDto]
     """


    kwargs = _get_kwargs(
        status=status,
branch_id=branch_id,
assignee_id=assignee_id,
page_number=page_number,
page_size=page_size,
keyword=keyword,
date_from=date_from,
date_to=date_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> PagedResultOfFeedbackQueueItemDto | None:
    """ Danh sách góp ý của hội viên và người đang xử lý.

    Args:
        status (str | Unset):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFeedbackQueueItemDto
     """


    return sync_detailed(
        client=client,
status=status,
branch_id=branch_id,
assignee_id=assignee_id,
page_number=page_number,
page_size=page_size,
keyword=keyword,
date_from=date_from,
date_to=date_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfFeedbackQueueItemDto]:
    """ Danh sách góp ý của hội viên và người đang xử lý.

    Args:
        status (str | Unset):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFeedbackQueueItemDto]
     """


    kwargs = _get_kwargs(
        status=status,
branch_id=branch_id,
assignee_id=assignee_id,
page_number=page_number,
page_size=page_size,
keyword=keyword,
date_from=date_from,
date_to=date_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> PagedResultOfFeedbackQueueItemDto | None:
    """ Danh sách góp ý của hội viên và người đang xử lý.

    Args:
        status (str | Unset):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFeedbackQueueItemDto
     """


    return (await asyncio_detailed(
        client=client,
status=status,
branch_id=branch_id,
assignee_id=assignee_id,
page_number=page_number,
page_size=page_size,
keyword=keyword,
date_from=date_from,
date_to=date_to,

    )).parsed
