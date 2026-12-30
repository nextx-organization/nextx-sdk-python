from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    scope: str | Unset = 'all',
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["scope"] = scope

    json_occurrence_start: str | Unset = UNSET
    if not isinstance(occurrence_start, Unset):
        json_occurrence_start = occurrence_start.isoformat()
    params["occurrenceStart"] = json_occurrence_start


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/office/events/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ProblemDetails | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ProblemDetails]:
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
    scope: str | Unset = 'all',
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Response[Any | ProblemDetails]:
    """ Huỷ sự kiện, trả phòng và báo người dự. Với lịch lặp, chọn phạm vi bằng scope.

    Args:
        id (UUID):
        scope (str | Unset):  Default: 'all'.
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
scope=scope,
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
    scope: str | Unset = 'all',
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Any | ProblemDetails | None:
    """ Huỷ sự kiện, trả phòng và báo người dự. Với lịch lặp, chọn phạm vi bằng scope.

    Args:
        id (UUID):
        scope (str | Unset):  Default: 'all'.
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
scope=scope,
occurrence_start=occurrence_start,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    scope: str | Unset = 'all',
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Response[Any | ProblemDetails]:
    """ Huỷ sự kiện, trả phòng và báo người dự. Với lịch lặp, chọn phạm vi bằng scope.

    Args:
        id (UUID):
        scope (str | Unset):  Default: 'all'.
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
scope=scope,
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
    scope: str | Unset = 'all',
    occurrence_start: datetime.datetime | Unset = UNSET,

) -> Any | ProblemDetails | None:
    """ Huỷ sự kiện, trả phòng và báo người dự. Với lịch lặp, chọn phạm vi bằng scope.

    Args:
        id (UUID):
        scope (str | Unset):  Default: 'all'.
        occurrence_start (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
scope=scope,
occurrence_start=occurrence_start,

    )).parsed
