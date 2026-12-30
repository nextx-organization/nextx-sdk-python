from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.tool_dto_paged_result import ToolDtoPagedResult
from ...models.tools_list_condition import check_tools_list_condition
from ...models.tools_list_condition import ToolsListCondition
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    condition: ToolsListCondition | Unset = UNSET,
    type_: str | Unset = UNSET,
    needs_attention: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    json_condition: str | Unset = UNSET
    if not isinstance(condition, Unset):
        json_condition = condition

    params["condition"] = json_condition

    params["type"] = type_

    params["needsAttention"] = needs_attention

    params["includeRetired"] = include_retired

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/tools",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ToolDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = ToolDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ToolDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    condition: ToolsListCondition | Unset = UNSET,
    type_: str | Unset = UNSET,
    needs_attention: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[ToolDtoPagedResult]:
    """ Danh sách khuôn, dao và đồ gá: số lượng, vị trí và tuổi thọ còn lại.

    Args:
        search (str | Unset):
        condition (ToolsListCondition | Unset):
        type_ (str | Unset):
        needs_attention (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ToolDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
condition=condition,
type_=type_,
needs_attention=needs_attention,
include_retired=include_retired,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    condition: ToolsListCondition | Unset = UNSET,
    type_: str | Unset = UNSET,
    needs_attention: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> ToolDtoPagedResult | None:
    """ Danh sách khuôn, dao và đồ gá: số lượng, vị trí và tuổi thọ còn lại.

    Args:
        search (str | Unset):
        condition (ToolsListCondition | Unset):
        type_ (str | Unset):
        needs_attention (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ToolDtoPagedResult
     """


    return sync_detailed(
        client=client,
search=search,
condition=condition,
type_=type_,
needs_attention=needs_attention,
include_retired=include_retired,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    condition: ToolsListCondition | Unset = UNSET,
    type_: str | Unset = UNSET,
    needs_attention: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[ToolDtoPagedResult]:
    """ Danh sách khuôn, dao và đồ gá: số lượng, vị trí và tuổi thọ còn lại.

    Args:
        search (str | Unset):
        condition (ToolsListCondition | Unset):
        type_ (str | Unset):
        needs_attention (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ToolDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
condition=condition,
type_=type_,
needs_attention=needs_attention,
include_retired=include_retired,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    condition: ToolsListCondition | Unset = UNSET,
    type_: str | Unset = UNSET,
    needs_attention: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> ToolDtoPagedResult | None:
    """ Danh sách khuôn, dao và đồ gá: số lượng, vị trí và tuổi thọ còn lại.

    Args:
        search (str | Unset):
        condition (ToolsListCondition | Unset):
        type_ (str | Unset):
        needs_attention (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ToolDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
condition=condition,
type_=type_,
needs_attention=needs_attention,
include_retired=include_retired,
page=page,
page_size=page_size,

    )).parsed
