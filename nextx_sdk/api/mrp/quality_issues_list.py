from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.quality_issue_summary_dto_paged_result import QualityIssueSummaryDtoPagedResult
from ...models.quality_issues_list_severity_item import check_quality_issues_list_severity_item
from ...models.quality_issues_list_severity_item import QualityIssuesListSeverityItem
from ...models.quality_issues_list_source_item import check_quality_issues_list_source_item
from ...models.quality_issues_list_source_item import QualityIssuesListSourceItem
from ...models.quality_issues_list_step_item import check_quality_issues_list_step_item
from ...models.quality_issues_list_step_item import QualityIssuesListStepItem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    step: list[QualityIssuesListStepItem] | Unset = UNSET,
    severity: list[QualityIssuesListSeverityItem] | Unset = UNSET,
    source: list[QualityIssuesListSourceItem] | Unset = UNSET,
    open_only: bool | Unset = False,
    owner_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    inspection_id: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_step: list[str] | Unset = UNSET
    if not isinstance(step, Unset):
        json_step = []
        for step_item_data in step:
            step_item: str = step_item_data
            json_step.append(step_item)


    params["step"] = json_step

    json_severity: list[str] | Unset = UNSET
    if not isinstance(severity, Unset):
        json_severity = []
        for severity_item_data in severity:
            severity_item: str = severity_item_data
            json_severity.append(severity_item)


    params["severity"] = json_severity

    json_source: list[str] | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = []
        for source_item_data in source:
            source_item: str = source_item_data
            json_source.append(source_item)


    params["source"] = json_source

    params["openOnly"] = open_only

    json_owner_id: str | Unset = UNSET
    if not isinstance(owner_id, Unset):
        json_owner_id = str(owner_id)
    params["ownerId"] = json_owner_id

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_supplier_id: str | Unset = UNSET
    if not isinstance(supplier_id, Unset):
        json_supplier_id = str(supplier_id)
    params["supplierId"] = json_supplier_id

    json_inspection_id: str | Unset = UNSET
    if not isinstance(inspection_id, Unset):
        json_inspection_id = str(inspection_id)
    params["inspectionId"] = json_inspection_id

    json_order_id: str | Unset = UNSET
    if not isinstance(order_id, Unset):
        json_order_id = str(order_id)
    params["orderId"] = json_order_id

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/quality/issues",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> QualityIssueSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = QualityIssueSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[QualityIssueSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    step: list[QualityIssuesListStepItem] | Unset = UNSET,
    severity: list[QualityIssuesListSeverityItem] | Unset = UNSET,
    source: list[QualityIssuesListSourceItem] | Unset = UNSET,
    open_only: bool | Unset = False,
    owner_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    inspection_id: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[QualityIssueSummaryDtoPagedResult]:
    """ Danh sách sự cố chất lượng.

    Args:
        step (list[QualityIssuesListStepItem] | Unset):
        severity (list[QualityIssuesListSeverityItem] | Unset):
        source (list[QualityIssuesListSourceItem] | Unset):
        open_only (bool | Unset):  Default: False.
        owner_id (UUID | Unset):
        product_id (UUID | Unset):
        supplier_id (UUID | Unset):
        inspection_id (UUID | Unset):
        order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QualityIssueSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        step=step,
severity=severity,
source=source,
open_only=open_only,
owner_id=owner_id,
product_id=product_id,
supplier_id=supplier_id,
inspection_id=inspection_id,
order_id=order_id,
from_=from_,
to=to,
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
    step: list[QualityIssuesListStepItem] | Unset = UNSET,
    severity: list[QualityIssuesListSeverityItem] | Unset = UNSET,
    source: list[QualityIssuesListSourceItem] | Unset = UNSET,
    open_only: bool | Unset = False,
    owner_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    inspection_id: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> QualityIssueSummaryDtoPagedResult | None:
    """ Danh sách sự cố chất lượng.

    Args:
        step (list[QualityIssuesListStepItem] | Unset):
        severity (list[QualityIssuesListSeverityItem] | Unset):
        source (list[QualityIssuesListSourceItem] | Unset):
        open_only (bool | Unset):  Default: False.
        owner_id (UUID | Unset):
        product_id (UUID | Unset):
        supplier_id (UUID | Unset):
        inspection_id (UUID | Unset):
        order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QualityIssueSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
step=step,
severity=severity,
source=source,
open_only=open_only,
owner_id=owner_id,
product_id=product_id,
supplier_id=supplier_id,
inspection_id=inspection_id,
order_id=order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    step: list[QualityIssuesListStepItem] | Unset = UNSET,
    severity: list[QualityIssuesListSeverityItem] | Unset = UNSET,
    source: list[QualityIssuesListSourceItem] | Unset = UNSET,
    open_only: bool | Unset = False,
    owner_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    inspection_id: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[QualityIssueSummaryDtoPagedResult]:
    """ Danh sách sự cố chất lượng.

    Args:
        step (list[QualityIssuesListStepItem] | Unset):
        severity (list[QualityIssuesListSeverityItem] | Unset):
        source (list[QualityIssuesListSourceItem] | Unset):
        open_only (bool | Unset):  Default: False.
        owner_id (UUID | Unset):
        product_id (UUID | Unset):
        supplier_id (UUID | Unset):
        inspection_id (UUID | Unset):
        order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QualityIssueSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        step=step,
severity=severity,
source=source,
open_only=open_only,
owner_id=owner_id,
product_id=product_id,
supplier_id=supplier_id,
inspection_id=inspection_id,
order_id=order_id,
from_=from_,
to=to,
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
    step: list[QualityIssuesListStepItem] | Unset = UNSET,
    severity: list[QualityIssuesListSeverityItem] | Unset = UNSET,
    source: list[QualityIssuesListSourceItem] | Unset = UNSET,
    open_only: bool | Unset = False,
    owner_id: UUID | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    supplier_id: UUID | Unset = UNSET,
    inspection_id: UUID | Unset = UNSET,
    order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> QualityIssueSummaryDtoPagedResult | None:
    """ Danh sách sự cố chất lượng.

    Args:
        step (list[QualityIssuesListStepItem] | Unset):
        severity (list[QualityIssuesListSeverityItem] | Unset):
        source (list[QualityIssuesListSourceItem] | Unset):
        open_only (bool | Unset):  Default: False.
        owner_id (UUID | Unset):
        product_id (UUID | Unset):
        supplier_id (UUID | Unset):
        inspection_id (UUID | Unset):
        order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QualityIssueSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
step=step,
severity=severity,
source=source,
open_only=open_only,
owner_id=owner_id,
product_id=product_id,
supplier_id=supplier_id,
inspection_id=inspection_id,
order_id=order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    )).parsed
