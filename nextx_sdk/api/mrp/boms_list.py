from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bom_summary_dto_paged_result import BomSummaryDtoPagedResult
from ...models.boms_list_status import BomsListStatus
from ...models.boms_list_status import check_boms_list_status
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    product_id: UUID | Unset = UNSET,
    status: BomsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    is_recipe: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size

    params["isRecipe"] = is_recipe


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/boms",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BomSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = BomSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BomSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    status: BomsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    is_recipe: bool | Unset = UNSET,

) -> Response[BomSummaryDtoPagedResult]:
    """ Danh sách định mức sản xuất, lọc theo sản phẩm và trạng thái.

    Args:
        product_id (UUID | Unset):
        status (BomsListStatus | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_recipe (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BomSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
status=status,
search=search,
page=page,
page_size=page_size,
is_recipe=is_recipe,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    status: BomsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    is_recipe: bool | Unset = UNSET,

) -> BomSummaryDtoPagedResult | None:
    """ Danh sách định mức sản xuất, lọc theo sản phẩm và trạng thái.

    Args:
        product_id (UUID | Unset):
        status (BomsListStatus | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_recipe (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BomSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
product_id=product_id,
status=status,
search=search,
page=page,
page_size=page_size,
is_recipe=is_recipe,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    status: BomsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    is_recipe: bool | Unset = UNSET,

) -> Response[BomSummaryDtoPagedResult]:
    """ Danh sách định mức sản xuất, lọc theo sản phẩm và trạng thái.

    Args:
        product_id (UUID | Unset):
        status (BomsListStatus | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_recipe (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BomSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
status=status,
search=search,
page=page,
page_size=page_size,
is_recipe=is_recipe,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    status: BomsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    is_recipe: bool | Unset = UNSET,

) -> BomSummaryDtoPagedResult | None:
    """ Danh sách định mức sản xuất, lọc theo sản phẩm và trạng thái.

    Args:
        product_id (UUID | Unset):
        status (BomsListStatus | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_recipe (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BomSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
product_id=product_id,
status=status,
search=search,
page=page,
page_size=page_size,
is_recipe=is_recipe,

    )).parsed
