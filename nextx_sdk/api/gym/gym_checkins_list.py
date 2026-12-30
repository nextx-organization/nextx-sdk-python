from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_check_in_dto import PagedResultOfCheckInDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    gym_profile_id: UUID | Unset = UNSET,
    checkin_type: str | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_checkout: bool | Unset = UNSET,
    hour: int | Unset = UNSET,
    day_of_week: int | Unset = UNSET,
    distinct_by_profile: bool | Unset = False,
    has_photo: bool | Unset = UNSET,
    has_sessions_deducted: bool | Unset = UNSET,
    include_active_rentals: bool | Unset = False,
    rental_holding: str | Unset = UNSET,
    gender: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_gym_profile_id: str | Unset = UNSET
    if not isinstance(gym_profile_id, Unset):
        json_gym_profile_id = str(gym_profile_id)
    params["gymProfileId"] = json_gym_profile_id

    params["checkinType"] = checkin_type

    params["isValid"] = is_valid

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    json_pt_id: str | Unset = UNSET
    if not isinstance(pt_id, Unset):
        json_pt_id = str(pt_id)
    params["ptId"] = json_pt_id

    json_package_id: str | Unset = UNSET
    if not isinstance(package_id, Unset):
        json_package_id = str(package_id)
    params["packageId"] = json_package_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    params["hasCheckout"] = has_checkout

    params["hour"] = hour

    params["dayOfWeek"] = day_of_week

    params["distinctByProfile"] = distinct_by_profile

    params["hasPhoto"] = has_photo

    params["hasSessionsDeducted"] = has_sessions_deducted

    params["includeActiveRentals"] = include_active_rentals

    params["rentalHolding"] = rental_holding

    params["gender"] = gender


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/checkins",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfCheckInDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfCheckInDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfCheckInDto | ProblemDetails]:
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
    page_size: int | Unset = 50,
    gym_profile_id: UUID | Unset = UNSET,
    checkin_type: str | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_checkout: bool | Unset = UNSET,
    hour: int | Unset = UNSET,
    day_of_week: int | Unset = UNSET,
    distinct_by_profile: bool | Unset = False,
    has_photo: bool | Unset = UNSET,
    has_sessions_deducted: bool | Unset = UNSET,
    include_active_rentals: bool | Unset = False,
    rental_holding: str | Unset = UNSET,
    gender: str | Unset = UNSET,

) -> Response[PagedResultOfCheckInDto | ProblemDetails]:
    """ Lịch sử check-in gym, lọc được theo hội viên và khoảng ngày.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        gym_profile_id (UUID | Unset):
        checkin_type (str | Unset):
        is_valid (bool | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        pt_id (UUID | Unset):
        package_id (UUID | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_checkout (bool | Unset):
        hour (int | Unset):
        day_of_week (int | Unset):
        distinct_by_profile (bool | Unset):  Default: False.
        has_photo (bool | Unset):
        has_sessions_deducted (bool | Unset):
        include_active_rentals (bool | Unset):  Default: False.
        rental_holding (str | Unset):
        gender (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCheckInDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
gym_profile_id=gym_profile_id,
checkin_type=checkin_type,
is_valid=is_valid,
date_from=date_from,
date_to=date_to,
pt_id=pt_id,
package_id=package_id,
branch_id=branch_id,
all_branches=all_branches,
has_checkout=has_checkout,
hour=hour,
day_of_week=day_of_week,
distinct_by_profile=distinct_by_profile,
has_photo=has_photo,
has_sessions_deducted=has_sessions_deducted,
include_active_rentals=include_active_rentals,
rental_holding=rental_holding,
gender=gender,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    gym_profile_id: UUID | Unset = UNSET,
    checkin_type: str | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_checkout: bool | Unset = UNSET,
    hour: int | Unset = UNSET,
    day_of_week: int | Unset = UNSET,
    distinct_by_profile: bool | Unset = False,
    has_photo: bool | Unset = UNSET,
    has_sessions_deducted: bool | Unset = UNSET,
    include_active_rentals: bool | Unset = False,
    rental_holding: str | Unset = UNSET,
    gender: str | Unset = UNSET,

) -> PagedResultOfCheckInDto | ProblemDetails | None:
    """ Lịch sử check-in gym, lọc được theo hội viên và khoảng ngày.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        gym_profile_id (UUID | Unset):
        checkin_type (str | Unset):
        is_valid (bool | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        pt_id (UUID | Unset):
        package_id (UUID | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_checkout (bool | Unset):
        hour (int | Unset):
        day_of_week (int | Unset):
        distinct_by_profile (bool | Unset):  Default: False.
        has_photo (bool | Unset):
        has_sessions_deducted (bool | Unset):
        include_active_rentals (bool | Unset):  Default: False.
        rental_holding (str | Unset):
        gender (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCheckInDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
gym_profile_id=gym_profile_id,
checkin_type=checkin_type,
is_valid=is_valid,
date_from=date_from,
date_to=date_to,
pt_id=pt_id,
package_id=package_id,
branch_id=branch_id,
all_branches=all_branches,
has_checkout=has_checkout,
hour=hour,
day_of_week=day_of_week,
distinct_by_profile=distinct_by_profile,
has_photo=has_photo,
has_sessions_deducted=has_sessions_deducted,
include_active_rentals=include_active_rentals,
rental_holding=rental_holding,
gender=gender,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    gym_profile_id: UUID | Unset = UNSET,
    checkin_type: str | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_checkout: bool | Unset = UNSET,
    hour: int | Unset = UNSET,
    day_of_week: int | Unset = UNSET,
    distinct_by_profile: bool | Unset = False,
    has_photo: bool | Unset = UNSET,
    has_sessions_deducted: bool | Unset = UNSET,
    include_active_rentals: bool | Unset = False,
    rental_holding: str | Unset = UNSET,
    gender: str | Unset = UNSET,

) -> Response[PagedResultOfCheckInDto | ProblemDetails]:
    """ Lịch sử check-in gym, lọc được theo hội viên và khoảng ngày.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        gym_profile_id (UUID | Unset):
        checkin_type (str | Unset):
        is_valid (bool | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        pt_id (UUID | Unset):
        package_id (UUID | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_checkout (bool | Unset):
        hour (int | Unset):
        day_of_week (int | Unset):
        distinct_by_profile (bool | Unset):  Default: False.
        has_photo (bool | Unset):
        has_sessions_deducted (bool | Unset):
        include_active_rentals (bool | Unset):  Default: False.
        rental_holding (str | Unset):
        gender (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfCheckInDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
gym_profile_id=gym_profile_id,
checkin_type=checkin_type,
is_valid=is_valid,
date_from=date_from,
date_to=date_to,
pt_id=pt_id,
package_id=package_id,
branch_id=branch_id,
all_branches=all_branches,
has_checkout=has_checkout,
hour=hour,
day_of_week=day_of_week,
distinct_by_profile=distinct_by_profile,
has_photo=has_photo,
has_sessions_deducted=has_sessions_deducted,
include_active_rentals=include_active_rentals,
rental_holding=rental_holding,
gender=gender,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 50,
    gym_profile_id: UUID | Unset = UNSET,
    checkin_type: str | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    has_checkout: bool | Unset = UNSET,
    hour: int | Unset = UNSET,
    day_of_week: int | Unset = UNSET,
    distinct_by_profile: bool | Unset = False,
    has_photo: bool | Unset = UNSET,
    has_sessions_deducted: bool | Unset = UNSET,
    include_active_rentals: bool | Unset = False,
    rental_holding: str | Unset = UNSET,
    gender: str | Unset = UNSET,

) -> PagedResultOfCheckInDto | ProblemDetails | None:
    """ Lịch sử check-in gym, lọc được theo hội viên và khoảng ngày.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        gym_profile_id (UUID | Unset):
        checkin_type (str | Unset):
        is_valid (bool | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):
        pt_id (UUID | Unset):
        package_id (UUID | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        has_checkout (bool | Unset):
        hour (int | Unset):
        day_of_week (int | Unset):
        distinct_by_profile (bool | Unset):  Default: False.
        has_photo (bool | Unset):
        has_sessions_deducted (bool | Unset):
        include_active_rentals (bool | Unset):  Default: False.
        rental_holding (str | Unset):
        gender (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfCheckInDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
gym_profile_id=gym_profile_id,
checkin_type=checkin_type,
is_valid=is_valid,
date_from=date_from,
date_to=date_to,
pt_id=pt_id,
package_id=package_id,
branch_id=branch_id,
all_branches=all_branches,
has_checkout=has_checkout,
hour=hour,
day_of_week=day_of_week,
distinct_by_profile=distinct_by_profile,
has_photo=has_photo,
has_sessions_deducted=has_sessions_deducted,
include_active_rentals=include_active_rentals,
rental_holding=rental_holding,
gender=gender,

    )).parsed
