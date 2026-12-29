from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.invoice_list_dto import InvoiceListDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    debt: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    direction: str | Unset = UNSET,
    source: str | Unset = UNSET,
    voucher_id: UUID | Unset = UNSET,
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

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_object_id: str | Unset = UNSET
    if not isinstance(object_id, Unset):
        json_object_id = str(object_id)
    params["objectId"] = json_object_id

    params["status"] = status

    params["debt"] = debt

    params["overdue"] = overdue

    params["direction"] = direction

    params["source"] = source

    json_voucher_id: str | Unset = UNSET
    if not isinstance(voucher_id, Unset):
        json_voucher_id = str(voucher_id)
    params["voucherId"] = json_voucher_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/invoices",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> InvoiceListDto | None:
    if response.status_code == 200:
        response_200 = InvoiceListDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[InvoiceListDto]:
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    debt: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    direction: str | Unset = UNSET,
    source: str | Unset = UNSET,
    voucher_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[InvoiceListDto]:
    """ Hoá đơn trong kế toán, lọc theo ngày, đối tượng, trạng thái và công nợ.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        object_id (UUID | Unset):
        status (str | Unset):
        debt (str | Unset):
        overdue (bool | Unset):
        direction (str | Unset):
        source (str | Unset):
        voucher_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceListDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
from_=from_,
to=to,
object_id=object_id,
status=status,
debt=debt,
overdue=overdue,
direction=direction,
source=source,
voucher_id=voucher_id,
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    debt: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    direction: str | Unset = UNSET,
    source: str | Unset = UNSET,
    voucher_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> InvoiceListDto | None:
    """ Hoá đơn trong kế toán, lọc theo ngày, đối tượng, trạng thái và công nợ.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        object_id (UUID | Unset):
        status (str | Unset):
        debt (str | Unset):
        overdue (bool | Unset):
        direction (str | Unset):
        source (str | Unset):
        voucher_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceListDto
     """


    return sync_detailed(
        client=client,
legal_entity_id=legal_entity_id,
from_=from_,
to=to,
object_id=object_id,
status=status,
debt=debt,
overdue=overdue,
direction=direction,
source=source,
voucher_id=voucher_id,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    debt: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    direction: str | Unset = UNSET,
    source: str | Unset = UNSET,
    voucher_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[InvoiceListDto]:
    """ Hoá đơn trong kế toán, lọc theo ngày, đối tượng, trạng thái và công nợ.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        object_id (UUID | Unset):
        status (str | Unset):
        debt (str | Unset):
        overdue (bool | Unset):
        direction (str | Unset):
        source (str | Unset):
        voucher_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceListDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
from_=from_,
to=to,
object_id=object_id,
status=status,
debt=debt,
overdue=overdue,
direction=direction,
source=source,
voucher_id=voucher_id,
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    debt: str | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    direction: str | Unset = UNSET,
    source: str | Unset = UNSET,
    voucher_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> InvoiceListDto | None:
    """ Hoá đơn trong kế toán, lọc theo ngày, đối tượng, trạng thái và công nợ.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        object_id (UUID | Unset):
        status (str | Unset):
        debt (str | Unset):
        overdue (bool | Unset):
        direction (str | Unset):
        source (str | Unset):
        voucher_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceListDto
     """


    return (await asyncio_detailed(
        client=client,
legal_entity_id=legal_entity_id,
from_=from_,
to=to,
object_id=object_id,
status=status,
debt=debt,
overdue=overdue,
direction=direction,
source=source,
voucher_id=voucher_id,
x_api_version=x_api_version,

    )).parsed
