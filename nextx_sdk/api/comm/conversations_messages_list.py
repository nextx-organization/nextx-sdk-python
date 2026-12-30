from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cursor_result_of_message_dto import CursorResultOfMessageDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    before_id: UUID | Unset = UNSET,
    limit: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_before_id: str | Unset = UNSET
    if not isinstance(before_id, Unset):
        json_before_id = str(before_id)
    params["beforeId"] = json_before_id

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/conversations/{id}/messages".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CursorResultOfMessageDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = CursorResultOfMessageDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CursorResultOfMessageDto | ProblemDetails]:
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
    before_id: UUID | Unset = UNSET,
    limit: int | Unset = 20,

) -> Response[CursorResultOfMessageDto | ProblemDetails]:
    """ Các tin cũ hơn tin beforeId, xếp theo thời gian tăng dần.

    Args:
        id (UUID):
        before_id (UUID | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CursorResultOfMessageDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
before_id=before_id,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before_id: UUID | Unset = UNSET,
    limit: int | Unset = 20,

) -> CursorResultOfMessageDto | ProblemDetails | None:
    """ Các tin cũ hơn tin beforeId, xếp theo thời gian tăng dần.

    Args:
        id (UUID):
        before_id (UUID | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CursorResultOfMessageDto | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
before_id=before_id,
limit=limit,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before_id: UUID | Unset = UNSET,
    limit: int | Unset = 20,

) -> Response[CursorResultOfMessageDto | ProblemDetails]:
    """ Các tin cũ hơn tin beforeId, xếp theo thời gian tăng dần.

    Args:
        id (UUID):
        before_id (UUID | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CursorResultOfMessageDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
before_id=before_id,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    before_id: UUID | Unset = UNSET,
    limit: int | Unset = 20,

) -> CursorResultOfMessageDto | ProblemDetails | None:
    """ Các tin cũ hơn tin beforeId, xếp theo thời gian tăng dần.

    Args:
        id (UUID):
        before_id (UUID | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CursorResultOfMessageDto | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
before_id=before_id,
limit=limit,

    )).parsed
