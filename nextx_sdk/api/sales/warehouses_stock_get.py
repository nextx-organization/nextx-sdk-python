from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.warehouse_stock_row import WarehouseStockRow
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    warehouse_id: UUID | Unset = UNSET,
    sku_id: UUID | Unset = UNSET,
    take: int | Unset = 500,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_warehouse_id: str | Unset = UNSET
    if not isinstance(warehouse_id, Unset):
        json_warehouse_id = str(warehouse_id)
    params["warehouseId"] = json_warehouse_id

    json_sku_id: str | Unset = UNSET
    if not isinstance(sku_id, Unset):
        json_sku_id = str(sku_id)
    params["skuId"] = json_sku_id

    params["take"] = take


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/warehouses/stock",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[WarehouseStockRow] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = WarehouseStockRow.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[WarehouseStockRow]]:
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
    warehouse_id: UUID | Unset = UNSET,
    sku_id: UUID | Unset = UNSET,
    take: int | Unset = 500,

) -> Response[list[WarehouseStockRow]]:
    """ Số lượng tồn của từng biến thể ở từng kho.

    Args:
        branch_id (UUID | Unset):
        warehouse_id (UUID | Unset):
        sku_id (UUID | Unset):
        take (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WarehouseStockRow]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
warehouse_id=warehouse_id,
sku_id=sku_id,
take=take,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    warehouse_id: UUID | Unset = UNSET,
    sku_id: UUID | Unset = UNSET,
    take: int | Unset = 500,

) -> list[WarehouseStockRow] | None:
    """ Số lượng tồn của từng biến thể ở từng kho.

    Args:
        branch_id (UUID | Unset):
        warehouse_id (UUID | Unset):
        sku_id (UUID | Unset):
        take (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WarehouseStockRow]
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
warehouse_id=warehouse_id,
sku_id=sku_id,
take=take,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    warehouse_id: UUID | Unset = UNSET,
    sku_id: UUID | Unset = UNSET,
    take: int | Unset = 500,

) -> Response[list[WarehouseStockRow]]:
    """ Số lượng tồn của từng biến thể ở từng kho.

    Args:
        branch_id (UUID | Unset):
        warehouse_id (UUID | Unset):
        sku_id (UUID | Unset):
        take (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WarehouseStockRow]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
warehouse_id=warehouse_id,
sku_id=sku_id,
take=take,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    warehouse_id: UUID | Unset = UNSET,
    sku_id: UUID | Unset = UNSET,
    take: int | Unset = 500,

) -> list[WarehouseStockRow] | None:
    """ Số lượng tồn của từng biến thể ở từng kho.

    Args:
        branch_id (UUID | Unset):
        warehouse_id (UUID | Unset):
        sku_id (UUID | Unset):
        take (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WarehouseStockRow]
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
warehouse_id=warehouse_id,
sku_id=sku_id,
take=take,

    )).parsed
