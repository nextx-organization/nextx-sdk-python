from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_daily_attendance_dto import PagedResultOfDailyAttendanceDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    date: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    source: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_date: str | Unset = UNSET
    if not isinstance(date, Unset):
        json_date = date.isoformat()
    params["date"] = json_date

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["status"] = status

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_staff_profile_id: str | Unset = UNSET
    if not isinstance(staff_profile_id, Unset):
        json_staff_profile_id = str(staff_profile_id)
    params["staffProfileId"] = json_staff_profile_id

    json_position_id: str | Unset = UNSET
    if not isinstance(position_id, Unset):
        json_position_id = str(position_id)
    params["positionId"] = json_position_id

    params["source"] = source

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/attendance/paged",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfDailyAttendanceDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfDailyAttendanceDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfDailyAttendanceDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    date: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    source: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfDailyAttendanceDto]:
    """ Chấm công nhân viên từng ngày, theo ca.

    Args:
        date (datetime.date | Unset):
        branch_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):
        source (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfDailyAttendanceDto]
     """


    kwargs = _get_kwargs(
        date=date,
branch_id=branch_id,
status=status,
from_=from_,
to=to,
staff_profile_id=staff_profile_id,
position_id=position_id,
source=source,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    date: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    source: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfDailyAttendanceDto | None:
    """ Chấm công nhân viên từng ngày, theo ca.

    Args:
        date (datetime.date | Unset):
        branch_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):
        source (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfDailyAttendanceDto
     """


    return sync_detailed(
        client=client,
date=date,
branch_id=branch_id,
status=status,
from_=from_,
to=to,
staff_profile_id=staff_profile_id,
position_id=position_id,
source=source,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    source: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfDailyAttendanceDto]:
    """ Chấm công nhân viên từng ngày, theo ca.

    Args:
        date (datetime.date | Unset):
        branch_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):
        source (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfDailyAttendanceDto]
     """


    kwargs = _get_kwargs(
        date=date,
branch_id=branch_id,
status=status,
from_=from_,
to=to,
staff_profile_id=staff_profile_id,
position_id=position_id,
source=source,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    date: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    source: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfDailyAttendanceDto | None:
    """ Chấm công nhân viên từng ngày, theo ca.

    Args:
        date (datetime.date | Unset):
        branch_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):
        source (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfDailyAttendanceDto
     """


    return (await asyncio_detailed(
        client=client,
date=date,
branch_id=branch_id,
status=status,
from_=from_,
to=to,
staff_profile_id=staff_profile_id,
position_id=position_id,
source=source,
page_number=page_number,
page_size=page_size,

    )).parsed
