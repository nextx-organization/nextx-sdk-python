from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.employees_list_employee_type import check_employees_list_employee_type
from ...models.employees_list_employee_type import EmployeesListEmployeeType
from ...models.employees_list_gender import check_employees_list_gender
from ...models.employees_list_gender import EmployeesListGender
from ...models.employees_list_status import check_employees_list_status
from ...models.employees_list_status import EmployeesListStatus
from ...models.paged_result_of_employee_list_item_dto import PagedResultOfEmployeeListItemDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: EmployeesListStatus | Unset = UNSET,
    employee_type: EmployeesListEmployeeType | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    current_only: bool | Unset = UNSET,
    gender: EmployeesListGender | Unset = UNSET,
    join_date_from: datetime.date | Unset = UNSET,
    join_date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    probation_ending_in_days: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_employee_type: str | Unset = UNSET
    if not isinstance(employee_type, Unset):
        json_employee_type = employee_type

    params["employeeType"] = json_employee_type

    json_position_id: str | Unset = UNSET
    if not isinstance(position_id, Unset):
        json_position_id = str(position_id)
    params["positionId"] = json_position_id

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    params["page"] = page

    params["pageSize"] = page_size

    params["currentOnly"] = current_only

    json_gender: str | Unset = UNSET
    if not isinstance(gender, Unset):
        json_gender = gender

    params["gender"] = json_gender

    json_join_date_from: str | Unset = UNSET
    if not isinstance(join_date_from, Unset):
        json_join_date_from = join_date_from.isoformat()
    params["joinDateFrom"] = json_join_date_from

    json_join_date_to: str | Unset = UNSET
    if not isinstance(join_date_to, Unset):
        json_join_date_to = join_date_to.isoformat()
    params["joinDateTo"] = json_join_date_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    params["probationEndingInDays"] = probation_ending_in_days


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/employees",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfEmployeeListItemDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfEmployeeListItemDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfEmployeeListItemDto | ProblemDetails]:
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
    org_unit_id: UUID | Unset = UNSET,
    status: EmployeesListStatus | Unset = UNSET,
    employee_type: EmployeesListEmployeeType | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    current_only: bool | Unset = UNSET,
    gender: EmployeesListGender | Unset = UNSET,
    join_date_from: datetime.date | Unset = UNSET,
    join_date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    probation_ending_in_days: int | Unset = UNSET,

) -> Response[PagedResultOfEmployeeListItemDto | ProblemDetails]:
    """ Danh sách nhân viên, tự giới hạn theo phạm vi được xem.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        status (EmployeesListStatus | Unset):
        employee_type (EmployeesListEmployeeType | Unset):
        position_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        current_only (bool | Unset):
        gender (EmployeesListGender | Unset):
        join_date_from (datetime.date | Unset):
        join_date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        probation_ending_in_days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfEmployeeListItemDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
org_unit_id=org_unit_id,
status=status,
employee_type=employee_type,
position_id=position_id,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
current_only=current_only,
gender=gender,
join_date_from=join_date_from,
join_date_to=join_date_to,
branch_id=branch_id,
all_branches=all_branches,
probation_ending_in_days=probation_ending_in_days,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: EmployeesListStatus | Unset = UNSET,
    employee_type: EmployeesListEmployeeType | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    current_only: bool | Unset = UNSET,
    gender: EmployeesListGender | Unset = UNSET,
    join_date_from: datetime.date | Unset = UNSET,
    join_date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    probation_ending_in_days: int | Unset = UNSET,

) -> PagedResultOfEmployeeListItemDto | ProblemDetails | None:
    """ Danh sách nhân viên, tự giới hạn theo phạm vi được xem.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        status (EmployeesListStatus | Unset):
        employee_type (EmployeesListEmployeeType | Unset):
        position_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        current_only (bool | Unset):
        gender (EmployeesListGender | Unset):
        join_date_from (datetime.date | Unset):
        join_date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        probation_ending_in_days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfEmployeeListItemDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
search=search,
org_unit_id=org_unit_id,
status=status,
employee_type=employee_type,
position_id=position_id,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
current_only=current_only,
gender=gender,
join_date_from=join_date_from,
join_date_to=join_date_to,
branch_id=branch_id,
all_branches=all_branches,
probation_ending_in_days=probation_ending_in_days,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: EmployeesListStatus | Unset = UNSET,
    employee_type: EmployeesListEmployeeType | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    current_only: bool | Unset = UNSET,
    gender: EmployeesListGender | Unset = UNSET,
    join_date_from: datetime.date | Unset = UNSET,
    join_date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    probation_ending_in_days: int | Unset = UNSET,

) -> Response[PagedResultOfEmployeeListItemDto | ProblemDetails]:
    """ Danh sách nhân viên, tự giới hạn theo phạm vi được xem.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        status (EmployeesListStatus | Unset):
        employee_type (EmployeesListEmployeeType | Unset):
        position_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        current_only (bool | Unset):
        gender (EmployeesListGender | Unset):
        join_date_from (datetime.date | Unset):
        join_date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        probation_ending_in_days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfEmployeeListItemDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
org_unit_id=org_unit_id,
status=status,
employee_type=employee_type,
position_id=position_id,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
current_only=current_only,
gender=gender,
join_date_from=join_date_from,
join_date_to=join_date_to,
branch_id=branch_id,
all_branches=all_branches,
probation_ending_in_days=probation_ending_in_days,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: EmployeesListStatus | Unset = UNSET,
    employee_type: EmployeesListEmployeeType | Unset = UNSET,
    position_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    current_only: bool | Unset = UNSET,
    gender: EmployeesListGender | Unset = UNSET,
    join_date_from: datetime.date | Unset = UNSET,
    join_date_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    probation_ending_in_days: int | Unset = UNSET,

) -> PagedResultOfEmployeeListItemDto | ProblemDetails | None:
    """ Danh sách nhân viên, tự giới hạn theo phạm vi được xem.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        status (EmployeesListStatus | Unset):
        employee_type (EmployeesListEmployeeType | Unset):
        position_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        current_only (bool | Unset):
        gender (EmployeesListGender | Unset):
        join_date_from (datetime.date | Unset):
        join_date_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        probation_ending_in_days (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfEmployeeListItemDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
search=search,
org_unit_id=org_unit_id,
status=status,
employee_type=employee_type,
position_id=position_id,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,
current_only=current_only,
gender=gender,
join_date_from=join_date_from,
join_date_to=join_date_to,
branch_id=branch_id,
all_branches=all_branches,
probation_ending_in_days=probation_ending_in_days,

    )).parsed
