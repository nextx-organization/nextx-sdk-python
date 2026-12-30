from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contract_provider_files_result import ContractProviderFilesResult
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    refresh: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["refresh"] = refresh


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/contract/contracts/{id}/provider-files".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ContractProviderFilesResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = ContractProviderFilesResult.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if response.status_code == 429:
        response_429 = ProblemDetails.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ContractProviderFilesResult | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = False,

) -> Response[ContractProviderFilesResult | ProblemDetails]:
    """ Địa chỉ xem tệp trên cổng ký. Muốn tải bản đã ký thì dùng lệnh lấy PDF của hợp đồng.

    Args:
        id (UUID):
        refresh (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractProviderFilesResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
refresh=refresh,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = False,

) -> ContractProviderFilesResult | ProblemDetails | None:
    """ Địa chỉ xem tệp trên cổng ký. Muốn tải bản đã ký thì dùng lệnh lấy PDF của hợp đồng.

    Args:
        id (UUID):
        refresh (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractProviderFilesResult | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
refresh=refresh,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = False,

) -> Response[ContractProviderFilesResult | ProblemDetails]:
    """ Địa chỉ xem tệp trên cổng ký. Muốn tải bản đã ký thì dùng lệnh lấy PDF của hợp đồng.

    Args:
        id (UUID):
        refresh (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractProviderFilesResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
refresh=refresh,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    refresh: bool | Unset = False,

) -> ContractProviderFilesResult | ProblemDetails | None:
    """ Địa chỉ xem tệp trên cổng ký. Muốn tải bản đã ký thì dùng lệnh lấy PDF của hợp đồng.

    Args:
        id (UUID):
        refresh (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractProviderFilesResult | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
refresh=refresh,

    )).parsed
