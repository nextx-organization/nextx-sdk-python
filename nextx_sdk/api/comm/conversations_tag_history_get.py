from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.tag_history_page_dto import TagHistoryPageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    conversation_id: UUID,
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,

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


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/conversations/{conversation_id}/tag-history".format(conversation_id=quote(str(conversation_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | TagHistoryPageDto | None:
    if response.status_code == 200:
        response_200 = TagHistoryPageDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | TagHistoryPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | TagHistoryPageDto]:
    """ Lịch sử gắn và gỡ nhãn của khách trong hội thoại.

    Args:
        conversation_id (UUID):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TagHistoryPageDto]
     """


    kwargs = _get_kwargs(
        conversation_id=conversation_id,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,

) -> ProblemDetails | TagHistoryPageDto | None:
    """ Lịch sử gắn và gỡ nhãn của khách trong hội thoại.

    Args:
        conversation_id (UUID):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TagHistoryPageDto
     """


    return sync_detailed(
        conversation_id=conversation_id,
client=client,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,

    ).parsed

async def asyncio_detailed(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | TagHistoryPageDto]:
    """ Lịch sử gắn và gỡ nhãn của khách trong hội thoại.

    Args:
        conversation_id (UUID):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TagHistoryPageDto]
     """


    kwargs = _get_kwargs(
        conversation_id=conversation_id,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    conversation_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    action: str | Unset = UNSET,
    is_auto: bool | Unset = UNSET,
    tag_id: UUID | Unset = UNSET,

) -> ProblemDetails | TagHistoryPageDto | None:
    """ Lịch sử gắn và gỡ nhãn của khách trong hội thoại.

    Args:
        conversation_id (UUID):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        action (str | Unset):
        is_auto (bool | Unset):
        tag_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TagHistoryPageDto
     """


    return (await asyncio_detailed(
        conversation_id=conversation_id,
client=client,
page=page,
page_size=page_size,
action=action,
is_auto=is_auto,
tag_id=tag_id,

    )).parsed
