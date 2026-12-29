from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.calendar_list_result_dto import CalendarListResultDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    event_type: str | Unset = UNSET,
    mine_only: bool | Unset = False,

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

    params["eventType"] = event_type

    params["mineOnly"] = mine_only


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/events",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CalendarListResultDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = CalendarListResultDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CalendarListResultDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    event_type: str | Unset = UNSET,
    mine_only: bool | Unset = False,

) -> Response[CalendarListResultDto | ProblemDetails]:
    """ Sự kiện lịch trong một khoảng thời gian, tối đa 120 ngày. truncated=true là danh sách bị cắt bớt.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        event_type (str | Unset):
        mine_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CalendarListResultDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
event_type=event_type,
mine_only=mine_only,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    event_type: str | Unset = UNSET,
    mine_only: bool | Unset = False,

) -> CalendarListResultDto | ProblemDetails | None:
    """ Sự kiện lịch trong một khoảng thời gian, tối đa 120 ngày. truncated=true là danh sách bị cắt bớt.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        event_type (str | Unset):
        mine_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CalendarListResultDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
event_type=event_type,
mine_only=mine_only,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    event_type: str | Unset = UNSET,
    mine_only: bool | Unset = False,

) -> Response[CalendarListResultDto | ProblemDetails]:
    """ Sự kiện lịch trong một khoảng thời gian, tối đa 120 ngày. truncated=true là danh sách bị cắt bớt.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        event_type (str | Unset):
        mine_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CalendarListResultDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
event_type=event_type,
mine_only=mine_only,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    event_type: str | Unset = UNSET,
    mine_only: bool | Unset = False,

) -> CalendarListResultDto | ProblemDetails | None:
    """ Sự kiện lịch trong một khoảng thời gian, tối đa 120 ngày. truncated=true là danh sách bị cắt bớt.

    Args:
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        event_type (str | Unset):
        mine_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CalendarListResultDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
event_type=event_type,
mine_only=mine_only,

    )).parsed
