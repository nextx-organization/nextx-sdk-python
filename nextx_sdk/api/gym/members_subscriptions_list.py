from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_subscription_summary_dto import PagedResultOfSubscriptionSummaryDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_all: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["includeAll"] = include_all


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members/{id}/subscriptions".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfSubscriptionSummaryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfSubscriptionSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfSubscriptionSummaryDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_all: bool | Unset = False,

) -> Response[PagedResultOfSubscriptionSummaryDto | ProblemDetails]:
    """ Các gói tập của hội viên, lọc theo trạng thái.

    Args:
        id (UUID):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_all (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSubscriptionSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,
page_number=page_number,
page_size=page_size,
include_all=include_all,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_all: bool | Unset = False,

) -> PagedResultOfSubscriptionSummaryDto | ProblemDetails | None:
    """ Các gói tập của hội viên, lọc theo trạng thái.

    Args:
        id (UUID):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_all (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSubscriptionSummaryDto | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
status=status,
page_number=page_number,
page_size=page_size,
include_all=include_all,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_all: bool | Unset = False,

) -> Response[PagedResultOfSubscriptionSummaryDto | ProblemDetails]:
    """ Các gói tập của hội viên, lọc theo trạng thái.

    Args:
        id (UUID):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_all (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSubscriptionSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,
page_number=page_number,
page_size=page_size,
include_all=include_all,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_all: bool | Unset = False,

) -> PagedResultOfSubscriptionSummaryDto | ProblemDetails | None:
    """ Các gói tập của hội viên, lọc theo trạng thái.

    Args:
        id (UUID):
        status (str | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_all (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSubscriptionSummaryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
status=status,
page_number=page_number,
page_size=page_size,
include_all=include_all,

    )).parsed
