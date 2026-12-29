from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_employee_directory_dto import PagedResultOfEmployeeDirectoryDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    json_org_unit_id: str | Unset = UNSET
    if not isinstance(org_unit_id, Unset):
        json_org_unit_id = str(org_unit_id)
    params["orgUnitId"] = json_org_unit_id

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/employees/directory",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfEmployeeDirectoryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfEmployeeDirectoryDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfEmployeeDirectoryDto | ProblemDetails]:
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
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfEmployeeDirectoryDto | ProblemDetails]:
    """ Danh bạ nhân viên đang làm: tên, mã, phòng ban, chức danh, email và ảnh.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfEmployeeDirectoryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
org_unit_id=org_unit_id,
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
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfEmployeeDirectoryDto | ProblemDetails | None:
    """ Danh bạ nhân viên đang làm: tên, mã, phòng ban, chức danh, email và ảnh.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfEmployeeDirectoryDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
search=search,
org_unit_id=org_unit_id,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[PagedResultOfEmployeeDirectoryDto | ProblemDetails]:
    """ Danh bạ nhân viên đang làm: tên, mã, phòng ban, chức danh, email và ảnh.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfEmployeeDirectoryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
org_unit_id=org_unit_id,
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
    org_unit_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> PagedResultOfEmployeeDirectoryDto | ProblemDetails | None:
    """ Danh bạ nhân viên đang làm: tên, mã, phòng ban, chức danh, email và ảnh.

    Args:
        search (str | Unset):
        org_unit_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfEmployeeDirectoryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
search=search,
org_unit_id=org_unit_id,
page=page,
page_size=page_size,

    )).parsed
