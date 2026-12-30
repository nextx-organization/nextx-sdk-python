from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_overtime_request_dto import PagedResultOfOvertimeRequestDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    work_date_from: datetime.date | Unset = UNSET,
    work_date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    params["status"] = status

    json_work_date_from: str | Unset = UNSET
    if not isinstance(work_date_from, Unset):
        json_work_date_from = work_date_from.isoformat()
    params["workDateFrom"] = json_work_date_from

    json_work_date_to: str | Unset = UNSET
    if not isinstance(work_date_to, Unset):
        json_work_date_to = work_date_to.isoformat()
    params["workDateTo"] = json_work_date_to

    params["page"] = page

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/overtime-requests",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfOvertimeRequestDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfOvertimeRequestDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfOvertimeRequestDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    work_date_from: datetime.date | Unset = UNSET,
    work_date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfOvertimeRequestDto]:
    """ Danh sách đơn tăng ca, lọc theo nhân viên, trạng thái và ngày làm.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        work_date_from (datetime.date | Unset):
        work_date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfOvertimeRequestDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
work_date_from=work_date_from,
work_date_to=work_date_to,
page=page,
page_size=page_size,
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
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    work_date_from: datetime.date | Unset = UNSET,
    work_date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfOvertimeRequestDto | None:
    """ Danh sách đơn tăng ca, lọc theo nhân viên, trạng thái và ngày làm.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        work_date_from (datetime.date | Unset):
        work_date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfOvertimeRequestDto
     """


    return sync_detailed(
        client=client,
employee_id=employee_id,
status=status,
work_date_from=work_date_from,
work_date_to=work_date_to,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    work_date_from: datetime.date | Unset = UNSET,
    work_date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfOvertimeRequestDto]:
    """ Danh sách đơn tăng ca, lọc theo nhân viên, trạng thái và ngày làm.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        work_date_from (datetime.date | Unset):
        work_date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfOvertimeRequestDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
work_date_from=work_date_from,
work_date_to=work_date_to,
page=page,
page_size=page_size,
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
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    work_date_from: datetime.date | Unset = UNSET,
    work_date_to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfOvertimeRequestDto | None:
    """ Danh sách đơn tăng ca, lọc theo nhân viên, trạng thái và ngày làm.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        work_date_from (datetime.date | Unset):
        work_date_to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfOvertimeRequestDto
     """


    return (await asyncio_detailed(
        client=client,
employee_id=employee_id,
status=status,
work_date_from=work_date_from,
work_date_to=work_date_to,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
