from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_product_location_dto import PagedResultOfProductLocationDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["isActive"] = is_active

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/locations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfProductLocationDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfProductLocationDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfProductLocationDto]:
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
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfProductLocationDto]:
    """ Danh sách vị trí để hàng trong kho.

    Args:
        search (str | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfProductLocationDto]
     """


    kwargs = _get_kwargs(
        search=search,
is_active=is_active,
branch_id=branch_id,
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
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfProductLocationDto | None:
    """ Danh sách vị trí để hàng trong kho.

    Args:
        search (str | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfProductLocationDto
     """


    return sync_detailed(
        client=client,
search=search,
is_active=is_active,
branch_id=branch_id,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfProductLocationDto]:
    """ Danh sách vị trí để hàng trong kho.

    Args:
        search (str | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfProductLocationDto]
     """


    kwargs = _get_kwargs(
        search=search,
is_active=is_active,
branch_id=branch_id,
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
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfProductLocationDto | None:
    """ Danh sách vị trí để hàng trong kho.

    Args:
        search (str | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfProductLocationDto
     """


    return (await asyncio_detailed(
        client=client,
search=search,
is_active=is_active,
branch_id=branch_id,
page_number=page_number,
page_size=page_size,

    )).parsed
