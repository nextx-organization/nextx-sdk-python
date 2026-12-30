from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.work_review_dto import WorkReviewDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    branch_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    low_only: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params["lowOnly"] = low_only


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/venue/automotive/workshop/reviews",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[WorkReviewDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = WorkReviewDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[WorkReviewDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    low_only: bool | Unset = UNSET,

) -> Response[list[WorkReviewDto]]:
    """ Đánh giá của khách sau khi sửa xe.

    Args:
        branch_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        low_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WorkReviewDto]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_=from_,
to=to,
low_only=low_only,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    low_only: bool | Unset = UNSET,

) -> list[WorkReviewDto] | None:
    """ Đánh giá của khách sau khi sửa xe.

    Args:
        branch_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        low_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WorkReviewDto]
     """


    return sync_detailed(
        client=client,
branch_id=branch_id,
from_=from_,
to=to,
low_only=low_only,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    low_only: bool | Unset = UNSET,

) -> Response[list[WorkReviewDto]]:
    """ Đánh giá của khách sau khi sửa xe.

    Args:
        branch_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        low_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WorkReviewDto]]
     """


    kwargs = _get_kwargs(
        branch_id=branch_id,
from_=from_,
to=to,
low_only=low_only,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    from_: datetime.date,
    to: datetime.date,
    low_only: bool | Unset = UNSET,

) -> list[WorkReviewDto] | None:
    """ Đánh giá của khách sau khi sửa xe.

    Args:
        branch_id (UUID | Unset):
        from_ (datetime.date):
        to (datetime.date):
        low_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WorkReviewDto]
     """


    return (await asyncio_detailed(
        client=client,
branch_id=branch_id,
from_=from_,
to=to,
low_only=low_only,

    )).parsed
