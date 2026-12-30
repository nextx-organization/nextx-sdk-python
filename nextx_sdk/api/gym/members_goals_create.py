from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_member_goal_request import CreateMemberGoalRequest
from ...models.member_goal_dto import MemberGoalDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    member_id: UUID,
    *,
    body: CreateMemberGoalRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gym/members/{member_id}/goals".format(member_id=quote(str(member_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MemberGoalDto | ProblemDetails | None:
    if response.status_code == 201:
        response_201 = MemberGoalDto.from_dict(response.json())



        return response_201

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MemberGoalDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateMemberGoalRequest | Unset = UNSET,

) -> Response[MemberGoalDto | ProblemDetails]:
    """ Đặt mục tiêu tập luyện cho hội viên.

    Args:
        member_id (UUID):
        body (CreateMemberGoalRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberGoalDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateMemberGoalRequest | Unset = UNSET,

) -> MemberGoalDto | ProblemDetails | None:
    """ Đặt mục tiêu tập luyện cho hội viên.

    Args:
        member_id (UUID):
        body (CreateMemberGoalRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberGoalDto | ProblemDetails
     """


    return sync_detailed(
        member_id=member_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateMemberGoalRequest | Unset = UNSET,

) -> Response[MemberGoalDto | ProblemDetails]:
    """ Đặt mục tiêu tập luyện cho hội viên.

    Args:
        member_id (UUID):
        body (CreateMemberGoalRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberGoalDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CreateMemberGoalRequest | Unset = UNSET,

) -> MemberGoalDto | ProblemDetails | None:
    """ Đặt mục tiêu tập luyện cho hội viên.

    Args:
        member_id (UUID):
        body (CreateMemberGoalRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberGoalDto | ProblemDetails
     """


    return (await asyncio_detailed(
        member_id=member_id,
client=client,
body=body,

    )).parsed
