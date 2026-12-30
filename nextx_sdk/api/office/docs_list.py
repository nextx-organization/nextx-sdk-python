from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.doc_node_page_dto import DocNodePageDto
from ...models.docs_list_node_type import check_docs_list_node_type
from ...models.docs_list_node_type import DocsListNodeType
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    parent_id: UUID | Unset = UNSET,
    node_type: DocsListNodeType | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_parent_id: str | Unset = UNSET
    if not isinstance(parent_id, Unset):
        json_parent_id = str(parent_id)
    params["parentId"] = json_parent_id

    json_node_type: str | Unset = UNSET
    if not isinstance(node_type, Unset):
        json_node_type = node_type

    params["nodeType"] = json_node_type

    params["cursor"] = cursor

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/docs",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DocNodePageDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = DocNodePageDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DocNodePageDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    parent_id: UUID | Unset = UNSET,
    node_type: DocsListNodeType | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[DocNodePageDto | ProblemDetails]:
    """ Tài liệu trong một thư mục, phân trang bằng cursor. Bỏ trống parentId để lấy các không gian ở gốc.

    Args:
        parent_id (UUID | Unset):
        node_type (DocsListNodeType | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocNodePageDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        parent_id=parent_id,
node_type=node_type,
cursor=cursor,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    parent_id: UUID | Unset = UNSET,
    node_type: DocsListNodeType | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> DocNodePageDto | ProblemDetails | None:
    """ Tài liệu trong một thư mục, phân trang bằng cursor. Bỏ trống parentId để lấy các không gian ở gốc.

    Args:
        parent_id (UUID | Unset):
        node_type (DocsListNodeType | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocNodePageDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
parent_id=parent_id,
node_type=node_type,
cursor=cursor,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    parent_id: UUID | Unset = UNSET,
    node_type: DocsListNodeType | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> Response[DocNodePageDto | ProblemDetails]:
    """ Tài liệu trong một thư mục, phân trang bằng cursor. Bỏ trống parentId để lấy các không gian ở gốc.

    Args:
        parent_id (UUID | Unset):
        node_type (DocsListNodeType | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocNodePageDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        parent_id=parent_id,
node_type=node_type,
cursor=cursor,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    parent_id: UUID | Unset = UNSET,
    node_type: DocsListNodeType | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,

) -> DocNodePageDto | ProblemDetails | None:
    """ Tài liệu trong một thư mục, phân trang bằng cursor. Bỏ trống parentId để lấy các không gian ở gốc.

    Args:
        parent_id (UUID | Unset):
        node_type (DocsListNodeType | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocNodePageDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
parent_id=parent_id,
node_type=node_type,
cursor=cursor,
limit=limit,

    )).parsed
