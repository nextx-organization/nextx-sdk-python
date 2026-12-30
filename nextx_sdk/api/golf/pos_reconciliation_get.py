from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.sales_reconciliation_dto import SalesReconciliationDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    sync_status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["syncStatus"] = sync_status

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/golf/pos/reconciliation",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SalesReconciliationDto | None:
    if response.status_code == 200:
        response_200 = SalesReconciliationDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SalesReconciliationDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    sync_status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[SalesReconciliationDto]:
    """ Đối chiếu sản phẩm bán kèm vé sân với đơn trong Bán hàng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        sync_status (str | Unset):
        branch_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SalesReconciliationDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
sync_status=sync_status,
branch_id=branch_id,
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    sync_status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> SalesReconciliationDto | None:
    """ Đối chiếu sản phẩm bán kèm vé sân với đơn trong Bán hàng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        sync_status (str | Unset):
        branch_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SalesReconciliationDto
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
sync_status=sync_status,
branch_id=branch_id,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    sync_status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[SalesReconciliationDto]:
    """ Đối chiếu sản phẩm bán kèm vé sân với đơn trong Bán hàng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        sync_status (str | Unset):
        branch_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SalesReconciliationDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
sync_status=sync_status,
branch_id=branch_id,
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
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    sync_status: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> SalesReconciliationDto | None:
    """ Đối chiếu sản phẩm bán kèm vé sân với đơn trong Bán hàng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        sync_status (str | Unset):
        branch_id (UUID | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SalesReconciliationDto
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
sync_status=sync_status,
branch_id=branch_id,
page=page,
page_size=page_size,

    )).parsed
