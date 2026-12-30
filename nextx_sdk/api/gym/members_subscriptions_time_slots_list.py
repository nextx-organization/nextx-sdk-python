from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.subscription_time_slots_dto import SubscriptionTimeSlotsDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    subscription_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members/{id}/subscriptions/{subscription_id}/time-slots".format(id=quote(str(id), safe=""),subscription_id=quote(str(subscription_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | SubscriptionTimeSlotsDto | None:
    if response.status_code == 200:
        response_200 = SubscriptionTimeSlotsDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | SubscriptionTimeSlotsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    subscription_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | SubscriptionTimeSlotsDto]:
    """ Khung giờ và ngày trong tuần hội viên được tập theo gói, kèm lúc này có được vào hay không.

    Args:
        id (UUID):
        subscription_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SubscriptionTimeSlotsDto]
     """


    kwargs = _get_kwargs(
        id=id,
subscription_id=subscription_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    subscription_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | SubscriptionTimeSlotsDto | None:
    """ Khung giờ và ngày trong tuần hội viên được tập theo gói, kèm lúc này có được vào hay không.

    Args:
        id (UUID):
        subscription_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SubscriptionTimeSlotsDto
     """


    return sync_detailed(
        id=id,
subscription_id=subscription_id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    subscription_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | SubscriptionTimeSlotsDto]:
    """ Khung giờ và ngày trong tuần hội viên được tập theo gói, kèm lúc này có được vào hay không.

    Args:
        id (UUID):
        subscription_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SubscriptionTimeSlotsDto]
     """


    kwargs = _get_kwargs(
        id=id,
subscription_id=subscription_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    subscription_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | SubscriptionTimeSlotsDto | None:
    """ Khung giờ và ngày trong tuần hội viên được tập theo gói, kèm lúc này có được vào hay không.

    Args:
        id (UUID):
        subscription_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SubscriptionTimeSlotsDto
     """


    return (await asyncio_detailed(
        id=id,
subscription_id=subscription_id,
client=client,

    )).parsed
