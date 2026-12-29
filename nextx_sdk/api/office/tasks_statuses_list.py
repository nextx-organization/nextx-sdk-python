from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.task_status_option_dto import TaskStatusOptionDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    list_ids: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["listIds"] = list_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/office/tasks/statuses",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[TaskStatusOptionDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = TaskStatusOptionDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[TaskStatusOptionDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    list_ids: str | Unset = UNSET,

) -> Response[list[TaskStatusOptionDto]]:
    """ Trạng thái tự đặt của nhiều danh sách việc trong một lượt gọi.

    Args:
        list_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TaskStatusOptionDto]]
     """


    kwargs = _get_kwargs(
        list_ids=list_ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    list_ids: str | Unset = UNSET,

) -> list[TaskStatusOptionDto] | None:
    """ Trạng thái tự đặt của nhiều danh sách việc trong một lượt gọi.

    Args:
        list_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TaskStatusOptionDto]
     """


    return sync_detailed(
        client=client,
list_ids=list_ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    list_ids: str | Unset = UNSET,

) -> Response[list[TaskStatusOptionDto]]:
    """ Trạng thái tự đặt của nhiều danh sách việc trong một lượt gọi.

    Args:
        list_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TaskStatusOptionDto]]
     """


    kwargs = _get_kwargs(
        list_ids=list_ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    list_ids: str | Unset = UNSET,

) -> list[TaskStatusOptionDto] | None:
    """ Trạng thái tự đặt của nhiều danh sách việc trong một lượt gọi.

    Args:
        list_ids (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TaskStatusOptionDto]
     """


    return (await asyncio_detailed(
        client=client,
list_ids=list_ids,

    )).parsed
