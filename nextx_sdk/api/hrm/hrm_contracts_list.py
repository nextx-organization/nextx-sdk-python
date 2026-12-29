from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.hrm_contracts_list_status import check_hrm_contracts_list_status
from ...models.hrm_contracts_list_status import HrmContractsListStatus
from ...models.hrm_contracts_list_type import check_hrm_contracts_list_type
from ...models.hrm_contracts_list_type import HrmContractsListType
from ...models.paged_result_of_contract_list_item_dto import PagedResultOfContractListItemDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    employee_id: UUID | Unset = UNSET,
    type_: HrmContractsListType | Unset = UNSET,
    status: HrmContractsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    view: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_employee_id: str | Unset = UNSET
    if not isinstance(employee_id, Unset):
        json_employee_id = str(employee_id)
    params["employeeId"] = json_employee_id

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["search"] = search

    params["view"] = view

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
        "url": "/api/v1/hrm/contracts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfContractListItemDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfContractListItemDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfContractListItemDto]:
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
    type_: HrmContractsListType | Unset = UNSET,
    status: HrmContractsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    view: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfContractListItemDto]:
    """ Danh sách hợp đồng lao động, lọc theo nhân viên, loại và trạng thái.

    Args:
        employee_id (UUID | Unset):
        type_ (HrmContractsListType | Unset):
        status (HrmContractsListStatus | Unset):
        search (str | Unset):
        view (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfContractListItemDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
type_=type_,
status=status,
search=search,
view=view,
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
    type_: HrmContractsListType | Unset = UNSET,
    status: HrmContractsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    view: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfContractListItemDto | None:
    """ Danh sách hợp đồng lao động, lọc theo nhân viên, loại và trạng thái.

    Args:
        employee_id (UUID | Unset):
        type_ (HrmContractsListType | Unset):
        status (HrmContractsListStatus | Unset):
        search (str | Unset):
        view (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfContractListItemDto
     """


    return sync_detailed(
        client=client,
employee_id=employee_id,
type_=type_,
status=status,
search=search,
view=view,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    employee_id: UUID | Unset = UNSET,
    type_: HrmContractsListType | Unset = UNSET,
    status: HrmContractsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    view: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfContractListItemDto]:
    """ Danh sách hợp đồng lao động, lọc theo nhân viên, loại và trạng thái.

    Args:
        employee_id (UUID | Unset):
        type_ (HrmContractsListType | Unset):
        status (HrmContractsListStatus | Unset):
        search (str | Unset):
        view (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfContractListItemDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
type_=type_,
status=status,
search=search,
view=view,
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
    type_: HrmContractsListType | Unset = UNSET,
    status: HrmContractsListStatus | Unset = UNSET,
    search: str | Unset = UNSET,
    view: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfContractListItemDto | None:
    """ Danh sách hợp đồng lao động, lọc theo nhân viên, loại và trạng thái.

    Args:
        employee_id (UUID | Unset):
        type_ (HrmContractsListType | Unset):
        status (HrmContractsListStatus | Unset):
        search (str | Unset):
        view (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfContractListItemDto
     """


    return (await asyncio_detailed(
        client=client,
employee_id=employee_id,
type_=type_,
status=status,
search=search,
view=view,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
