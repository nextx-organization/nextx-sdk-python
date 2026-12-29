from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.directive_list_dto import DirectiveListDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    box: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["box"] = box

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/directives",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DirectiveListDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = DirectiveListDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DirectiveListDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    box: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[DirectiveListDto | ProblemDetails]:
    """ Danh sách chỉ đạo, chọn hộp bằng box.

    Args:
        box (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectiveListDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        box=box,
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
    box: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> DirectiveListDto | ProblemDetails | None:
    """ Danh sách chỉ đạo, chọn hộp bằng box.

    Args:
        box (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectiveListDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
box=box,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    box: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[DirectiveListDto | ProblemDetails]:
    """ Danh sách chỉ đạo, chọn hộp bằng box.

    Args:
        box (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectiveListDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        box=box,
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
    box: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> DirectiveListDto | ProblemDetails | None:
    """ Danh sách chỉ đạo, chọn hộp bằng box.

    Args:
        box (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectiveListDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
box=box,
page=page,
page_size=page_size,

    )).parsed
