from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.customer_segment_counts_dto import CustomerSegmentCountsDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    new_days: int | Unset = 7,
    high_value_threshold: float | Unset = 50000000.0,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["newDays"] = new_days

    params["highValueThreshold"] = high_value_threshold


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/customers/segments/counts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CustomerSegmentCountsDto | None:
    if response.status_code == 200:
        response_200 = CustomerSegmentCountsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CustomerSegmentCountsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    new_days: int | Unset = 7,
    high_value_threshold: float | Unset = 50000000.0,

) -> Response[CustomerSegmentCountsDto]:
    """ Số khách trong các nhóm dựng sẵn: VIP, mới, nên bán thêm, đồng ý nhận tin, bị chặn.

    Args:
        new_days (int | Unset):  Default: 7.
        high_value_threshold (float | Unset):  Default: 50000000.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerSegmentCountsDto]
     """


    kwargs = _get_kwargs(
        new_days=new_days,
high_value_threshold=high_value_threshold,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    new_days: int | Unset = 7,
    high_value_threshold: float | Unset = 50000000.0,

) -> CustomerSegmentCountsDto | None:
    """ Số khách trong các nhóm dựng sẵn: VIP, mới, nên bán thêm, đồng ý nhận tin, bị chặn.

    Args:
        new_days (int | Unset):  Default: 7.
        high_value_threshold (float | Unset):  Default: 50000000.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerSegmentCountsDto
     """


    return sync_detailed(
        client=client,
new_days=new_days,
high_value_threshold=high_value_threshold,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    new_days: int | Unset = 7,
    high_value_threshold: float | Unset = 50000000.0,

) -> Response[CustomerSegmentCountsDto]:
    """ Số khách trong các nhóm dựng sẵn: VIP, mới, nên bán thêm, đồng ý nhận tin, bị chặn.

    Args:
        new_days (int | Unset):  Default: 7.
        high_value_threshold (float | Unset):  Default: 50000000.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerSegmentCountsDto]
     """


    kwargs = _get_kwargs(
        new_days=new_days,
high_value_threshold=high_value_threshold,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    new_days: int | Unset = 7,
    high_value_threshold: float | Unset = 50000000.0,

) -> CustomerSegmentCountsDto | None:
    """ Số khách trong các nhóm dựng sẵn: VIP, mới, nên bán thêm, đồng ý nhận tin, bị chặn.

    Args:
        new_days (int | Unset):  Default: 7.
        high_value_threshold (float | Unset):  Default: 50000000.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerSegmentCountsDto
     """


    return (await asyncio_detailed(
        client=client,
new_days=new_days,
high_value_threshold=high_value_threshold,

    )).parsed
