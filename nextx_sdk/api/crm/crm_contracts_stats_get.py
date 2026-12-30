from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.crm_contract_stats_dto import CrmContractStatsDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    period_days: int | Unset = 30,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["periodDays"] = period_days


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/contracts/stats",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CrmContractStatsDto | None:
    if response.status_code == 200:
        response_200 = CrmContractStatsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CrmContractStatsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    period_days: int | Unset = 30,

) -> Response[CrmContractStatsDto]:
    """ Số hợp đồng theo trạng thái, giá trị đang hiệu lực và số sắp hết hạn, so với tháng trước.

    Args:
        period_days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CrmContractStatsDto]
     """


    kwargs = _get_kwargs(
        period_days=period_days,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    period_days: int | Unset = 30,

) -> CrmContractStatsDto | None:
    """ Số hợp đồng theo trạng thái, giá trị đang hiệu lực và số sắp hết hạn, so với tháng trước.

    Args:
        period_days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CrmContractStatsDto
     """


    return sync_detailed(
        client=client,
period_days=period_days,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period_days: int | Unset = 30,

) -> Response[CrmContractStatsDto]:
    """ Số hợp đồng theo trạng thái, giá trị đang hiệu lực và số sắp hết hạn, so với tháng trước.

    Args:
        period_days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CrmContractStatsDto]
     """


    kwargs = _get_kwargs(
        period_days=period_days,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period_days: int | Unset = 30,

) -> CrmContractStatsDto | None:
    """ Số hợp đồng theo trạng thái, giá trị đang hiệu lực và số sắp hết hạn, so với tháng trước.

    Args:
        period_days (int | Unset):  Default: 30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CrmContractStatsDto
     """


    return (await asyncio_detailed(
        client=client,
period_days=period_days,

    )).parsed
