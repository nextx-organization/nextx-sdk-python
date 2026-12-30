from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.conversation_attachment_dto import ConversationAttachmentDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    type_: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["type"] = type_

    params["limit"] = limit

    params["offset"] = offset


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/conversations/{id}/attachments".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[ConversationAttachmentDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = ConversationAttachmentDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[ConversationAttachmentDto]]:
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
    type_: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,

) -> Response[ProblemDetails | list[ConversationAttachmentDto]]:
    """ Ảnh, video và tệp trong hội thoại, mới nhất trước. type=media hoặc file; bỏ trống thì trả tất cả.

    Args:
        id (UUID):
        type_ (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[ConversationAttachmentDto]]
     """


    kwargs = _get_kwargs(
        id=id,
type_=type_,
limit=limit,
offset=offset,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,

) -> ProblemDetails | list[ConversationAttachmentDto] | None:
    """ Ảnh, video và tệp trong hội thoại, mới nhất trước. type=media hoặc file; bỏ trống thì trả tất cả.

    Args:
        id (UUID):
        type_ (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[ConversationAttachmentDto]
     """


    return sync_detailed(
        id=id,
client=client,
type_=type_,
limit=limit,
offset=offset,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,

) -> Response[ProblemDetails | list[ConversationAttachmentDto]]:
    """ Ảnh, video và tệp trong hội thoại, mới nhất trước. type=media hoặc file; bỏ trống thì trả tất cả.

    Args:
        id (UUID):
        type_ (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[ConversationAttachmentDto]]
     """


    kwargs = _get_kwargs(
        id=id,
type_=type_,
limit=limit,
offset=offset,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,

) -> ProblemDetails | list[ConversationAttachmentDto] | None:
    """ Ảnh, video và tệp trong hội thoại, mới nhất trước. type=media hoặc file; bỏ trống thì trả tất cả.

    Args:
        id (UUID):
        type_ (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[ConversationAttachmentDto]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
type_=type_,
limit=limit,
offset=offset,

    )).parsed
