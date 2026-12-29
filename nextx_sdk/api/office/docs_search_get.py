from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.doc_node_dto import DocNodeDto
from ...models.docs_search_get_node_type import check_docs_search_get_node_type
from ...models.docs_search_get_node_type import DocsSearchGetNodeType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str,
    node_type: DocsSearchGetNodeType | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    json_node_type: str | Unset = UNSET
    if not isinstance(node_type, Unset):
        json_node_type = node_type

    params["nodeType"] = json_node_type

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/docs/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[DocNodeDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = DocNodeDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[DocNodeDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    node_type: DocsSearchGetNodeType | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[list[DocNodeDto]]:
    """ Tìm tài liệu theo tên trong phần người gọi được xem.

    Args:
        q (str):
        node_type (DocsSearchGetNodeType | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[DocNodeDto]]
     """


    kwargs = _get_kwargs(
        q=q,
node_type=node_type,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    node_type: DocsSearchGetNodeType | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> list[DocNodeDto] | None:
    """ Tìm tài liệu theo tên trong phần người gọi được xem.

    Args:
        q (str):
        node_type (DocsSearchGetNodeType | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[DocNodeDto]
     """


    return sync_detailed(
        client=client,
q=q,
node_type=node_type,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    node_type: DocsSearchGetNodeType | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[list[DocNodeDto]]:
    """ Tìm tài liệu theo tên trong phần người gọi được xem.

    Args:
        q (str):
        node_type (DocsSearchGetNodeType | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[DocNodeDto]]
     """


    kwargs = _get_kwargs(
        q=q,
node_type=node_type,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    node_type: DocsSearchGetNodeType | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> list[DocNodeDto] | None:
    """ Tìm tài liệu theo tên trong phần người gọi được xem.

    Args:
        q (str):
        node_type (DocsSearchGetNodeType | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[DocNodeDto]
     """


    return (await asyncio_detailed(
        client=client,
q=q,
node_type=node_type,
limit=limit,

    )).parsed
