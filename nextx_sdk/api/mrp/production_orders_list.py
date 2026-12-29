from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.production_order_summary_dto_paged_result import ProductionOrderSummaryDtoPagedResult
from ...models.production_orders_list_kind import check_production_orders_list_kind
from ...models.production_orders_list_kind import ProductionOrdersListKind
from ...models.production_orders_list_status import check_production_orders_list_status
from ...models.production_orders_list_status import ProductionOrdersListStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    status: ProductionOrdersListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    workcenter_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    by_priority: bool | Unset = False,
    kind: ProductionOrdersListKind | Unset = UNSET,
    tree_roots: bool | Unset = False,
    project_id: UUID | Unset = UNSET,
    status_tag_id: UUID | Unset = UNSET,
    is_locked: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_workcenter_id: str | Unset = UNSET
    if not isinstance(workcenter_id, Unset):
        json_workcenter_id = str(workcenter_id)
    params["workcenterId"] = json_workcenter_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size

    params["byPriority"] = by_priority

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    params["treeRoots"] = tree_roots

    json_project_id: str | Unset = UNSET
    if not isinstance(project_id, Unset):
        json_project_id = str(project_id)
    params["projectId"] = json_project_id

    json_status_tag_id: str | Unset = UNSET
    if not isinstance(status_tag_id, Unset):
        json_status_tag_id = str(status_tag_id)
    params["statusTagId"] = json_status_tag_id

    params["isLocked"] = is_locked


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/production-orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProductionOrderSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = ProductionOrderSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProductionOrderSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ProductionOrdersListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    workcenter_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    by_priority: bool | Unset = False,
    kind: ProductionOrdersListKind | Unset = UNSET,
    tree_roots: bool | Unset = False,
    project_id: UUID | Unset = UNSET,
    status_tag_id: UUID | Unset = UNSET,
    is_locked: bool | Unset = UNSET,

) -> Response[ProductionOrderSummaryDtoPagedResult]:
    """ Danh sách lệnh sản xuất, lọc theo trạng thái, sản phẩm, phân xưởng và chi nhánh.

    Args:
        status (ProductionOrdersListStatus | Unset):
        product_id (UUID | Unset):
        workcenter_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        by_priority (bool | Unset):  Default: False.
        kind (ProductionOrdersListKind | Unset):
        tree_roots (bool | Unset):  Default: False.
        project_id (UUID | Unset):
        status_tag_id (UUID | Unset):
        is_locked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductionOrderSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
product_id=product_id,
workcenter_id=workcenter_id,
branch_id=branch_id,
search=search,
page=page,
page_size=page_size,
by_priority=by_priority,
kind=kind,
tree_roots=tree_roots,
project_id=project_id,
status_tag_id=status_tag_id,
is_locked=is_locked,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: ProductionOrdersListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    workcenter_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    by_priority: bool | Unset = False,
    kind: ProductionOrdersListKind | Unset = UNSET,
    tree_roots: bool | Unset = False,
    project_id: UUID | Unset = UNSET,
    status_tag_id: UUID | Unset = UNSET,
    is_locked: bool | Unset = UNSET,

) -> ProductionOrderSummaryDtoPagedResult | None:
    """ Danh sách lệnh sản xuất, lọc theo trạng thái, sản phẩm, phân xưởng và chi nhánh.

    Args:
        status (ProductionOrdersListStatus | Unset):
        product_id (UUID | Unset):
        workcenter_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        by_priority (bool | Unset):  Default: False.
        kind (ProductionOrdersListKind | Unset):
        tree_roots (bool | Unset):  Default: False.
        project_id (UUID | Unset):
        status_tag_id (UUID | Unset):
        is_locked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductionOrderSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
status=status,
product_id=product_id,
workcenter_id=workcenter_id,
branch_id=branch_id,
search=search,
page=page,
page_size=page_size,
by_priority=by_priority,
kind=kind,
tree_roots=tree_roots,
project_id=project_id,
status_tag_id=status_tag_id,
is_locked=is_locked,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ProductionOrdersListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    workcenter_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    by_priority: bool | Unset = False,
    kind: ProductionOrdersListKind | Unset = UNSET,
    tree_roots: bool | Unset = False,
    project_id: UUID | Unset = UNSET,
    status_tag_id: UUID | Unset = UNSET,
    is_locked: bool | Unset = UNSET,

) -> Response[ProductionOrderSummaryDtoPagedResult]:
    """ Danh sách lệnh sản xuất, lọc theo trạng thái, sản phẩm, phân xưởng và chi nhánh.

    Args:
        status (ProductionOrdersListStatus | Unset):
        product_id (UUID | Unset):
        workcenter_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        by_priority (bool | Unset):  Default: False.
        kind (ProductionOrdersListKind | Unset):
        tree_roots (bool | Unset):  Default: False.
        project_id (UUID | Unset):
        status_tag_id (UUID | Unset):
        is_locked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductionOrderSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
product_id=product_id,
workcenter_id=workcenter_id,
branch_id=branch_id,
search=search,
page=page,
page_size=page_size,
by_priority=by_priority,
kind=kind,
tree_roots=tree_roots,
project_id=project_id,
status_tag_id=status_tag_id,
is_locked=is_locked,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: ProductionOrdersListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    workcenter_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    by_priority: bool | Unset = False,
    kind: ProductionOrdersListKind | Unset = UNSET,
    tree_roots: bool | Unset = False,
    project_id: UUID | Unset = UNSET,
    status_tag_id: UUID | Unset = UNSET,
    is_locked: bool | Unset = UNSET,

) -> ProductionOrderSummaryDtoPagedResult | None:
    """ Danh sách lệnh sản xuất, lọc theo trạng thái, sản phẩm, phân xưởng và chi nhánh.

    Args:
        status (ProductionOrdersListStatus | Unset):
        product_id (UUID | Unset):
        workcenter_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        by_priority (bool | Unset):  Default: False.
        kind (ProductionOrdersListKind | Unset):
        tree_roots (bool | Unset):  Default: False.
        project_id (UUID | Unset):
        status_tag_id (UUID | Unset):
        is_locked (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductionOrderSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
status=status,
product_id=product_id,
workcenter_id=workcenter_id,
branch_id=branch_id,
search=search,
page=page,
page_size=page_size,
by_priority=by_priority,
kind=kind,
tree_roots=tree_roots,
project_id=project_id,
status_tag_id=status_tag_id,
is_locked=is_locked,

    )).parsed
