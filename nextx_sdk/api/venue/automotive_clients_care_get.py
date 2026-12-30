from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.care_list_dto import CareListDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    reason: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 30,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["reason"] = reason

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/automotive/clients/care",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CareListDto | None:
    if response.status_code == 200:
        response_200 = CareListDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CareListDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    reason: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 30,

) -> Response[CareListDto]:
    """ Khách nên gọi lại: lâu chưa đến, gói sắp hết hạn hoặc sắp hết buổi.

    Args:
        reason (str | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CareListDto]
     """


    kwargs = _get_kwargs(
        reason=reason,
search=search,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    reason: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 30,

) -> CareListDto | None:
    """ Khách nên gọi lại: lâu chưa đến, gói sắp hết hạn hoặc sắp hết buổi.

    Args:
        reason (str | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CareListDto
     """


    return sync_detailed(
        client=client,
reason=reason,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    reason: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 30,

) -> Response[CareListDto]:
    """ Khách nên gọi lại: lâu chưa đến, gói sắp hết hạn hoặc sắp hết buổi.

    Args:
        reason (str | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CareListDto]
     """


    kwargs = _get_kwargs(
        reason=reason,
search=search,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    reason: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 30,

) -> CareListDto | None:
    """ Khách nên gọi lại: lâu chưa đến, gói sắp hết hạn hoặc sắp hết buổi.

    Args:
        reason (str | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CareListDto
     """


    return (await asyncio_detailed(
        client=client,
reason=reason,
search=search,
page=page,
page_size=page_size,

    )).parsed
