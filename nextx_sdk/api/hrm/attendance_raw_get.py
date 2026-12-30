from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_attendance_raw_dto import PagedResultOfAttendanceRawDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    date: datetime.date | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_date: str | Unset = UNSET
    if not isinstance(date, Unset):
        json_date = date.isoformat()
    params["date"] = json_date

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/raw",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfAttendanceRawDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfAttendanceRawDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfAttendanceRawDto | ProblemDetails]:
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
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfAttendanceRawDto | ProblemDetails]:
    """ Dữ liệu chấm công thô theo ngày.

    Args:
        date (datetime.date | Unset):
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAttendanceRawDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        date=date,
employee_id=employee_id,
org_unit_id=org_unit_id,
page=page,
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
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfAttendanceRawDto | ProblemDetails | None:
    """ Dữ liệu chấm công thô theo ngày.

    Args:
        date (datetime.date | Unset):
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAttendanceRawDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
date=date,
employee_id=employee_id,
org_unit_id=org_unit_id,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date: datetime.date | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfAttendanceRawDto | ProblemDetails]:
    """ Dữ liệu chấm công thô theo ngày.

    Args:
        date (datetime.date | Unset):
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAttendanceRawDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        date=date,
employee_id=employee_id,
org_unit_id=org_unit_id,
page=page,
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
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfAttendanceRawDto | ProblemDetails | None:
    """ Dữ liệu chấm công thô theo ngày.

    Args:
        date (datetime.date | Unset):
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAttendanceRawDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
date=date,
employee_id=employee_id,
org_unit_id=org_unit_id,
page=page,
page_size=page_size,

    )).parsed
