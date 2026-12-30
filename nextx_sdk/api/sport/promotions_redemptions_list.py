from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.promotion_redemption_dto_paged_result import PromotionRedemptionDtoPagedResult
from ...models.promotions_redemptions_list_source_type import check_promotions_redemptions_list_source_type
from ...models.promotions_redemptions_list_source_type import PromotionsRedemptionsListSourceType
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    promotion_id: UUID | Unset = UNSET,
    profile_id: UUID | Unset = UNSET,
    include_revoked: bool | Unset = True,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    source_type: PromotionsRedemptionsListSourceType | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_promotion_id: str | Unset = UNSET
    if not isinstance(promotion_id, Unset):
        json_promotion_id = str(promotion_id)
    params["promotionId"] = json_promotion_id

    json_profile_id: str | Unset = UNSET
    if not isinstance(profile_id, Unset):
        json_profile_id = str(profile_id)
    params["profileId"] = json_profile_id

    params["includeRevoked"] = include_revoked

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    json_source_type: str | Unset = UNSET
    if not isinstance(source_type, Unset):
        json_source_type = source_type

    params["sourceType"] = json_source_type


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/promotions/redemptions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PromotionRedemptionDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = PromotionRedemptionDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PromotionRedemptionDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    promotion_id: UUID | Unset = UNSET,
    profile_id: UUID | Unset = UNSET,
    include_revoked: bool | Unset = True,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    source_type: PromotionsRedemptionsListSourceType | Unset = UNSET,

) -> Response[PromotionRedemptionDtoPagedResult]:
    """ Các lần khuyến mãi được áp dụng.

    Args:
        promotion_id (UUID | Unset):
        profile_id (UUID | Unset):
        include_revoked (bool | Unset):  Default: True.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        source_type (PromotionsRedemptionsListSourceType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PromotionRedemptionDtoPagedResult]
     """


    kwargs = _get_kwargs(
        promotion_id=promotion_id,
profile_id=profile_id,
include_revoked=include_revoked,
page_number=page_number,
page_size=page_size,
from_date=from_date,
to_date=to_date,
source_type=source_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    promotion_id: UUID | Unset = UNSET,
    profile_id: UUID | Unset = UNSET,
    include_revoked: bool | Unset = True,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    source_type: PromotionsRedemptionsListSourceType | Unset = UNSET,

) -> PromotionRedemptionDtoPagedResult | None:
    """ Các lần khuyến mãi được áp dụng.

    Args:
        promotion_id (UUID | Unset):
        profile_id (UUID | Unset):
        include_revoked (bool | Unset):  Default: True.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        source_type (PromotionsRedemptionsListSourceType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PromotionRedemptionDtoPagedResult
     """


    return sync_detailed(
        client=client,
promotion_id=promotion_id,
profile_id=profile_id,
include_revoked=include_revoked,
page_number=page_number,
page_size=page_size,
from_date=from_date,
to_date=to_date,
source_type=source_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    promotion_id: UUID | Unset = UNSET,
    profile_id: UUID | Unset = UNSET,
    include_revoked: bool | Unset = True,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    source_type: PromotionsRedemptionsListSourceType | Unset = UNSET,

) -> Response[PromotionRedemptionDtoPagedResult]:
    """ Các lần khuyến mãi được áp dụng.

    Args:
        promotion_id (UUID | Unset):
        profile_id (UUID | Unset):
        include_revoked (bool | Unset):  Default: True.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        source_type (PromotionsRedemptionsListSourceType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PromotionRedemptionDtoPagedResult]
     """


    kwargs = _get_kwargs(
        promotion_id=promotion_id,
profile_id=profile_id,
include_revoked=include_revoked,
page_number=page_number,
page_size=page_size,
from_date=from_date,
to_date=to_date,
source_type=source_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    promotion_id: UUID | Unset = UNSET,
    profile_id: UUID | Unset = UNSET,
    include_revoked: bool | Unset = True,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    source_type: PromotionsRedemptionsListSourceType | Unset = UNSET,

) -> PromotionRedemptionDtoPagedResult | None:
    """ Các lần khuyến mãi được áp dụng.

    Args:
        promotion_id (UUID | Unset):
        profile_id (UUID | Unset):
        include_revoked (bool | Unset):  Default: True.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        source_type (PromotionsRedemptionsListSourceType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PromotionRedemptionDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
promotion_id=promotion_id,
profile_id=profile_id,
include_revoked=include_revoked,
page_number=page_number,
page_size=page_size,
from_date=from_date,
to_date=to_date,
source_type=source_type,

    )).parsed
