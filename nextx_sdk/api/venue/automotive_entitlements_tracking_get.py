from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.tracking_page_dto import TrackingPageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    search: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    plan_id: UUID | Unset = UNSET,
    sold_by: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["search"] = search

    params["filter"] = filter_

    json_plan_id: str | Unset = UNSET
    if not isinstance(plan_id, Unset):
        json_plan_id = str(plan_id)
    params["planId"] = json_plan_id

    json_sold_by: str | Unset = UNSET
    if not isinstance(sold_by, Unset):
        json_sold_by = str(sold_by)
    params["soldBy"] = json_sold_by

    params["page"] = page

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/automotive/entitlements/tracking",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> TrackingPageDto | None:
    if response.status_code == 200:
        response_200 = TrackingPageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[TrackingPageDto]:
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
    filter_: str | Unset = UNSET,
    plan_id: UUID | Unset = UNSET,
    sold_by: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,

) -> Response[TrackingPageDto]:
    """ Theo dõi các gói khách đã mua: số buổi còn lại, hạn dùng, công nợ.

    Args:
        search (str | Unset):
        filter_ (str | Unset):
        plan_id (UUID | Unset):
        sold_by (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingPageDto]
     """


    kwargs = _get_kwargs(
        search=search,
filter_=filter_,
plan_id=plan_id,
sold_by=sold_by,
page=page,
page_size=page_size,
branch_id=branch_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    plan_id: UUID | Unset = UNSET,
    sold_by: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,

) -> TrackingPageDto | None:
    """ Theo dõi các gói khách đã mua: số buổi còn lại, hạn dùng, công nợ.

    Args:
        search (str | Unset):
        filter_ (str | Unset):
        plan_id (UUID | Unset):
        sold_by (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingPageDto
     """


    return sync_detailed(
        client=client,
search=search,
filter_=filter_,
plan_id=plan_id,
sold_by=sold_by,
page=page,
page_size=page_size,
branch_id=branch_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    plan_id: UUID | Unset = UNSET,
    sold_by: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,

) -> Response[TrackingPageDto]:
    """ Theo dõi các gói khách đã mua: số buổi còn lại, hạn dùng, công nợ.

    Args:
        search (str | Unset):
        filter_ (str | Unset):
        plan_id (UUID | Unset):
        sold_by (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingPageDto]
     """


    kwargs = _get_kwargs(
        search=search,
filter_=filter_,
plan_id=plan_id,
sold_by=sold_by,
page=page,
page_size=page_size,
branch_id=branch_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    plan_id: UUID | Unset = UNSET,
    sold_by: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    branch_id: UUID | Unset = UNSET,

) -> TrackingPageDto | None:
    """ Theo dõi các gói khách đã mua: số buổi còn lại, hạn dùng, công nợ.

    Args:
        search (str | Unset):
        filter_ (str | Unset):
        plan_id (UUID | Unset):
        sold_by (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingPageDto
     """


    return (await asyncio_detailed(
        client=client,
search=search,
filter_=filter_,
plan_id=plan_id,
sold_by=sold_by,
page=page,
page_size=page_size,
branch_id=branch_id,

    )).parsed
