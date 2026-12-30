from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.missed_followup_report_dto import MissedFollowupReportDto
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    sla_minutes: int | Unset = 15,
    status: str | Unset = UNSET,
    assignee: str | Unset = UNSET,
    team: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_date_from: str | Unset = UNSET
    if not isinstance(date_from, Unset):
        json_date_from = date_from.isoformat()
    params["dateFrom"] = json_date_from

    json_date_to: str | Unset = UNSET
    if not isinstance(date_to, Unset):
        json_date_to = date_to.isoformat()
    params["dateTo"] = json_date_to

    params["slaMinutes"] = sla_minutes

    params["status"] = status

    params["assignee"] = assignee

    params["team"] = team


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/call/reports/missed-followup",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MissedFollowupReportDto | None:
    if response.status_code == 200:
        response_200 = MissedFollowupReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MissedFollowupReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    sla_minutes: int | Unset = 15,
    status: str | Unset = UNSET,
    assignee: str | Unset = UNSET,
    team: str | Unset = UNSET,

) -> Response[MissedFollowupReportDto]:
    """ Cuộc gọi nhỡ và việc gọi lại: mỗi lượt nhỡ của một số được tính là xong ở lần liên lạc được đầu
    tiên.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        sla_minutes (int | Unset):  Default: 15.
        status (str | Unset):
        assignee (str | Unset):
        team (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MissedFollowupReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
sla_minutes=sla_minutes,
status=status,
assignee=assignee,
team=team,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    sla_minutes: int | Unset = 15,
    status: str | Unset = UNSET,
    assignee: str | Unset = UNSET,
    team: str | Unset = UNSET,

) -> MissedFollowupReportDto | None:
    """ Cuộc gọi nhỡ và việc gọi lại: mỗi lượt nhỡ của một số được tính là xong ở lần liên lạc được đầu
    tiên.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        sla_minutes (int | Unset):  Default: 15.
        status (str | Unset):
        assignee (str | Unset):
        team (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MissedFollowupReportDto
     """


    return sync_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
sla_minutes=sla_minutes,
status=status,
assignee=assignee,
team=team,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    sla_minutes: int | Unset = 15,
    status: str | Unset = UNSET,
    assignee: str | Unset = UNSET,
    team: str | Unset = UNSET,

) -> Response[MissedFollowupReportDto]:
    """ Cuộc gọi nhỡ và việc gọi lại: mỗi lượt nhỡ của một số được tính là xong ở lần liên lạc được đầu
    tiên.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        sla_minutes (int | Unset):  Default: 15.
        status (str | Unset):
        assignee (str | Unset):
        team (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MissedFollowupReportDto]
     """


    kwargs = _get_kwargs(
        date_from=date_from,
date_to=date_to,
sla_minutes=sla_minutes,
status=status,
assignee=assignee,
team=team,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    date_from: datetime.date | Unset = UNSET,
    date_to: datetime.date | Unset = UNSET,
    sla_minutes: int | Unset = 15,
    status: str | Unset = UNSET,
    assignee: str | Unset = UNSET,
    team: str | Unset = UNSET,

) -> MissedFollowupReportDto | None:
    """ Cuộc gọi nhỡ và việc gọi lại: mỗi lượt nhỡ của một số được tính là xong ở lần liên lạc được đầu
    tiên.

    Args:
        date_from (datetime.date | Unset):
        date_to (datetime.date | Unset):
        sla_minutes (int | Unset):  Default: 15.
        status (str | Unset):
        assignee (str | Unset):
        team (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MissedFollowupReportDto
     """


    return (await asyncio_detailed(
        client=client,
date_from=date_from,
date_to=date_to,
sla_minutes=sla_minutes,
status=status,
assignee=assignee,
team=team,

    )).parsed
