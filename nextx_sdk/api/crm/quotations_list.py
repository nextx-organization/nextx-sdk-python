from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_quotation_summary_dto import PagedResultOfQuotationSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    total_gte: float | Unset = UNSET,
    total_lte: float | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    params["status"] = status

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_opportunity_id: str | Unset = UNSET
    if not isinstance(opportunity_id, Unset):
        json_opportunity_id = str(opportunity_id)
    params["opportunityId"] = json_opportunity_id

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["search"] = search

    params["totalGte"] = total_gte

    params["totalLte"] = total_lte


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/quotations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfQuotationSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfQuotationSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfQuotationSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    total_gte: float | Unset = UNSET,
    total_lte: float | Unset = UNSET,

) -> Response[PagedResultOfQuotationSummaryDto]:
    """ Lấy danh sách báo giá

     Trả về danh sách báo giá phân trang. Hỗ trợ lọc theo status, contact, opportunity, assignee, ngày
    tạo, khoảng tổng tiền (totalGte/totalLte — VND), và tìm kiếm theo code/tiêu đề.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        search (str | Unset):
        total_gte (float | Unset):
        total_lte (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfQuotationSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
status=status,
contact_id=contact_id,
opportunity_id=opportunity_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
total_gte=total_gte,
total_lte=total_lte,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    total_gte: float | Unset = UNSET,
    total_lte: float | Unset = UNSET,

) -> PagedResultOfQuotationSummaryDto | None:
    """ Lấy danh sách báo giá

     Trả về danh sách báo giá phân trang. Hỗ trợ lọc theo status, contact, opportunity, assignee, ngày
    tạo, khoảng tổng tiền (totalGte/totalLte — VND), và tìm kiếm theo code/tiêu đề.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        search (str | Unset):
        total_gte (float | Unset):
        total_lte (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfQuotationSummaryDto
     """


    return sync_detailed(
        client=client,
page=page,
page_size=page_size,
status=status,
contact_id=contact_id,
opportunity_id=opportunity_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
total_gte=total_gte,
total_lte=total_lte,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    total_gte: float | Unset = UNSET,
    total_lte: float | Unset = UNSET,

) -> Response[PagedResultOfQuotationSummaryDto]:
    """ Lấy danh sách báo giá

     Trả về danh sách báo giá phân trang. Hỗ trợ lọc theo status, contact, opportunity, assignee, ngày
    tạo, khoảng tổng tiền (totalGte/totalLte — VND), và tìm kiếm theo code/tiêu đề.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        search (str | Unset):
        total_gte (float | Unset):
        total_lte (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfQuotationSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
status=status,
contact_id=contact_id,
opportunity_id=opportunity_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
total_gte=total_gte,
total_lte=total_lte,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    total_gte: float | Unset = UNSET,
    total_lte: float | Unset = UNSET,

) -> PagedResultOfQuotationSummaryDto | None:
    """ Lấy danh sách báo giá

     Trả về danh sách báo giá phân trang. Hỗ trợ lọc theo status, contact, opportunity, assignee, ngày
    tạo, khoảng tổng tiền (totalGte/totalLte — VND), và tìm kiếm theo code/tiêu đề.

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        assignee_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        search (str | Unset):
        total_gte (float | Unset):
        total_lte (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfQuotationSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_size=page_size,
status=status,
contact_id=contact_id,
opportunity_id=opportunity_id,
assignee_id=assignee_id,
from_date=from_date,
to_date=to_date,
search=search,
total_gte=total_gte,
total_lte=total_lte,

    )).parsed
