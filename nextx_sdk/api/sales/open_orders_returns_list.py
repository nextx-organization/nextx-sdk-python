from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.open_api_return_dto import OpenApiReturnDto
from ...models.problem_details import ProblemDetails
from typing import cast



def _get_kwargs(
    external_order_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/open/orders/{external_order_id}/returns".format(external_order_id=quote(str(external_order_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[OpenApiReturnDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpenApiReturnDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[OpenApiReturnDto]]:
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

) -> Response[ProblemDetails | list[OpenApiReturnDto]]:
    """ Các phiếu hoàn trả của đơn (mới nhất trước) kèm trạng thái duyệt / hoàn tiền.

    Args:
        external_order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiReturnDto]]
     """


    kwargs = _get_kwargs(
        external_order_id=external_order_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[OpenApiReturnDto] | None:
    """ Các phiếu hoàn trả của đơn (mới nhất trước) kèm trạng thái duyệt / hoàn tiền.

    Args:
        external_order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiReturnDto]
     """


    return sync_detailed(
        external_order_id=external_order_id,
client=client,

    ).parsed

async def asyncio_detailed(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | list[OpenApiReturnDto]]:
    """ Các phiếu hoàn trả của đơn (mới nhất trước) kèm trạng thái duyệt / hoàn tiền.

    Args:
        external_order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiReturnDto]]
     """


    kwargs = _get_kwargs(
        external_order_id=external_order_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    external_order_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[OpenApiReturnDto] | None:
    """ Các phiếu hoàn trả của đơn (mới nhất trước) kèm trạng thái duyệt / hoàn tiền.

    Args:
        external_order_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiReturnDto]
     """


    return (await asyncio_detailed(
        external_order_id=external_order_id,
client=client,

    )).parsed
