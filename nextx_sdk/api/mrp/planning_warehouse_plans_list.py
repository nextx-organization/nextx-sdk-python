from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.warehouse_plan_dto import WarehousePlanDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    variant_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_variant_id: str | Unset = UNSET
    if not isinstance(variant_id, Unset):
        json_variant_id = str(variant_id)
    params["variantId"] = json_variant_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/planning/warehouse-plans",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[WarehousePlanDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = WarehousePlanDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[WarehousePlanDto]]:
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
    product_id: UUID | Unset = UNSET,
    variant_id: UUID | Unset = UNSET,

) -> Response[list[WarehousePlanDto]]:
    """ Mức tồn an toàn, điểm đặt lại và lượng chuyển của từng mặt hàng theo kho.

    Args:
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WarehousePlanDto]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
product_id=product_id,
variant_id=variant_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    variant_id: UUID | Unset = UNSET,

) -> list[WarehousePlanDto] | None:
    """ Mức tồn an toàn, điểm đặt lại và lượng chuyển của từng mặt hàng theo kho.

    Args:
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WarehousePlanDto]
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
product_id=product_id,
variant_id=variant_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    variant_id: UUID | Unset = UNSET,

) -> Response[list[WarehousePlanDto]]:
    """ Mức tồn an toàn, điểm đặt lại và lượng chuyển của từng mặt hàng theo kho.

    Args:
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WarehousePlanDto]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
product_id=product_id,
variant_id=variant_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    variant_id: UUID | Unset = UNSET,

) -> list[WarehousePlanDto] | None:
    """ Mức tồn an toàn, điểm đặt lại và lượng chuyển của từng mặt hàng theo kho.

    Args:
        branch_id (UUID | Unset):
        product_id (UUID | Unset):
        variant_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WarehousePlanDto]
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
product_id=product_id,
variant_id=variant_id,

    )).parsed
