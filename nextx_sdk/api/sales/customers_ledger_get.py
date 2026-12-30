from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.customer_ledger_list_result import CustomerLedgerListResult
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_reversals: bool | Unset = False,
    entry_types: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["includeReversals"] = include_reversals

    params["entryTypes"] = entry_types


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/customers/{id}/ledger".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CustomerLedgerListResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = CustomerLedgerListResult.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CustomerLedgerListResult | ProblemDetails]:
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
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_reversals: bool | Unset = False,
    entry_types: str | Unset = UNSET,

) -> Response[CustomerLedgerListResult | ProblemDetails]:
    """ Sổ công nợ của khách: đơn hàng, phiếu thu và số dư, mới nhất trước.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_reversals (bool | Unset):  Default: False.
        entry_types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerLedgerListResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page_number=page_number,
page_size=page_size,
include_reversals=include_reversals,
entry_types=entry_types,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_reversals: bool | Unset = False,
    entry_types: str | Unset = UNSET,

) -> CustomerLedgerListResult | ProblemDetails | None:
    """ Sổ công nợ của khách: đơn hàng, phiếu thu và số dư, mới nhất trước.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_reversals (bool | Unset):  Default: False.
        entry_types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerLedgerListResult | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
page_number=page_number,
page_size=page_size,
include_reversals=include_reversals,
entry_types=entry_types,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_reversals: bool | Unset = False,
    entry_types: str | Unset = UNSET,

) -> Response[CustomerLedgerListResult | ProblemDetails]:
    """ Sổ công nợ của khách: đơn hàng, phiếu thu và số dư, mới nhất trước.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_reversals (bool | Unset):  Default: False.
        entry_types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomerLedgerListResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page_number=page_number,
page_size=page_size,
include_reversals=include_reversals,
entry_types=entry_types,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    include_reversals: bool | Unset = False,
    entry_types: str | Unset = UNSET,

) -> CustomerLedgerListResult | ProblemDetails | None:
    """ Sổ công nợ của khách: đơn hàng, phiếu thu và số dư, mới nhất trước.

    Args:
        id (UUID):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        include_reversals (bool | Unset):  Default: False.
        entry_types (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomerLedgerListResult | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
page_number=page_number,
page_size=page_size,
include_reversals=include_reversals,
entry_types=entry_types,

    )).parsed
