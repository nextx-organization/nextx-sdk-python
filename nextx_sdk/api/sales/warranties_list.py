from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_warranty_list_dto import PagedResultOfWarrantyListDto
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    serial_number: str | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["serialNumber"] = serial_number

    json_expiring_before: str | Unset = UNSET
    if not isinstance(expiring_before, Unset):
        json_expiring_before = expiring_before.isoformat()
    params["expiringBefore"] = json_expiring_before

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/warranties",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfWarrantyListDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfWarrantyListDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfWarrantyListDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    serial_number: str | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfWarrantyListDto]:
    """ Danh sách phiếu bảo hành.

    Args:
        status (str | Unset):
        serial_number (str | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWarrantyListDto]
     """


    kwargs = _get_kwargs(
        status=status,
serial_number=serial_number,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
search=search,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    serial_number: str | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,

) -> PagedResultOfWarrantyListDto | None:
    """ Danh sách phiếu bảo hành.

    Args:
        status (str | Unset):
        serial_number (str | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWarrantyListDto
     """


    return sync_detailed(
        client=client,
status=status,
serial_number=serial_number,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
search=search,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    serial_number: str | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfWarrantyListDto]:
    """ Danh sách phiếu bảo hành.

    Args:
        status (str | Unset):
        serial_number (str | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWarrantyListDto]
     """


    kwargs = _get_kwargs(
        status=status,
serial_number=serial_number,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
search=search,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    serial_number: str | Unset = UNSET,
    expiring_before: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,

) -> PagedResultOfWarrantyListDto | None:
    """ Danh sách phiếu bảo hành.

    Args:
        status (str | Unset):
        serial_number (str | Unset):
        expiring_before (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWarrantyListDto
     """


    return (await asyncio_detailed(
        client=client,
status=status,
serial_number=serial_number,
expiring_before=expiring_before,
page_number=page_number,
page_size=page_size,
search=search,

    )).parsed
