from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_correction_dto import PagedResultOfCorrectionDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    params["status"] = status

    params["page"] = page

    params["pageSize"] = page_size

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/attendance/corrections",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfCorrectionDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfCorrectionDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfCorrectionDto]:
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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfCorrectionDto]:
    """ Các đơn xin chấm công bù, lọc theo nhân viên, trạng thái, phòng ban và chi nhánh.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        org_unit_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCorrectionDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
page=page,
page_size=page_size,
from_=from_,
to=to,
org_unit_id=org_unit_id,
branch_id=branch_id,
search=search,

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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> PagedResultOfCorrectionDto | None:
    """ Các đơn xin chấm công bù, lọc theo nhân viên, trạng thái, phòng ban và chi nhánh.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        org_unit_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCorrectionDto
     """


    return sync_detailed(
        client=client,
employee_id=employee_id,
status=status,
page=page,
page_size=page_size,
from_=from_,
to=to,
org_unit_id=org_unit_id,
branch_id=branch_id,
search=search,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    employee_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[PagedResultOfCorrectionDto]:
    """ Các đơn xin chấm công bù, lọc theo nhân viên, trạng thái, phòng ban và chi nhánh.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        org_unit_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCorrectionDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
page=page,
page_size=page_size,
from_=from_,
to=to,
org_unit_id=org_unit_id,
branch_id=branch_id,
search=search,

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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,

) -> PagedResultOfCorrectionDto | None:
    """ Các đơn xin chấm công bù, lọc theo nhân viên, trạng thái, phòng ban và chi nhánh.

    Args:
        employee_id (UUID | Unset):
        status (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        org_unit_id (UUID | Unset):
        branch_id (UUID | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCorrectionDto
     """


    return (await asyncio_detailed(
        client=client,
employee_id=employee_id,
status=status,
page=page,
page_size=page_size,
from_=from_,
to=to,
org_unit_id=org_unit_id,
branch_id=branch_id,
search=search,

    )).parsed
