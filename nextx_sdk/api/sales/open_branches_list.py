from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.open_api_branch_dto import OpenApiBranchDto
from ...models.problem_details import ProblemDetails
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/open/branches",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[OpenApiBranchDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpenApiBranchDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[OpenApiBranchDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | list[OpenApiBranchDto]]:
    """ Chi nhánh nhận đơn

     Chi nhánh đang hoạt động trong phạm vi của khoá API — dùng lấy branchId khi đẩy đơn. isDefault = chi
    nhánh đơn rơi vào khi không gửi branchId (không dòng nào true ⇒ phải gửi branchId).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiBranchDto]]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[OpenApiBranchDto] | None:
    """ Chi nhánh nhận đơn

     Chi nhánh đang hoạt động trong phạm vi của khoá API — dùng lấy branchId khi đẩy đơn. isDefault = chi
    nhánh đơn rơi vào khi không gửi branchId (không dòng nào true ⇒ phải gửi branchId).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiBranchDto]
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | list[OpenApiBranchDto]]:
    """ Chi nhánh nhận đơn

     Chi nhánh đang hoạt động trong phạm vi của khoá API — dùng lấy branchId khi đẩy đơn. isDefault = chi
    nhánh đơn rơi vào khi không gửi branchId (không dòng nào true ⇒ phải gửi branchId).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiBranchDto]]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[OpenApiBranchDto] | None:
    """ Chi nhánh nhận đơn

     Chi nhánh đang hoạt động trong phạm vi của khoá API — dùng lấy branchId khi đẩy đơn. isDefault = chi
    nhánh đơn rơi vào khi không gửi branchId (không dòng nào true ⇒ phải gửi branchId).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiBranchDto]
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
