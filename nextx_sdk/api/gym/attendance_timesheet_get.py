from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.timesheet_dto import TimesheetDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_staff_profile_id: str | Unset = UNSET
    if not isinstance(staff_profile_id, Unset):
        json_staff_profile_id = str(staff_profile_id)
    params["staffProfileId"] = json_staff_profile_id

    json_position_id: str | Unset = UNSET
    if not isinstance(position_id, Unset):
        json_position_id = str(position_id)
    params["positionId"] = json_position_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/attendance/timesheet",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TimesheetDto | None:
    if response.status_code == 200:
        response_200 = TimesheetDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TimesheetDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,

) -> Response[TimesheetDto]:
    """ Bảng công của nhân viên trong một khoảng ngày.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        branch_id (UUID | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TimesheetDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
branch_id=branch_id,
staff_profile_id=staff_profile_id,
position_id=position_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,

) -> TimesheetDto | None:
    """ Bảng công của nhân viên trong một khoảng ngày.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        branch_id (UUID | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TimesheetDto
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
branch_id=branch_id,
staff_profile_id=staff_profile_id,
position_id=position_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,

) -> Response[TimesheetDto]:
    """ Bảng công của nhân viên trong một khoảng ngày.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        branch_id (UUID | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TimesheetDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
branch_id=branch_id,
staff_profile_id=staff_profile_id,
position_id=position_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    staff_profile_id: UUID | Unset = UNSET,
    position_id: UUID | Unset = UNSET,

) -> TimesheetDto | None:
    """ Bảng công của nhân viên trong một khoảng ngày.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        branch_id (UUID | Unset):
        staff_profile_id (UUID | Unset):
        position_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TimesheetDto
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
branch_id=branch_id,
staff_profile_id=staff_profile_id,
position_id=position_id,

    )).parsed
