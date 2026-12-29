from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.service_frequency_report_dto import ServiceFrequencyReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    service_code: str | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,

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

    params["serviceCode"] = service_code

    params["groupBy"] = group_by

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/reports/service-frequency",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | ServiceFrequencyReportDto | None:
    if response.status_code == 200:
        response_200 = ServiceFrequencyReportDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | ServiceFrequencyReportDto]:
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
    service_code: str | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,

) -> Response[ProblemDetails | ServiceFrequencyReportDto]:
    """ Mức độ sử dụng từng loại dịch vụ, tính theo lượt vào tập.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        service_code (str | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ServiceFrequencyReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
branch_id=branch_id,
service_code=service_code,
group_by=group_by,
all_branches=all_branches,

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
    service_code: str | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,

) -> ProblemDetails | ServiceFrequencyReportDto | None:
    """ Mức độ sử dụng từng loại dịch vụ, tính theo lượt vào tập.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        service_code (str | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ServiceFrequencyReportDto
     """


    return sync_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
branch_id=branch_id,
service_code=service_code,
group_by=group_by,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    service_code: str | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,

) -> Response[ProblemDetails | ServiceFrequencyReportDto]:
    """ Mức độ sử dụng từng loại dịch vụ, tính theo lượt vào tập.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        service_code (str | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ServiceFrequencyReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
branch_id=branch_id,
service_code=service_code,
group_by=group_by,
all_branches=all_branches,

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
    service_code: str | Unset = UNSET,
    group_by: str | Unset = 'service',
    all_branches: bool | Unset = False,

) -> ProblemDetails | ServiceFrequencyReportDto | None:
    """ Mức độ sử dụng từng loại dịch vụ, tính theo lượt vào tập.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        service_code (str | Unset):
        group_by (str | Unset):  Default: 'service'.
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ServiceFrequencyReportDto
     """


    return (await asyncio_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
branch_id=branch_id,
service_code=service_code,
group_by=group_by,
all_branches=all_branches,

    )).parsed
