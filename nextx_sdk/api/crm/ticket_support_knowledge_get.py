from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.knowledge_article_dto import KnowledgeArticleDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    keyword: str | Unset = UNSET,
    published_only: bool | Unset = True,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["keyword"] = keyword

    params["publishedOnly"] = published_only


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/ticket-support/knowledge",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[KnowledgeArticleDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = KnowledgeArticleDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[KnowledgeArticleDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    keyword: str | Unset = UNSET,
    published_only: bool | Unset = True,

) -> Response[list[KnowledgeArticleDto]]:
    """ Tra bài hướng dẫn dùng khi hỗ trợ khách.

    Args:
        keyword (str | Unset):
        published_only (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[KnowledgeArticleDto]]
     """


    kwargs = _get_kwargs(
        keyword=keyword,
published_only=published_only,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    keyword: str | Unset = UNSET,
    published_only: bool | Unset = True,

) -> list[KnowledgeArticleDto] | None:
    """ Tra bài hướng dẫn dùng khi hỗ trợ khách.

    Args:
        keyword (str | Unset):
        published_only (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[KnowledgeArticleDto]
     """


    return sync_detailed(
        client=client,
keyword=keyword,
published_only=published_only,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    keyword: str | Unset = UNSET,
    published_only: bool | Unset = True,

) -> Response[list[KnowledgeArticleDto]]:
    """ Tra bài hướng dẫn dùng khi hỗ trợ khách.

    Args:
        keyword (str | Unset):
        published_only (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[KnowledgeArticleDto]]
     """


    kwargs = _get_kwargs(
        keyword=keyword,
published_only=published_only,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    keyword: str | Unset = UNSET,
    published_only: bool | Unset = True,

) -> list[KnowledgeArticleDto] | None:
    """ Tra bài hướng dẫn dùng khi hỗ trợ khách.

    Args:
        keyword (str | Unset):
        published_only (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[KnowledgeArticleDto]
     """


    return (await asyncio_detailed(
        client=client,
keyword=keyword,
published_only=published_only,

    )).parsed
