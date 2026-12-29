from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.appointments_list_column_filters import AppointmentsListColumnFilters
from ...models.paged_result_of_appointment_summary_dto import PagedResultOfAppointmentSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    appointment_type: str | Unset = UNSET,
    location_type: str | Unset = UNSET,
    organizer_id: UUID | Unset = UNSET,
    attendee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    keyword: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: AppointmentsListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["status"] = status

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["appointmentType"] = appointment_type

    params["locationType"] = location_type

    json_organizer_id: str | Unset = UNSET
    if not isinstance(organizer_id, Unset):
        json_organizer_id = str(organizer_id)
    params["organizerId"] = json_organizer_id

    json_attendee_id: str | Unset = UNSET
    if not isinstance(attendee_id, Unset):
        json_attendee_id = str(attendee_id)
    params["attendeeId"] = json_attendee_id

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    params["keyword"] = keyword

    params["sortBy"] = sort_by

    params["sortDirection"] = sort_direction

    json_column_filters: dict[str, Any] | Unset = UNSET
    if not isinstance(column_filters, Unset):
        json_column_filters = column_filters.to_dict()
    if not isinstance(json_column_filters, Unset):
        params.update(json_column_filters)


    params["f"] = f

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["assigneeIds"] = assignee_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/appointments",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfAppointmentSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfAppointmentSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfAppointmentSummaryDto]:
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
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    appointment_type: str | Unset = UNSET,
    location_type: str | Unset = UNSET,
    organizer_id: UUID | Unset = UNSET,
    attendee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    keyword: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: AppointmentsListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_ids: str | Unset = UNSET,

) -> Response[PagedResultOfAppointmentSummaryDto]:
    """ Danh sách lịch hẹn. Các bộ lọc trạng thái, loại và hình thức nhận nhiều giá trị cách nhau bằng dấu
    phẩy.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        appointment_type (str | Unset):
        location_type (str | Unset):
        organizer_id (UUID | Unset):
        attendee_id (UUID | Unset):
        contact_id (UUID | Unset):
        keyword (str | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (AppointmentsListColumnFilters | Unset):
        f (str | Unset):
        branch_id (UUID | Unset):
        assignee_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAppointmentSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
from_date=from_date,
to_date=to_date,
appointment_type=appointment_type,
location_type=location_type,
organizer_id=organizer_id,
attendee_id=attendee_id,
contact_id=contact_id,
keyword=keyword,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,
branch_id=branch_id,
assignee_ids=assignee_ids,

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
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    appointment_type: str | Unset = UNSET,
    location_type: str | Unset = UNSET,
    organizer_id: UUID | Unset = UNSET,
    attendee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    keyword: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: AppointmentsListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_ids: str | Unset = UNSET,

) -> PagedResultOfAppointmentSummaryDto | None:
    """ Danh sách lịch hẹn. Các bộ lọc trạng thái, loại và hình thức nhận nhiều giá trị cách nhau bằng dấu
    phẩy.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        appointment_type (str | Unset):
        location_type (str | Unset):
        organizer_id (UUID | Unset):
        attendee_id (UUID | Unset):
        contact_id (UUID | Unset):
        keyword (str | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (AppointmentsListColumnFilters | Unset):
        f (str | Unset):
        branch_id (UUID | Unset):
        assignee_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAppointmentSummaryDto
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
from_date=from_date,
to_date=to_date,
appointment_type=appointment_type,
location_type=location_type,
organizer_id=organizer_id,
attendee_id=attendee_id,
contact_id=contact_id,
keyword=keyword,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,
branch_id=branch_id,
assignee_ids=assignee_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    appointment_type: str | Unset = UNSET,
    location_type: str | Unset = UNSET,
    organizer_id: UUID | Unset = UNSET,
    attendee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    keyword: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: AppointmentsListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_ids: str | Unset = UNSET,

) -> Response[PagedResultOfAppointmentSummaryDto]:
    """ Danh sách lịch hẹn. Các bộ lọc trạng thái, loại và hình thức nhận nhiều giá trị cách nhau bằng dấu
    phẩy.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        appointment_type (str | Unset):
        location_type (str | Unset):
        organizer_id (UUID | Unset):
        attendee_id (UUID | Unset):
        contact_id (UUID | Unset):
        keyword (str | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (AppointmentsListColumnFilters | Unset):
        f (str | Unset):
        branch_id (UUID | Unset):
        assignee_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAppointmentSummaryDto]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
status=status,
from_date=from_date,
to_date=to_date,
appointment_type=appointment_type,
location_type=location_type,
organizer_id=organizer_id,
attendee_id=attendee_id,
contact_id=contact_id,
keyword=keyword,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,
branch_id=branch_id,
assignee_ids=assignee_ids,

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
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    appointment_type: str | Unset = UNSET,
    location_type: str | Unset = UNSET,
    organizer_id: UUID | Unset = UNSET,
    attendee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    keyword: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_direction: str | Unset = UNSET,
    column_filters: AppointmentsListColumnFilters | Unset = UNSET,
    f: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    assignee_ids: str | Unset = UNSET,

) -> PagedResultOfAppointmentSummaryDto | None:
    """ Danh sách lịch hẹn. Các bộ lọc trạng thái, loại và hình thức nhận nhiều giá trị cách nhau bằng dấu
    phẩy.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        appointment_type (str | Unset):
        location_type (str | Unset):
        organizer_id (UUID | Unset):
        attendee_id (UUID | Unset):
        contact_id (UUID | Unset):
        keyword (str | Unset):
        sort_by (str | Unset):
        sort_direction (str | Unset):
        column_filters (AppointmentsListColumnFilters | Unset):
        f (str | Unset):
        branch_id (UUID | Unset):
        assignee_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAppointmentSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
status=status,
from_date=from_date,
to_date=to_date,
appointment_type=appointment_type,
location_type=location_type,
organizer_id=organizer_id,
attendee_id=attendee_id,
contact_id=contact_id,
keyword=keyword,
sort_by=sort_by,
sort_direction=sort_direction,
column_filters=column_filters,
f=f,
branch_id=branch_id,
assignee_ids=assignee_ids,

    )).parsed
