from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_teetime_booking_summary_dto import PagedResultOfTeetimeBookingSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    zone_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["memberId"] = json_member_id

    params["status"] = status

    json_zone_id: str | Unset = UNSET
    if not isinstance(zone_id, Unset):
        json_zone_id = str(zone_id)
    params["zoneId"] = json_zone_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["page"] = page

    params["pageSize"] = page_size

    params["search"] = search

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["branchIds"] = branch_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/teetime/bookings",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTeetimeBookingSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTeetimeBookingSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTeetimeBookingSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    zone_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedResultOfTeetimeBookingSummaryDto]:
    """ Danh sách đặt giờ chơi, lọc theo hội viên, trạng thái, khu vực và ngày.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        zone_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTeetimeBookingSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
zone_id=zone_id,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    zone_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedResultOfTeetimeBookingSummaryDto | None:
    """ Danh sách đặt giờ chơi, lọc theo hội viên, trạng thái, khu vực và ngày.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        zone_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTeetimeBookingSummaryDto
     """


    return sync_detailed(
        client=client,
member_id=member_id,
status=status,
zone_id=zone_id,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    zone_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedResultOfTeetimeBookingSummaryDto]:
    """ Danh sách đặt giờ chơi, lọc theo hội viên, trạng thái, khu vực và ngày.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        zone_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTeetimeBookingSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
zone_id=zone_id,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    zone_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedResultOfTeetimeBookingSummaryDto | None:
    """ Danh sách đặt giờ chơi, lọc theo hội viên, trạng thái, khu vực và ngày.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        zone_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTeetimeBookingSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
member_id=member_id,
status=status,
zone_id=zone_id,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,

    )).parsed
