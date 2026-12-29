from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.attendance_grid_dto import AttendanceGridDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    year: int,
    month: int,
    *,
    org_unit_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_position_id: str | Unset = UNSET
    if not isinstance(position_id, Unset):
        json_position_id = str(position_id)
    params["positionId"] = json_position_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/grid/{year}/{month}".format(year=quote(str(year), safe=""),month=quote(str(month), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AttendanceGridDto | None:
    if response.status_code == 200:
        response_200 = AttendanceGridDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AttendanceGridDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    year: int,
    month: int,
    *,
    client: AuthenticatedClient | Client,
    org_unit_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[AttendanceGridDto]:
    """ Bảng chấm công của tháng: mỗi người một dòng, mỗi ngày một cột.

    Args:
        year (int):
        month (int):
        org_unit_id (UUID | Unset):
        employee_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttendanceGridDto]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
org_unit_id=org_unit_id,
employee_id=employee_id,
search=search,
page=page,
page_size=page_size,
branch_id=branch_id,
position_id=position_id,
all_branches=all_branches,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    year: int,
    month: int,
    *,
    client: AuthenticatedClient | Client,
    org_unit_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> AttendanceGridDto | None:
    """ Bảng chấm công của tháng: mỗi người một dòng, mỗi ngày một cột.

    Args:
        year (int):
        month (int):
        org_unit_id (UUID | Unset):
        employee_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttendanceGridDto
     """


    return sync_detailed(
        year=year,
month=month,
client=client,
org_unit_id=org_unit_id,
employee_id=employee_id,
search=search,
page=page,
page_size=page_size,
branch_id=branch_id,
position_id=position_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    year: int,
    month: int,
    *,
    client: AuthenticatedClient | Client,
    org_unit_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[AttendanceGridDto]:
    """ Bảng chấm công của tháng: mỗi người một dòng, mỗi ngày một cột.

    Args:
        year (int):
        month (int):
        org_unit_id (UUID | Unset):
        employee_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttendanceGridDto]
     """


    kwargs = _get_kwargs(
        year=year,
month=month,
org_unit_id=org_unit_id,
employee_id=employee_id,
search=search,
page=page,
page_size=page_size,
branch_id=branch_id,
position_id=position_id,
all_branches=all_branches,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    year: int,
    month: int,
    *,
    client: AuthenticatedClient | Client,
    org_unit_id: UUID | Unset = UNSET,
    employee_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> AttendanceGridDto | None:
    """ Bảng chấm công của tháng: mỗi người một dòng, mỗi ngày một cột.

    Args:
        year (int):
        month (int):
        org_unit_id (UUID | Unset):
        employee_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        position_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttendanceGridDto
     """


    return (await asyncio_detailed(
        year=year,
month=month,
client=client,
org_unit_id=org_unit_id,
employee_id=employee_id,
search=search,
page=page,
page_size=page_size,
branch_id=branch_id,
position_id=position_id,
all_branches=all_branches,

    )).parsed
