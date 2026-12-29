from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.monthly_leave_balance_dto import MonthlyLeaveBalanceDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["year"] = year

    params["month"] = month

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/leaves/monthly-balance",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MonthlyLeaveBalanceDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = MonthlyLeaveBalanceDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MonthlyLeaveBalanceDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,

) -> Response[MonthlyLeaveBalanceDto | ProblemDetails]:
    """ Số phép đã tích, đã dùng và còn lại tính đến cuối tháng được hỏi.

    Args:
        year (int | Unset):
        month (int | Unset):
        employee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MonthlyLeaveBalanceDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
employee_id=employee_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,

) -> MonthlyLeaveBalanceDto | ProblemDetails | None:
    """ Số phép đã tích, đã dùng và còn lại tính đến cuối tháng được hỏi.

    Args:
        year (int | Unset):
        month (int | Unset):
        employee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MonthlyLeaveBalanceDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
year=year,
month=month,
employee_id=employee_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,

) -> Response[MonthlyLeaveBalanceDto | ProblemDetails]:
    """ Số phép đã tích, đã dùng và còn lại tính đến cuối tháng được hỏi.

    Args:
        year (int | Unset):
        month (int | Unset):
        employee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MonthlyLeaveBalanceDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
employee_id=employee_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,

) -> MonthlyLeaveBalanceDto | ProblemDetails | None:
    """ Số phép đã tích, đã dùng và còn lại tính đến cuối tháng được hỏi.

    Args:
        year (int | Unset):
        month (int | Unset):
        employee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MonthlyLeaveBalanceDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
year=year,
month=month,
employee_id=employee_id,

    )).parsed
