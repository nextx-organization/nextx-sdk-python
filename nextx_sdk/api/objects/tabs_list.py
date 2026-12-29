from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.object_tab_dto import ObjectTabDto
from typing import cast
from uuid import UUID



def _get_kwargs(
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
        "method": "get",
        "url": "/api/v1/objects/tabs",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[ObjectTabDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = ObjectTabDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[ObjectTabDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    target_type: str,
    target_id: UUID,

) -> Response[list[ObjectTabDto]]:
    """ Các loại đối tượng gắn được vào một hồ sơ và số bản ghi đang gắn.

    Args:
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[ObjectTabDto]]
     """


    kwargs = _get_kwargs(
        target_type=target_type,
target_id=target_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    target_type: str,
    target_id: UUID,

) -> list[ObjectTabDto] | None:
    """ Các loại đối tượng gắn được vào một hồ sơ và số bản ghi đang gắn.

    Args:
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[ObjectTabDto]
     """


    return sync_detailed(
        client=client,
target_type=target_type,
target_id=target_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    target_type: str,
    target_id: UUID,

) -> Response[list[ObjectTabDto]]:
    """ Các loại đối tượng gắn được vào một hồ sơ và số bản ghi đang gắn.

    Args:
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[ObjectTabDto]]
     """


    kwargs = _get_kwargs(
        target_type=target_type,
target_id=target_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    target_type: str,
    target_id: UUID,

) -> list[ObjectTabDto] | None:
    """ Các loại đối tượng gắn được vào một hồ sơ và số bản ghi đang gắn.

    Args:
        target_type (str):
        target_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[ObjectTabDto]
     """


    return (await asyncio_detailed(
        client=client,
target_type=target_type,
target_id=target_id,

    )).parsed
