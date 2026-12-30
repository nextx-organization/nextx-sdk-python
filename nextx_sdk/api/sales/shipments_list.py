from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_shipment_list_dto import PagedResultOfShipmentListDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    carrier_code: str | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_cod: bool | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    cod_unsettled: bool | Unset = UNSET,
    delivered_from: datetime.datetime | Unset = UNSET,
    delivered_to: datetime.datetime | Unset = UNSET,
    cod_transferred: bool | Unset = UNSET,
    order_assigned_to: UUID | Unset = UNSET,
    partner_id: UUID | Unset = UNSET,
    partner_unassigned: bool | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["carrierCode"] = carrier_code

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    params["search"] = search

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    params["hasCod"] = has_cod

    json_created_by: str | Unset = UNSET
    if not isinstance(created_by, Unset):
        json_created_by = str(created_by)
    params["createdBy"] = json_created_by

    json_order_id: str | Unset = UNSET
    if not isinstance(order_id, Unset):
        json_order_id = str(order_id)
    params["orderId"] = json_order_id

    params["codUnsettled"] = cod_unsettled

    json_delivered_from: str | Unset = UNSET
    if not isinstance(delivered_from, Unset):
        json_delivered_from = delivered_from.isoformat()
    params["deliveredFrom"] = json_delivered_from

    json_delivered_to: str | Unset = UNSET
    if not isinstance(delivered_to, Unset):
        json_delivered_to = delivered_to.isoformat()
    params["deliveredTo"] = json_delivered_to

    params["codTransferred"] = cod_transferred

    json_order_assigned_to: str | Unset = UNSET
    if not isinstance(order_assigned_to, Unset):
        json_order_assigned_to = str(order_assigned_to)
    params["orderAssignedTo"] = json_order_assigned_to

    json_partner_id: str | Unset = UNSET
    if not isinstance(partner_id, Unset):
        json_partner_id = str(partner_id)
    params["partnerId"] = json_partner_id

    params["partnerUnassigned"] = partner_unassigned

    params["hasDebt"] = has_debt


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/shipments",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfShipmentListDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfShipmentListDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfShipmentListDto]:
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
    carrier_code: str | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_cod: bool | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    cod_unsettled: bool | Unset = UNSET,
    delivered_from: datetime.datetime | Unset = UNSET,
    delivered_to: datetime.datetime | Unset = UNSET,
    cod_transferred: bool | Unset = UNSET,
    order_assigned_to: UUID | Unset = UNSET,
    partner_id: UUID | Unset = UNSET,
    partner_unassigned: bool | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> Response[PagedResultOfShipmentListDto]:
    """ Danh sách vận đơn, kèm phí giao và tiền thu hộ.

    Args:
        status (str | Unset):
        carrier_code (str | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_cod (bool | Unset):
        created_by (UUID | Unset):
        order_id (UUID | Unset):
        cod_unsettled (bool | Unset):
        delivered_from (datetime.datetime | Unset):
        delivered_to (datetime.datetime | Unset):
        cod_transferred (bool | Unset):
        order_assigned_to (UUID | Unset):
        partner_id (UUID | Unset):
        partner_unassigned (bool | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfShipmentListDto]
     """


    kwargs = _get_kwargs(
        status=status,
carrier_code=carrier_code,
date_from=date_from,
date_to=date_to,
search=search,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
has_cod=has_cod,
created_by=created_by,
order_id=order_id,
cod_unsettled=cod_unsettled,
delivered_from=delivered_from,
delivered_to=delivered_to,
cod_transferred=cod_transferred,
order_assigned_to=order_assigned_to,
partner_id=partner_id,
partner_unassigned=partner_unassigned,
has_debt=has_debt,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    carrier_code: str | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_cod: bool | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    cod_unsettled: bool | Unset = UNSET,
    delivered_from: datetime.datetime | Unset = UNSET,
    delivered_to: datetime.datetime | Unset = UNSET,
    cod_transferred: bool | Unset = UNSET,
    order_assigned_to: UUID | Unset = UNSET,
    partner_id: UUID | Unset = UNSET,
    partner_unassigned: bool | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> PagedResultOfShipmentListDto | None:
    """ Danh sách vận đơn, kèm phí giao và tiền thu hộ.

    Args:
        status (str | Unset):
        carrier_code (str | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_cod (bool | Unset):
        created_by (UUID | Unset):
        order_id (UUID | Unset):
        cod_unsettled (bool | Unset):
        delivered_from (datetime.datetime | Unset):
        delivered_to (datetime.datetime | Unset):
        cod_transferred (bool | Unset):
        order_assigned_to (UUID | Unset):
        partner_id (UUID | Unset):
        partner_unassigned (bool | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfShipmentListDto
     """


    return sync_detailed(
        client=client,
status=status,
carrier_code=carrier_code,
date_from=date_from,
date_to=date_to,
search=search,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
has_cod=has_cod,
created_by=created_by,
order_id=order_id,
cod_unsettled=cod_unsettled,
delivered_from=delivered_from,
delivered_to=delivered_to,
cod_transferred=cod_transferred,
order_assigned_to=order_assigned_to,
partner_id=partner_id,
partner_unassigned=partner_unassigned,
has_debt=has_debt,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    carrier_code: str | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_cod: bool | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    cod_unsettled: bool | Unset = UNSET,
    delivered_from: datetime.datetime | Unset = UNSET,
    delivered_to: datetime.datetime | Unset = UNSET,
    cod_transferred: bool | Unset = UNSET,
    order_assigned_to: UUID | Unset = UNSET,
    partner_id: UUID | Unset = UNSET,
    partner_unassigned: bool | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> Response[PagedResultOfShipmentListDto]:
    """ Danh sách vận đơn, kèm phí giao và tiền thu hộ.

    Args:
        status (str | Unset):
        carrier_code (str | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_cod (bool | Unset):
        created_by (UUID | Unset):
        order_id (UUID | Unset):
        cod_unsettled (bool | Unset):
        delivered_from (datetime.datetime | Unset):
        delivered_to (datetime.datetime | Unset):
        cod_transferred (bool | Unset):
        order_assigned_to (UUID | Unset):
        partner_id (UUID | Unset):
        partner_unassigned (bool | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfShipmentListDto]
     """


    kwargs = _get_kwargs(
        status=status,
carrier_code=carrier_code,
date_from=date_from,
date_to=date_to,
search=search,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
has_cod=has_cod,
created_by=created_by,
order_id=order_id,
cod_unsettled=cod_unsettled,
delivered_from=delivered_from,
delivered_to=delivered_to,
cod_transferred=cod_transferred,
order_assigned_to=order_assigned_to,
partner_id=partner_id,
partner_unassigned=partner_unassigned,
has_debt=has_debt,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    carrier_code: str | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_cod: bool | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    cod_unsettled: bool | Unset = UNSET,
    delivered_from: datetime.datetime | Unset = UNSET,
    delivered_to: datetime.datetime | Unset = UNSET,
    cod_transferred: bool | Unset = UNSET,
    order_assigned_to: UUID | Unset = UNSET,
    partner_id: UUID | Unset = UNSET,
    partner_unassigned: bool | Unset = UNSET,
    has_debt: bool | Unset = UNSET,

) -> PagedResultOfShipmentListDto | None:
    """ Danh sách vận đơn, kèm phí giao và tiền thu hộ.

    Args:
        status (str | Unset):
        carrier_code (str | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_cod (bool | Unset):
        created_by (UUID | Unset):
        order_id (UUID | Unset):
        cod_unsettled (bool | Unset):
        delivered_from (datetime.datetime | Unset):
        delivered_to (datetime.datetime | Unset):
        cod_transferred (bool | Unset):
        order_assigned_to (UUID | Unset):
        partner_id (UUID | Unset):
        partner_unassigned (bool | Unset):
        has_debt (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfShipmentListDto
     """


    return (await asyncio_detailed(
        client=client,
status=status,
carrier_code=carrier_code,
date_from=date_from,
date_to=date_to,
search=search,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
has_cod=has_cod,
created_by=created_by,
order_id=order_id,
cod_unsettled=cod_unsettled,
delivered_from=delivered_from,
delivered_to=delivered_to,
cod_transferred=cod_transferred,
order_assigned_to=order_assigned_to,
partner_id=partner_id,
partner_unassigned=partner_unassigned,
has_debt=has_debt,

    )).parsed
