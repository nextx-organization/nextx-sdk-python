from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_warehouse_ledger_row import PagedResultOfWarehouseLedgerRow
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    branch_id: UUID,
    warehouse_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    search: str | Unset = UNSET,
    usage: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_warehouse_id: str | Unset = UNSET
    if not isinstance(warehouse_id, Unset):
        json_warehouse_id = str(warehouse_id)
    params["warehouseId"] = json_warehouse_id

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["search"] = search

    params["usage"] = usage

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/warehouses/ledger",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfWarehouseLedgerRow | None:
    if response.status_code == 200:
        response_200 = PagedResultOfWarehouseLedgerRow.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfWarehouseLedgerRow]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    warehouse_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    search: str | Unset = UNSET,
    usage: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfWarehouseLedgerRow]:
    """ Tồn đầu, nhập, xuất và tồn cuối của hàng trong một chi nhánh hoặc kho.

    Args:
        branch_id (UUID):
        warehouse_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        search (str | Unset):
        usage (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWarehouseLedgerRow]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
warehouse_id=warehouse_id,
from_=from_,
to=to,
search=search,
usage=usage,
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
    branch_id: UUID,
    warehouse_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    search: str | Unset = UNSET,
    usage: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfWarehouseLedgerRow | None:
    """ Tồn đầu, nhập, xuất và tồn cuối của hàng trong một chi nhánh hoặc kho.

    Args:
        branch_id (UUID):
        warehouse_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        search (str | Unset):
        usage (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWarehouseLedgerRow
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
warehouse_id=warehouse_id,
from_=from_,
to=to,
search=search,
usage=usage,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,
    warehouse_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    search: str | Unset = UNSET,
    usage: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfWarehouseLedgerRow]:
    """ Tồn đầu, nhập, xuất và tồn cuối của hàng trong một chi nhánh hoặc kho.

    Args:
        branch_id (UUID):
        warehouse_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        search (str | Unset):
        usage (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWarehouseLedgerRow]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
warehouse_id=warehouse_id,
from_=from_,
to=to,
search=search,
usage=usage,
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
    branch_id: UUID,
    warehouse_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    search: str | Unset = UNSET,
    usage: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfWarehouseLedgerRow | None:
    """ Tồn đầu, nhập, xuất và tồn cuối của hàng trong một chi nhánh hoặc kho.

    Args:
        branch_id (UUID):
        warehouse_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        search (str | Unset):
        usage (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWarehouseLedgerRow
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
warehouse_id=warehouse_id,
from_=from_,
to=to,
search=search,
usage=usage,
page=page,
page_size=page_size,

    )).parsed
