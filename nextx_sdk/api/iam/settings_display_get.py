from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.display_settings_dto import DisplaySettingsDto
from ...models.settings_display_get_x_client_type import check_settings_display_get_x_client_type
from ...models.settings_display_get_x_client_type import SettingsDisplayGetXClientType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    x_client_type: SettingsDisplayGetXClientType | Unset = 'web',

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_client_type, Unset):
        headers["X-Client-Type"] = str(x_client_type)




    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/iam/settings/display",
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DisplaySettingsDto | None:
    if response.status_code == 200:
        response_200 = DisplaySettingsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DisplaySettingsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_client_type: SettingsDisplayGetXClientType | Unset = 'web',

) -> Response[DisplaySettingsDto]:
    """ Cài đặt hiển thị của công ty: múi giờ, cách viết ngày, số và tiền.

    Args:
        x_client_type (SettingsDisplayGetXClientType | Unset):  Default: 'web'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisplaySettingsDto]
     """


    kwargs = _get_kwargs(
        x_client_type=x_client_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    x_client_type: SettingsDisplayGetXClientType | Unset = 'web',

) -> DisplaySettingsDto | None:
    """ Cài đặt hiển thị của công ty: múi giờ, cách viết ngày, số và tiền.

    Args:
        x_client_type (SettingsDisplayGetXClientType | Unset):  Default: 'web'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisplaySettingsDto
     """


    return sync_detailed(
        client=client,
x_client_type=x_client_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_client_type: SettingsDisplayGetXClientType | Unset = 'web',

) -> Response[DisplaySettingsDto]:
    """ Cài đặt hiển thị của công ty: múi giờ, cách viết ngày, số và tiền.

    Args:
        x_client_type (SettingsDisplayGetXClientType | Unset):  Default: 'web'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisplaySettingsDto]
     """


    kwargs = _get_kwargs(
        x_client_type=x_client_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_client_type: SettingsDisplayGetXClientType | Unset = 'web',

) -> DisplaySettingsDto | None:
    """ Cài đặt hiển thị của công ty: múi giờ, cách viết ngày, số và tiền.

    Args:
        x_client_type (SettingsDisplayGetXClientType | Unset):  Default: 'web'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisplaySettingsDto
     """


    return (await asyncio_detailed(
        client=client,
x_client_type=x_client_type,

    )).parsed
