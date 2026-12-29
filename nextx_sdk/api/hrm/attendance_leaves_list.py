from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_leave_request_list_dto import PagedResultOfLeaveRequestListDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    leave_symbol: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    params["status"] = status

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["page"] = page

    params["pageSize"] = page_size

    params["search"] = search

    params["leaveSymbol"] = leave_symbol

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/leaves",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfLeaveRequestListDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfLeaveRequestListDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfLeaveRequestListDto | ProblemDetails]:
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
    org_unit_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    leave_symbol: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfLeaveRequestListDto | ProblemDetails]:
    """ Danh sách đơn nghỉ, tự giới hạn theo phạm vi được xem.

    Args:
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        leave_symbol (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLeaveRequestListDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
org_unit_id=org_unit_id,
status=status,
from_=from_,
to=to,
page=page,
page_size=page_size,
search=search,
leave_symbol=leave_symbol,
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
    org_unit_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    leave_symbol: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfLeaveRequestListDto | ProblemDetails | None:
    """ Danh sách đơn nghỉ, tự giới hạn theo phạm vi được xem.

    Args:
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        leave_symbol (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLeaveRequestListDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
employee_id=employee_id,
org_unit_id=org_unit_id,
status=status,
from_=from_,
to=to,
page=page,
page_size=page_size,
search=search,
leave_symbol=leave_symbol,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    employee_id: UUID | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    leave_symbol: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfLeaveRequestListDto | ProblemDetails]:
    """ Danh sách đơn nghỉ, tự giới hạn theo phạm vi được xem.

    Args:
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        leave_symbol (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfLeaveRequestListDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
org_unit_id=org_unit_id,
status=status,
from_=from_,
to=to,
page=page,
page_size=page_size,
search=search,
leave_symbol=leave_symbol,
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
    org_unit_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    leave_symbol: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfLeaveRequestListDto | ProblemDetails | None:
    """ Danh sách đơn nghỉ, tự giới hạn theo phạm vi được xem.

    Args:
        employee_id (UUID | Unset):
        org_unit_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        leave_symbol (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfLeaveRequestListDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
employee_id=employee_id,
org_unit_id=org_unit_id,
status=status,
from_=from_,
to=to,
page=page,
page_size=page_size,
search=search,
leave_symbol=leave_symbol,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
