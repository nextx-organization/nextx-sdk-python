from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pipeline_dto import PipelineDto
from ...models.pipelines_list_kind import check_pipelines_list_kind
from ...models.pipelines_list_kind import PipelinesListKind
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    include_archived: bool | Unset = False,
    kind: PipelinesListKind | Unset = 'Sales',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["includeArchived"] = include_archived

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/pipelines",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[PipelineDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = PipelineDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[PipelineDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    include_archived: bool | Unset = False,
    kind: PipelinesListKind | Unset = 'Sales',

) -> Response[list[PipelineDto]]:
    """ Các quy trình bán hàng kèm giai đoạn và số cơ hội đang mở. Quy trình mặc định đứng đầu.

    Args:
        include_archived (bool | Unset):  Default: False.
        kind (PipelinesListKind | Unset):  Default: 'Sales'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PipelineDto]]
     """


    kwargs = _get_kwargs(
        include_archived=include_archived,
kind=kind,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    include_archived: bool | Unset = False,
    kind: PipelinesListKind | Unset = 'Sales',

) -> list[PipelineDto] | None:
    """ Các quy trình bán hàng kèm giai đoạn và số cơ hội đang mở. Quy trình mặc định đứng đầu.

    Args:
        include_archived (bool | Unset):  Default: False.
        kind (PipelinesListKind | Unset):  Default: 'Sales'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PipelineDto]
     """


    return sync_detailed(
        client=client,
include_archived=include_archived,
kind=kind,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    include_archived: bool | Unset = False,
    kind: PipelinesListKind | Unset = 'Sales',

) -> Response[list[PipelineDto]]:
    """ Các quy trình bán hàng kèm giai đoạn và số cơ hội đang mở. Quy trình mặc định đứng đầu.

    Args:
        include_archived (bool | Unset):  Default: False.
        kind (PipelinesListKind | Unset):  Default: 'Sales'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PipelineDto]]
     """


    kwargs = _get_kwargs(
        include_archived=include_archived,
kind=kind,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    include_archived: bool | Unset = False,
    kind: PipelinesListKind | Unset = 'Sales',

) -> list[PipelineDto] | None:
    """ Các quy trình bán hàng kèm giai đoạn và số cơ hội đang mở. Quy trình mặc định đứng đầu.

    Args:
        include_archived (bool | Unset):  Default: False.
        kind (PipelinesListKind | Unset):  Default: 'Sales'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PipelineDto]
     """


    return (await asyncio_detailed(
        client=client,
include_archived=include_archived,
kind=kind,

    )).parsed
