from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_body_measurement_summary_dto import PagedResultOfBodyMeasurementSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    member_id: UUID,
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    weight_kg_min: float | Unset = UNSET,
    weight_kg_max: float | Unset = UNSET,
    body_fat_pct_min: float | Unset = UNSET,
    body_fat_pct_max: float | Unset = UNSET,
    bmi_min: float | Unset = UNSET,
    bmi_max: float | Unset = UNSET,
    inbody_score_min: int | Unset = UNSET,
    inbody_score_max: int | Unset = UNSET,
    source: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["weightKgMin"] = weight_kg_min

    params["weightKgMax"] = weight_kg_max

    params["bodyFatPctMin"] = body_fat_pct_min

    params["bodyFatPctMax"] = body_fat_pct_max

    params["bmiMin"] = bmi_min

    params["bmiMax"] = bmi_max

    params["inbodyScoreMin"] = inbody_score_min

    params["inbodyScoreMax"] = inbody_score_max

    params["source"] = source


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members/{member_id}/body-measurements".format(member_id=quote(str(member_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfBodyMeasurementSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfBodyMeasurementSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfBodyMeasurementSummaryDto]:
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
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    weight_kg_min: float | Unset = UNSET,
    weight_kg_max: float | Unset = UNSET,
    body_fat_pct_min: float | Unset = UNSET,
    body_fat_pct_max: float | Unset = UNSET,
    bmi_min: float | Unset = UNSET,
    bmi_max: float | Unset = UNSET,
    inbody_score_min: int | Unset = UNSET,
    inbody_score_max: int | Unset = UNSET,
    source: str | Unset = UNSET,

) -> Response[PagedResultOfBodyMeasurementSummaryDto]:
    """ Các lần đo chỉ số cơ thể của một hội viên.

    Args:
        member_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        weight_kg_min (float | Unset):
        weight_kg_max (float | Unset):
        body_fat_pct_min (float | Unset):
        body_fat_pct_max (float | Unset):
        bmi_min (float | Unset):
        bmi_max (float | Unset):
        inbody_score_min (int | Unset):
        inbody_score_max (int | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfBodyMeasurementSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
page_number=page_number,
page_size=page_size,
from_=from_,
to=to,
weight_kg_min=weight_kg_min,
weight_kg_max=weight_kg_max,
body_fat_pct_min=body_fat_pct_min,
body_fat_pct_max=body_fat_pct_max,
bmi_min=bmi_min,
bmi_max=bmi_max,
inbody_score_min=inbody_score_min,
inbody_score_max=inbody_score_max,
source=source,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    weight_kg_min: float | Unset = UNSET,
    weight_kg_max: float | Unset = UNSET,
    body_fat_pct_min: float | Unset = UNSET,
    body_fat_pct_max: float | Unset = UNSET,
    bmi_min: float | Unset = UNSET,
    bmi_max: float | Unset = UNSET,
    inbody_score_min: int | Unset = UNSET,
    inbody_score_max: int | Unset = UNSET,
    source: str | Unset = UNSET,

) -> PagedResultOfBodyMeasurementSummaryDto | None:
    """ Các lần đo chỉ số cơ thể của một hội viên.

    Args:
        member_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        weight_kg_min (float | Unset):
        weight_kg_max (float | Unset):
        body_fat_pct_min (float | Unset):
        body_fat_pct_max (float | Unset):
        bmi_min (float | Unset):
        bmi_max (float | Unset):
        inbody_score_min (int | Unset):
        inbody_score_max (int | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfBodyMeasurementSummaryDto
     """


    return sync_detailed(
        member_id=member_id,
client=client,
page_number=page_number,
page_size=page_size,
from_=from_,
to=to,
weight_kg_min=weight_kg_min,
weight_kg_max=weight_kg_max,
body_fat_pct_min=body_fat_pct_min,
body_fat_pct_max=body_fat_pct_max,
bmi_min=bmi_min,
bmi_max=bmi_max,
inbody_score_min=inbody_score_min,
inbody_score_max=inbody_score_max,
source=source,

    ).parsed

async def asyncio_detailed(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    weight_kg_min: float | Unset = UNSET,
    weight_kg_max: float | Unset = UNSET,
    body_fat_pct_min: float | Unset = UNSET,
    body_fat_pct_max: float | Unset = UNSET,
    bmi_min: float | Unset = UNSET,
    bmi_max: float | Unset = UNSET,
    inbody_score_min: int | Unset = UNSET,
    inbody_score_max: int | Unset = UNSET,
    source: str | Unset = UNSET,

) -> Response[PagedResultOfBodyMeasurementSummaryDto]:
    """ Các lần đo chỉ số cơ thể của một hội viên.

    Args:
        member_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        weight_kg_min (float | Unset):
        weight_kg_max (float | Unset):
        body_fat_pct_min (float | Unset):
        body_fat_pct_max (float | Unset):
        bmi_min (float | Unset):
        bmi_max (float | Unset):
        inbody_score_min (int | Unset):
        inbody_score_max (int | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfBodyMeasurementSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
page_number=page_number,
page_size=page_size,
from_=from_,
to=to,
weight_kg_min=weight_kg_min,
weight_kg_max=weight_kg_max,
body_fat_pct_min=body_fat_pct_min,
body_fat_pct_max=body_fat_pct_max,
bmi_min=bmi_min,
bmi_max=bmi_max,
inbody_score_min=inbody_score_min,
inbody_score_max=inbody_score_max,
source=source,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    member_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    weight_kg_min: float | Unset = UNSET,
    weight_kg_max: float | Unset = UNSET,
    body_fat_pct_min: float | Unset = UNSET,
    body_fat_pct_max: float | Unset = UNSET,
    bmi_min: float | Unset = UNSET,
    bmi_max: float | Unset = UNSET,
    inbody_score_min: int | Unset = UNSET,
    inbody_score_max: int | Unset = UNSET,
    source: str | Unset = UNSET,

) -> PagedResultOfBodyMeasurementSummaryDto | None:
    """ Các lần đo chỉ số cơ thể của một hội viên.

    Args:
        member_id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        weight_kg_min (float | Unset):
        weight_kg_max (float | Unset):
        body_fat_pct_min (float | Unset):
        body_fat_pct_max (float | Unset):
        bmi_min (float | Unset):
        bmi_max (float | Unset):
        inbody_score_min (int | Unset):
        inbody_score_max (int | Unset):
        source (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfBodyMeasurementSummaryDto
     """


    return (await asyncio_detailed(
        member_id=member_id,
client=client,
page_number=page_number,
page_size=page_size,
from_=from_,
to=to,
weight_kg_min=weight_kg_min,
weight_kg_max=weight_kg_max,
body_fat_pct_min=body_fat_pct_min,
body_fat_pct_max=body_fat_pct_max,
bmi_min=bmi_min,
bmi_max=bmi_max,
inbody_score_min=inbody_score_min,
inbody_score_max=inbody_score_max,
source=source,

    )).parsed
