from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.ad_account_dto import AdAccountDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    only_linked: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["onlyLinked"] = only_linked


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/ads/accounts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[AdAccountDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = AdAccountDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[AdAccountDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    only_linked: bool | Unset = False,

) -> Response[list[AdAccountDto]]:
    """ Danh sách tài khoản quảng cáo của các trang đã kết nối.

    Args:
        only_linked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AdAccountDto]]
     """


    kwargs = _get_kwargs(
        only_linked=only_linked,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    only_linked: bool | Unset = False,

) -> list[AdAccountDto] | None:
    """ Danh sách tài khoản quảng cáo của các trang đã kết nối.

    Args:
        only_linked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AdAccountDto]
     """


    return sync_detailed(
        client=client,
only_linked=only_linked,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    only_linked: bool | Unset = False,

) -> Response[list[AdAccountDto]]:
    """ Danh sách tài khoản quảng cáo của các trang đã kết nối.

    Args:
        only_linked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AdAccountDto]]
     """


    kwargs = _get_kwargs(
        only_linked=only_linked,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    only_linked: bool | Unset = False,

) -> list[AdAccountDto] | None:
    """ Danh sách tài khoản quảng cáo của các trang đã kết nối.

    Args:
        only_linked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AdAccountDto]
     """


    return (await asyncio_detailed(
        client=client,
only_linked=only_linked,

    )).parsed
