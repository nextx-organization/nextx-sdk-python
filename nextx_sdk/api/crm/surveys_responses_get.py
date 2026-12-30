from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.survey_response_detail_dto import SurveyResponseDetailDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    response_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/surveys/{id}/responses/{response_id}".format(id=quote(str(id), safe=""),response_id=quote(str(response_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | SurveyResponseDetailDto | None:
    if response.status_code == 200:
        response_200 = SurveyResponseDetailDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | SurveyResponseDetailDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    response_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | SurveyResponseDetailDto]:
    """ Chi tiết một câu trả lời khảo sát.

    Args:
        id (UUID):
        response_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SurveyResponseDetailDto]
     """


    kwargs = _get_kwargs(
        id=id,
response_id=response_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    response_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | SurveyResponseDetailDto | None:
    """ Chi tiết một câu trả lời khảo sát.

    Args:
        id (UUID):
        response_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SurveyResponseDetailDto
     """


    return sync_detailed(
        id=id,
response_id=response_id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    response_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | SurveyResponseDetailDto]:
    """ Chi tiết một câu trả lời khảo sát.

    Args:
        id (UUID):
        response_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SurveyResponseDetailDto]
     """


    kwargs = _get_kwargs(
        id=id,
response_id=response_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    response_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | SurveyResponseDetailDto | None:
    """ Chi tiết một câu trả lời khảo sát.

    Args:
        id (UUID):
        response_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SurveyResponseDetailDto
     """


    return (await asyncio_detailed(
        id=id,
response_id=response_id,
client=client,

    )).parsed
