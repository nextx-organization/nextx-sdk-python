from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_class_booking_dto import PagedResultOfClassBookingDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    gym_profile_id: UUID | Unset = UNSET,
    schedule_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    booked_from: datetime.date | Unset = UNSET,
    booked_to: datetime.date | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_gym_profile_id: str | Unset = UNSET
    if not isinstance(gym_profile_id, Unset):
        json_gym_profile_id = str(gym_profile_id)
    params["gymProfileId"] = json_gym_profile_id

    json_schedule_id: str | Unset = UNSET
    if not isinstance(schedule_id, Unset):
        json_schedule_id = str(schedule_id)
    params["scheduleId"] = json_schedule_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["status"] = status

    params["keyword"] = keyword

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    json_booked_from: str | Unset = UNSET
    if not isinstance(booked_from, Unset):
        json_booked_from = booked_from.isoformat()
    params["bookedFrom"] = json_booked_from

    json_booked_to: str | Unset = UNSET
    if not isinstance(booked_to, Unset):
        json_booked_to = booked_to.isoformat()
    params["bookedTo"] = json_booked_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/class-bookings",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfClassBookingDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfClassBookingDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfClassBookingDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    schedule_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    booked_from: datetime.date | Unset = UNSET,
    booked_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfClassBookingDto | ProblemDetails]:
    """ Các lượt đặt chỗ lớp tập, lọc theo hội viên, buổi học, ngày và trạng thái.

    Args:
        gym_profile_id (UUID | Unset):
        schedule_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        status (str | Unset):
        keyword (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        booked_from (datetime.date | Unset):
        booked_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfClassBookingDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
schedule_id=schedule_id,
from_date=from_date,
to_date=to_date,
status=status,
keyword=keyword,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
booked_from=booked_from,
booked_to=booked_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    schedule_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    booked_from: datetime.date | Unset = UNSET,
    booked_to: datetime.date | Unset = UNSET,

) -> PagedResultOfClassBookingDto | ProblemDetails | None:
    """ Các lượt đặt chỗ lớp tập, lọc theo hội viên, buổi học, ngày và trạng thái.

    Args:
        gym_profile_id (UUID | Unset):
        schedule_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        status (str | Unset):
        keyword (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        booked_from (datetime.date | Unset):
        booked_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfClassBookingDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
gym_profile_id=gym_profile_id,
schedule_id=schedule_id,
from_date=from_date,
to_date=to_date,
status=status,
keyword=keyword,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
booked_from=booked_from,
booked_to=booked_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    schedule_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    booked_from: datetime.date | Unset = UNSET,
    booked_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfClassBookingDto | ProblemDetails]:
    """ Các lượt đặt chỗ lớp tập, lọc theo hội viên, buổi học, ngày và trạng thái.

    Args:
        gym_profile_id (UUID | Unset):
        schedule_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        status (str | Unset):
        keyword (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        booked_from (datetime.date | Unset):
        booked_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfClassBookingDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
schedule_id=schedule_id,
from_date=from_date,
to_date=to_date,
status=status,
keyword=keyword,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
booked_from=booked_from,
booked_to=booked_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    schedule_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    booked_from: datetime.date | Unset = UNSET,
    booked_to: datetime.date | Unset = UNSET,

) -> PagedResultOfClassBookingDto | ProblemDetails | None:
    """ Các lượt đặt chỗ lớp tập, lọc theo hội viên, buổi học, ngày và trạng thái.

    Args:
        gym_profile_id (UUID | Unset):
        schedule_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        status (str | Unset):
        keyword (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        booked_from (datetime.date | Unset):
        booked_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfClassBookingDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
gym_profile_id=gym_profile_id,
schedule_id=schedule_id,
from_date=from_date,
to_date=to_date,
status=status,
keyword=keyword,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
booked_from=booked_from,
booked_to=booked_to,

    )).parsed
