from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.loyalty_transaction_dto_paged_result import LoyaltyTransactionDtoPagedResult
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    profile_id: UUID,
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/loyalty/members/{profile_id}/transactions".format(profile_id=quote(str(profile_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> LoyaltyTransactionDtoPagedResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = LoyaltyTransactionDtoPagedResult.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[LoyaltyTransactionDtoPagedResult | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[LoyaltyTransactionDtoPagedResult | ProblemDetails]:
    """ Lịch sử cộng, trừ điểm của một người chơi.

    Args:
        profile_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyTransactionDtoPagedResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        profile_id=profile_id,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> LoyaltyTransactionDtoPagedResult | ProblemDetails | None:
    """ Lịch sử cộng, trừ điểm của một người chơi.

    Args:
        profile_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyTransactionDtoPagedResult | ProblemDetails
     """


    return sync_detailed(
        profile_id=profile_id,
client=client,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[LoyaltyTransactionDtoPagedResult | ProblemDetails]:
    """ Lịch sử cộng, trừ điểm của một người chơi.

    Args:
        profile_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyTransactionDtoPagedResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        profile_id=profile_id,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> LoyaltyTransactionDtoPagedResult | ProblemDetails | None:
    """ Lịch sử cộng, trừ điểm của một người chơi.

    Args:
        profile_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyTransactionDtoPagedResult | ProblemDetails
     """


    return (await asyncio_detailed(
        profile_id=profile_id,
client=client,
page_number=page_number,
page_size=page_size,

    )).parsed
