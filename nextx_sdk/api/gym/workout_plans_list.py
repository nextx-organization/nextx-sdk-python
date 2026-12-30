from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_workout_plan_list_item_dto import PagedResultOfWorkoutPlanListItemDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    gym_profile_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    access: str | Unset = UNSET,
    is_online: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_gym_profile_id: str | Unset = UNSET
    if not isinstance(gym_profile_id, Unset):
        json_gym_profile_id = str(gym_profile_id)
    params["gymProfileId"] = json_gym_profile_id

    params["search"] = search

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["access"] = access

    params["isOnline"] = is_online


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/workout/plans",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfWorkoutPlanListItemDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfWorkoutPlanListItemDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfWorkoutPlanListItemDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    access: str | Unset = UNSET,
    is_online: bool | Unset = UNSET,

) -> Response[PagedResultOfWorkoutPlanListItemDto]:
    """ Danh sách giáo án đã giao cho hội viên.

    Args:
        gym_profile_id (UUID | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        access (str | Unset):
        is_online (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWorkoutPlanListItemDto]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
search=search,
page_number=page_number,
page_size=page_size,
access=access,
is_online=is_online,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    access: str | Unset = UNSET,
    is_online: bool | Unset = UNSET,

) -> PagedResultOfWorkoutPlanListItemDto | None:
    """ Danh sách giáo án đã giao cho hội viên.

    Args:
        gym_profile_id (UUID | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        access (str | Unset):
        is_online (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWorkoutPlanListItemDto
     """


    return sync_detailed(
        client=client,
gym_profile_id=gym_profile_id,
search=search,
page_number=page_number,
page_size=page_size,
access=access,
is_online=is_online,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    access: str | Unset = UNSET,
    is_online: bool | Unset = UNSET,

) -> Response[PagedResultOfWorkoutPlanListItemDto]:
    """ Danh sách giáo án đã giao cho hội viên.

    Args:
        gym_profile_id (UUID | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        access (str | Unset):
        is_online (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWorkoutPlanListItemDto]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
search=search,
page_number=page_number,
page_size=page_size,
access=access,
is_online=is_online,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    access: str | Unset = UNSET,
    is_online: bool | Unset = UNSET,

) -> PagedResultOfWorkoutPlanListItemDto | None:
    """ Danh sách giáo án đã giao cho hội viên.

    Args:
        gym_profile_id (UUID | Unset):
        search (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        access (str | Unset):
        is_online (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWorkoutPlanListItemDto
     """


    return (await asyncio_detailed(
        client=client,
gym_profile_id=gym_profile_id,
search=search,
page_number=page_number,
page_size=page_size,
access=access,
is_online=is_online,

    )).parsed
