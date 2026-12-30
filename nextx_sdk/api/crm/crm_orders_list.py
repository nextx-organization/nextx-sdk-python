from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_order_summary_result_dto import PagedResultOfOrderSummaryResultDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    contact_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    total_min: float | Unset = UNSET,
    total_max: float | Unset = UNSET,
    assigned_to: UUID | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["createdFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["createdTo"] = json_created_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["paymentMethod"] = payment_method

    params["totalMin"] = total_min

    params["totalMax"] = total_max

    json_assigned_to: str | Unset = UNSET
    if not isinstance(assigned_to, Unset):
        json_assigned_to = str(assigned_to)
    params["assignedTo"] = json_assigned_to

    params["paymentStatus"] = payment_status

    params["keyword"] = keyword

    params["status"] = status

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfOrderSummaryResultDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfOrderSummaryResultDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfOrderSummaryResultDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    contact_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    total_min: float | Unset = UNSET,
    total_max: float | Unset = UNSET,
    assigned_to: UUID | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfOrderSummaryResultDto]:
    """ Danh sách đơn hàng của khách, lọc theo khách, chi nhánh, nhân viên, trạng thái và khoảng tiền.

    Args:
        contact_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        payment_method (str | Unset):
        total_min (float | Unset):
        total_max (float | Unset):
        assigned_to (UUID | Unset):
        payment_status (str | Unset):
        keyword (str | Unset):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfOrderSummaryResultDto]
     """


    kwargs = _get_kwargs(
        contact_id=contact_id,
created_from=created_from,
created_to=created_to,
branch_id=branch_id,
payment_method=payment_method,
total_min=total_min,
total_max=total_max,
assigned_to=assigned_to,
payment_status=payment_status,
keyword=keyword,
status=status,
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
    contact_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    total_min: float | Unset = UNSET,
    total_max: float | Unset = UNSET,
    assigned_to: UUID | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfOrderSummaryResultDto | None:
    """ Danh sách đơn hàng của khách, lọc theo khách, chi nhánh, nhân viên, trạng thái và khoảng tiền.

    Args:
        contact_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        payment_method (str | Unset):
        total_min (float | Unset):
        total_max (float | Unset):
        assigned_to (UUID | Unset):
        payment_status (str | Unset):
        keyword (str | Unset):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfOrderSummaryResultDto
     """


    return sync_detailed(
        client=client,
contact_id=contact_id,
created_from=created_from,
created_to=created_to,
branch_id=branch_id,
payment_method=payment_method,
total_min=total_min,
total_max=total_max,
assigned_to=assigned_to,
payment_status=payment_status,
keyword=keyword,
status=status,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    contact_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    total_min: float | Unset = UNSET,
    total_max: float | Unset = UNSET,
    assigned_to: UUID | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfOrderSummaryResultDto]:
    """ Danh sách đơn hàng của khách, lọc theo khách, chi nhánh, nhân viên, trạng thái và khoảng tiền.

    Args:
        contact_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        payment_method (str | Unset):
        total_min (float | Unset):
        total_max (float | Unset):
        assigned_to (UUID | Unset):
        payment_status (str | Unset):
        keyword (str | Unset):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfOrderSummaryResultDto]
     """


    kwargs = _get_kwargs(
        contact_id=contact_id,
created_from=created_from,
created_to=created_to,
branch_id=branch_id,
payment_method=payment_method,
total_min=total_min,
total_max=total_max,
assigned_to=assigned_to,
payment_status=payment_status,
keyword=keyword,
status=status,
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
    contact_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    total_min: float | Unset = UNSET,
    total_max: float | Unset = UNSET,
    assigned_to: UUID | Unset = UNSET,
    payment_status: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfOrderSummaryResultDto | None:
    """ Danh sách đơn hàng của khách, lọc theo khách, chi nhánh, nhân viên, trạng thái và khoảng tiền.

    Args:
        contact_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        payment_method (str | Unset):
        total_min (float | Unset):
        total_max (float | Unset):
        assigned_to (UUID | Unset):
        payment_status (str | Unset):
        keyword (str | Unset):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfOrderSummaryResultDto
     """


    return (await asyncio_detailed(
        client=client,
contact_id=contact_id,
created_from=created_from,
created_to=created_to,
branch_id=branch_id,
payment_method=payment_method,
total_min=total_min,
total_max=total_max,
assigned_to=assigned_to,
payment_status=payment_status,
keyword=keyword,
status=status,
page_number=page_number,
page_size=page_size,

    )).parsed
