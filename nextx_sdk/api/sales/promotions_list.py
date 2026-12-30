from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_promotion_list_dto import PagedResultOfPromotionListDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    is_active: bool | Unset = UNSET,
    discount_type: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["isActive"] = is_active

    params["discountType"] = discount_type

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["status"] = status

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/promotions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfPromotionListDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfPromotionListDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfPromotionListDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    discount_type: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfPromotionListDto]:
    """ Danh sách chương trình khuyến mãi.

    Args:
        is_active (bool | Unset):
        discount_type (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPromotionListDto]
     """


    kwargs = _get_kwargs(
        is_active=is_active,
discount_type=discount_type,
page_number=page_number,
page_size=page_size,
status=status,
search=search,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    discount_type: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,

) -> PagedResultOfPromotionListDto | None:
    """ Danh sách chương trình khuyến mãi.

    Args:
        is_active (bool | Unset):
        discount_type (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPromotionListDto
     """


    return sync_detailed(
        client=client,
is_active=is_active,
discount_type=discount_type,
page_number=page_number,
page_size=page_size,
status=status,
search=search,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    discount_type: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfPromotionListDto]:
    """ Danh sách chương trình khuyến mãi.

    Args:
        is_active (bool | Unset):
        discount_type (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPromotionListDto]
     """


    kwargs = _get_kwargs(
        is_active=is_active,
discount_type=discount_type,
page_number=page_number,
page_size=page_size,
status=status,
search=search,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    discount_type: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,

) -> PagedResultOfPromotionListDto | None:
    """ Danh sách chương trình khuyến mãi.

    Args:
        is_active (bool | Unset):
        discount_type (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPromotionListDto
     """


    return (await asyncio_detailed(
        client=client,
is_active=is_active,
discount_type=discount_type,
page_number=page_number,
page_size=page_size,
status=status,
search=search,

    )).parsed
