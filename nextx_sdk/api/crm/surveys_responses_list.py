from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_survey_response_dto import PagedResultOfSurveyResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    contact_id: UUID | Unset = UNSET,
    min_score: float | Unset = UNSET,
    max_score: float | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    params["minScore"] = min_score

    params["maxScore"] = max_score

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["sortBy"] = sort_by

    params["sortDirection"] = sort_direction


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/surveys/{id}/responses".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfSurveyResponseDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfSurveyResponseDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfSurveyResponseDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    contact_id: UUID | Unset = UNSET,
    min_score: float | Unset = UNSET,
    max_score: float | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,

) -> Response[PagedResultOfSurveyResponseDto | ProblemDetails]:
    """ Các câu trả lời của một khảo sát, lọc theo điểm và ngày.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        contact_id (UUID | Unset):
        min_score (float | Unset):
        max_score (float | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSurveyResponseDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page_number=page_number,
page_size=page_size,
contact_id=contact_id,
min_score=min_score,
max_score=max_score,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    contact_id: UUID | Unset = UNSET,
    min_score: float | Unset = UNSET,
    max_score: float | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,

) -> PagedResultOfSurveyResponseDto | ProblemDetails | None:
    """ Các câu trả lời của một khảo sát, lọc theo điểm và ngày.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        contact_id (UUID | Unset):
        min_score (float | Unset):
        max_score (float | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSurveyResponseDto | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
page_number=page_number,
page_size=page_size,
contact_id=contact_id,
min_score=min_score,
max_score=max_score,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    contact_id: UUID | Unset = UNSET,
    min_score: float | Unset = UNSET,
    max_score: float | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,

) -> Response[PagedResultOfSurveyResponseDto | ProblemDetails]:
    """ Các câu trả lời của một khảo sát, lọc theo điểm và ngày.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        contact_id (UUID | Unset):
        min_score (float | Unset):
        max_score (float | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSurveyResponseDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page_number=page_number,
page_size=page_size,
contact_id=contact_id,
min_score=min_score,
max_score=max_score,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    contact_id: UUID | Unset = UNSET,
    min_score: float | Unset = UNSET,
    max_score: float | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,

) -> PagedResultOfSurveyResponseDto | ProblemDetails | None:
    """ Các câu trả lời của một khảo sát, lọc theo điểm và ngày.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        contact_id (UUID | Unset):
        min_score (float | Unset):
        max_score (float | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSurveyResponseDto | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
page_number=page_number,
page_size=page_size,
contact_id=contact_id,
min_score=min_score,
max_score=max_score,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,

    )).parsed
