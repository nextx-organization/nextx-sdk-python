from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.inspection_summary_dto_paged_result import InspectionSummaryDtoPagedResult
from ...models.quality_inspections_list_point_item import check_quality_inspections_list_point_item
from ...models.quality_inspections_list_point_item import QualityInspectionsListPointItem
from ...models.quality_inspections_list_result_item import check_quality_inspections_list_result_item
from ...models.quality_inspections_list_result_item import QualityInspectionsListResultItem
from ...models.quality_inspections_list_status_item import check_quality_inspections_list_status_item
from ...models.quality_inspections_list_status_item import QualityInspectionsListStatusItem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    point: list[QualityInspectionsListPointItem] | Unset = UNSET,
    status: list[QualityInspectionsListStatusItem] | Unset = UNSET,
    result: list[QualityInspectionsListResultItem] | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_point: list[str] | Unset = UNSET
    if not isinstance(point, Unset):
        json_point = []
        for point_item_data in point:
            point_item: str = point_item_data
            json_point.append(point_item)


    params["point"] = json_point

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_result: list[str] | Unset = UNSET
    if not isinstance(result, Unset):
        json_result = []
        for result_item_data in result:
            result_item: str = result_item_data
            json_result.append(result_item)


    params["result"] = json_result

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_order_id: str | Unset = UNSET
    if not isinstance(order_id, Unset):
        json_order_id = str(order_id)
    params["orderId"] = json_order_id

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/quality/inspections",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> InspectionSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = InspectionSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[InspectionSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    point: list[QualityInspectionsListPointItem] | Unset = UNSET,
    status: list[QualityInspectionsListStatusItem] | Unset = UNSET,
    result: list[QualityInspectionsListResultItem] | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[InspectionSummaryDtoPagedResult]:
    """ Danh sách phiếu kiểm chất lượng.

    Args:
        point (list[QualityInspectionsListPointItem] | Unset):
        status (list[QualityInspectionsListStatusItem] | Unset):
        result (list[QualityInspectionsListResultItem] | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        order_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InspectionSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        point=point,
status=status,
result=result,
from_=from_,
to=to,
order_id=order_id,
product_id=product_id,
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
    point: list[QualityInspectionsListPointItem] | Unset = UNSET,
    status: list[QualityInspectionsListStatusItem] | Unset = UNSET,
    result: list[QualityInspectionsListResultItem] | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> InspectionSummaryDtoPagedResult | None:
    """ Danh sách phiếu kiểm chất lượng.

    Args:
        point (list[QualityInspectionsListPointItem] | Unset):
        status (list[QualityInspectionsListStatusItem] | Unset):
        result (list[QualityInspectionsListResultItem] | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        order_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InspectionSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
point=point,
status=status,
result=result,
from_=from_,
to=to,
order_id=order_id,
product_id=product_id,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    point: list[QualityInspectionsListPointItem] | Unset = UNSET,
    status: list[QualityInspectionsListStatusItem] | Unset = UNSET,
    result: list[QualityInspectionsListResultItem] | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[InspectionSummaryDtoPagedResult]:
    """ Danh sách phiếu kiểm chất lượng.

    Args:
        point (list[QualityInspectionsListPointItem] | Unset):
        status (list[QualityInspectionsListStatusItem] | Unset):
        result (list[QualityInspectionsListResultItem] | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        order_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InspectionSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        point=point,
status=status,
result=result,
from_=from_,
to=to,
order_id=order_id,
product_id=product_id,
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
    point: list[QualityInspectionsListPointItem] | Unset = UNSET,
    status: list[QualityInspectionsListStatusItem] | Unset = UNSET,
    result: list[QualityInspectionsListResultItem] | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> InspectionSummaryDtoPagedResult | None:
    """ Danh sách phiếu kiểm chất lượng.

    Args:
        point (list[QualityInspectionsListPointItem] | Unset):
        status (list[QualityInspectionsListStatusItem] | Unset):
        result (list[QualityInspectionsListResultItem] | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        order_id (UUID | Unset):
        product_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InspectionSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
point=point,
status=status,
result=result,
from_=from_,
to=to,
order_id=order_id,
product_id=product_id,
search=search,
page=page,
page_size=page_size,

    )).parsed
