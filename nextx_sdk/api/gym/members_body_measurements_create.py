from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.body_measurement_dto import BodyMeasurementDto
from ...models.problem_details import ProblemDetails
from ...models.record_body_measurement_request import RecordBodyMeasurementRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    member_id: UUID,
    *,
    body: RecordBodyMeasurementRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gym/members/{member_id}/body-measurements".format(member_id=quote(str(member_id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BodyMeasurementDto | ProblemDetails | None:
    if response.status_code == 201:
        response_201 = BodyMeasurementDto.from_dict(response.json())



        return response_201

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BodyMeasurementDto | ProblemDetails]:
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
    body: RecordBodyMeasurementRequest | Unset = UNSET,

) -> Response[BodyMeasurementDto | ProblemDetails]:
    """ Thêm một lần đo chỉ số cơ thể cho hội viên.

    Args:
        member_id (UUID):
        body (RecordBodyMeasurementRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BodyMeasurementDto | ProblemDetails]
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
    body: RecordBodyMeasurementRequest | Unset = UNSET,

) -> BodyMeasurementDto | ProblemDetails | None:
    """ Thêm một lần đo chỉ số cơ thể cho hội viên.

    Args:
        member_id (UUID):
        body (RecordBodyMeasurementRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BodyMeasurementDto | ProblemDetails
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
    body: RecordBodyMeasurementRequest | Unset = UNSET,

) -> Response[BodyMeasurementDto | ProblemDetails]:
    """ Thêm một lần đo chỉ số cơ thể cho hội viên.

    Args:
        member_id (UUID):
        body (RecordBodyMeasurementRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BodyMeasurementDto | ProblemDetails]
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
    body: RecordBodyMeasurementRequest | Unset = UNSET,

) -> BodyMeasurementDto | ProblemDetails | None:
    """ Thêm một lần đo chỉ số cơ thể cho hội viên.

    Args:
        member_id (UUID):
        body (RecordBodyMeasurementRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BodyMeasurementDto | ProblemDetails
     """


    return (await asyncio_detailed(
        member_id=member_id,
client=client,
body=body,

    )).parsed
