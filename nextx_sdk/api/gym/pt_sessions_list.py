from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_pt_session_dto import PagedResultOfPtSessionDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    pt_user_id: UUID | Unset = UNSET,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    session_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_pt_user_id: str | Unset = UNSET
    if not isinstance(pt_user_id, Unset):
        json_pt_user_id = str(pt_user_id)
    params["ptUserId"] = json_pt_user_id

    json_gym_profile_id: str | Unset = UNSET
    if not isinstance(gym_profile_id, Unset):
        json_gym_profile_id = str(gym_profile_id)
    params["gymProfileId"] = json_gym_profile_id

    params["status"] = status

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["sessionType"] = session_type

    params["search"] = search

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/pt/sessions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfPtSessionDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfPtSessionDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfPtSessionDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    pt_user_id: UUID | Unset = UNSET,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    session_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfPtSessionDto | ProblemDetails]:
    """ Các buổi tập với huấn luyện viên, lọc theo huấn luyện viên, hội viên, trạng thái và ngày.

    Args:
        pt_user_id (UUID | Unset):
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        session_type (str | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPtSessionDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        pt_user_id=pt_user_id,
gym_profile_id=gym_profile_id,
status=status,
date_from=date_from,
date_to=date_to,
page_number=page_number,
page_size=page_size,
session_type=session_type,
search=search,
branch_id=branch_id,
all_branches=all_branches,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    pt_user_id: UUID | Unset = UNSET,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    session_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfPtSessionDto | ProblemDetails | None:
    """ Các buổi tập với huấn luyện viên, lọc theo huấn luyện viên, hội viên, trạng thái và ngày.

    Args:
        pt_user_id (UUID | Unset):
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        session_type (str | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPtSessionDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
pt_user_id=pt_user_id,
gym_profile_id=gym_profile_id,
status=status,
date_from=date_from,
date_to=date_to,
page_number=page_number,
page_size=page_size,
session_type=session_type,
search=search,
branch_id=branch_id,
all_branches=all_branches,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    pt_user_id: UUID | Unset = UNSET,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    session_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> Response[PagedResultOfPtSessionDto | ProblemDetails]:
    """ Các buổi tập với huấn luyện viên, lọc theo huấn luyện viên, hội viên, trạng thái và ngày.

    Args:
        pt_user_id (UUID | Unset):
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        session_type (str | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPtSessionDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        pt_user_id=pt_user_id,
gym_profile_id=gym_profile_id,
status=status,
date_from=date_from,
date_to=date_to,
page_number=page_number,
page_size=page_size,
session_type=session_type,
search=search,
branch_id=branch_id,
all_branches=all_branches,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    pt_user_id: UUID | Unset = UNSET,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    session_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,

) -> PagedResultOfPtSessionDto | ProblemDetails | None:
    """ Các buổi tập với huấn luyện viên, lọc theo huấn luyện viên, hội viên, trạng thái và ngày.

    Args:
        pt_user_id (UUID | Unset):
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        session_type (str | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPtSessionDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
pt_user_id=pt_user_id,
gym_profile_id=gym_profile_id,
status=status,
date_from=date_from,
date_to=date_to,
page_number=page_number,
page_size=page_size,
session_type=session_type,
search=search,
branch_id=branch_id,
all_branches=all_branches,

    )).parsed
