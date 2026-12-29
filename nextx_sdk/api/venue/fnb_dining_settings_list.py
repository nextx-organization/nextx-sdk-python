from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.dining_setting_dto import DiningSettingDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    branch_id: UUID,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/fnb/dining/settings",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DiningSettingDto | None:
    if response.status_code == 200:
        response_200 = DiningSettingDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DiningSettingDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,

) -> Response[DiningSettingDto]:
    """ Cài đặt nhà hàng của một chi nhánh: phục vụ tại bàn, phí dịch vụ, gọi món bằng mã QR và giữ bàn.

    Args:
        branch_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiningSettingDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,

) -> DiningSettingDto | None:
    """ Cài đặt nhà hàng của một chi nhánh: phục vụ tại bàn, phí dịch vụ, gọi món bằng mã QR và giữ bàn.

    Args:
        branch_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiningSettingDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,

) -> Response[DiningSettingDto]:
    """ Cài đặt nhà hàng của một chi nhánh: phục vụ tại bàn, phí dịch vụ, gọi món bằng mã QR và giữ bàn.

    Args:
        branch_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiningSettingDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID,

) -> DiningSettingDto | None:
    """ Cài đặt nhà hàng của một chi nhánh: phục vụ tại bàn, phí dịch vụ, gọi món bằng mã QR và giữ bàn.

    Args:
        branch_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiningSettingDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,

    )).parsed
