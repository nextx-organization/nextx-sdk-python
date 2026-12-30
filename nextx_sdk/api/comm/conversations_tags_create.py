from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.assign_tag_request import AssignTagRequest
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    conversation_id: UUID,
    *,
    body: AssignTagRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/comm/conversations/{conversation_id}/tags".format(conversation_id=quote(str(conversation_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ProblemDetails | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssignTagRequest | Unset = UNSET,

) -> Response[Any | ProblemDetails]:
    """ Gắn một nhãn có sẵn vào hội thoại. Mỗi nhãn chỉ gắn được một lần.

    Args:
        conversation_id (UUID):
        body (AssignTagRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
     """


    kwargs = _get_kwargs(
        conversation_id=conversation_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssignTagRequest | Unset = UNSET,

) -> Any | ProblemDetails | None:
    """ Gắn một nhãn có sẵn vào hội thoại. Mỗi nhãn chỉ gắn được một lần.

    Args:
        conversation_id (UUID):
        body (AssignTagRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
     """


    return sync_detailed(
        conversation_id=conversation_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssignTagRequest | Unset = UNSET,

) -> Response[Any | ProblemDetails]:
    """ Gắn một nhãn có sẵn vào hội thoại. Mỗi nhãn chỉ gắn được một lần.

    Args:
        conversation_id (UUID):
        body (AssignTagRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
     """


    kwargs = _get_kwargs(
        conversation_id=conversation_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssignTagRequest | Unset = UNSET,

) -> Any | ProblemDetails | None:
    """ Gắn một nhãn có sẵn vào hội thoại. Mỗi nhãn chỉ gắn được một lần.

    Args:
        conversation_id (UUID):
        body (AssignTagRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
     """


    return (await asyncio_detailed(
        conversation_id=conversation_id,
client=client,
body=body,

    )).parsed
