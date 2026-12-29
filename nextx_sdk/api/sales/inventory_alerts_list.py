from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_stock_alert_item_dto import PagedResultOfStockAlertItemDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    category_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["status"] = status

    params["search"] = search

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    params["page"] = page

    params["pageSize"] = page_size

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/inventory/alerts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfStockAlertItemDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfStockAlertItemDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfStockAlertItemDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    category_id: UUID | Unset = UNSET,

) -> Response[PagedResultOfStockAlertItemDto]:
    """ Sản phẩm có tồn dưới mức tối thiểu, trên mức tối đa hoặc đã hết hàng.

    Args:
        branch_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfStockAlertItemDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
status=status,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
category_id=category_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    category_id: UUID | Unset = UNSET,

) -> PagedResultOfStockAlertItemDto | None:
    """ Sản phẩm có tồn dưới mức tối thiểu, trên mức tối đa hoặc đã hết hàng.

    Args:
        branch_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfStockAlertItemDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
status=status,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
category_id=category_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    category_id: UUID | Unset = UNSET,

) -> Response[PagedResultOfStockAlertItemDto]:
    """ Sản phẩm có tồn dưới mức tối thiểu, trên mức tối đa hoặc đã hết hàng.

    Args:
        branch_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfStockAlertItemDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
status=status,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
category_id=category_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    category_id: UUID | Unset = UNSET,

) -> PagedResultOfStockAlertItemDto | None:
    """ Sản phẩm có tồn dưới mức tối thiểu, trên mức tối đa hoặc đã hết hàng.

    Args:
        branch_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfStockAlertItemDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
status=status,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
category_id=category_id,

    )).parsed
