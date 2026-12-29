from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.queue_report_dto import QueueReportDto
from ...models.report_job_dto import ReportJobDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    queue_id: UUID | Unset = UNSET,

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

    json_queue_id: str | Unset = UNSET
    if not isinstance(queue_id, Unset):
        json_queue_id = str(queue_id)
    params["queueId"] = json_queue_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/call/reports/queues",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | QueueReportDto | ReportJobDto | None:
    if response.status_code == 200:
        response_200 = QueueReportDto.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = ReportJobDto.from_dict(response.json())



        return response_202

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | QueueReportDto | ReportJobDto]:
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
    queue_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | QueueReportDto | ReportJobDto]:
    """ Hiệu suất các hàng chờ trong một khoảng thời gian.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        queue_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | QueueReportDto | ReportJobDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
queue_id=queue_id,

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
    queue_id: UUID | Unset = UNSET,

) -> ProblemDetails | QueueReportDto | ReportJobDto | None:
    """ Hiệu suất các hàng chờ trong một khoảng thời gian.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        queue_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | QueueReportDto | ReportJobDto
     """


    return sync_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
queue_id=queue_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    queue_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | QueueReportDto | ReportJobDto]:
    """ Hiệu suất các hàng chờ trong một khoảng thời gian.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        queue_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | QueueReportDto | ReportJobDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
queue_id=queue_id,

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
    queue_id: UUID | Unset = UNSET,

) -> ProblemDetails | QueueReportDto | ReportJobDto | None:
    """ Hiệu suất các hàng chờ trong một khoảng thời gian.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        queue_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | QueueReportDto | ReportJobDto
     """


    return (await asyncio_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
queue_id=queue_id,

    )).parsed
