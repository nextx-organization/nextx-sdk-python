from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.project_summary_dto_paged_result import ProjectSummaryDtoPagedResult
from ...models.projects_list_status import check_projects_list_status
from ...models.projects_list_status import ProjectsListStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    status: ProjectsListStatus | Unset = UNSET,
    open_only: bool | Unset = False,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["openOnly"] = open_only

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_customer_id: str | Unset = UNSET
    if not isinstance(customer_id, Unset):
        json_customer_id = str(customer_id)
    params["customerId"] = json_customer_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/projects",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProjectSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = ProjectSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProjectSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ProjectsListStatus | Unset = UNSET,
    open_only: bool | Unset = False,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[ProjectSummaryDtoPagedResult]:
    """ Danh sách dự án sản xuất kèm tiến độ.

    Args:
        status (ProjectsListStatus | Unset):
        open_only (bool | Unset):  Default: False.
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
open_only=open_only,
branch_id=branch_id,
customer_id=customer_id,
search=search,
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
    status: ProjectsListStatus | Unset = UNSET,
    open_only: bool | Unset = False,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> ProjectSummaryDtoPagedResult | None:
    """ Danh sách dự án sản xuất kèm tiến độ.

    Args:
        status (ProjectsListStatus | Unset):
        open_only (bool | Unset):  Default: False.
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
status=status,
open_only=open_only,
branch_id=branch_id,
customer_id=customer_id,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ProjectsListStatus | Unset = UNSET,
    open_only: bool | Unset = False,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[ProjectSummaryDtoPagedResult]:
    """ Danh sách dự án sản xuất kèm tiến độ.

    Args:
        status (ProjectsListStatus | Unset):
        open_only (bool | Unset):  Default: False.
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
open_only=open_only,
branch_id=branch_id,
customer_id=customer_id,
search=search,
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
    status: ProjectsListStatus | Unset = UNSET,
    open_only: bool | Unset = False,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> ProjectSummaryDtoPagedResult | None:
    """ Danh sách dự án sản xuất kèm tiến độ.

    Args:
        status (ProjectsListStatus | Unset):
        open_only (bool | Unset):  Default: False.
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
status=status,
open_only=open_only,
branch_id=branch_id,
customer_id=customer_id,
search=search,
page=page,
page_size=page_size,

    )).parsed
