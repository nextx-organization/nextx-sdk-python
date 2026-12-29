from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.caddie_dto import CaddieDto
from ...models.caddies_list_level import CaddiesListLevel
from ...models.caddies_list_level import check_caddies_list_level
from ...models.caddies_list_status import CaddiesListStatus
from ...models.caddies_list_status import check_caddies_list_status
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    level: CaddiesListLevel | Unset = UNSET,
    status: CaddiesListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    include_terminated: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level

    params["level"] = json_level

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["search"] = search

    params["includeTerminated"] = include_terminated


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/caddies",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[CaddieDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = CaddieDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[CaddieDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: CaddiesListLevel | Unset = UNSET,
    status: CaddiesListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    include_terminated: bool | Unset = False,

) -> Response[list[CaddieDto]]:
    """ Danh sách caddie, lọc theo cấp bậc, trạng thái, tên hoặc mã.

    Args:
        level (CaddiesListLevel | Unset):
        status (CaddiesListStatus | Unset):
        search (str | Unset):
        include_terminated (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[CaddieDto]]
     """


    kwargs = _get_kwargs(
        level=level,
status=status,
search=search,
include_terminated=include_terminated,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    level: CaddiesListLevel | Unset = UNSET,
    status: CaddiesListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    include_terminated: bool | Unset = False,

) -> list[CaddieDto] | None:
    """ Danh sách caddie, lọc theo cấp bậc, trạng thái, tên hoặc mã.

    Args:
        level (CaddiesListLevel | Unset):
        status (CaddiesListStatus | Unset):
        search (str | Unset):
        include_terminated (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[CaddieDto]
     """


    return sync_detailed(
        client=client,
level=level,
status=status,
search=search,
include_terminated=include_terminated,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: CaddiesListLevel | Unset = UNSET,
    status: CaddiesListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    include_terminated: bool | Unset = False,

) -> Response[list[CaddieDto]]:
    """ Danh sách caddie, lọc theo cấp bậc, trạng thái, tên hoặc mã.

    Args:
        level (CaddiesListLevel | Unset):
        status (CaddiesListStatus | Unset):
        search (str | Unset):
        include_terminated (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[CaddieDto]]
     """


    kwargs = _get_kwargs(
        level=level,
status=status,
search=search,
include_terminated=include_terminated,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    level: CaddiesListLevel | Unset = UNSET,
    status: CaddiesListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    include_terminated: bool | Unset = False,

) -> list[CaddieDto] | None:
    """ Danh sách caddie, lọc theo cấp bậc, trạng thái, tên hoặc mã.

    Args:
        level (CaddiesListLevel | Unset):
        status (CaddiesListStatus | Unset):
        search (str | Unset):
        include_terminated (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[CaddieDto]
     """


    return (await asyncio_detailed(
        client=client,
level=level,
status=status,
search=search,
include_terminated=include_terminated,

    )).parsed
