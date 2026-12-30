from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.aging_report_dto import AgingReportDto
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    party_type: str | Unset = 'customer',
    as_of: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["partyType"] = party_type

    json_as_of: str | Unset = UNSET
    if not isinstance(as_of, Unset):
        json_as_of = as_of.isoformat()
    params["asOf"] = json_as_of

    params["search"] = search

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/reports/aging",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AgingReportDto | None:
    if response.status_code == 200:
        response_200 = AgingReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AgingReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    party_type: str | Unset = 'customer',
    as_of: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[AgingReportDto]:
    """ Công nợ theo số ngày quá hạn của khách hàng hoặc nhà cung cấp.

    Args:
        party_type (str | Unset):  Default: 'customer'.
        as_of (datetime.datetime | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgingReportDto]
     """


    kwargs = _get_kwargs(
        party_type=party_type,
as_of=as_of,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    party_type: str | Unset = 'customer',
    as_of: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> AgingReportDto | None:
    """ Công nợ theo số ngày quá hạn của khách hàng hoặc nhà cung cấp.

    Args:
        party_type (str | Unset):  Default: 'customer'.
        as_of (datetime.datetime | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgingReportDto
     """


    return sync_detailed(
        client=client,
party_type=party_type,
as_of=as_of,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    party_type: str | Unset = 'customer',
    as_of: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[AgingReportDto]:
    """ Công nợ theo số ngày quá hạn của khách hàng hoặc nhà cung cấp.

    Args:
        party_type (str | Unset):  Default: 'customer'.
        as_of (datetime.datetime | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgingReportDto]
     """


    kwargs = _get_kwargs(
        party_type=party_type,
as_of=as_of,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    party_type: str | Unset = 'customer',
    as_of: datetime.datetime | Unset = UNSET,
    search: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> AgingReportDto | None:
    """ Công nợ theo số ngày quá hạn của khách hàng hoặc nhà cung cấp.

    Args:
        party_type (str | Unset):  Default: 'customer'.
        as_of (datetime.datetime | Unset):
        search (str | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgingReportDto
     """


    return (await asyncio_detailed(
        client=client,
party_type=party_type,
as_of=as_of,
search=search,
sort_by=sort_by,
sort_dir=sort_dir,
page=page,
page_size=page_size,

    )).parsed
