from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.occupancy_report_dto import OccupancyReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    branch_id: UUID,
    from_: datetime.date,
    to: datetime.date,
    by: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["by"] = by


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/hotel/stay/reports/occupancy",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> OccupancyReportDto | None:
    if response.status_code == 200:
        response_200 = OccupancyReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[OccupancyReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    from_: datetime.date,
    to: datetime.date,
    by: str | Unset = UNSET,

) -> Response[OccupancyReportDto]:
    """ Công suất phòng theo loại phòng, theo ngày hoặc theo thứ.

    Args:
        branch_id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OccupancyReportDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_=from_,
to=to,
by=by,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    from_: datetime.date,
    to: datetime.date,
    by: str | Unset = UNSET,

) -> OccupancyReportDto | None:
    """ Công suất phòng theo loại phòng, theo ngày hoặc theo thứ.

    Args:
        branch_id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OccupancyReportDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
from_=from_,
to=to,
by=by,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    from_: datetime.date,
    to: datetime.date,
    by: str | Unset = UNSET,

) -> Response[OccupancyReportDto]:
    """ Công suất phòng theo loại phòng, theo ngày hoặc theo thứ.

    Args:
        branch_id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OccupancyReportDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_=from_,
to=to,
by=by,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    from_: datetime.date,
    to: datetime.date,
    by: str | Unset = UNSET,

) -> OccupancyReportDto | None:
    """ Công suất phòng theo loại phòng, theo ngày hoặc theo thứ.

    Args:
        branch_id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OccupancyReportDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
from_=from_,
to=to,
by=by,

    )).parsed
