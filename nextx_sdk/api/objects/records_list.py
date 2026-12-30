from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.object_record_page_dto import ObjectRecordPageDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    type_key: str,
    *,
    target_type: str | Unset = UNSET,
    target_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["targetType"] = target_type

    json_target_id: str | Unset = UNSET
    if not isinstance(target_id, Unset):
        json_target_id = str(target_id)
    params["targetId"] = json_target_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/objects/{type_key}/records".format(type_key=quote(str(type_key), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ObjectRecordPageDto | None:
    if response.status_code == 200:
        response_200 = ObjectRecordPageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ObjectRecordPageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_key: str,
    *,
    client: AuthenticatedClient | Client,
    target_type: str | Unset = UNSET,
    target_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[ObjectRecordPageDto]:
    """ Các bản ghi của một loại đối tượng. Lọc theo hồ sơ thì cần quyền xem hồ sơ đó.

    Args:
        type_key (str):
        target_type (str | Unset):
        target_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ObjectRecordPageDto]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
target_type=target_type,
target_id=target_id,
search=search,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    type_key: str,
    *,
    client: AuthenticatedClient | Client,
    target_type: str | Unset = UNSET,
    target_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> ObjectRecordPageDto | None:
    """ Các bản ghi của một loại đối tượng. Lọc theo hồ sơ thì cần quyền xem hồ sơ đó.

    Args:
        type_key (str):
        target_type (str | Unset):
        target_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ObjectRecordPageDto
     """


    return sync_detailed(
        type_key=type_key,
client=client,
target_type=target_type,
target_id=target_id,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    type_key: str,
    *,
    client: AuthenticatedClient | Client,
    target_type: str | Unset = UNSET,
    target_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> Response[ObjectRecordPageDto]:
    """ Các bản ghi của một loại đối tượng. Lọc theo hồ sơ thì cần quyền xem hồ sơ đó.

    Args:
        type_key (str):
        target_type (str | Unset):
        target_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ObjectRecordPageDto]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
target_type=target_type,
target_id=target_id,
search=search,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    type_key: str,
    *,
    client: AuthenticatedClient | Client,
    target_type: str | Unset = UNSET,
    target_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,

) -> ObjectRecordPageDto | None:
    """ Các bản ghi của một loại đối tượng. Lọc theo hồ sơ thì cần quyền xem hồ sơ đó.

    Args:
        type_key (str):
        target_type (str | Unset):
        target_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ObjectRecordPageDto
     """


    return (await asyncio_detailed(
        type_key=type_key,
client=client,
target_type=target_type,
target_id=target_id,
search=search,
page=page,
page_size=page_size,

    )).parsed
