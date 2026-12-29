from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.object_record_dto import ObjectRecordDto
from ...models.update_record_request import UpdateRecordRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    type_key: str,
    id: UUID,
    *,
    body: UpdateRecordRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/objects/{type_key}/records/{id}".format(type_key=quote(str(type_key), safe=""),id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ObjectRecordDto | None:
    if response.status_code == 200:
        response_200 = ObjectRecordDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ObjectRecordDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_key: str,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordRequest | Unset = UNSET,

) -> Response[ObjectRecordDto]:
    """ Sửa bản ghi. Chỉ trường gửi lên thay đổi; gửi null để xoá giá trị. Chỉ ứng dụng sở hữu loại này ghi
    được, bằng token của ứng dụng; khoá API trả 403.

    Args:
        type_key (str):
        id (UUID):
        body (UpdateRecordRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ObjectRecordDto]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    type_key: str,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordRequest | Unset = UNSET,

) -> ObjectRecordDto | None:
    """ Sửa bản ghi. Chỉ trường gửi lên thay đổi; gửi null để xoá giá trị. Chỉ ứng dụng sở hữu loại này ghi
    được, bằng token của ứng dụng; khoá API trả 403.

    Args:
        type_key (str):
        id (UUID):
        body (UpdateRecordRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ObjectRecordDto
     """


    return sync_detailed(
        type_key=type_key,
id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    type_key: str,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordRequest | Unset = UNSET,

) -> Response[ObjectRecordDto]:
    """ Sửa bản ghi. Chỉ trường gửi lên thay đổi; gửi null để xoá giá trị. Chỉ ứng dụng sở hữu loại này ghi
    được, bằng token của ứng dụng; khoá API trả 403.

    Args:
        type_key (str):
        id (UUID):
        body (UpdateRecordRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ObjectRecordDto]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    type_key: str,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordRequest | Unset = UNSET,

) -> ObjectRecordDto | None:
    """ Sửa bản ghi. Chỉ trường gửi lên thay đổi; gửi null để xoá giá trị. Chỉ ứng dụng sở hữu loại này ghi
    được, bằng token của ứng dụng; khoá API trả 403.

    Args:
        type_key (str):
        id (UUID):
        body (UpdateRecordRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ObjectRecordDto
     """


    return (await asyncio_detailed(
        type_key=type_key,
id=id,
client=client,
body=body,

    )).parsed
