from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.voucher_detail_dto import VoucherDetailDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    x_api_version: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_version, Unset):
        headers["X-Api-Version"] = x_api_version



    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/vouchers/{id}".format(id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VoucherDetailDto | None:
    if response.status_code == 200:
        response_200 = VoucherDetailDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VoucherDetailDto]:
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
    x_api_version: str | Unset = UNSET,

) -> Response[VoucherDetailDto]:
    """ Chi tiết một chứng từ kế toán.

    Args:
        id (UUID):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VoucherDetailDto]
     """


    kwargs = _get_kwargs(
        id=id,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str | Unset = UNSET,

) -> VoucherDetailDto | None:
    """ Chi tiết một chứng từ kế toán.

    Args:
        id (UUID):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VoucherDetailDto
     """


    return sync_detailed(
        id=id,
client=client,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str | Unset = UNSET,

) -> Response[VoucherDetailDto]:
    """ Chi tiết một chứng từ kế toán.

    Args:
        id (UUID):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VoucherDetailDto]
     """


    kwargs = _get_kwargs(
        id=id,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str | Unset = UNSET,

) -> VoucherDetailDto | None:
    """ Chi tiết một chứng từ kế toán.

    Args:
        id (UUID):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VoucherDetailDto
     """


    return (await asyncio_detailed(
        id=id,
client=client,
x_api_version=x_api_version,

    )).parsed
