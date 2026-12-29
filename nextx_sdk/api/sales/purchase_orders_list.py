from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.purchase_order_list_result import PurchaseOrderListResult
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    sort_by: str | Unset = UNSET,
    total_from: float | Unset = UNSET,
    total_to: float | Unset = UNSET,
    has_debt: bool | Unset = UNSET,
    bank_account_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["status"] = status

    json_supplier_id: str | Unset = UNSET
    if not isinstance(supplier_id, Unset):
        json_supplier_id = str(supplier_id)
    params["supplierId"] = json_supplier_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    params["page"] = page

    params["pageSize"] = page_size

    params["sortBy"] = sort_by

    params["totalFrom"] = total_from

    params["totalTo"] = total_to

    params["hasDebt"] = has_debt

    json_bank_account_id: str | Unset = UNSET
    if not isinstance(bank_account_id, Unset):
        json_bank_account_id = str(bank_account_id)
    params["bankAccountId"] = json_bank_account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/purchase-orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PurchaseOrderListResult | None:
    if response.status_code == 200:
        response_200 = PurchaseOrderListResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PurchaseOrderListResult]:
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
    status: str | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    sort_by: str | Unset = UNSET,
    total_from: float | Unset = UNSET,
    total_to: float | Unset = UNSET,
    has_debt: bool | Unset = UNSET,
    bank_account_id: UUID | Unset = UNSET,

) -> Response[PurchaseOrderListResult]:
    """ Danh sách đơn đặt hàng nhà cung cấp, lọc theo trạng thái, nhà cung cấp, chi nhánh và ngày.

    Args:
        search (str | Unset):
        status (str | Unset):
        supplier_id (UUID | Unset):
        branch_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        sort_by (str | Unset):
        total_from (float | Unset):
        total_to (float | Unset):
        has_debt (bool | Unset):
        bank_account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseOrderListResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
supplier_id=supplier_id,
branch_id=branch_id,
date_from=date_from,
date_to=date_to,
page=page,
page_size=page_size,
sort_by=sort_by,
total_from=total_from,
total_to=total_to,
has_debt=has_debt,
bank_account_id=bank_account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    sort_by: str | Unset = UNSET,
    total_from: float | Unset = UNSET,
    total_to: float | Unset = UNSET,
    has_debt: bool | Unset = UNSET,
    bank_account_id: UUID | Unset = UNSET,

) -> PurchaseOrderListResult | None:
    """ Danh sách đơn đặt hàng nhà cung cấp, lọc theo trạng thái, nhà cung cấp, chi nhánh và ngày.

    Args:
        search (str | Unset):
        status (str | Unset):
        supplier_id (UUID | Unset):
        branch_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        sort_by (str | Unset):
        total_from (float | Unset):
        total_to (float | Unset):
        has_debt (bool | Unset):
        bank_account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseOrderListResult
     """


    return sync_detailed(
        client=client,
search=search,
status=status,
supplier_id=supplier_id,
branch_id=branch_id,
date_from=date_from,
date_to=date_to,
page=page,
page_size=page_size,
sort_by=sort_by,
total_from=total_from,
total_to=total_to,
has_debt=has_debt,
bank_account_id=bank_account_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    sort_by: str | Unset = UNSET,
    total_from: float | Unset = UNSET,
    total_to: float | Unset = UNSET,
    has_debt: bool | Unset = UNSET,
    bank_account_id: UUID | Unset = UNSET,

) -> Response[PurchaseOrderListResult]:
    """ Danh sách đơn đặt hàng nhà cung cấp, lọc theo trạng thái, nhà cung cấp, chi nhánh và ngày.

    Args:
        search (str | Unset):
        status (str | Unset):
        supplier_id (UUID | Unset):
        branch_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        sort_by (str | Unset):
        total_from (float | Unset):
        total_to (float | Unset):
        has_debt (bool | Unset):
        bank_account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseOrderListResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
supplier_id=supplier_id,
branch_id=branch_id,
date_from=date_from,
date_to=date_to,
page=page,
page_size=page_size,
sort_by=sort_by,
total_from=total_from,
total_to=total_to,
has_debt=has_debt,
bank_account_id=bank_account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    sort_by: str | Unset = UNSET,
    total_from: float | Unset = UNSET,
    total_to: float | Unset = UNSET,
    has_debt: bool | Unset = UNSET,
    bank_account_id: UUID | Unset = UNSET,

) -> PurchaseOrderListResult | None:
    """ Danh sách đơn đặt hàng nhà cung cấp, lọc theo trạng thái, nhà cung cấp, chi nhánh và ngày.

    Args:
        search (str | Unset):
        status (str | Unset):
        supplier_id (UUID | Unset):
        branch_id (UUID | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        sort_by (str | Unset):
        total_from (float | Unset):
        total_to (float | Unset):
        has_debt (bool | Unset):
        bank_account_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseOrderListResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
status=status,
supplier_id=supplier_id,
branch_id=branch_id,
date_from=date_from,
date_to=date_to,
page=page,
page_size=page_size,
sort_by=sort_by,
total_from=total_from,
total_to=total_to,
has_debt=has_debt,
bank_account_id=bank_account_id,

    )).parsed
