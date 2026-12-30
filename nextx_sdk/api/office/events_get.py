from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.event_dto import EventDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_occurrence_start: str | Unset = UNSET
    if not isinstance(occurrence_start, Unset):
        json_occurrence_start = occurrence_start.isoformat()
    params["occurrenceStart"] = json_occurrence_start


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/events/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> EventDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = EventDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[EventDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Response[EventDto | ProblemDetails]:
    """ Chi tiết sự kiện, kèm người dự và phòng. Với lịch lặp, gửi occurrenceStart để lấy đúng một lần.

    Args:
        id (UUID):
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EventDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
occurrence_start=occurrence_start,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> EventDto | ProblemDetails | None:
    """ Chi tiết sự kiện, kèm người dự và phòng. Với lịch lặp, gửi occurrenceStart để lấy đúng một lần.

    Args:
        id (UUID):
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EventDto | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
occurrence_start=occurrence_start,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Response[EventDto | ProblemDetails]:
    """ Chi tiết sự kiện, kèm người dự và phòng. Với lịch lặp, gửi occurrenceStart để lấy đúng một lần.

    Args:
        id (UUID):
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EventDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
occurrence_start=occurrence_start,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> EventDto | ProblemDetails | None:
    """ Chi tiết sự kiện, kèm người dự và phòng. Với lịch lặp, gửi occurrenceStart để lấy đúng một lần.

    Args:
        id (UUID):
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EventDto | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
occurrence_start=occurrence_start,

    )).parsed
