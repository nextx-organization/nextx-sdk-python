from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_web_form_summary_dto import PagedResultOfWebFormSummaryDto
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    desc: bool | Unset = UNSET,
    has_crm_failed: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["size"] = size

    params["search"] = search

    params["isActive"] = is_active

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["status"] = status

    params["sort"] = sort

    params["desc"] = desc

    params["hasCrmFailed"] = has_crm_failed


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketing/web-forms",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfWebFormSummaryDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfWebFormSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfWebFormSummaryDto]:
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
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    desc: bool | Unset = UNSET,
    has_crm_failed: bool | Unset = UNSET,

) -> Response[PagedResultOfWebFormSummaryDto]:
    """ Danh sách biểu mẫu web, lọc theo tên, trạng thái và ngày tạo.

    Args:
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        status (str | Unset):
        sort (str | Unset):
        desc (bool | Unset):
        has_crm_failed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWebFormSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
size=size,
search=search,
is_active=is_active,
from_=from_,
to=to,
status=status,
sort=sort,
desc=desc,
has_crm_failed=has_crm_failed,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    desc: bool | Unset = UNSET,
    has_crm_failed: bool | Unset = UNSET,

) -> PagedResultOfWebFormSummaryDto | None:
    """ Danh sách biểu mẫu web, lọc theo tên, trạng thái và ngày tạo.

    Args:
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        status (str | Unset):
        sort (str | Unset):
        desc (bool | Unset):
        has_crm_failed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWebFormSummaryDto
     """


    return sync_detailed(
        client=client,
page=page,
size=size,
search=search,
is_active=is_active,
from_=from_,
to=to,
status=status,
sort=sort,
desc=desc,
has_crm_failed=has_crm_failed,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    desc: bool | Unset = UNSET,
    has_crm_failed: bool | Unset = UNSET,

) -> Response[PagedResultOfWebFormSummaryDto]:
    """ Danh sách biểu mẫu web, lọc theo tên, trạng thái và ngày tạo.

    Args:
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        status (str | Unset):
        sort (str | Unset):
        desc (bool | Unset):
        has_crm_failed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfWebFormSummaryDto]
     """


    kwargs = _get_kwargs(
        page=page,
size=size,
search=search,
is_active=is_active,
from_=from_,
to=to,
status=status,
sort=sort,
desc=desc,
has_crm_failed=has_crm_failed,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    desc: bool | Unset = UNSET,
    has_crm_failed: bool | Unset = UNSET,

) -> PagedResultOfWebFormSummaryDto | None:
    """ Danh sách biểu mẫu web, lọc theo tên, trạng thái và ngày tạo.

    Args:
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        status (str | Unset):
        sort (str | Unset):
        desc (bool | Unset):
        has_crm_failed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfWebFormSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
page=page,
size=size,
search=search,
is_active=is_active,
from_=from_,
to=to,
status=status,
sort=sort,
desc=desc,
has_crm_failed=has_crm_failed,

    )).parsed
