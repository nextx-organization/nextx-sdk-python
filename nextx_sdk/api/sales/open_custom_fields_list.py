from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.open_api_custom_field_dto import OpenApiCustomFieldDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    entity: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["entity"] = entity


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/open/custom-fields",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[OpenApiCustomFieldDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpenApiCustomFieldDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[OpenApiCustomFieldDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    entity: str | Unset = UNSET,

) -> Response[ProblemDetails | list[OpenApiCustomFieldDto]]:
    """ Trường tuỳ chỉnh của đơn

     Trường tuỳ chỉnh đang bật (entity=ORDER, mặc định): mã, tên, kiểu, bắt buộc, lựa chọn — dùng cho
    customFields. entity khác ⇒ 422 OPEN_API_CUSTOM_FIELD_ENTITY_INVALID.

    Args:
        entity (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiCustomFieldDto]]
     """


    kwargs = _get_kwargs(
        entity=entity,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    entity: str | Unset = UNSET,

) -> ProblemDetails | list[OpenApiCustomFieldDto] | None:
    """ Trường tuỳ chỉnh của đơn

     Trường tuỳ chỉnh đang bật (entity=ORDER, mặc định): mã, tên, kiểu, bắt buộc, lựa chọn — dùng cho
    customFields. entity khác ⇒ 422 OPEN_API_CUSTOM_FIELD_ENTITY_INVALID.

    Args:
        entity (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiCustomFieldDto]
     """


    return sync_detailed(
        client=client,
entity=entity,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    entity: str | Unset = UNSET,

) -> Response[ProblemDetails | list[OpenApiCustomFieldDto]]:
    """ Trường tuỳ chỉnh của đơn

     Trường tuỳ chỉnh đang bật (entity=ORDER, mặc định): mã, tên, kiểu, bắt buộc, lựa chọn — dùng cho
    customFields. entity khác ⇒ 422 OPEN_API_CUSTOM_FIELD_ENTITY_INVALID.

    Args:
        entity (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[OpenApiCustomFieldDto]]
     """


    kwargs = _get_kwargs(
        entity=entity,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    entity: str | Unset = UNSET,

) -> ProblemDetails | list[OpenApiCustomFieldDto] | None:
    """ Trường tuỳ chỉnh của đơn

     Trường tuỳ chỉnh đang bật (entity=ORDER, mặc định): mã, tên, kiểu, bắt buộc, lựa chọn — dùng cho
    customFields. entity khác ⇒ 422 OPEN_API_CUSTOM_FIELD_ENTITY_INVALID.

    Args:
        entity (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[OpenApiCustomFieldDto]
     """


    return (await asyncio_detailed(
        client=client,
entity=entity,

    )).parsed
