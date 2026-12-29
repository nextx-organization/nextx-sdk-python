from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_food_summary_dto import PagedResultOfFoodSummaryDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    is_system: bool | Unset = UNSET,
    source: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["category"] = category

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["isSystem"] = is_system

    params["source"] = source


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/nutrition/foods",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfFoodSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfFoodSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfFoodSummaryDto]:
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
    category: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    is_system: bool | Unset = UNSET,
    source: str | Unset = UNSET,

) -> Response[PagedResultOfFoodSummaryDto]:
    """ Thư viện món ăn kèm lượng calo, tìm theo tên hoặc nhóm.

    Args:
        search (str | Unset):
        category (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_system (bool | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFoodSummaryDto]
     """


    kwargs = _get_kwargs(
        search=search,
category=category,
page_number=page_number,
page_size=page_size,
is_system=is_system,
source=source,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    is_system: bool | Unset = UNSET,
    source: str | Unset = UNSET,

) -> PagedResultOfFoodSummaryDto | None:
    """ Thư viện món ăn kèm lượng calo, tìm theo tên hoặc nhóm.

    Args:
        search (str | Unset):
        category (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_system (bool | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFoodSummaryDto
     """


    return sync_detailed(
        client=client,
search=search,
category=category,
page_number=page_number,
page_size=page_size,
is_system=is_system,
source=source,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    is_system: bool | Unset = UNSET,
    source: str | Unset = UNSET,

) -> Response[PagedResultOfFoodSummaryDto]:
    """ Thư viện món ăn kèm lượng calo, tìm theo tên hoặc nhóm.

    Args:
        search (str | Unset):
        category (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_system (bool | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFoodSummaryDto]
     """


    kwargs = _get_kwargs(
        search=search,
category=category,
page_number=page_number,
page_size=page_size,
is_system=is_system,
source=source,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    is_system: bool | Unset = UNSET,
    source: str | Unset = UNSET,

) -> PagedResultOfFoodSummaryDto | None:
    """ Thư viện món ăn kèm lượng calo, tìm theo tên hoặc nhóm.

    Args:
        search (str | Unset):
        category (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        is_system (bool | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFoodSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
search=search,
category=category,
page_number=page_number,
page_size=page_size,
is_system=is_system,
source=source,

    )).parsed
