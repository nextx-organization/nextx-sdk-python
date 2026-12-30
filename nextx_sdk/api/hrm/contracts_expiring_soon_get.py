from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_expiring_contract_dto import PagedResultOfExpiringContractDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    days: int | Unset = 30,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["days"] = days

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
        "url": "/api/v1/hrm/contracts/expiring-soon",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfExpiringContractDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfExpiringContractDto.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfExpiringContractDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfExpiringContractDto | ProblemDetails]:
    """ Các hợp đồng lao động sắp hết hạn trong số ngày cho trước.

    Args:
        days (int | Unset):  Default: 30.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfExpiringContractDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        days=days,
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
    days: int | Unset = 30,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfExpiringContractDto | ProblemDetails | None:
    """ Các hợp đồng lao động sắp hết hạn trong số ngày cho trước.

    Args:
        days (int | Unset):  Default: 30.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfExpiringContractDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
days=days,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 30,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfExpiringContractDto | ProblemDetails]:
    """ Các hợp đồng lao động sắp hết hạn trong số ngày cho trước.

    Args:
        days (int | Unset):  Default: 30.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfExpiringContractDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        days=days,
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
    days: int | Unset = 30,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfExpiringContractDto | ProblemDetails | None:
    """ Các hợp đồng lao động sắp hết hạn trong số ngày cho trước.

    Args:
        days (int | Unset):  Default: 30.
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfExpiringContractDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
days=days,
page=page,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
