from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.promotion_dto import PromotionDto
from ...models.sport_promotions_list_channel import check_sport_promotions_list_channel
from ...models.sport_promotions_list_channel import SportPromotionsListChannel
from ...models.sport_promotions_list_status import check_sport_promotions_list_status
from ...models.sport_promotions_list_status import SportPromotionsListStatus
from ...models.sport_promotions_list_type import check_sport_promotions_list_type
from ...models.sport_promotions_list_type import SportPromotionsListType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    type_: SportPromotionsListType | Unset = UNSET,
    status: SportPromotionsListStatus | Unset = UNSET,
    channel: SportPromotionsListChannel | Unset = UNSET,
    has_code: bool | Unset = UNSET,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_channel: str | Unset = UNSET
    if not isinstance(channel, Unset):
        json_channel = channel

    params["channel"] = json_channel

    params["hasCode"] = has_code

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/promotions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[PromotionDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = PromotionDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[PromotionDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: SportPromotionsListType | Unset = UNSET,
    status: SportPromotionsListStatus | Unset = UNSET,
    channel: SportPromotionsListChannel | Unset = UNSET,
    has_code: bool | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[list[PromotionDto]]:
    """ Danh sách khuyến mãi.

    Args:
        type_ (SportPromotionsListType | Unset):
        status (SportPromotionsListStatus | Unset):
        channel (SportPromotionsListChannel | Unset):
        has_code (bool | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PromotionDto]]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
channel=channel,
has_code=has_code,
search=search,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    type_: SportPromotionsListType | Unset = UNSET,
    status: SportPromotionsListStatus | Unset = UNSET,
    channel: SportPromotionsListChannel | Unset = UNSET,
    has_code: bool | Unset = UNSET,
    search: str | Unset = UNSET,

) -> list[PromotionDto] | None:
    """ Danh sách khuyến mãi.

    Args:
        type_ (SportPromotionsListType | Unset):
        status (SportPromotionsListStatus | Unset):
        channel (SportPromotionsListChannel | Unset):
        has_code (bool | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PromotionDto]
     """


    return sync_detailed(
        client=client,
type_=type_,
status=status,
channel=channel,
has_code=has_code,
search=search,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: SportPromotionsListType | Unset = UNSET,
    status: SportPromotionsListStatus | Unset = UNSET,
    channel: SportPromotionsListChannel | Unset = UNSET,
    has_code: bool | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[list[PromotionDto]]:
    """ Danh sách khuyến mãi.

    Args:
        type_ (SportPromotionsListType | Unset):
        status (SportPromotionsListStatus | Unset):
        channel (SportPromotionsListChannel | Unset):
        has_code (bool | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PromotionDto]]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
channel=channel,
has_code=has_code,
search=search,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    type_: SportPromotionsListType | Unset = UNSET,
    status: SportPromotionsListStatus | Unset = UNSET,
    channel: SportPromotionsListChannel | Unset = UNSET,
    has_code: bool | Unset = UNSET,
    search: str | Unset = UNSET,

) -> list[PromotionDto] | None:
    """ Danh sách khuyến mãi.

    Args:
        type_ (SportPromotionsListType | Unset):
        status (SportPromotionsListStatus | Unset):
        channel (SportPromotionsListChannel | Unset):
        has_code (bool | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PromotionDto]
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,
status=status,
channel=channel,
has_code=has_code,
search=search,

    )).parsed
