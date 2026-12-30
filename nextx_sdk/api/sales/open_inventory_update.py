from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.open_api_inventory_sync_result_dto import OpenApiInventorySyncResultDto
from ...models.problem_details import ProblemDetails
from ...models.sync_open_api_inventory_request import SyncOpenApiInventoryRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SyncOpenApiInventoryRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/sales/open/inventory",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> OpenApiInventorySyncResultDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = OpenApiInventorySyncResultDto.from_dict(response.json())



        return response_200

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[OpenApiInventorySyncResultDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SyncOpenApiInventoryRequest | Unset = UNSET,

) -> Response[OpenApiInventorySyncResultDto | ProblemDetails]:
    """ Đồng bộ tồn từ ERP (số tuyệt đối, ≤ 2000 dòng/lần): hệ thống lập một phiếu kiểm kho cho các dòng
    lệch. Gửi lại cùng số không ghi thêm.

    Args:
        body (SyncOpenApiInventoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiInventorySyncResultDto | ProblemDetails]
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
    body: SyncOpenApiInventoryRequest | Unset = UNSET,

) -> OpenApiInventorySyncResultDto | ProblemDetails | None:
    """ Đồng bộ tồn từ ERP (số tuyệt đối, ≤ 2000 dòng/lần): hệ thống lập một phiếu kiểm kho cho các dòng
    lệch. Gửi lại cùng số không ghi thêm.

    Args:
        body (SyncOpenApiInventoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiInventorySyncResultDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SyncOpenApiInventoryRequest | Unset = UNSET,

) -> Response[OpenApiInventorySyncResultDto | ProblemDetails]:
    """ Đồng bộ tồn từ ERP (số tuyệt đối, ≤ 2000 dòng/lần): hệ thống lập một phiếu kiểm kho cho các dòng
    lệch. Gửi lại cùng số không ghi thêm.

    Args:
        body (SyncOpenApiInventoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiInventorySyncResultDto | ProblemDetails]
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
    body: SyncOpenApiInventoryRequest | Unset = UNSET,

) -> OpenApiInventorySyncResultDto | ProblemDetails | None:
    """ Đồng bộ tồn từ ERP (số tuyệt đối, ≤ 2000 dòng/lần): hệ thống lập một phiếu kiểm kho cho các dòng
    lệch. Gửi lại cùng số không ghi thêm.

    Args:
        body (SyncOpenApiInventoryRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiInventorySyncResultDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
