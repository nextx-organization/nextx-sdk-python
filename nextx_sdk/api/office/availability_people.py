from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.availability_people_response_200 import AvailabilityPeopleResponse200
from ...models.people_busy_request import PeopleBusyRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PeopleBusyRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/office/availability/people",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AvailabilityPeopleResponse200 | None:
    if response.status_code == 200:
        response_200 = AvailabilityPeopleResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AvailabilityPeopleResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PeopleBusyRequest | Unset = UNSET,

) -> Response[AvailabilityPeopleResponse200]:
    """ Giờ bận của một nhóm người. Chỉ trả mốc giờ, không trả nội dung lịch.

    Args:
        body (PeopleBusyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityPeopleResponse200]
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
    body: PeopleBusyRequest | Unset = UNSET,

) -> AvailabilityPeopleResponse200 | None:
    """ Giờ bận của một nhóm người. Chỉ trả mốc giờ, không trả nội dung lịch.

    Args:
        body (PeopleBusyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityPeopleResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PeopleBusyRequest | Unset = UNSET,

) -> Response[AvailabilityPeopleResponse200]:
    """ Giờ bận của một nhóm người. Chỉ trả mốc giờ, không trả nội dung lịch.

    Args:
        body (PeopleBusyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AvailabilityPeopleResponse200]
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
    body: PeopleBusyRequest | Unset = UNSET,

) -> AvailabilityPeopleResponse200 | None:
    """ Giờ bận của một nhóm người. Chỉ trả mốc giờ, không trả nội dung lịch.

    Args:
        body (PeopleBusyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AvailabilityPeopleResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
