from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.voucher_list_item_dto import VoucherListItemDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    legal_entity_id: UUID | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
    object_type: str | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    missing_attachments: bool | Unset = False,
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

    params["type"] = type_

    params["status"] = status

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    json_account_id: str | Unset = UNSET
    if not isinstance(account_id, Unset):
        json_account_id = str(account_id)
    params["accountId"] = json_account_id

    params["objectType"] = object_type

    json_object_id: str | Unset = UNSET
    if not isinstance(object_id, Unset):
        json_object_id = str(object_id)
    params["objectId"] = json_object_id

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id

    params["missingAttachments"] = missing_attachments


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/vouchers",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[VoucherListItemDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = VoucherListItemDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[VoucherListItemDto]]:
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
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
    object_type: str | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    missing_attachments: bool | Unset = False,
    x_api_version: str | Unset = UNSET,

) -> Response[list[VoucherListItemDto]]:
    """ Chứng từ kế toán, lọc theo loại, trạng thái, ngày, tài khoản và đối tượng.

    Args:
        legal_entity_id (UUID | Unset):
        type_ (str | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        account_id (UUID | Unset):
        object_type (str | Unset):
        object_id (UUID | Unset):
        category_id (UUID | Unset):
        missing_attachments (bool | Unset):  Default: False.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[VoucherListItemDto]]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
type_=type_,
status=status,
from_=from_,
to=to,
account_id=account_id,
object_type=object_type,
object_id=object_id,
category_id=category_id,
missing_attachments=missing_attachments,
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
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
    object_type: str | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    missing_attachments: bool | Unset = False,
    x_api_version: str | Unset = UNSET,

) -> list[VoucherListItemDto] | None:
    """ Chứng từ kế toán, lọc theo loại, trạng thái, ngày, tài khoản và đối tượng.

    Args:
        legal_entity_id (UUID | Unset):
        type_ (str | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        account_id (UUID | Unset):
        object_type (str | Unset):
        object_id (UUID | Unset):
        category_id (UUID | Unset):
        missing_attachments (bool | Unset):  Default: False.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[VoucherListItemDto]
     """


    return sync_detailed(
        client=client,
legal_entity_id=legal_entity_id,
type_=type_,
status=status,
from_=from_,
to=to,
account_id=account_id,
object_type=object_type,
object_id=object_id,
category_id=category_id,
missing_attachments=missing_attachments,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
    object_type: str | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    missing_attachments: bool | Unset = False,
    x_api_version: str | Unset = UNSET,

) -> Response[list[VoucherListItemDto]]:
    """ Chứng từ kế toán, lọc theo loại, trạng thái, ngày, tài khoản và đối tượng.

    Args:
        legal_entity_id (UUID | Unset):
        type_ (str | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        account_id (UUID | Unset):
        object_type (str | Unset):
        object_id (UUID | Unset):
        category_id (UUID | Unset):
        missing_attachments (bool | Unset):  Default: False.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[VoucherListItemDto]]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
type_=type_,
status=status,
from_=from_,
to=to,
account_id=account_id,
object_type=object_type,
object_id=object_id,
category_id=category_id,
missing_attachments=missing_attachments,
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
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    account_id: UUID | Unset = UNSET,
    object_type: str | Unset = UNSET,
    object_id: UUID | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    missing_attachments: bool | Unset = False,
    x_api_version: str | Unset = UNSET,

) -> list[VoucherListItemDto] | None:
    """ Chứng từ kế toán, lọc theo loại, trạng thái, ngày, tài khoản và đối tượng.

    Args:
        legal_entity_id (UUID | Unset):
        type_ (str | Unset):
        status (str | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        account_id (UUID | Unset):
        object_type (str | Unset):
        object_id (UUID | Unset):
        category_id (UUID | Unset):
        missing_attachments (bool | Unset):  Default: False.
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[VoucherListItemDto]
     """


    return (await asyncio_detailed(
        client=client,
legal_entity_id=legal_entity_id,
type_=type_,
status=status,
from_=from_,
to=to,
account_id=account_id,
object_type=object_type,
object_id=object_id,
category_id=category_id,
missing_attachments=missing_attachments,
x_api_version=x_api_version,

    )).parsed
