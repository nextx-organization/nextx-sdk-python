from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.attribute_definition_dto import AttributeDefinitionDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    is_active: bool | Unset = UNSET,
    category_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["isActive"] = is_active

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/settings/attribute-definitions",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[AttributeDefinitionDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = AttributeDefinitionDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[AttributeDefinitionDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    category_id: UUID | Unset = UNSET,

) -> Response[list[AttributeDefinitionDto]]:
    """ Danh sách thuộc tính sản phẩm và các lựa chọn.

    Args:
        is_active (bool | Unset):
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AttributeDefinitionDto]]
     """


    kwargs = _get_kwargs(
        is_active=is_active,
category_id=category_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    category_id: UUID | Unset = UNSET,

) -> list[AttributeDefinitionDto] | None:
    """ Danh sách thuộc tính sản phẩm và các lựa chọn.

    Args:
        is_active (bool | Unset):
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AttributeDefinitionDto]
     """


    return sync_detailed(
        client=client,
is_active=is_active,
category_id=category_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    category_id: UUID | Unset = UNSET,

) -> Response[list[AttributeDefinitionDto]]:
    """ Danh sách thuộc tính sản phẩm và các lựa chọn.

    Args:
        is_active (bool | Unset):
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AttributeDefinitionDto]]
     """


    kwargs = _get_kwargs(
        is_active=is_active,
category_id=category_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    category_id: UUID | Unset = UNSET,

) -> list[AttributeDefinitionDto] | None:
    """ Danh sách thuộc tính sản phẩm và các lựa chọn.

    Args:
        is_active (bool | Unset):
        category_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AttributeDefinitionDto]
     """


    return (await asyncio_detailed(
        client=client,
is_active=is_active,
category_id=category_id,

    )).parsed
