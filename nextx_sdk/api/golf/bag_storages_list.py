from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_bag_storage_rental_summary_dto import PagedResultOfBagStorageRentalSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["MemberId"] = json_member_id

    params["Status"] = status

    params["Search"] = search

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["From"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["To"] = json_to

    params["Page"] = page

    params["PageSize"] = page_size

    params["BranchIds"] = branch_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/bag-storages",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfBagStorageRentalSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfBagStorageRentalSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfBagStorageRentalSummaryDto]:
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
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedResultOfBagStorageRentalSummaryDto]:
    """ Danh sách phiếu gửi túi gậy theo gói tháng.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfBagStorageRentalSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
search=search,
from_=from_,
to=to,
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
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedResultOfBagStorageRentalSummaryDto | None:
    """ Danh sách phiếu gửi túi gậy theo gói tháng.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfBagStorageRentalSummaryDto
     """


    return sync_detailed(
        client=client,
member_id=member_id,
status=status,
search=search,
from_=from_,
to=to,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> Response[PagedResultOfBagStorageRentalSummaryDto]:
    """ Danh sách phiếu gửi túi gậy theo gói tháng.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfBagStorageRentalSummaryDto]
     """


    kwargs = _get_kwargs(
        member_id=member_id,
status=status,
search=search,
from_=from_,
to=to,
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
    member_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    search: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    branch_ids: str | Unset = UNSET,

) -> PagedResultOfBagStorageRentalSummaryDto | None:
    """ Danh sách phiếu gửi túi gậy theo gói tháng.

    Args:
        member_id (UUID | Unset):
        status (str | Unset):
        search (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        page (int | Unset):
        page_size (int | Unset):
        branch_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfBagStorageRentalSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
member_id=member_id,
status=status,
search=search,
from_=from_,
to=to,
page=page,
page_size=page_size,
branch_ids=branch_ids,

    )).parsed
