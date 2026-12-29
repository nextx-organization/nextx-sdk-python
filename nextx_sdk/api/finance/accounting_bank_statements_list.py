from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bank_statement_dto import BankStatementDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_version, Unset):
        headers["X-Api-Version"] = x_api_version



    

    params: dict[str, Any] = {}

    json_legal_entity_id: str | Unset = UNSET
    if not isinstance(legal_entity_id, Unset):
        json_legal_entity_id = str(legal_entity_id)
    params["legalEntityId"] = json_legal_entity_id

    json_fund_account_id: str | Unset = UNSET
    if not isinstance(fund_account_id, Unset):
        json_fund_account_id = str(fund_account_id)
    params["fundAccountId"] = json_fund_account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/bank-statements",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[BankStatementDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = BankStatementDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[BankStatementDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[list[BankStatementDto]]:
    """ Các lần nhập sao kê ngân hàng.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BankStatementDto]]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> list[BankStatementDto] | None:
    """ Các lần nhập sao kê ngân hàng.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BankStatementDto]
     """


    return sync_detailed(
        client=client,
legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[list[BankStatementDto]]:
    """ Các lần nhập sao kê ngân hàng.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[BankStatementDto]]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> list[BankStatementDto] | None:
    """ Các lần nhập sao kê ngân hàng.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[BankStatementDto]
     """


    return (await asyncio_detailed(
        client=client,
legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
x_api_version=x_api_version,

    )).parsed
