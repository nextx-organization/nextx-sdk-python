from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_calendar_schedule_dto import PagedResultOfCalendarScheduleDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    gym_class_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_gym_class_id: str | Unset = UNSET
    if not isinstance(gym_class_id, Unset):
        json_gym_class_id = str(gym_class_id)
    params["gymClassId"] = json_gym_class_id

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    params["status"] = status

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/class-schedules/list",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfCalendarScheduleDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfCalendarScheduleDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfCalendarScheduleDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_class_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfCalendarScheduleDto | ProblemDetails]:
    """ Các buổi học theo khoảng ngày, lớp và chi nhánh.

    Args:
        gym_class_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        status (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCalendarScheduleDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_class_id=gym_class_id,
date_from=date_from,
date_to=date_to,
status=status,
branch_id=branch_id,
all_branches=all_branches,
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
    gym_class_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfCalendarScheduleDto | ProblemDetails | None:
    """ Các buổi học theo khoảng ngày, lớp và chi nhánh.

    Args:
        gym_class_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        status (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCalendarScheduleDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
gym_class_id=gym_class_id,
date_from=date_from,
date_to=date_to,
status=status,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_class_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfCalendarScheduleDto | ProblemDetails]:
    """ Các buổi học theo khoảng ngày, lớp và chi nhánh.

    Args:
        gym_class_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        status (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCalendarScheduleDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_class_id=gym_class_id,
date_from=date_from,
date_to=date_to,
status=status,
branch_id=branch_id,
all_branches=all_branches,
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
    gym_class_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfCalendarScheduleDto | ProblemDetails | None:
    """ Các buổi học theo khoảng ngày, lớp và chi nhánh.

    Args:
        gym_class_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        status (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCalendarScheduleDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
gym_class_id=gym_class_id,
date_from=date_from,
date_to=date_to,
status=status,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,

    )).parsed
