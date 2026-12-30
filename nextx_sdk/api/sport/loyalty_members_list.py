from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.loyalty_member_dto_paged_result import LoyaltyMemberDtoPagedResult
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    min_balance: int | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["minBalance"] = min_balance

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/loyalty/members",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> LoyaltyMemberDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = LoyaltyMemberDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[LoyaltyMemberDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    min_balance: int | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[LoyaltyMemberDtoPagedResult]:
    """ Số dư điểm của người chơi.

    Args:
        search (str | Unset):
        min_balance (int | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyMemberDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
min_balance=min_balance,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    min_balance: int | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> LoyaltyMemberDtoPagedResult | None:
    """ Số dư điểm của người chơi.

    Args:
        search (str | Unset):
        min_balance (int | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyMemberDtoPagedResult
     """


    return sync_detailed(
        client=client,
search=search,
min_balance=min_balance,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    min_balance: int | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[LoyaltyMemberDtoPagedResult]:
    """ Số dư điểm của người chơi.

    Args:
        search (str | Unset):
        min_balance (int | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyMemberDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
min_balance=min_balance,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    min_balance: int | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> LoyaltyMemberDtoPagedResult | None:
    """ Số dư điểm của người chơi.

    Args:
        search (str | Unset):
        min_balance (int | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyMemberDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
min_balance=min_balance,
page_number=page_number,
page_size=page_size,

    )).parsed
