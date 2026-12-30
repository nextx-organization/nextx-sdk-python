from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_training_course_list_item_dto import PagedResultOfTrainingCourseListItemDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    is_required: bool | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["category"] = category

    params["isActive"] = is_active

    params["isRequired"] = is_required

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/training/courses",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTrainingCourseListItemDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTrainingCourseListItemDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTrainingCourseListItemDto]:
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
    category: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    is_required: bool | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfTrainingCourseListItemDto]:
    """ Danh sách khoá đào tạo.

    Args:
        search (str | Unset):
        category (str | Unset):
        is_active (bool | Unset):
        is_required (bool | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTrainingCourseListItemDto]
     """


    kwargs = _get_kwargs(
        search=search,
category=category,
is_active=is_active,
is_required=is_required,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    is_required: bool | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfTrainingCourseListItemDto | None:
    """ Danh sách khoá đào tạo.

    Args:
        search (str | Unset):
        category (str | Unset):
        is_active (bool | Unset):
        is_required (bool | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTrainingCourseListItemDto
     """


    return sync_detailed(
        client=client,
search=search,
category=category,
is_active=is_active,
is_required=is_required,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    is_required: bool | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfTrainingCourseListItemDto]:
    """ Danh sách khoá đào tạo.

    Args:
        search (str | Unset):
        category (str | Unset):
        is_active (bool | Unset):
        is_required (bool | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTrainingCourseListItemDto]
     """


    kwargs = _get_kwargs(
        search=search,
category=category,
is_active=is_active,
is_required=is_required,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    is_required: bool | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfTrainingCourseListItemDto | None:
    """ Danh sách khoá đào tạo.

    Args:
        search (str | Unset):
        category (str | Unset):
        is_active (bool | Unset):
        is_required (bool | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTrainingCourseListItemDto
     """


    return (await asyncio_detailed(
        client=client,
search=search,
category=category,
is_active=is_active,
is_required=is_required,
page=page,
page_size=page_size,

    )).parsed
