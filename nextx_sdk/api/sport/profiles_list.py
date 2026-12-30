from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.sport_profile_summary_dto_paged_result import SportProfileSummaryDtoPagedResult
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    preferred_sport_type_id: UUID | Unset = UNSET,
    has_no_show: bool | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["status"] = status

    json_preferred_sport_type_id: str | Unset = UNSET
    if not isinstance(preferred_sport_type_id, Unset):
        json_preferred_sport_type_id = str(preferred_sport_type_id)
    params["preferredSportTypeId"] = json_preferred_sport_type_id

    params["hasNoShow"] = has_no_show

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["createdFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["createdTo"] = json_created_to

    json_customer_group_id: str | Unset = UNSET
    if not isinstance(customer_group_id, Unset):
        json_customer_group_id = str(customer_group_id)
    params["customerGroupId"] = json_customer_group_id

    json_source_id: str | Unset = UNSET
    if not isinstance(source_id, Unset):
        json_source_id = str(source_id)
    params["sourceId"] = json_source_id

    json_birthday_from: str | Unset = UNSET
    if not isinstance(birthday_from, Unset):
        json_birthday_from = birthday_from.isoformat()
    params["birthdayFrom"] = json_birthday_from

    json_birthday_to: str | Unset = UNSET
    if not isinstance(birthday_to, Unset):
        json_birthday_to = birthday_to.isoformat()
    params["birthdayTo"] = json_birthday_to

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sport/profiles",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SportProfileSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = SportProfileSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SportProfileSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    preferred_sport_type_id: UUID | Unset = UNSET,
    has_no_show: bool | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[SportProfileSummaryDtoPagedResult]:
    """ Danh sách người chơi.

    Args:
        search (str | Unset):
        status (str | Unset):
        preferred_sport_type_id (UUID | Unset):
        has_no_show (bool | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        customer_group_id (UUID | Unset):
        source_id (UUID | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SportProfileSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
preferred_sport_type_id=preferred_sport_type_id,
has_no_show=has_no_show,
created_from=created_from,
created_to=created_to,
customer_group_id=customer_group_id,
source_id=source_id,
birthday_from=birthday_from,
birthday_to=birthday_to,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    preferred_sport_type_id: UUID | Unset = UNSET,
    has_no_show: bool | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> SportProfileSummaryDtoPagedResult | None:
    """ Danh sách người chơi.

    Args:
        search (str | Unset):
        status (str | Unset):
        preferred_sport_type_id (UUID | Unset):
        has_no_show (bool | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        customer_group_id (UUID | Unset):
        source_id (UUID | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SportProfileSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
search=search,
status=status,
preferred_sport_type_id=preferred_sport_type_id,
has_no_show=has_no_show,
created_from=created_from,
created_to=created_to,
customer_group_id=customer_group_id,
source_id=source_id,
birthday_from=birthday_from,
birthday_to=birthday_to,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    preferred_sport_type_id: UUID | Unset = UNSET,
    has_no_show: bool | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[SportProfileSummaryDtoPagedResult]:
    """ Danh sách người chơi.

    Args:
        search (str | Unset):
        status (str | Unset):
        preferred_sport_type_id (UUID | Unset):
        has_no_show (bool | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        customer_group_id (UUID | Unset):
        source_id (UUID | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SportProfileSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        search=search,
status=status,
preferred_sport_type_id=preferred_sport_type_id,
has_no_show=has_no_show,
created_from=created_from,
created_to=created_to,
customer_group_id=customer_group_id,
source_id=source_id,
birthday_from=birthday_from,
birthday_to=birthday_to,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    status: str | Unset = UNSET,
    preferred_sport_type_id: UUID | Unset = UNSET,
    has_no_show: bool | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,

) -> SportProfileSummaryDtoPagedResult | None:
    """ Danh sách người chơi.

    Args:
        search (str | Unset):
        status (str | Unset):
        preferred_sport_type_id (UUID | Unset):
        has_no_show (bool | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        customer_group_id (UUID | Unset):
        source_id (UUID | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SportProfileSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
search=search,
status=status,
preferred_sport_type_id=preferred_sport_type_id,
has_no_show=has_no_show,
created_from=created_from,
created_to=created_to,
customer_group_id=customer_group_id,
source_id=source_id,
birthday_from=birthday_from,
birthday_to=birthday_to,
page_number=page_number,
page_size=page_size,

    )).parsed
