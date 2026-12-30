from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.tag_history_page_dto import TagHistoryPageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,
    channel_contact_id: UUID | Unset = UNSET,
    performed_by: UUID | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    params["action"] = action

    params["isAuto"] = is_auto

    json_tag_id: str | Unset = UNSET
    if not isinstance(tag_id, Unset):
        json_tag_id = str(tag_id)
    params["tagId"] = json_tag_id

    json_channel_contact_id: str | Unset = UNSET
    if not isinstance(channel_contact_id, Unset):
        json_channel_contact_id = str(channel_contact_id)
    params["channelContactId"] = json_channel_contact_id

    json_performed_by: str | Unset = UNSET
    if not isinstance(performed_by, Unset):
        json_performed_by = str(performed_by)
    params["performedBy"] = json_performed_by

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
        "url": "/api/v1/comm/tags/activity",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TagHistoryPageDto | None:
    if response.status_code == 200:
        response_200 = TagHistoryPageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TagHistoryPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,
    channel_contact_id: UUID | Unset = UNSET,
    performed_by: UUID | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,

) -> Response[TagHistoryPageDto]:
    """ Nhật ký gắn và gỡ nhãn của toàn công ty.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):
        channel_contact_id (UUID | Unset):
        performed_by (UUID | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TagHistoryPageDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,
channel_contact_id=channel_contact_id,
performed_by=performed_by,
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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,
    channel_contact_id: UUID | Unset = UNSET,
    performed_by: UUID | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,

) -> TagHistoryPageDto | None:
    """ Nhật ký gắn và gỡ nhãn của toàn công ty.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):
        channel_contact_id (UUID | Unset):
        performed_by (UUID | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TagHistoryPageDto
     """


    return sync_detailed(
        client=client,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,
channel_contact_id=channel_contact_id,
performed_by=performed_by,
date_from=date_from,
date_to=date_to,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,
    channel_contact_id: UUID | Unset = UNSET,
    performed_by: UUID | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,

) -> Response[TagHistoryPageDto]:
    """ Nhật ký gắn và gỡ nhãn của toàn công ty.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):
        channel_contact_id (UUID | Unset):
        performed_by (UUID | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TagHistoryPageDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,
channel_contact_id=channel_contact_id,
performed_by=performed_by,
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
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,
    channel_contact_id: UUID | Unset = UNSET,
    performed_by: UUID | Unset = UNSET,
    date_from: datetime.datetime | Unset = UNSET,
    date_to: datetime.datetime | Unset = UNSET,

) -> TagHistoryPageDto | None:
    """ Nhật ký gắn và gỡ nhãn của toàn công ty.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):
        channel_contact_id (UUID | Unset):
        performed_by (UUID | Unset):
        date_from (datetime.datetime | Unset):
        date_to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TagHistoryPageDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,
channel_contact_id=channel_contact_id,
performed_by=performed_by,
date_from=date_from,
date_to=date_to,

    )).parsed
