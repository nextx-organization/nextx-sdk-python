from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_integration_contract_dto import PagedResultOfIntegrationContractDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["memberId"] = json_member_id

    params["status"] = status

    params["branchCode"] = branch_code

    params["updatedSince"] = updated_since

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/integrations/contracts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfIntegrationContractDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfIntegrationContractDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfIntegrationContractDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationContractDto | ProblemDetails]:
    """ Lấy hợp đồng về hệ thống của bạn. Dùng updatedSince để chỉ lấy phần mới thay đổi.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        branch_code (str | Unset):
        updated_since (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationContractDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
branch_code=branch_code,
updated_since=updated_since,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationContractDto | ProblemDetails | None:
    """ Lấy hợp đồng về hệ thống của bạn. Dùng updatedSince để chỉ lấy phần mới thay đổi.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        branch_code (str | Unset):
        updated_since (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationContractDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
member_id=member_id,
status=status,
branch_code=branch_code,
updated_since=updated_since,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationContractDto | ProblemDetails]:
    """ Lấy hợp đồng về hệ thống của bạn. Dùng updatedSince để chỉ lấy phần mới thay đổi.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        branch_code (str | Unset):
        updated_since (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationContractDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
branch_code=branch_code,
updated_since=updated_since,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationContractDto | ProblemDetails | None:
    """ Lấy hợp đồng về hệ thống của bạn. Dùng updatedSince để chỉ lấy phần mới thay đổi.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        branch_code (str | Unset):
        updated_since (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationContractDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
member_id=member_id,
status=status,
branch_code=branch_code,
updated_since=updated_since,
page_number=page_number,
page_size=page_size,

    )).parsed
