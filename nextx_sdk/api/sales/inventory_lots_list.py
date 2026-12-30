from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_lot_tracking_dto import PagedResultOfLotTrackingDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    product_id: UUID | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    sellable_only: bool | Unset = False,
    variant_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_expiring_before: str | Unset = UNSET
    if not isinstance(expiring_before, Unset):
        json_expiring_before = expiring_before.isoformat()
    params["expiringBefore"] = json_expiring_before

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["sellableOnly"] = sellable_only

    json_variant_id: str | Unset = UNSET
    if not isinstance(variant_id, Unset):
        json_variant_id = str(variant_id)
    params["variantId"] = json_variant_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/inventory/lots",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfLotTrackingDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfLotTrackingDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfLotTrackingDto]:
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
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    sellable_only: bool | Unset = False,
    variant_id: UUID | Unset = UNSET,

) -> Response[PagedResultOfLotTrackingDto]:
    """ Danh sách lô hàng, lô sắp hết hạn đứng trước.

    Args:
        product_id (UUID | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        sellable_only (bool | Unset):  Default: False.
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLotTrackingDto]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
sellable_only=sellable_only,
variant_id=variant_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    sellable_only: bool | Unset = False,
    variant_id: UUID | Unset = UNSET,

) -> PagedResultOfLotTrackingDto | None:
    """ Danh sách lô hàng, lô sắp hết hạn đứng trước.

    Args:
        product_id (UUID | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        sellable_only (bool | Unset):  Default: False.
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLotTrackingDto
     """


    return sync_detailed(
        client=client,
product_id=product_id,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
sellable_only=sellable_only,
variant_id=variant_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    sellable_only: bool | Unset = False,
    variant_id: UUID | Unset = UNSET,

) -> Response[PagedResultOfLotTrackingDto]:
    """ Danh sách lô hàng, lô sắp hết hạn đứng trước.

    Args:
        product_id (UUID | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        sellable_only (bool | Unset):  Default: False.
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLotTrackingDto]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
sellable_only=sellable_only,
variant_id=variant_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    product_id: UUID | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    sellable_only: bool | Unset = False,
    variant_id: UUID | Unset = UNSET,

) -> PagedResultOfLotTrackingDto | None:
    """ Danh sách lô hàng, lô sắp hết hạn đứng trước.

    Args:
        product_id (UUID | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        sellable_only (bool | Unset):  Default: False.
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLotTrackingDto
     """


    return (await asyncio_detailed(
        client=client,
product_id=product_id,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
sellable_only=sellable_only,
variant_id=variant_id,

    )).parsed
