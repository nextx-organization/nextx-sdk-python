from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from uuid import UUID



def _get_kwargs(
    type_key: str,
    id: UUID,
    *,
    target_type: str,
    target_id: UUID,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["targetType"] = target_type

    json_target_id = str(target_id)
    params["targetId"] = json_target_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/objects/{type_key}/records/{id}/links".format(type_key=quote(str(type_key), safe=""),id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 204:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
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
    target_type: str,
    target_id: UUID,

) -> Response[Any]:
    """ Gỡ bản ghi khỏi một hồ sơ. Chỉ ứng dụng sở hữu loại này ghi được, bằng token của ứng dụng; khoá API
    trả 403.

    Args:
        type_key (str):
        id (UUID):
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
id=id,
target_type=target_type,
target_id=target_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    type_key: str,
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    target_type: str,
    target_id: UUID,

) -> Response[Any]:
    """ Gỡ bản ghi khỏi một hồ sơ. Chỉ ứng dụng sở hữu loại này ghi được, bằng token của ứng dụng; khoá API
    trả 403.

    Args:
        type_key (str):
        id (UUID):
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        type_key=type_key,
id=id,
target_type=target_type,
target_id=target_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

