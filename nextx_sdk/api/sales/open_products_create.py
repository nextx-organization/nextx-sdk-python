from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_open_api_products_request import CreateOpenApiProductsRequest
from ...models.open_api_product_sync_result_dto import OpenApiProductSyncResultDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateOpenApiProductsRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/sales/open/products",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> OpenApiProductSyncResultDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = OpenApiProductSyncResultDto.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[OpenApiProductSyncResultDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiProductsRequest | Unset = UNSET,

) -> Response[OpenApiProductSyncResultDto | ProblemDetails]:
    """ Tạo mã hàng mới từ ERP (≤ 500 mã/lần): tên, giá, giá vốn, mã vạch, ĐVT + đơn vị quy đổi, thuế suất.
    Mã đã có ⇒ báo dòng lỗi, không ghi đè.

    Args:
        body (CreateOpenApiProductsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiProductSyncResultDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiProductsRequest | Unset = UNSET,

) -> OpenApiProductSyncResultDto | ProblemDetails | None:
    """ Tạo mã hàng mới từ ERP (≤ 500 mã/lần): tên, giá, giá vốn, mã vạch, ĐVT + đơn vị quy đổi, thuế suất.
    Mã đã có ⇒ báo dòng lỗi, không ghi đè.

    Args:
        body (CreateOpenApiProductsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiProductSyncResultDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiProductsRequest | Unset = UNSET,

) -> Response[OpenApiProductSyncResultDto | ProblemDetails]:
    """ Tạo mã hàng mới từ ERP (≤ 500 mã/lần): tên, giá, giá vốn, mã vạch, ĐVT + đơn vị quy đổi, thuế suất.
    Mã đã có ⇒ báo dòng lỗi, không ghi đè.

    Args:
        body (CreateOpenApiProductsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiProductSyncResultDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiProductsRequest | Unset = UNSET,

) -> OpenApiProductSyncResultDto | ProblemDetails | None:
    """ Tạo mã hàng mới từ ERP (≤ 500 mã/lần): tên, giá, giá vốn, mã vạch, ĐVT + đơn vị quy đổi, thuế suất.
    Mã đã có ⇒ báo dòng lỗi, không ghi đè.

    Args:
        body (CreateOpenApiProductsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiProductSyncResultDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
