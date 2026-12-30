from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.program_enrollment_stats_dto import ProgramEnrollmentStatsDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    coach_staff_id: UUID | Unset = UNSET,
    program_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_coach_staff_id: str | Unset = UNSET
    if not isinstance(coach_staff_id, Unset):
        json_coach_staff_id = str(coach_staff_id)
    params["coachStaffId"] = json_coach_staff_id

    json_program_id: str | Unset = UNSET
    if not isinstance(program_id, Unset):
        json_program_id = str(program_id)
    params["programId"] = json_program_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/program-enrollments/stats",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | ProgramEnrollmentStatsDto | None:
    if response.status_code == 200:
        response_200 = ProgramEnrollmentStatsDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | ProgramEnrollmentStatsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    coach_staff_id: UUID | Unset = UNSET,
    program_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[ProblemDetails | ProgramEnrollmentStatsDto]:
    """ Số lượt tham gia chương trình tập theo tình trạng.

    Args:
        branch_id (UUID | Unset):
        coach_staff_id (UUID | Unset):
        program_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ProgramEnrollmentStatsDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
coach_staff_id=coach_staff_id,
program_id=program_id,
all_branches=all_branches,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    coach_staff_id: UUID | Unset = UNSET,
    program_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> ProblemDetails | ProgramEnrollmentStatsDto | None:
    """ Số lượt tham gia chương trình tập theo tình trạng.

    Args:
        branch_id (UUID | Unset):
        coach_staff_id (UUID | Unset):
        program_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ProgramEnrollmentStatsDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
coach_staff_id=coach_staff_id,
program_id=program_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    coach_staff_id: UUID | Unset = UNSET,
    program_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[ProblemDetails | ProgramEnrollmentStatsDto]:
    """ Số lượt tham gia chương trình tập theo tình trạng.

    Args:
        branch_id (UUID | Unset):
        coach_staff_id (UUID | Unset):
        program_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ProgramEnrollmentStatsDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
coach_staff_id=coach_staff_id,
program_id=program_id,
all_branches=all_branches,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    coach_staff_id: UUID | Unset = UNSET,
    program_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> ProblemDetails | ProgramEnrollmentStatsDto | None:
    """ Số lượt tham gia chương trình tập theo tình trạng.

    Args:
        branch_id (UUID | Unset):
        coach_staff_id (UUID | Unset):
        program_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ProgramEnrollmentStatsDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
coach_staff_id=coach_staff_id,
program_id=program_id,
all_branches=all_branches,

    )).parsed
