from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.body_measurement_chart_dto import BodyMeasurementChartDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    member_id: UUID,
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    metrics: str | Unset = UNSET,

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

    params["metrics"] = metrics


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members/{member_id}/body-measurements/chart".format(member_id=quote(str(member_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BodyMeasurementChartDto | None:
    if response.status_code == 200:
        response_200 = BodyMeasurementChartDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BodyMeasurementChartDto]:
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    metrics: str | Unset = UNSET,

) -> Response[BodyMeasurementChartDto]:
    """ Chỉ số cơ thể của hội viên theo thời gian, để vẽ biểu đồ.

    Args:
        member_id (UUID):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        metrics (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BodyMeasurementChartDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
from_=from_,
to=to,
metrics=metrics,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    metrics: str | Unset = UNSET,

) -> BodyMeasurementChartDto | None:
    """ Chỉ số cơ thể của hội viên theo thời gian, để vẽ biểu đồ.

    Args:
        member_id (UUID):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        metrics (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BodyMeasurementChartDto
     """


    return sync_detailed(
        member_id=member_id,
client=client,
from_=from_,
to=to,
metrics=metrics,

    ).parsed

async def asyncio_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    metrics: str | Unset = UNSET,

) -> Response[BodyMeasurementChartDto]:
    """ Chỉ số cơ thể của hội viên theo thời gian, để vẽ biểu đồ.

    Args:
        member_id (UUID):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        metrics (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BodyMeasurementChartDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
from_=from_,
to=to,
metrics=metrics,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    metrics: str | Unset = UNSET,

) -> BodyMeasurementChartDto | None:
    """ Chỉ số cơ thể của hội viên theo thời gian, để vẽ biểu đồ.

    Args:
        member_id (UUID):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        metrics (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BodyMeasurementChartDto
     """


    return (await asyncio_detailed(
        member_id=member_id,
client=client,
from_=from_,
to=to,
metrics=metrics,

    )).parsed
