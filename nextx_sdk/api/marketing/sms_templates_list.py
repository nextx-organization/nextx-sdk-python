from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_sms_template_dto import PagedResultOfSmsTemplateDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["type"] = type_

    params["status"] = status

    params["q"] = q

    params["page"] = page

    params["size"] = size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketing/sms-templates",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfSmsTemplateDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfSmsTemplateDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfSmsTemplateDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> Response[PagedResultOfSmsTemplateDto]:
    """ Danh sách mẫu SMS, lọc theo loại, trạng thái và từ khoá.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        q (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSmsTemplateDto]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
q=q,
page=page,
size=size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> PagedResultOfSmsTemplateDto | None:
    """ Danh sách mẫu SMS, lọc theo loại, trạng thái và từ khoá.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        q (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSmsTemplateDto
     """


    return sync_detailed(
        client=client,
type_=type_,
status=status,
q=q,
page=page,
size=size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> Response[PagedResultOfSmsTemplateDto]:
    """ Danh sách mẫu SMS, lọc theo loại, trạng thái và từ khoá.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        q (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfSmsTemplateDto]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
q=q,
page=page,
size=size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> PagedResultOfSmsTemplateDto | None:
    """ Danh sách mẫu SMS, lọc theo loại, trạng thái và từ khoá.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        q (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfSmsTemplateDto
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,
status=status,
q=q,
page=page,
size=size,

    )).parsed
