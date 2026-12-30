from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_gym_class_dto import PagedResultOfGymClassDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_id: UUID | Unset = UNSET,
    primary_instructor_id: UUID | Unset = UNSET,
    primary_instructor_ids: list[UUID] | Unset = UNSET,
    secondary_instructor_id: UUID | Unset = UNSET,
    secondary_instructor_ids: list[UUID] | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id

    params["isActive"] = is_active

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_package_id: str | Unset = UNSET
    if not isinstance(package_id, Unset):
        json_package_id = str(package_id)
    params["packageId"] = json_package_id

    json_primary_instructor_id: str | Unset = UNSET
    if not isinstance(primary_instructor_id, Unset):
        json_primary_instructor_id = str(primary_instructor_id)
    params["primaryInstructorId"] = json_primary_instructor_id

    json_primary_instructor_ids: list[str] | Unset = UNSET
    if not isinstance(primary_instructor_ids, Unset):
        json_primary_instructor_ids = []
        for primary_instructor_ids_item_data in primary_instructor_ids:
            primary_instructor_ids_item = str(primary_instructor_ids_item_data)
            json_primary_instructor_ids.append(primary_instructor_ids_item)


    params["primaryInstructorIds"] = json_primary_instructor_ids

    json_secondary_instructor_id: str | Unset = UNSET
    if not isinstance(secondary_instructor_id, Unset):
        json_secondary_instructor_id = str(secondary_instructor_id)
    params["secondaryInstructorId"] = json_secondary_instructor_id

    json_secondary_instructor_ids: list[str] | Unset = UNSET
    if not isinstance(secondary_instructor_ids, Unset):
        json_secondary_instructor_ids = []
        for secondary_instructor_ids_item_data in secondary_instructor_ids:
            secondary_instructor_ids_item = str(secondary_instructor_ids_item_data)
            json_secondary_instructor_ids.append(secondary_instructor_ids_item)


    params["secondaryInstructorIds"] = json_secondary_instructor_ids

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/classes",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfGymClassDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfGymClassDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfGymClassDto | ProblemDetails]:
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
    category_id: UUID | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_id: UUID | Unset = UNSET,
    primary_instructor_id: UUID | Unset = UNSET,
    primary_instructor_ids: list[UUID] | Unset = UNSET,
    secondary_instructor_id: UUID | Unset = UNSET,
    secondary_instructor_ids: list[UUID] | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfGymClassDto | ProblemDetails]:
    """ Danh sách lớp tập nhóm.

    Args:
        search (str | Unset):
        category_id (UUID | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_id (UUID | Unset):
        primary_instructor_id (UUID | Unset):
        primary_instructor_ids (list[UUID] | Unset):
        secondary_instructor_id (UUID | Unset):
        secondary_instructor_ids (list[UUID] | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfGymClassDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
category_id=category_id,
is_active=is_active,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,
package_id=package_id,
primary_instructor_id=primary_instructor_id,
primary_instructor_ids=primary_instructor_ids,
secondary_instructor_id=secondary_instructor_id,
secondary_instructor_ids=secondary_instructor_ids,
date_from=date_from,
date_to=date_to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_id: UUID | Unset = UNSET,
    primary_instructor_id: UUID | Unset = UNSET,
    primary_instructor_ids: list[UUID] | Unset = UNSET,
    secondary_instructor_id: UUID | Unset = UNSET,
    secondary_instructor_ids: list[UUID] | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> PagedResultOfGymClassDto | ProblemDetails | None:
    """ Danh sách lớp tập nhóm.

    Args:
        search (str | Unset):
        category_id (UUID | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_id (UUID | Unset):
        primary_instructor_id (UUID | Unset):
        primary_instructor_ids (list[UUID] | Unset):
        secondary_instructor_id (UUID | Unset):
        secondary_instructor_ids (list[UUID] | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfGymClassDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
search=search,
category_id=category_id,
is_active=is_active,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,
package_id=package_id,
primary_instructor_id=primary_instructor_id,
primary_instructor_ids=primary_instructor_ids,
secondary_instructor_id=secondary_instructor_id,
secondary_instructor_ids=secondary_instructor_ids,
date_from=date_from,
date_to=date_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_id: UUID | Unset = UNSET,
    primary_instructor_id: UUID | Unset = UNSET,
    primary_instructor_ids: list[UUID] | Unset = UNSET,
    secondary_instructor_id: UUID | Unset = UNSET,
    secondary_instructor_ids: list[UUID] | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> Response[PagedResultOfGymClassDto | ProblemDetails]:
    """ Danh sách lớp tập nhóm.

    Args:
        search (str | Unset):
        category_id (UUID | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_id (UUID | Unset):
        primary_instructor_id (UUID | Unset):
        primary_instructor_ids (list[UUID] | Unset):
        secondary_instructor_id (UUID | Unset):
        secondary_instructor_ids (list[UUID] | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfGymClassDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        search=search,
category_id=category_id,
is_active=is_active,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,
package_id=package_id,
primary_instructor_id=primary_instructor_id,
primary_instructor_ids=primary_instructor_ids,
secondary_instructor_id=secondary_instructor_id,
secondary_instructor_ids=secondary_instructor_ids,
date_from=date_from,
date_to=date_to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_id: UUID | Unset = UNSET,
    primary_instructor_id: UUID | Unset = UNSET,
    primary_instructor_ids: list[UUID] | Unset = UNSET,
    secondary_instructor_id: UUID | Unset = UNSET,
    secondary_instructor_ids: list[UUID] | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,

) -> PagedResultOfGymClassDto | ProblemDetails | None:
    """ Danh sách lớp tập nhóm.

    Args:
        search (str | Unset):
        category_id (UUID | Unset):
        is_active (bool | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_id (UUID | Unset):
        primary_instructor_id (UUID | Unset):
        primary_instructor_ids (list[UUID] | Unset):
        secondary_instructor_id (UUID | Unset):
        secondary_instructor_ids (list[UUID] | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfGymClassDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
search=search,
category_id=category_id,
is_active=is_active,
branch_id=branch_id,
all_branches=all_branches,
page_number=page_number,
page_size=page_size,
package_id=package_id,
primary_instructor_id=primary_instructor_id,
primary_instructor_ids=primary_instructor_ids,
secondary_instructor_id=secondary_instructor_id,
secondary_instructor_ids=secondary_instructor_ids,
date_from=date_from,
date_to=date_to,

    )).parsed
