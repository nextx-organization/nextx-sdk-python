from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_ticket_note_request import AddTicketNoteRequest
from ...models.problem_details import ProblemDetails
from ...models.ticket_note_dto import TicketNoteDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: AddTicketNoteRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/crm/tickets/{id}/notes".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | TicketNoteDto | None:
    if response.status_code == 201:
        response_201 = TicketNoteDto.from_dict(response.json())



        return response_201

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | TicketNoteDto]:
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
    body: AddTicketNoteRequest | Unset = UNSET,

) -> Response[ProblemDetails | TicketNoteDto]:
    """ Thêm ghi chú vào phiếu hỗ trợ. isInternal là false thì nội dung được gửi email cho khách. Ghi chú đã
    thêm thì không sửa, không xoá được.

    Args:
        id (UUID):
        body (AddTicketNoteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TicketNoteDto]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddTicketNoteRequest | Unset = UNSET,

) -> ProblemDetails | TicketNoteDto | None:
    """ Thêm ghi chú vào phiếu hỗ trợ. isInternal là false thì nội dung được gửi email cho khách. Ghi chú đã
    thêm thì không sửa, không xoá được.

    Args:
        id (UUID):
        body (AddTicketNoteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TicketNoteDto
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddTicketNoteRequest | Unset = UNSET,

) -> Response[ProblemDetails | TicketNoteDto]:
    """ Thêm ghi chú vào phiếu hỗ trợ. isInternal là false thì nội dung được gửi email cho khách. Ghi chú đã
    thêm thì không sửa, không xoá được.

    Args:
        id (UUID):
        body (AddTicketNoteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | TicketNoteDto]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AddTicketNoteRequest | Unset = UNSET,

) -> ProblemDetails | TicketNoteDto | None:
    """ Thêm ghi chú vào phiếu hỗ trợ. isInternal là false thì nội dung được gửi email cho khách. Ghi chú đã
    thêm thì không sửa, không xoá được.

    Args:
        id (UUID):
        body (AddTicketNoteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | TicketNoteDto
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
