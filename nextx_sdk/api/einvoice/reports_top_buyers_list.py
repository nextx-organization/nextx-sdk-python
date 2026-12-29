from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.top_buyer_dto import TopBuyerDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    limit: int | Unset = 5,
    branch_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_date: str | Unset = UNSET
    if not isinstance(from_date, Unset):
        json_from_date = from_date.isoformat()
    params["fromDate"] = json_from_date

    json_to_date: str | Unset = UNSET
    if not isinstance(to_date, Unset):
        json_to_date = to_date.isoformat()
    params["toDate"] = json_to_date

    params["limit"] = limit

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/einvoice/reports/top-buyers",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[TopBuyerDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = TopBuyerDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[TopBuyerDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    limit: int | Unset = 5,
    branch_id: UUID | Unset = UNSET,

) -> Response[list[TopBuyerDto]]:
    """ Khách mua có tổng giá trị hoá đơn cao nhất trong kỳ.

    Args:
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        limit (int | Unset):  Default: 5.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TopBuyerDto]]
     """


    kwargs = _get_kwargs(
        from_date=from_date,
to_date=to_date,
limit=limit,
branch_id=branch_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    limit: int | Unset = 5,
    branch_id: UUID | Unset = UNSET,

) -> list[TopBuyerDto] | None:
    """ Khách mua có tổng giá trị hoá đơn cao nhất trong kỳ.

    Args:
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        limit (int | Unset):  Default: 5.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TopBuyerDto]
     """


    return sync_detailed(
        client=client,
from_date=from_date,
to_date=to_date,
limit=limit,
branch_id=branch_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    limit: int | Unset = 5,
    branch_id: UUID | Unset = UNSET,

) -> Response[list[TopBuyerDto]]:
    """ Khách mua có tổng giá trị hoá đơn cao nhất trong kỳ.

    Args:
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        limit (int | Unset):  Default: 5.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TopBuyerDto]]
     """


    kwargs = _get_kwargs(
        from_date=from_date,
to_date=to_date,
limit=limit,
branch_id=branch_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_date: datetime.date | Unset = UNSET,
    to_date: datetime.date | Unset = UNSET,
    limit: int | Unset = 5,
    branch_id: UUID | Unset = UNSET,

) -> list[TopBuyerDto] | None:
    """ Khách mua có tổng giá trị hoá đơn cao nhất trong kỳ.

    Args:
        from_date (datetime.date | Unset):
        to_date (datetime.date | Unset):
        limit (int | Unset):  Default: 5.
        branch_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TopBuyerDto]
     """


    return (await asyncio_detailed(
        client=client,
from_date=from_date,
to_date=to_date,
limit=limit,
branch_id=branch_id,

    )).parsed
