from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.workout_plan_summary_dto import WorkoutPlanSummaryDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    gym_profile_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/workout/plans/members/{gym_profile_id}".format(gym_profile_id=quote(str(gym_profile_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[WorkoutPlanSummaryDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = WorkoutPlanSummaryDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[WorkoutPlanSummaryDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[list[WorkoutPlanSummaryDto]]:
    """ Các giáo án của một hội viên.

    Args:
        gym_profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WorkoutPlanSummaryDto]]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> list[WorkoutPlanSummaryDto] | None:
    """ Các giáo án của một hội viên.

    Args:
        gym_profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WorkoutPlanSummaryDto]
     """


    return sync_detailed(
        gym_profile_id=gym_profile_id,
client=client,

    ).parsed

async def asyncio_detailed(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[list[WorkoutPlanSummaryDto]]:
    """ Các giáo án của một hội viên.

    Args:
        gym_profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WorkoutPlanSummaryDto]]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> list[WorkoutPlanSummaryDto] | None:
    """ Các giáo án của một hội viên.

    Args:
        gym_profile_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WorkoutPlanSummaryDto]
     """


    return (await asyncio_detailed(
        gym_profile_id=gym_profile_id,
client=client,

    )).parsed
