from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_member_summary_dto import PagedResultOfMemberSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = 'desc',
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_ids: str | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    params["search"] = search

    params["status"] = status

    json_group_id: str | Unset = UNSET
    if not isinstance(group_id, Unset):
        json_group_id = str(group_id)
    params["groupId"] = json_group_id

    json_source_id: str | Unset = UNSET
    if not isinstance(source_id, Unset):
        json_source_id = str(source_id)
    params["sourceId"] = json_source_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["createdFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["createdTo"] = json_created_to

    params["branchIds"] = branch_ids

    params["hasDebt"] = has_debt


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/members",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfMemberSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfMemberSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfMemberSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = 'desc',
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_ids: str | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> Response[PagedResultOfMemberSummaryDto]:
    """ Danh sách hội viên golf, kèm tổng còn nợ.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        status (str | Unset):
        group_id (UUID | Unset):
        source_id (UUID | Unset):
        branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):  Default: 'desc'.
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_ids (str | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfMemberSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
search=search,
status=status,
group_id=group_id,
source_id=source_id,
branch_id=branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
created_from=created_from,
created_to=created_to,
branch_ids=branch_ids,
has_debt=has_debt,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = 'desc',
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_ids: str | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> PagedResultOfMemberSummaryDto | None:
    """ Danh sách hội viên golf, kèm tổng còn nợ.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        status (str | Unset):
        group_id (UUID | Unset):
        source_id (UUID | Unset):
        branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):  Default: 'desc'.
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_ids (str | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfMemberSummaryDto
     """


    return sync_detailed(
        client=client,
page=page,
page_size=page_size,
search=search,
status=status,
group_id=group_id,
source_id=source_id,
branch_id=branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
created_from=created_from,
created_to=created_to,
branch_ids=branch_ids,
has_debt=has_debt,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = 'desc',
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_ids: str | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> Response[PagedResultOfMemberSummaryDto]:
    """ Danh sách hội viên golf, kèm tổng còn nợ.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        status (str | Unset):
        group_id (UUID | Unset):
        source_id (UUID | Unset):
        branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):  Default: 'desc'.
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_ids (str | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfMemberSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
search=search,
status=status,
group_id=group_id,
source_id=source_id,
branch_id=branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
created_from=created_from,
created_to=created_to,
branch_ids=branch_ids,
has_debt=has_debt,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = 'desc',
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_ids: str | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> PagedResultOfMemberSummaryDto | None:
    """ Danh sách hội viên golf, kèm tổng còn nợ.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        status (str | Unset):
        group_id (UUID | Unset):
        source_id (UUID | Unset):
        branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):  Default: 'desc'.
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_ids (str | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfMemberSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_size=page_size,
search=search,
status=status,
group_id=group_id,
source_id=source_id,
branch_id=branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
created_from=created_from,
created_to=created_to,
branch_ids=branch_ids,
has_debt=has_debt,

    )).parsed
