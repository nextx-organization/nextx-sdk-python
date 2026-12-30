from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.loyalty_member_detail_dto import LoyaltyMemberDetailDto
from ...models.problem_details import ProblemDetails
from typing import cast
from uuid import UUID



def _get_kwargs(
    profile_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/loyalty/members/{profile_id}".format(profile_id=quote(str(profile_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> LoyaltyMemberDetailDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = LoyaltyMemberDetailDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[LoyaltyMemberDetailDto | ProblemDetails]:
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

) -> Response[LoyaltyMemberDetailDto | ProblemDetails]:
    """ Số dư điểm của một người chơi kèm 20 giao dịch gần nhất.

    Args:
        profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyMemberDetailDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        profile_id=profile_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> LoyaltyMemberDetailDto | ProblemDetails | None:
    """ Số dư điểm của một người chơi kèm 20 giao dịch gần nhất.

    Args:
        profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyMemberDetailDto | ProblemDetails
     """


    return sync_detailed(
        profile_id=profile_id,
client=client,

    ).parsed

async def asyncio_detailed(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[LoyaltyMemberDetailDto | ProblemDetails]:
    """ Số dư điểm của một người chơi kèm 20 giao dịch gần nhất.

    Args:
        profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LoyaltyMemberDetailDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        profile_id=profile_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> LoyaltyMemberDetailDto | ProblemDetails | None:
    """ Số dư điểm của một người chơi kèm 20 giao dịch gần nhất.

    Args:
        profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LoyaltyMemberDetailDto | ProblemDetails
     """


    return (await asyncio_detailed(
        profile_id=profile_id,
client=client,

    )).parsed
