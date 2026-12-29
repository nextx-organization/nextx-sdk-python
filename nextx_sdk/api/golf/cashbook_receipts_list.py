from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_receipts_dto import PagedReceiptsDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    receipt_type: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["BranchId"] = json_branch_id

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["MemberId"] = json_member_id

    params["ReceiptType"] = receipt_type

    params["PaymentMethod"] = payment_method

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["FromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["ToDate"] = json_to_date

    params["Search"] = search

    params["Page"] = page

    params["PageSize"] = page_size

    params["branchIds"] = branch_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/cashbook/receipts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedReceiptsDto | None:
    if response.status_code == 200:
        response_200 = PagedReceiptsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedReceiptsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    receipt_type: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedReceiptsDto]:
    """ Danh sách phiếu thu của sân golf.

    Args:
        branch_id (UUID | Unset):
        member_id (UUID | Unset):
        receipt_type (str | Unset):
        payment_method (str | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedReceiptsDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
member_id=member_id,
receipt_type=receipt_type,
payment_method=payment_method,
from_date=from_date,
to_date=to_date,
search=search,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    receipt_type: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedReceiptsDto | None:
    """ Danh sách phiếu thu của sân golf.

    Args:
        branch_id (UUID | Unset):
        member_id (UUID | Unset):
        receipt_type (str | Unset):
        payment_method (str | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedReceiptsDto
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
member_id=member_id,
receipt_type=receipt_type,
payment_method=payment_method,
from_date=from_date,
to_date=to_date,
search=search,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    receipt_type: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedReceiptsDto]:
    """ Danh sách phiếu thu của sân golf.

    Args:
        branch_id (UUID | Unset):
        member_id (UUID | Unset):
        receipt_type (str | Unset):
        payment_method (str | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedReceiptsDto]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
member_id=member_id,
receipt_type=receipt_type,
payment_method=payment_method,
from_date=from_date,
to_date=to_date,
search=search,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    receipt_type: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedReceiptsDto | None:
    """ Danh sách phiếu thu của sân golf.

    Args:
        branch_id (UUID | Unset):
        member_id (UUID | Unset):
        receipt_type (str | Unset):
        payment_method (str | Unset):
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedReceiptsDto
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
member_id=member_id,
receipt_type=receipt_type,
payment_method=payment_method,
from_date=from_date,
to_date=to_date,
search=search,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    )).parsed
