from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pro_shop_orders_summary_dto import ProShopOrdersSummaryDto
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


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/pro-shop/orders/summary",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProShopOrdersSummaryDto | None:
    if response.status_code == 200:
        response_200 = ProShopOrdersSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProShopOrdersSummaryDto]:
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

) -> Response[ProShopOrdersSummaryDto]:
    """ Tổng số hoá đơn, doanh thu, giảm giá và còn nợ của quầy.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProShopOrdersSummaryDto]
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

) -> ProShopOrdersSummaryDto | None:
    """ Tổng số hoá đơn, doanh thu, giảm giá và còn nợ của quầy.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProShopOrdersSummaryDto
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

) -> Response[ProShopOrdersSummaryDto]:
    """ Tổng số hoá đơn, doanh thu, giảm giá và còn nợ của quầy.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProShopOrdersSummaryDto]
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

) -> ProShopOrdersSummaryDto | None:
    """ Tổng số hoá đơn, doanh thu, giảm giá và còn nợ của quầy.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProShopOrdersSummaryDto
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

    )).parsed
