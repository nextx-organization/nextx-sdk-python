from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.held_stock_dto_paged_result import HeldStockDtoPagedResult
from ...models.quality_stock_get_state_item import check_quality_stock_get_state_item
from ...models.quality_stock_get_state_item import QualityStockGetStateItem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    state: list[QualityStockGetStateItem] | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_state: list[str] | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = []
        for state_item_data in state:
            state_item: str = state_item_data
            json_state.append(state_item)


    params["state"] = json_state

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/quality/stock",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> HeldStockDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = HeldStockDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[HeldStockDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: list[QualityStockGetStateItem] | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[HeldStockDtoPagedResult]:
    """ Hàng đang chờ kiểm hoặc bị khoá.

    Args:
        state (list[QualityStockGetStateItem] | Unset):
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HeldStockDtoPagedResult]
     """


    kwargs = _get_kwargs(
        state=state,
branch_id=branch_id,
product_id=product_id,
search=search,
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
    state: list[QualityStockGetStateItem] | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> HeldStockDtoPagedResult | None:
    """ Hàng đang chờ kiểm hoặc bị khoá.

    Args:
        state (list[QualityStockGetStateItem] | Unset):
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HeldStockDtoPagedResult
     """


    return sync_detailed(
        client=client,
state=state,
branch_id=branch_id,
product_id=product_id,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    state: list[QualityStockGetStateItem] | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[HeldStockDtoPagedResult]:
    """ Hàng đang chờ kiểm hoặc bị khoá.

    Args:
        state (list[QualityStockGetStateItem] | Unset):
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HeldStockDtoPagedResult]
     """


    kwargs = _get_kwargs(
        state=state,
branch_id=branch_id,
product_id=product_id,
search=search,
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
    state: list[QualityStockGetStateItem] | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> HeldStockDtoPagedResult | None:
    """ Hàng đang chờ kiểm hoặc bị khoá.

    Args:
        state (list[QualityStockGetStateItem] | Unset):
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HeldStockDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
state=state,
branch_id=branch_id,
product_id=product_id,
search=search,
page=page,
page_size=page_size,

    )).parsed
