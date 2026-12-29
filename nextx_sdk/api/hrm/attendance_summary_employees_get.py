from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.employee_attendance_summary_dto import EmployeeAttendanceSummaryDto
from ...models.problem_details import ProblemDetails
from typing import cast
from uuid import UUID



def _get_kwargs(
    year: int,
    month: int,
    id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/summary/{year}/{month}/employees/{id}".format(year=quote(str(year), safe=""),month=quote(str(month), safe=""),id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> EmployeeAttendanceSummaryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = EmployeeAttendanceSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[EmployeeAttendanceSummaryDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    year: int,
    month: int,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[EmployeeAttendanceSummaryDto | ProblemDetails]:
    """ Tổng hợp công của một nhân viên, kèm chi tiết từng ngày.

    Args:
        year (int):
        month (int):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmployeeAttendanceSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    year: int,
    month: int,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> EmployeeAttendanceSummaryDto | ProblemDetails | None:
    """ Tổng hợp công của một nhân viên, kèm chi tiết từng ngày.

    Args:
        year (int):
        month (int):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmployeeAttendanceSummaryDto | ProblemDetails
     """


    return sync_detailed(
        year=year,
month=month,
id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    year: int,
    month: int,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[EmployeeAttendanceSummaryDto | ProblemDetails]:
    """ Tổng hợp công của một nhân viên, kèm chi tiết từng ngày.

    Args:
        year (int):
        month (int):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmployeeAttendanceSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    year: int,
    month: int,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> EmployeeAttendanceSummaryDto | ProblemDetails | None:
    """ Tổng hợp công của một nhân viên, kèm chi tiết từng ngày.

    Args:
        year (int):
        month (int):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmployeeAttendanceSummaryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        year=year,
month=month,
id=id,
client=client,

    )).parsed
