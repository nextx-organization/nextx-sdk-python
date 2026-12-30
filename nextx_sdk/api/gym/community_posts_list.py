from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_community_moderation_post_dto import PagedResultOfCommunityModerationPostDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    author_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    json_author_id: str | Unset = UNSET
    if not isinstance(author_id, Unset):
        json_author_id = str(author_id)
    params["authorId"] = json_author_id

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/community/posts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfCommunityModerationPostDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfCommunityModerationPostDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfCommunityModerationPostDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    author_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfCommunityModerationPostDto]:
    """ Danh sách bài đăng của hội viên trong cộng đồng.

    Args:
        status (str | Unset):
        author_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCommunityModerationPostDto]
     """


    kwargs = _get_kwargs(
        status=status,
author_id=author_id,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    author_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfCommunityModerationPostDto | None:
    """ Danh sách bài đăng của hội viên trong cộng đồng.

    Args:
        status (str | Unset):
        author_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCommunityModerationPostDto
     """


    return sync_detailed(
        client=client,
status=status,
author_id=author_id,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    author_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfCommunityModerationPostDto]:
    """ Danh sách bài đăng của hội viên trong cộng đồng.

    Args:
        status (str | Unset):
        author_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCommunityModerationPostDto]
     """


    kwargs = _get_kwargs(
        status=status,
author_id=author_id,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    author_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfCommunityModerationPostDto | None:
    """ Danh sách bài đăng của hội viên trong cộng đồng.

    Args:
        status (str | Unset):
        author_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCommunityModerationPostDto
     """


    return (await asyncio_detailed(
        client=client,
status=status,
author_id=author_id,
page_number=page_number,
page_size=page_size,

    )).parsed
