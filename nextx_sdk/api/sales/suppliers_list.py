from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.supplier_list_result import SupplierListResult
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    smart_view: str | Unset = UNSET,
    partner_type: str | Unset = UNSET,
    total_purchase_from: float | Unset = UNSET,
    total_purchase_to: float | Unset = UNSET,
    debt_from: float | Unset = UNSET,
    debt_to: float | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["status"] = status

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["smartView"] = smart_view

    params["partnerType"] = partner_type

    params["totalPurchaseFrom"] = total_purchase_from

    params["totalPurchaseTo"] = total_purchase_to

    params["debtFrom"] = debt_from

    params["debtTo"] = debt_to

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    json_crm_contact_id: str | Unset = UNSET
    if not isinstance(crm_contact_id, Unset):
        json_crm_contact_id = str(crm_contact_id)
    params["crmContactId"] = json_crm_contact_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/suppliers",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SupplierListResult | None:
    if response.status_code == 200:
        response_200 = SupplierListResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SupplierListResult]:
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
    category_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    smart_view: str | Unset = UNSET,
    partner_type: str | Unset = UNSET,
    total_purchase_from: float | Unset = UNSET,
    total_purchase_to: float | Unset = UNSET,
    debt_from: float | Unset = UNSET,
    debt_to: float | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,

) -> Response[SupplierListResult]:
    """ Danh sách nhà cung cấp, có tìm kiếm và phân trang.

    Args:
        search (str | Unset):
        status (str | Unset):
        category_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        smart_view (str | Unset):
        partner_type (str | Unset):
        total_purchase_from (float | Unset):
        total_purchase_to (float | Unset):
        debt_from (float | Unset):
        debt_to (float | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        crm_contact_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SupplierListResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
category_id=category_id,
page_number=page_number,
page_size=page_size,
smart_view=smart_view,
partner_type=partner_type,
total_purchase_from=total_purchase_from,
total_purchase_to=total_purchase_to,
debt_from=debt_from,
debt_to=debt_to,
sort_by=sort_by,
sort_dir=sort_dir,
crm_contact_id=crm_contact_id,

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
    category_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    smart_view: str | Unset = UNSET,
    partner_type: str | Unset = UNSET,
    total_purchase_from: float | Unset = UNSET,
    total_purchase_to: float | Unset = UNSET,
    debt_from: float | Unset = UNSET,
    debt_to: float | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,

) -> SupplierListResult | None:
    """ Danh sách nhà cung cấp, có tìm kiếm và phân trang.

    Args:
        search (str | Unset):
        status (str | Unset):
        category_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        smart_view (str | Unset):
        partner_type (str | Unset):
        total_purchase_from (float | Unset):
        total_purchase_to (float | Unset):
        debt_from (float | Unset):
        debt_to (float | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        crm_contact_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SupplierListResult
     """


    return sync_detailed(
        client=client,
search=search,
status=status,
category_id=category_id,
page_number=page_number,
page_size=page_size,
smart_view=smart_view,
partner_type=partner_type,
total_purchase_from=total_purchase_from,
total_purchase_to=total_purchase_to,
debt_from=debt_from,
debt_to=debt_to,
sort_by=sort_by,
sort_dir=sort_dir,
crm_contact_id=crm_contact_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    smart_view: str | Unset = UNSET,
    partner_type: str | Unset = UNSET,
    total_purchase_from: float | Unset = UNSET,
    total_purchase_to: float | Unset = UNSET,
    debt_from: float | Unset = UNSET,
    debt_to: float | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,

) -> Response[SupplierListResult]:
    """ Danh sách nhà cung cấp, có tìm kiếm và phân trang.

    Args:
        search (str | Unset):
        status (str | Unset):
        category_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        smart_view (str | Unset):
        partner_type (str | Unset):
        total_purchase_from (float | Unset):
        total_purchase_to (float | Unset):
        debt_from (float | Unset):
        debt_to (float | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        crm_contact_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SupplierListResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
category_id=category_id,
page_number=page_number,
page_size=page_size,
smart_view=smart_view,
partner_type=partner_type,
total_purchase_from=total_purchase_from,
total_purchase_to=total_purchase_to,
debt_from=debt_from,
debt_to=debt_to,
sort_by=sort_by,
sort_dir=sort_dir,
crm_contact_id=crm_contact_id,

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
    category_id: UUID | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    smart_view: str | Unset = UNSET,
    partner_type: str | Unset = UNSET,
    total_purchase_from: float | Unset = UNSET,
    total_purchase_to: float | Unset = UNSET,
    debt_from: float | Unset = UNSET,
    debt_to: float | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,

) -> SupplierListResult | None:
    """ Danh sách nhà cung cấp, có tìm kiếm và phân trang.

    Args:
        search (str | Unset):
        status (str | Unset):
        category_id (UUID | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        smart_view (str | Unset):
        partner_type (str | Unset):
        total_purchase_from (float | Unset):
        total_purchase_to (float | Unset):
        debt_from (float | Unset):
        debt_to (float | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        crm_contact_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SupplierListResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
status=status,
category_id=category_id,
page_number=page_number,
page_size=page_size,
smart_view=smart_view,
partner_type=partner_type,
total_purchase_from=total_purchase_from,
total_purchase_to=total_purchase_to,
debt_from=debt_from,
debt_to=debt_to,
sort_by=sort_by,
sort_dir=sort_dir,
crm_contact_id=crm_contact_id,

    )).parsed
