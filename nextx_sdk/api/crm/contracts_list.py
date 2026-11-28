from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_contract_summary_dto import PagedResultOfContractSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    q: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    total_value_gte: float | Unset = UNSET,
    total_value_lte: float | Unset = UNSET,
    e_sign_status: str | Unset = UNSET,
    document_count: str | Unset = UNSET,
    copy_kind: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageSize"] = page_size

    params["status"] = status

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id

    json_contact_id: str | Unset = UNSET
    if not isinstance(contact_id, Unset):
        json_contact_id = str(contact_id)
    params["contactId"] = json_contact_id

    json_opportunity_id: str | Unset = UNSET
    if not isinstance(opportunity_id, Unset):
        json_opportunity_id = str(opportunity_id)
    params["opportunityId"] = json_opportunity_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["q"] = q

    params["sortBy"] = sort_by

    params["sortOrder"] = sort_order

    params["totalValueGte"] = total_value_gte

    params["totalValueLte"] = total_value_lte

    params["eSignStatus"] = e_sign_status

    params["documentCount"] = document_count

    params["copyKind"] = copy_kind


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/contracts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfContractSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfContractSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfContractSummaryDto]:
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
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    q: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    total_value_gte: float | Unset = UNSET,
    total_value_lte: float | Unset = UNSET,
    e_sign_status: str | Unset = UNSET,
    document_count: str | Unset = UNSET,
    copy_kind: str | Unset = UNSET,

) -> Response[PagedResultOfContractSummaryDto]:
    """ Lấy danh sách hợp đồng

     Trả về danh sách hợp đồng phân trang. Filter: status, assigneeId, contactId, opportunityId,
    fromDate, toDate, totalValueGte/totalValueLte (khoảng giá trị HĐ trước VAT — VND), q (tìm theo
    tên/mã). Sort: sortBy (name|totalwithvat|effectivedate|expirydate), sortOrder (asc|desc).

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        q (str | Unset):
        sort_by (str | Unset):
        sort_order (str | Unset):
        total_value_gte (float | Unset):
        total_value_lte (float | Unset):
        e_sign_status (str | Unset):
        document_count (str | Unset):
        copy_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfContractSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
status=status,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
from_date=from_date,
to_date=to_date,
q=q,
sort_by=sort_by,
sort_order=sort_order,
total_value_gte=total_value_gte,
total_value_lte=total_value_lte,
e_sign_status=e_sign_status,
document_count=document_count,
copy_kind=copy_kind,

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
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    q: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    total_value_gte: float | Unset = UNSET,
    total_value_lte: float | Unset = UNSET,
    e_sign_status: str | Unset = UNSET,
    document_count: str | Unset = UNSET,
    copy_kind: str | Unset = UNSET,

) -> PagedResultOfContractSummaryDto | None:
    """ Lấy danh sách hợp đồng

     Trả về danh sách hợp đồng phân trang. Filter: status, assigneeId, contactId, opportunityId,
    fromDate, toDate, totalValueGte/totalValueLte (khoảng giá trị HĐ trước VAT — VND), q (tìm theo
    tên/mã). Sort: sortBy (name|totalwithvat|effectivedate|expirydate), sortOrder (asc|desc).

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        q (str | Unset):
        sort_by (str | Unset):
        sort_order (str | Unset):
        total_value_gte (float | Unset):
        total_value_lte (float | Unset):
        e_sign_status (str | Unset):
        document_count (str | Unset):
        copy_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfContractSummaryDto
     """


    return sync_detailed(
        client=client,
page=page,
page_size=page_size,
status=status,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
from_date=from_date,
to_date=to_date,
q=q,
sort_by=sort_by,
sort_order=sort_order,
total_value_gte=total_value_gte,
total_value_lte=total_value_lte,
e_sign_status=e_sign_status,
document_count=document_count,
copy_kind=copy_kind,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_size: int | Unset = 20,
    status: str | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    q: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    total_value_gte: float | Unset = UNSET,
    total_value_lte: float | Unset = UNSET,
    e_sign_status: str | Unset = UNSET,
    document_count: str | Unset = UNSET,
    copy_kind: str | Unset = UNSET,

) -> Response[PagedResultOfContractSummaryDto]:
    """ Lấy danh sách hợp đồng

     Trả về danh sách hợp đồng phân trang. Filter: status, assigneeId, contactId, opportunityId,
    fromDate, toDate, totalValueGte/totalValueLte (khoảng giá trị HĐ trước VAT — VND), q (tìm theo
    tên/mã). Sort: sortBy (name|totalwithvat|effectivedate|expirydate), sortOrder (asc|desc).

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        q (str | Unset):
        sort_by (str | Unset):
        sort_order (str | Unset):
        total_value_gte (float | Unset):
        total_value_lte (float | Unset):
        e_sign_status (str | Unset):
        document_count (str | Unset):
        copy_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfContractSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
page_size=page_size,
status=status,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
from_date=from_date,
to_date=to_date,
q=q,
sort_by=sort_by,
sort_order=sort_order,
total_value_gte=total_value_gte,
total_value_lte=total_value_lte,
e_sign_status=e_sign_status,
document_count=document_count,
copy_kind=copy_kind,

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
    assignee_id: UUID | Unset = UNSET,
    contact_id: UUID | Unset = UNSET,
    opportunity_id: UUID | Unset = UNSET,
    from_date: datetime.datetime | Unset = UNSET,
    to_date: datetime.datetime | Unset = UNSET,
    q: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    total_value_gte: float | Unset = UNSET,
    total_value_lte: float | Unset = UNSET,
    e_sign_status: str | Unset = UNSET,
    document_count: str | Unset = UNSET,
    copy_kind: str | Unset = UNSET,

) -> PagedResultOfContractSummaryDto | None:
    """ Lấy danh sách hợp đồng

     Trả về danh sách hợp đồng phân trang. Filter: status, assigneeId, contactId, opportunityId,
    fromDate, toDate, totalValueGte/totalValueLte (khoảng giá trị HĐ trước VAT — VND), q (tìm theo
    tên/mã). Sort: sortBy (name|totalwithvat|effectivedate|expirydate), sortOrder (asc|desc).

    Args:
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        status (str | Unset):
        assignee_id (UUID | Unset):
        contact_id (UUID | Unset):
        opportunity_id (UUID | Unset):
        from_date (datetime.datetime | Unset):
        to_date (datetime.datetime | Unset):
        q (str | Unset):
        sort_by (str | Unset):
        sort_order (str | Unset):
        total_value_gte (float | Unset):
        total_value_lte (float | Unset):
        e_sign_status (str | Unset):
        document_count (str | Unset):
        copy_kind (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfContractSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_size=page_size,
status=status,
assignee_id=assignee_id,
contact_id=contact_id,
opportunity_id=opportunity_id,
from_date=from_date,
to_date=to_date,
q=q,
sort_by=sort_by,
sort_order=sort_order,
total_value_gte=total_value_gte,
total_value_lte=total_value_lte,
e_sign_status=e_sign_status,
document_count=document_count,
copy_kind=copy_kind,

    )).parsed
