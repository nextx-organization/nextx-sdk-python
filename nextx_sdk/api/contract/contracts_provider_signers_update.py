from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.update_provider_signers_request import UpdateProviderSignersRequest
from ...models.update_provider_signers_result import UpdateProviderSignersResult
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: UpdateProviderSignersRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/contract/contracts/{id}/provider-signers".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | UpdateProviderSignersResult | None:
    if response.status_code == 200:
        response_200 = UpdateProviderSignersResult.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | UpdateProviderSignersResult]:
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
    body: UpdateProviderSignersRequest | Unset = UNSET,

) -> Response[ProblemDetails | UpdateProviderSignersResult]:
    """ Sửa thông tin người ký sau khi đã gửi lên cổng ký, ví dụ gõ sai email. Lấy signerGuid ở lệnh lấy địa
    chỉ ký.

    Args:
        id (UUID):
        body (UpdateProviderSignersRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UpdateProviderSignersResult]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateProviderSignersRequest | Unset = UNSET,

) -> ProblemDetails | UpdateProviderSignersResult | None:
    """ Sửa thông tin người ký sau khi đã gửi lên cổng ký, ví dụ gõ sai email. Lấy signerGuid ở lệnh lấy địa
    chỉ ký.

    Args:
        id (UUID):
        body (UpdateProviderSignersRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UpdateProviderSignersResult
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateProviderSignersRequest | Unset = UNSET,

) -> Response[ProblemDetails | UpdateProviderSignersResult]:
    """ Sửa thông tin người ký sau khi đã gửi lên cổng ký, ví dụ gõ sai email. Lấy signerGuid ở lệnh lấy địa
    chỉ ký.

    Args:
        id (UUID):
        body (UpdateProviderSignersRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UpdateProviderSignersResult]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateProviderSignersRequest | Unset = UNSET,

) -> ProblemDetails | UpdateProviderSignersResult | None:
    """ Sửa thông tin người ký sau khi đã gửi lên cổng ký, ví dụ gõ sai email. Lấy signerGuid ở lệnh lấy địa
    chỉ ký.

    Args:
        id (UUID):
        body (UpdateProviderSignersRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UpdateProviderSignersResult
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
