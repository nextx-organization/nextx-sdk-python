from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_lifecycle_gap_item_dto import PagedResultOfLifecycleGapItemDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    key: str,
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 15,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/lifecycle/gaps/{key}".format(key=quote(str(key), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfLifecycleGapItemDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfLifecycleGapItemDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfLifecycleGapItemDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key: str,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 15,

) -> Response[PagedResultOfLifecycleGapItemDto | ProblemDetails]:
    """ Danh sách hồ sơ đang kẹt ở một khâu, ví dụ khách chưa có người phụ trách hoặc báo giá quá hạn chưa
    đóng.

    Args:
        key (str):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 15.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLifecycleGapItemDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        key=key,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    key: str,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 15,

) -> PagedResultOfLifecycleGapItemDto | ProblemDetails | None:
    """ Danh sách hồ sơ đang kẹt ở một khâu, ví dụ khách chưa có người phụ trách hoặc báo giá quá hạn chưa
    đóng.

    Args:
        key (str):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 15.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLifecycleGapItemDto | ProblemDetails
     """


    return sync_detailed(
        key=key,
client=client,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    key: str,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 15,

) -> Response[PagedResultOfLifecycleGapItemDto | ProblemDetails]:
    """ Danh sách hồ sơ đang kẹt ở một khâu, ví dụ khách chưa có người phụ trách hoặc báo giá quá hạn chưa
    đóng.

    Args:
        key (str):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 15.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLifecycleGapItemDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        key=key,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    key: str,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 15,

) -> PagedResultOfLifecycleGapItemDto | ProblemDetails | None:
    """ Danh sách hồ sơ đang kẹt ở một khâu, ví dụ khách chưa có người phụ trách hoặc báo giá quá hạn chưa
    đóng.

    Args:
        key (str):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 15.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLifecycleGapItemDto | ProblemDetails
     """


    return (await asyncio_detailed(
        key=key,
client=client,
page_number=page_number,
page_size=page_size,

    )).parsed
