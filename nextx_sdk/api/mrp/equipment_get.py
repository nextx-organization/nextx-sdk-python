from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.equipment_dto_paged_result import EquipmentDtoPagedResult
from ...models.equipment_get_condition import check_equipment_get_condition
from ...models.equipment_get_condition import EquipmentGetCondition
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    condition: EquipmentGetCondition | Unset = UNSET,
    station_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    plan_overdue: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    json_condition: str | Unset = UNSET
    if not isinstance(condition, Unset):
        json_condition = condition

    params["condition"] = json_condition

    json_station_id: str | Unset = UNSET
    if not isinstance(station_id, Unset):
        json_station_id = str(station_id)
    params["stationId"] = json_station_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["planOverdue"] = plan_overdue

    params["includeRetired"] = include_retired

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/equipment",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> EquipmentDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = EquipmentDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[EquipmentDtoPagedResult]:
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
    condition: EquipmentGetCondition | Unset = UNSET,
    station_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    plan_overdue: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[EquipmentDtoPagedResult]:
    """ Danh sách máy móc: chi nhánh, tình trạng và giờ máy đã chạy.

    Args:
        search (str | Unset):
        condition (EquipmentGetCondition | Unset):
        station_id (UUID | Unset):
        branch_id (UUID | Unset):
        plan_overdue (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EquipmentDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
condition=condition,
station_id=station_id,
branch_id=branch_id,
plan_overdue=plan_overdue,
include_retired=include_retired,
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
    search: str | Unset = UNSET,
    condition: EquipmentGetCondition | Unset = UNSET,
    station_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    plan_overdue: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> EquipmentDtoPagedResult | None:
    """ Danh sách máy móc: chi nhánh, tình trạng và giờ máy đã chạy.

    Args:
        search (str | Unset):
        condition (EquipmentGetCondition | Unset):
        station_id (UUID | Unset):
        branch_id (UUID | Unset):
        plan_overdue (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EquipmentDtoPagedResult
     """


    return sync_detailed(
        client=client,
search=search,
condition=condition,
station_id=station_id,
branch_id=branch_id,
plan_overdue=plan_overdue,
include_retired=include_retired,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    condition: EquipmentGetCondition | Unset = UNSET,
    station_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    plan_overdue: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[EquipmentDtoPagedResult]:
    """ Danh sách máy móc: chi nhánh, tình trạng và giờ máy đã chạy.

    Args:
        search (str | Unset):
        condition (EquipmentGetCondition | Unset):
        station_id (UUID | Unset):
        branch_id (UUID | Unset):
        plan_overdue (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EquipmentDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
condition=condition,
station_id=station_id,
branch_id=branch_id,
plan_overdue=plan_overdue,
include_retired=include_retired,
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
    search: str | Unset = UNSET,
    condition: EquipmentGetCondition | Unset = UNSET,
    station_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    plan_overdue: bool | Unset = False,
    include_retired: bool | Unset = False,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> EquipmentDtoPagedResult | None:
    """ Danh sách máy móc: chi nhánh, tình trạng và giờ máy đã chạy.

    Args:
        search (str | Unset):
        condition (EquipmentGetCondition | Unset):
        station_id (UUID | Unset):
        branch_id (UUID | Unset):
        plan_overdue (bool | Unset):  Default: False.
        include_retired (bool | Unset):  Default: False.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EquipmentDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
condition=condition,
station_id=station_id,
branch_id=branch_id,
plan_overdue=plan_overdue,
include_retired=include_retired,
page=page,
page_size=page_size,

    )).parsed
