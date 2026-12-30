from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_exercise_summary_dto import PagedResultOfExerciseSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    level: str | Unset = UNSET,
    muscle_group: str | Unset = UNSET,
    is_system: bool | Unset = UNSET,
    equipment: str | Unset = UNSET,
    source: str | Unset = UNSET,
    ad_hoc: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["search"] = search

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id

    params["level"] = level

    params["muscleGroup"] = muscle_group

    params["isSystem"] = is_system

    params["equipment"] = equipment

    params["source"] = source

    params["adHoc"] = ad_hoc


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/workout/exercises",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfExerciseSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfExerciseSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfExerciseSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    level: str | Unset = UNSET,
    muscle_group: str | Unset = UNSET,
    is_system: bool | Unset = UNSET,
    equipment: str | Unset = UNSET,
    source: str | Unset = UNSET,
    ad_hoc: bool | Unset = False,

) -> Response[PagedResultOfExerciseSummaryDto]:
    """ Thư viện bài tập, lọc theo nhóm cơ, dụng cụ và mức độ.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        category_id (UUID | Unset):
        level (str | Unset):
        muscle_group (str | Unset):
        is_system (bool | Unset):
        equipment (str | Unset):
        source (str | Unset):
        ad_hoc (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfExerciseSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
search=search,
category_id=category_id,
level=level,
muscle_group=muscle_group,
is_system=is_system,
equipment=equipment,
source=source,
ad_hoc=ad_hoc,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    level: str | Unset = UNSET,
    muscle_group: str | Unset = UNSET,
    is_system: bool | Unset = UNSET,
    equipment: str | Unset = UNSET,
    source: str | Unset = UNSET,
    ad_hoc: bool | Unset = False,

) -> PagedResultOfExerciseSummaryDto | None:
    """ Thư viện bài tập, lọc theo nhóm cơ, dụng cụ và mức độ.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        category_id (UUID | Unset):
        level (str | Unset):
        muscle_group (str | Unset):
        is_system (bool | Unset):
        equipment (str | Unset):
        source (str | Unset):
        ad_hoc (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfExerciseSummaryDto
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
search=search,
category_id=category_id,
level=level,
muscle_group=muscle_group,
is_system=is_system,
equipment=equipment,
source=source,
ad_hoc=ad_hoc,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    level: str | Unset = UNSET,
    muscle_group: str | Unset = UNSET,
    is_system: bool | Unset = UNSET,
    equipment: str | Unset = UNSET,
    source: str | Unset = UNSET,
    ad_hoc: bool | Unset = False,

) -> Response[PagedResultOfExerciseSummaryDto]:
    """ Thư viện bài tập, lọc theo nhóm cơ, dụng cụ và mức độ.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        category_id (UUID | Unset):
        level (str | Unset):
        muscle_group (str | Unset):
        is_system (bool | Unset):
        equipment (str | Unset):
        source (str | Unset):
        ad_hoc (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfExerciseSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
search=search,
category_id=category_id,
level=level,
muscle_group=muscle_group,
is_system=is_system,
equipment=equipment,
source=source,
ad_hoc=ad_hoc,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    level: str | Unset = UNSET,
    muscle_group: str | Unset = UNSET,
    is_system: bool | Unset = UNSET,
    equipment: str | Unset = UNSET,
    source: str | Unset = UNSET,
    ad_hoc: bool | Unset = False,

) -> PagedResultOfExerciseSummaryDto | None:
    """ Thư viện bài tập, lọc theo nhóm cơ, dụng cụ và mức độ.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        category_id (UUID | Unset):
        level (str | Unset):
        muscle_group (str | Unset):
        is_system (bool | Unset):
        equipment (str | Unset):
        source (str | Unset):
        ad_hoc (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfExerciseSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
search=search,
category_id=category_id,
level=level,
muscle_group=muscle_group,
is_system=is_system,
equipment=equipment,
source=source,
ad_hoc=ad_hoc,

    )).parsed
