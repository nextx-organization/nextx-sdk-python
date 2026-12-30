from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.bank_lines_dto import BankLinesDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    statement_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 200,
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

    json_statement_id: str | Unset = UNSET
    if not isinstance(statement_id, Unset):
        json_statement_id = str(statement_id)
    params["statementId"] = json_statement_id

    params["status"] = status

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["search"] = search

    params["offset"] = offset

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/bank-statements/lines",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BankLinesDto | None:
    if response.status_code == 200:
        response_200 = BankLinesDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BankLinesDto]:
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
    statement_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 200,
    x_api_version: str | Unset = UNSET,

) -> Response[BankLinesDto]:
    """ Các dòng sao kê, lọc theo quỹ, lần nhập, trạng thái đối chiếu và ngày.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        statement_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 200.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BankLinesDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
statement_id=statement_id,
status=status,
from_=from_,
to=to,
search=search,
offset=offset,
limit=limit,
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
    statement_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 200,
    x_api_version: str | Unset = UNSET,

) -> BankLinesDto | None:
    """ Các dòng sao kê, lọc theo quỹ, lần nhập, trạng thái đối chiếu và ngày.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        statement_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 200.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BankLinesDto
     """


    return sync_detailed(
        client=client,
legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
statement_id=statement_id,
status=status,
from_=from_,
to=to,
search=search,
offset=offset,
limit=limit,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    fund_account_id: UUID | Unset = UNSET,
    statement_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 200,
    x_api_version: str | Unset = UNSET,

) -> Response[BankLinesDto]:
    """ Các dòng sao kê, lọc theo quỹ, lần nhập, trạng thái đối chiếu và ngày.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        statement_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 200.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BankLinesDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
statement_id=statement_id,
status=status,
from_=from_,
to=to,
search=search,
offset=offset,
limit=limit,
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
    statement_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 200,
    x_api_version: str | Unset = UNSET,

) -> BankLinesDto | None:
    """ Các dòng sao kê, lọc theo quỹ, lần nhập, trạng thái đối chiếu và ngày.

    Args:
        legal_entity_id (UUID | Unset):
        fund_account_id (UUID | Unset):
        statement_id (UUID | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 200.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BankLinesDto
     """


    return (await asyncio_detailed(
        client=client,
legal_entity_id=legal_entity_id,
fund_account_id=fund_account_id,
statement_id=statement_id,
status=status,
from_=from_,
to=to,
search=search,
offset=offset,
limit=limit,
x_api_version=x_api_version,

    )).parsed
