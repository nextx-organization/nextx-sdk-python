from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.key_result_check_in_dto import KeyResultCheckInDto
from typing import cast
from uuid import UUID



def _get_kwargs(
    key_result_id: UUID,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/objectives/key-results/{key_result_id}/check-ins".format(key_result_id=quote(str(key_result_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[KeyResultCheckInDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = KeyResultCheckInDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[KeyResultCheckInDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key_result_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[list[KeyResultCheckInDto]]:
    """ Lịch sử cập nhật của một kết quả then chốt.

    Args:
        key_result_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[KeyResultCheckInDto]]
     """


    kwargs = _get_kwargs(
        key_result_id=key_result_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    key_result_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> list[KeyResultCheckInDto] | None:
    """ Lịch sử cập nhật của một kết quả then chốt.

    Args:
        key_result_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[KeyResultCheckInDto]
     """


    return sync_detailed(
        key_result_id=key_result_id,
client=client,

    ).parsed

async def asyncio_detailed(
    key_result_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> Response[list[KeyResultCheckInDto]]:
    """ Lịch sử cập nhật của một kết quả then chốt.

    Args:
        key_result_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[KeyResultCheckInDto]]
     """


    kwargs = _get_kwargs(
        key_result_id=key_result_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    key_result_id: UUID,
    *,
    client: AuthenticatedClient | Client,

) -> list[KeyResultCheckInDto] | None:
    """ Lịch sử cập nhật của một kết quả then chốt.

    Args:
        key_result_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[KeyResultCheckInDto]
     """


    return (await asyncio_detailed(
        key_result_id=key_result_id,
client=client,

    )).parsed
