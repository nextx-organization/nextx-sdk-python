from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.report_export_status_dto import ReportExportStatusDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    job_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/reports/export/{job_id}".format(job_id=quote(str(job_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | ReportExportStatusDto | None:
    if response.status_code == 200:
        response_200 = ReportExportStatusDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | ReportExportStatusDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    job_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | ReportExportStatusDto]:
    """ Kiểm tra trạng thái export và lấy download URL

     Poll job. Khi status = COMPLETED trả về presigned GET URL (TTL 1h). URL không lưu DB. Authorize theo
    chủ job (creator) HOẶC sales.reports.export; luôn kiểm workspace.

    Args:
        job_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ReportExportStatusDto]
     """


    kwargs = _get_kwargs(
        job_id=job_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    job_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | ReportExportStatusDto | None:
    """ Kiểm tra trạng thái export và lấy download URL

     Poll job. Khi status = COMPLETED trả về presigned GET URL (TTL 1h). URL không lưu DB. Authorize theo
    chủ job (creator) HOẶC sales.reports.export; luôn kiểm workspace.

    Args:
        job_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ReportExportStatusDto
     """


    return sync_detailed(
        job_id=job_id,
client=client,

    ).parsed

async def asyncio_detailed(
    job_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | ReportExportStatusDto]:
    """ Kiểm tra trạng thái export và lấy download URL

     Poll job. Khi status = COMPLETED trả về presigned GET URL (TTL 1h). URL không lưu DB. Authorize theo
    chủ job (creator) HOẶC sales.reports.export; luôn kiểm workspace.

    Args:
        job_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ReportExportStatusDto]
     """


    kwargs = _get_kwargs(
        job_id=job_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    job_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | ReportExportStatusDto | None:
    """ Kiểm tra trạng thái export và lấy download URL

     Poll job. Khi status = COMPLETED trả về presigned GET URL (TTL 1h). URL không lưu DB. Authorize theo
    chủ job (creator) HOẶC sales.reports.export; luôn kiểm workspace.

    Args:
        job_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ReportExportStatusDto
     """


    return (await asyncio_detailed(
        job_id=job_id,
client=client,

    )).parsed
