from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.staff_status_counts_dto import StaffStatusCountsDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    role: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    all_branches: bool | Unset = UNSET,
    department_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["role"] = role

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_position_id: str | Unset = UNSET
    if not isinstance(position_id, Unset):
        json_position_id = str(position_id)
    params["positionId"] = json_position_id

    params["search"] = search

    params["allBranches"] = all_branches

    json_department_id: str | Unset = UNSET
    if not isinstance(department_id, Unset):
        json_department_id = str(department_id)
    params["departmentId"] = json_department_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/staff/status-counts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | StaffStatusCountsDto | None:
    if response.status_code == 200:
        response_200 = StaffStatusCountsDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | StaffStatusCountsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    role: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    all_branches: bool | Unset = UNSET,
    department_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | StaffStatusCountsDto]:
    """ Số nhân viên phòng tập đang làm, tạm ngưng và đã nghỉ.

    Args:
        role (str | Unset):
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        search (str | Unset):
        all_branches (bool | Unset):
        department_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | StaffStatusCountsDto]
     """


    kwargs = _get_kwargs(
        role=role,
branch_id=branch_id,
position_id=position_id,
search=search,
all_branches=all_branches,
department_id=department_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    role: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    all_branches: bool | Unset = UNSET,
    department_id: UUID | Unset = UNSET,

) -> ProblemDetails | StaffStatusCountsDto | None:
    """ Số nhân viên phòng tập đang làm, tạm ngưng và đã nghỉ.

    Args:
        role (str | Unset):
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        search (str | Unset):
        all_branches (bool | Unset):
        department_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | StaffStatusCountsDto
     """


    return sync_detailed(
        client=client,
role=role,
branch_id=branch_id,
position_id=position_id,
search=search,
all_branches=all_branches,
department_id=department_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    role: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    all_branches: bool | Unset = UNSET,
    department_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | StaffStatusCountsDto]:
    """ Số nhân viên phòng tập đang làm, tạm ngưng và đã nghỉ.

    Args:
        role (str | Unset):
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        search (str | Unset):
        all_branches (bool | Unset):
        department_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | StaffStatusCountsDto]
     """


    kwargs = _get_kwargs(
        role=role,
branch_id=branch_id,
position_id=position_id,
search=search,
all_branches=all_branches,
department_id=department_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    role: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    all_branches: bool | Unset = UNSET,
    department_id: UUID | Unset = UNSET,

) -> ProblemDetails | StaffStatusCountsDto | None:
    """ Số nhân viên phòng tập đang làm, tạm ngưng và đã nghỉ.

    Args:
        role (str | Unset):
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        search (str | Unset):
        all_branches (bool | Unset):
        department_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | StaffStatusCountsDto
     """


    return (await asyncio_detailed(
        client=client,
role=role,
branch_id=branch_id,
position_id=position_id,
search=search,
all_branches=all_branches,
department_id=department_id,

    )).parsed
