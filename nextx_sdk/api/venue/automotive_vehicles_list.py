from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.vehicle_page_dto import VehiclePageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    owner_contact_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    idle_months: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["kind"] = kind

    json_owner_contact_id: str | Unset = UNSET
    if not isinstance(owner_contact_id, Unset):
        json_owner_contact_id = str(owner_contact_id)
    params["ownerContactId"] = json_owner_contact_id

    params["page"] = page

    params["pageSize"] = page_size

    params["idleMonths"] = idle_months


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/automotive/vehicles",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VehiclePageDto | None:
    if response.status_code == 200:
        response_200 = VehiclePageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VehiclePageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    owner_contact_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    idle_months: int | Unset = UNSET,

) -> Response[VehiclePageDto]:
    """ Danh sách xe của khách.

    Args:
        search (str | Unset):
        kind (str | Unset):
        owner_contact_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        idle_months (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VehiclePageDto]
     """


    kwargs = _get_kwargs(
        search=search,
kind=kind,
owner_contact_id=owner_contact_id,
page=page,
page_size=page_size,
idle_months=idle_months,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    owner_contact_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    idle_months: int | Unset = UNSET,

) -> VehiclePageDto | None:
    """ Danh sách xe của khách.

    Args:
        search (str | Unset):
        kind (str | Unset):
        owner_contact_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        idle_months (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VehiclePageDto
     """


    return sync_detailed(
        client=client,
search=search,
kind=kind,
owner_contact_id=owner_contact_id,
page=page,
page_size=page_size,
idle_months=idle_months,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    owner_contact_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    idle_months: int | Unset = UNSET,

) -> Response[VehiclePageDto]:
    """ Danh sách xe của khách.

    Args:
        search (str | Unset):
        kind (str | Unset):
        owner_contact_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        idle_months (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VehiclePageDto]
     """


    kwargs = _get_kwargs(
        search=search,
kind=kind,
owner_contact_id=owner_contact_id,
page=page,
page_size=page_size,
idle_months=idle_months,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    owner_contact_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    idle_months: int | Unset = UNSET,

) -> VehiclePageDto | None:
    """ Danh sách xe của khách.

    Args:
        search (str | Unset):
        kind (str | Unset):
        owner_contact_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        idle_months (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VehiclePageDto
     """


    return (await asyncio_detailed(
        client=client,
search=search,
kind=kind,
owner_contact_id=owner_contact_id,
page=page,
page_size=page_size,
idle_months=idle_months,

    )).parsed
