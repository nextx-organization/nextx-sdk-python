from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.taggable_conversation_page_dto import TaggableConversationPageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    tag_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    json_tag_id: str | Unset = UNSET
    if not isinstance(tag_id, Unset):
        json_tag_id = str(tag_id)
    params["tagId"] = json_tag_id

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/tags/conversations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TaggableConversationPageDto | None:
    if response.status_code == 200:
        response_200 = TaggableConversationPageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TaggableConversationPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    tag_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[TaggableConversationPageDto]:
    """ Danh sách hội thoại kèm nhãn đang gắn, lọc theo nhãn hoặc tên khách.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        tag_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TaggableConversationPageDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
tag_id=tag_id,
search=search,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    tag_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> TaggableConversationPageDto | None:
    """ Danh sách hội thoại kèm nhãn đang gắn, lọc theo nhãn hoặc tên khách.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        tag_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TaggableConversationPageDto
     """


    return sync_detailed(
        client=client,
page=page,
page_size=page_size,
tag_id=tag_id,
search=search,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    tag_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[TaggableConversationPageDto]:
    """ Danh sách hội thoại kèm nhãn đang gắn, lọc theo nhãn hoặc tên khách.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        tag_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TaggableConversationPageDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
tag_id=tag_id,
search=search,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    tag_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> TaggableConversationPageDto | None:
    """ Danh sách hội thoại kèm nhãn đang gắn, lọc theo nhãn hoặc tên khách.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        tag_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TaggableConversationPageDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_size=page_size,
tag_id=tag_id,
search=search,

    )).parsed
