from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.performance_goal_dto import PerformanceGoalDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    cycle_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    parent_goal_id: UUID | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_cycle_id: str | Unset = UNSET
    if not isinstance(cycle_id, Unset):
        json_cycle_id = str(cycle_id)
    params["cycleId"] = json_cycle_id

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    json_parent_goal_id: str | Unset = UNSET
    if not isinstance(parent_goal_id, Unset):
        json_parent_goal_id = str(parent_goal_id)
    params["parentGoalId"] = json_parent_goal_id

    params["rootsOnly"] = roots_only

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/performance/goals",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[PerformanceGoalDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = PerformanceGoalDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[PerformanceGoalDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cycle_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    parent_goal_id: UUID | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[list[PerformanceGoalDto]]:
    """ Danh sách mục tiêu, lọc theo kỳ đánh giá và nhân viên.

    Args:
        cycle_id (UUID | Unset):
        employee_id (UUID | Unset):
        parent_goal_id (UUID | Unset):
        roots_only (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PerformanceGoalDto]]
     """


    kwargs = _get_kwargs(
        cycle_id=cycle_id,
employee_id=employee_id,
parent_goal_id=parent_goal_id,
roots_only=roots_only,
branch_id=branch_id,
all_branches=all_branches,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    cycle_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    parent_goal_id: UUID | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> list[PerformanceGoalDto] | None:
    """ Danh sách mục tiêu, lọc theo kỳ đánh giá và nhân viên.

    Args:
        cycle_id (UUID | Unset):
        employee_id (UUID | Unset):
        parent_goal_id (UUID | Unset):
        roots_only (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PerformanceGoalDto]
     """


    return sync_detailed(
        client=client,
cycle_id=cycle_id,
employee_id=employee_id,
parent_goal_id=parent_goal_id,
roots_only=roots_only,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cycle_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    parent_goal_id: UUID | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[list[PerformanceGoalDto]]:
    """ Danh sách mục tiêu, lọc theo kỳ đánh giá và nhân viên.

    Args:
        cycle_id (UUID | Unset):
        employee_id (UUID | Unset):
        parent_goal_id (UUID | Unset):
        roots_only (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PerformanceGoalDto]]
     """


    kwargs = _get_kwargs(
        cycle_id=cycle_id,
employee_id=employee_id,
parent_goal_id=parent_goal_id,
roots_only=roots_only,
branch_id=branch_id,
all_branches=all_branches,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cycle_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    parent_goal_id: UUID | Unset = UNSET,
    roots_only: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> list[PerformanceGoalDto] | None:
    """ Danh sách mục tiêu, lọc theo kỳ đánh giá và nhân viên.

    Args:
        cycle_id (UUID | Unset):
        employee_id (UUID | Unset):
        parent_goal_id (UUID | Unset):
        roots_only (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PerformanceGoalDto]
     """


    return (await asyncio_detailed(
        client=client,
cycle_id=cycle_id,
employee_id=employee_id,
parent_goal_id=parent_goal_id,
roots_only=roots_only,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
