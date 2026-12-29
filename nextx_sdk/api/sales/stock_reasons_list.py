from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.stock_reason_dto import StockReasonDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    direction: str | Unset = UNSET,
    doc_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["direction"] = direction

    params["docType"] = doc_type

    params["isActive"] = is_active


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/stock-reasons",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[StockReasonDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = StockReasonDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[StockReasonDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    direction: str | Unset = UNSET,
    doc_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,

) -> Response[list[StockReasonDto]]:
    """ Danh mục lý do nhập kho và xuất kho.

    Args:
        direction (str | Unset):
        doc_type (str | Unset):
        is_active (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[StockReasonDto]]
     """


    kwargs = _get_kwargs(
        direction=direction,
doc_type=doc_type,
is_active=is_active,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    direction: str | Unset = UNSET,
    doc_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,

) -> list[StockReasonDto] | None:
    """ Danh mục lý do nhập kho và xuất kho.

    Args:
        direction (str | Unset):
        doc_type (str | Unset):
        is_active (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[StockReasonDto]
     """


    return sync_detailed(
        client=client,
direction=direction,
doc_type=doc_type,
is_active=is_active,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    direction: str | Unset = UNSET,
    doc_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,

) -> Response[list[StockReasonDto]]:
    """ Danh mục lý do nhập kho và xuất kho.

    Args:
        direction (str | Unset):
        doc_type (str | Unset):
        is_active (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[StockReasonDto]]
     """


    kwargs = _get_kwargs(
        direction=direction,
doc_type=doc_type,
is_active=is_active,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    direction: str | Unset = UNSET,
    doc_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,

) -> list[StockReasonDto] | None:
    """ Danh mục lý do nhập kho và xuất kho.

    Args:
        direction (str | Unset):
        doc_type (str | Unset):
        is_active (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[StockReasonDto]
     """


    return (await asyncio_detailed(
        client=client,
direction=direction,
doc_type=doc_type,
is_active=is_active,

    )).parsed
