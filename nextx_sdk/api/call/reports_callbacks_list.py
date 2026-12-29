from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.callback_dto_paged_result import CallbackDtoPagedResult
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["page"] = page

    params["pageSize"] = page_size

    params["phoneNumber"] = phone_number


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/call/reports/callbacks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CallbackDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = CallbackDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CallbackDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,

) -> Response[CallbackDtoPagedResult]:
    """ Danh sách yêu cầu gọi lại, mới nhất trước, lọc theo trạng thái hoặc số điện thoại.

    Args:
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallbackDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
page_size=page_size,
phone_number=phone_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,

) -> CallbackDtoPagedResult | None:
    """ Danh sách yêu cầu gọi lại, mới nhất trước, lọc theo trạng thái hoặc số điện thoại.

    Args:
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallbackDtoPagedResult
     """


    return sync_detailed(
        client=client,
status=status,
page=page,
page_size=page_size,
phone_number=phone_number,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,

) -> Response[CallbackDtoPagedResult]:
    """ Danh sách yêu cầu gọi lại, mới nhất trước, lọc theo trạng thái hoặc số điện thoại.

    Args:
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CallbackDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
page=page,
page_size=page_size,
phone_number=phone_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    phone_number: str | Unset = UNSET,

) -> CallbackDtoPagedResult | None:
    """ Danh sách yêu cầu gọi lại, mới nhất trước, lọc theo trạng thái hoặc số điện thoại.

    Args:
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        phone_number (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CallbackDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
status=status,
page=page,
page_size=page_size,
phone_number=phone_number,

    )).parsed
