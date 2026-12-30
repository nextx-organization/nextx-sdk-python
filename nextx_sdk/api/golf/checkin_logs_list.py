from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_checkin_logs_dto import PagedCheckinLogsDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    member_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    method: str | Unset = UNSET,
    status: str | Unset = UNSET,
    device_id: UUID | Unset = UNSET,
    linked_booking_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    contract_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["MemberId"] = json_member_id

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["BranchId"] = json_branch_id

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["FromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["ToDate"] = json_to_date

    params["Method"] = method

    params["Status"] = status

    json_device_id: str | Unset = UNSET
    if not isinstance(device_id, Unset):
        json_device_id = str(device_id)
    params["DeviceId"] = json_device_id

    params["LinkedBookingType"] = linked_booking_type

    params["Search"] = search

    params["Page"] = page

    params["PageSize"] = page_size

    json_contract_id: str | Unset = UNSET
    if not isinstance(contract_id, Unset):
        json_contract_id = str(contract_id)
    params["ContractId"] = json_contract_id

    params["branchIds"] = branch_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/checkin/logs",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedCheckinLogsDto | None:
    if response.status_code == 200:
        response_200 = PagedCheckinLogsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedCheckinLogsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    method: str | Unset = UNSET,
    status: str | Unset = UNSET,
    device_id: UUID | Unset = UNSET,
    linked_booking_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    contract_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedCheckinLogsDto]:
    """ Lịch sử vào ra sân, lọc theo hội viên, chi nhánh, ngày, cách vào và thiết bị.

    Args:
        member_id (UUID | Unset):
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        method (str | Unset):
        status (str | Unset):
        device_id (UUID | Unset):
        linked_booking_type (str | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        contract_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedCheckinLogsDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
method=method,
status=status,
device_id=device_id,
linked_booking_type=linked_booking_type,
search=search,
page=page,
page_size=page_size,
contract_id=contract_id,
branch_ids=branch_ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    method: str | Unset = UNSET,
    status: str | Unset = UNSET,
    device_id: UUID | Unset = UNSET,
    linked_booking_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    contract_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedCheckinLogsDto | None:
    """ Lịch sử vào ra sân, lọc theo hội viên, chi nhánh, ngày, cách vào và thiết bị.

    Args:
        member_id (UUID | Unset):
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        method (str | Unset):
        status (str | Unset):
        device_id (UUID | Unset):
        linked_booking_type (str | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        contract_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedCheckinLogsDto
     """


    return sync_detailed(
        client=client,
member_id=member_id,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
method=method,
status=status,
device_id=device_id,
linked_booking_type=linked_booking_type,
search=search,
page=page,
page_size=page_size,
contract_id=contract_id,
branch_ids=branch_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    method: str | Unset = UNSET,
    status: str | Unset = UNSET,
    device_id: UUID | Unset = UNSET,
    linked_booking_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    contract_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedCheckinLogsDto]:
    """ Lịch sử vào ra sân, lọc theo hội viên, chi nhánh, ngày, cách vào và thiết bị.

    Args:
        member_id (UUID | Unset):
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        method (str | Unset):
        status (str | Unset):
        device_id (UUID | Unset):
        linked_booking_type (str | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        contract_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedCheckinLogsDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
method=method,
status=status,
device_id=device_id,
linked_booking_type=linked_booking_type,
search=search,
page=page,
page_size=page_size,
contract_id=contract_id,
branch_ids=branch_ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    method: str | Unset = UNSET,
    status: str | Unset = UNSET,
    device_id: UUID | Unset = UNSET,
    linked_booking_type: str | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    contract_id: UUID | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedCheckinLogsDto | None:
    """ Lịch sử vào ra sân, lọc theo hội viên, chi nhánh, ngày, cách vào và thiết bị.

    Args:
        member_id (UUID | Unset):
        branch_id (UUID | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        method (str | Unset):
        status (str | Unset):
        device_id (UUID | Unset):
        linked_booking_type (str | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        contract_id (UUID | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedCheckinLogsDto
     """


    return (await asyncio_detailed(
        client=client,
member_id=member_id,
branch_id=branch_id,
from_date=from_date,
to_date=to_date,
method=method,
status=status,
device_id=device_id,
linked_booking_type=linked_booking_type,
search=search,
page=page,
page_size=page_size,
contract_id=contract_id,
branch_ids=branch_ids,

    )).parsed
