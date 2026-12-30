from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_pro_shop_order_summary_dto import PagedResultOfProShopOrderSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    staff_id: UUID | Unset = UNSET,
    customer_type: str | Unset = UNSET,
    sales_sync_status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["search"] = search

    params["status"] = status

    params["paymentState"] = payment_state

    params["paymentMethod"] = payment_method

    json_staff_id: str | Unset = UNSET
    if not isinstance(staff_id, Unset):
        json_staff_id = str(staff_id)
    params["staffId"] = json_staff_id

    params["customerType"] = customer_type

    params["salesSyncStatus"] = sales_sync_status

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/pro-shop/orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfProShopOrderSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfProShopOrderSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfProShopOrderSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    staff_id: UUID | Unset = UNSET,
    customer_type: str | Unset = UNSET,
    sales_sync_status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfProShopOrderSummaryDto]:
    """ Danh sách hoá đơn bán tại quầy.

    Args:
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        status (str | Unset):
        payment_state (str | Unset):
        payment_method (str | Unset):
        staff_id (UUID | Unset):
        customer_type (str | Unset):
        sales_sync_status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfProShopOrderSummaryDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_date=from_date,
to_date=to_date,
search=search,
status=status,
payment_state=payment_state,
payment_method=payment_method,
staff_id=staff_id,
customer_type=customer_type,
sales_sync_status=sales_sync_status,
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
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    staff_id: UUID | Unset = UNSET,
    customer_type: str | Unset = UNSET,
    sales_sync_status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfProShopOrderSummaryDto | None:
    """ Danh sách hoá đơn bán tại quầy.

    Args:
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        status (str | Unset):
        payment_state (str | Unset):
        payment_method (str | Unset):
        staff_id (UUID | Unset):
        customer_type (str | Unset):
        sales_sync_status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfProShopOrderSummaryDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
search=search,
status=status,
payment_state=payment_state,
payment_method=payment_method,
staff_id=staff_id,
customer_type=customer_type,
sales_sync_status=sales_sync_status,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    staff_id: UUID | Unset = UNSET,
    customer_type: str | Unset = UNSET,
    sales_sync_status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfProShopOrderSummaryDto]:
    """ Danh sách hoá đơn bán tại quầy.

    Args:
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        status (str | Unset):
        payment_state (str | Unset):
        payment_method (str | Unset):
        staff_id (UUID | Unset):
        customer_type (str | Unset):
        sales_sync_status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfProShopOrderSummaryDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_date=from_date,
to_date=to_date,
search=search,
status=status,
payment_state=payment_state,
payment_method=payment_method,
staff_id=staff_id,
customer_type=customer_type,
sales_sync_status=sales_sync_status,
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
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    staff_id: UUID | Unset = UNSET,
    customer_type: str | Unset = UNSET,
    sales_sync_status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfProShopOrderSummaryDto | None:
    """ Danh sách hoá đơn bán tại quầy.

    Args:
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        status (str | Unset):
        payment_state (str | Unset):
        payment_method (str | Unset):
        staff_id (UUID | Unset):
        customer_type (str | Unset):
        sales_sync_status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfProShopOrderSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
search=search,
status=status,
payment_state=payment_state,
payment_method=payment_method,
staff_id=staff_id,
customer_type=customer_type,
sales_sync_status=sales_sync_status,
page_number=page_number,
page_size=page_size,

    )).parsed
