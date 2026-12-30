from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.lead_screen_settings_dto import LeadScreenSettingsDto
from ...models.problem_details import ProblemDetails
from ...models.update_lead_screen_settings_request import UpdateLeadScreenSettingsRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: UpdateLeadScreenSettingsRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/crm/settings/lead-screen",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> LeadScreenSettingsDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = LeadScreenSettingsDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[LeadScreenSettingsDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateLeadScreenSettingsRequest | Unset = UNSET,

) -> Response[LeadScreenSettingsDto | ProblemDetails]:
    """ Đổi cài đặt màn Lead: chỉ khách chưa mua, giữ khách đã chốt thêm một số ngày, hoặc hiện tất cả.

    Args:
        body (UpdateLeadScreenSettingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LeadScreenSettingsDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateLeadScreenSettingsRequest | Unset = UNSET,

) -> LeadScreenSettingsDto | ProblemDetails | None:
    """ Đổi cài đặt màn Lead: chỉ khách chưa mua, giữ khách đã chốt thêm một số ngày, hoặc hiện tất cả.

    Args:
        body (UpdateLeadScreenSettingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LeadScreenSettingsDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateLeadScreenSettingsRequest | Unset = UNSET,

) -> Response[LeadScreenSettingsDto | ProblemDetails]:
    """ Đổi cài đặt màn Lead: chỉ khách chưa mua, giữ khách đã chốt thêm một số ngày, hoặc hiện tất cả.

    Args:
        body (UpdateLeadScreenSettingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LeadScreenSettingsDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateLeadScreenSettingsRequest | Unset = UNSET,

) -> LeadScreenSettingsDto | ProblemDetails | None:
    """ Đổi cài đặt màn Lead: chỉ khách chưa mua, giữ khách đã chốt thêm một số ngày, hoặc hiện tất cả.

    Args:
        body (UpdateLeadScreenSettingsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LeadScreenSettingsDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
