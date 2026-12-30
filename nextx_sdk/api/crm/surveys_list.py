from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_survey_dto import PagedResultOfSurveyDto
from ...models.surveys_list_column_filters import SurveysListColumnFilters
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    survey_type: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: SurveysListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["status"] = status

    params["surveyType"] = survey_type

    params["keyword"] = keyword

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

    json_column_filters: dict[str, Any] | Unset = UNSET
    if not isinstance(column_filters, Unset):
        json_column_filters = column_filters.to_dict()
    if not isinstance(json_column_filters, Unset):
        params.update(json_column_filters)


    params["f"] = f


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/surveys",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfSurveyDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfSurveyDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfSurveyDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    survey_type: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: SurveysListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,

) -> Response[PagedResultOfSurveyDto]:
    """ Danh sách khảo sát, lọc theo loại, trạng thái và ngày tạo.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        survey_type (str | Unset):
        keyword (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (SurveysListColumnFilters | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSurveyDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
survey_type=survey_type,
keyword=keyword,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    survey_type: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: SurveysListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,

) -> PagedResultOfSurveyDto | None:
    """ Danh sách khảo sát, lọc theo loại, trạng thái và ngày tạo.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        survey_type (str | Unset):
        keyword (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (SurveysListColumnFilters | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSurveyDto
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
survey_type=survey_type,
keyword=keyword,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    survey_type: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: SurveysListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,

) -> Response[PagedResultOfSurveyDto]:
    """ Danh sách khảo sát, lọc theo loại, trạng thái và ngày tạo.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        survey_type (str | Unset):
        keyword (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (SurveysListColumnFilters | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSurveyDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
survey_type=survey_type,
keyword=keyword,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    survey_type: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: SurveysListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,

) -> PagedResultOfSurveyDto | None:
    """ Danh sách khảo sát, lọc theo loại, trạng thái và ngày tạo.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        survey_type (str | Unset):
        keyword (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (SurveysListColumnFilters | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSurveyDto
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
survey_type=survey_type,
keyword=keyword,
from_date=from_date,
to_date=to_date,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,

    )).parsed
