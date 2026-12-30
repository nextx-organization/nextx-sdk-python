from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.revenue_by_service_report_dto import RevenueByServiceReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,
    service_code: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["groupBy"] = group_by

    params["allBranches"] = all_branches

    params["serviceCode"] = service_code


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/reports/revenue-by-service",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | RevenueByServiceReportDto | None:
    if response.status_code == 200:
        response_200 = RevenueByServiceReportDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | RevenueByServiceReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,
    service_code: str | Unset = UNSET,

) -> Response[ProblemDetails | RevenueByServiceReportDto]:
    """ Doanh thu và lượt vào tập theo từng loại dịch vụ.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.
        service_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RevenueByServiceReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
branch_id=branch_id,
group_by=group_by,
all_branches=all_branches,
service_code=service_code,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,
    service_code: str | Unset = UNSET,

) -> ProblemDetails | RevenueByServiceReportDto | None:
    """ Doanh thu và lượt vào tập theo từng loại dịch vụ.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.
        service_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RevenueByServiceReportDto
     """


    return sync_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
branch_id=branch_id,
group_by=group_by,
all_branches=all_branches,
service_code=service_code,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,
    service_code: str | Unset = UNSET,

) -> Response[ProblemDetails | RevenueByServiceReportDto]:
    """ Doanh thu và lượt vào tập theo từng loại dịch vụ.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.
        service_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RevenueByServiceReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
branch_id=branch_id,
group_by=group_by,
all_branches=all_branches,
service_code=service_code,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,
    service_code: str | Unset = UNSET,

) -> ProblemDetails | RevenueByServiceReportDto | None:
    """ Doanh thu và lượt vào tập theo từng loại dịch vụ.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.
        service_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RevenueByServiceReportDto
     """


    return (await asyncio_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
branch_id=branch_id,
group_by=group_by,
all_branches=all_branches,
service_code=service_code,

    )).parsed
