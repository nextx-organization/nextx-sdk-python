from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.training_summary_dto import TrainingSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    gym_profile_id: UUID,
    *,
    weeks: int | Unset = 8,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["weeks"] = weeks


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/coaching/members/{gym_profile_id}/training-summary".format(gym_profile_id=quote(str(gym_profile_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | TrainingSummaryDto | None:
    if response.status_code == 200:
        response_200 = TrainingSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | TrainingSummaryDto]:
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
    weeks: int | Unset = 8,

) -> Response[ProblemDetails | TrainingSummaryDto]:
    """ Số buổi, chuỗi ngày tập và khối lượng tập của một hội viên.

    Args:
        gym_profile_id (UUID):
        weeks (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TrainingSummaryDto]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
weeks=weeks,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    weeks: int | Unset = 8,

) -> ProblemDetails | TrainingSummaryDto | None:
    """ Số buổi, chuỗi ngày tập và khối lượng tập của một hội viên.

    Args:
        gym_profile_id (UUID):
        weeks (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TrainingSummaryDto
     """


    return sync_detailed(
        gym_profile_id=gym_profile_id,
client=client,
weeks=weeks,

    ).parsed

async def asyncio_detailed(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    weeks: int | Unset = 8,

) -> Response[ProblemDetails | TrainingSummaryDto]:
    """ Số buổi, chuỗi ngày tập và khối lượng tập của một hội viên.

    Args:
        gym_profile_id (UUID):
        weeks (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TrainingSummaryDto]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
weeks=weeks,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    gym_profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    weeks: int | Unset = 8,

) -> ProblemDetails | TrainingSummaryDto | None:
    """ Số buổi, chuỗi ngày tập và khối lượng tập của một hội viên.

    Args:
        gym_profile_id (UUID):
        weeks (int | Unset):  Default: 8.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TrainingSummaryDto
     """


    return (await asyncio_detailed(
        gym_profile_id=gym_profile_id,
client=client,
weeks=weeks,

    )).parsed
