from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_voucher_batch_dto import PagedResultOfVoucherBatchDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    effect: str | Unset = UNSET,
    code_mode: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["search"] = search

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["effect"] = effect

    params["codeMode"] = code_mode


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/voucher-batches",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfVoucherBatchDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfVoucherBatchDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfVoucherBatchDto]:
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
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    effect: str | Unset = UNSET,
    code_mode: str | Unset = UNSET,

) -> Response[PagedResultOfVoucherBatchDto]:
    """ Danh sách đợt phát hành phiếu quà tặng, mã giảm giá.

    Args:
        status (str | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        effect (str | Unset):
        code_mode (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfVoucherBatchDto]
     """


    kwargs = _get_kwargs(
        status=status,
search=search,
page_number=page_number,
page_size=page_size,
effect=effect,
code_mode=code_mode,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    effect: str | Unset = UNSET,
    code_mode: str | Unset = UNSET,

) -> PagedResultOfVoucherBatchDto | None:
    """ Danh sách đợt phát hành phiếu quà tặng, mã giảm giá.

    Args:
        status (str | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        effect (str | Unset):
        code_mode (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfVoucherBatchDto
     """


    return sync_detailed(
        client=client,
status=status,
search=search,
page_number=page_number,
page_size=page_size,
effect=effect,
code_mode=code_mode,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    effect: str | Unset = UNSET,
    code_mode: str | Unset = UNSET,

) -> Response[PagedResultOfVoucherBatchDto]:
    """ Danh sách đợt phát hành phiếu quà tặng, mã giảm giá.

    Args:
        status (str | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        effect (str | Unset):
        code_mode (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfVoucherBatchDto]
     """


    kwargs = _get_kwargs(
        status=status,
search=search,
page_number=page_number,
page_size=page_size,
effect=effect,
code_mode=code_mode,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    effect: str | Unset = UNSET,
    code_mode: str | Unset = UNSET,

) -> PagedResultOfVoucherBatchDto | None:
    """ Danh sách đợt phát hành phiếu quà tặng, mã giảm giá.

    Args:
        status (str | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        effect (str | Unset):
        code_mode (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfVoucherBatchDto
     """


    return (await asyncio_detailed(
        client=client,
status=status,
search=search,
page_number=page_number,
page_size=page_size,
effect=effect,
code_mode=code_mode,

    )).parsed
