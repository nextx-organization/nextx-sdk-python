from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_open_api_return_request import CreateOpenApiReturnRequest
from ...models.open_api_return_dto import OpenApiReturnDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    external_order_id: str,
    *,
    body: CreateOpenApiReturnRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/sales/open/orders/{external_order_id}/returns".format(external_order_id=quote(str(external_order_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> OpenApiReturnDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = OpenApiReturnDto.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = OpenApiReturnDto.from_dict(response.json())



        return response_201

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[OpenApiReturnDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiReturnRequest | Unset = UNSET,

) -> Response[OpenApiReturnDto | ProblemDetails]:
    """ Yêu cầu hoàn trả đơn đã hoàn tất: tạo phiếu Đổi/trả hàng bán chờ cửa hàng duyệt (cả đơn hoặc từng mã
    + số lượng). Chống trùng theo externalReturnId; trạng thái phiếu báo qua webhook
    order.return_updated.

    Args:
        external_order_id (str):
        body (CreateOpenApiReturnRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiReturnDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        external_order_id=external_order_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiReturnRequest | Unset = UNSET,

) -> OpenApiReturnDto | ProblemDetails | None:
    """ Yêu cầu hoàn trả đơn đã hoàn tất: tạo phiếu Đổi/trả hàng bán chờ cửa hàng duyệt (cả đơn hoặc từng mã
    + số lượng). Chống trùng theo externalReturnId; trạng thái phiếu báo qua webhook
    order.return_updated.

    Args:
        external_order_id (str):
        body (CreateOpenApiReturnRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiReturnDto | ProblemDetails
     """


    return sync_detailed(
        external_order_id=external_order_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiReturnRequest | Unset = UNSET,

) -> Response[OpenApiReturnDto | ProblemDetails]:
    """ Yêu cầu hoàn trả đơn đã hoàn tất: tạo phiếu Đổi/trả hàng bán chờ cửa hàng duyệt (cả đơn hoặc từng mã
    + số lượng). Chống trùng theo externalReturnId; trạng thái phiếu báo qua webhook
    order.return_updated.

    Args:
        external_order_id (str):
        body (CreateOpenApiReturnRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenApiReturnDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        external_order_id=external_order_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateOpenApiReturnRequest | Unset = UNSET,

) -> OpenApiReturnDto | ProblemDetails | None:
    """ Yêu cầu hoàn trả đơn đã hoàn tất: tạo phiếu Đổi/trả hàng bán chờ cửa hàng duyệt (cả đơn hoặc từng mã
    + số lượng). Chống trùng theo externalReturnId; trạng thái phiếu báo qua webhook
    order.return_updated.

    Args:
        external_order_id (str):
        body (CreateOpenApiReturnRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenApiReturnDto | ProblemDetails
     """


    return (await asyncio_detailed(
        external_order_id=external_order_id,
client=client,
body=body,

    )).parsed
