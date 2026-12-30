from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_integration_pt_session_dto import PagedResultOfIntegrationPtSessionDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    trainer_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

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

    json_trainer_id: str | Unset = UNSET
    if not isinstance(trainer_id, Unset):
        json_trainer_id = str(trainer_id)
    params["trainerId"] = json_trainer_id

    json_member_id: str | Unset = UNSET
    if not isinstance(member_id, Unset):
        json_member_id = str(member_id)
    params["memberId"] = json_member_id

    params["branchCode"] = branch_code

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/integrations/pt-schedule",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfIntegrationPtSessionDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfIntegrationPtSessionDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfIntegrationPtSessionDto]:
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
    trainer_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationPtSessionDto]:
    """ Lịch tập với huấn luyện viên theo khoảng ngày, huấn luyện viên hoặc hội viên.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        trainer_id (UUID | Unset):
        member_id (UUID | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationPtSessionDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
trainer_id=trainer_id,
member_id=member_id,
branch_code=branch_code,
page_number=page_number,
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
    trainer_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationPtSessionDto | None:
    """ Lịch tập với huấn luyện viên theo khoảng ngày, huấn luyện viên hoặc hội viên.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        trainer_id (UUID | Unset):
        member_id (UUID | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationPtSessionDto
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
trainer_id=trainer_id,
member_id=member_id,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    trainer_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationPtSessionDto]:
    """ Lịch tập với huấn luyện viên theo khoảng ngày, huấn luyện viên hoặc hội viên.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        trainer_id (UUID | Unset):
        member_id (UUID | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationPtSessionDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
trainer_id=trainer_id,
member_id=member_id,
branch_code=branch_code,
page_number=page_number,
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
    trainer_id: UUID | Unset = UNSET,
    member_id: UUID | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationPtSessionDto | None:
    """ Lịch tập với huấn luyện viên theo khoảng ngày, huấn luyện viên hoặc hội viên.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        trainer_id (UUID | Unset):
        member_id (UUID | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationPtSessionDto
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
trainer_id=trainer_id,
member_id=member_id,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    )).parsed
