from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.app_fields_write_request import AppFieldsWriteRequest
from ...models.problem_details import ProblemDetails
from ...models.record_app_fields_result import RecordAppFieldsResult
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: AppFieldsWriteRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/crm/tickets/{id}/app-fields".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | RecordAppFieldsResult | None:
    if response.status_code == 200:
        response_200 = RecordAppFieldsResult.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | RecordAppFieldsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AppFieldsWriteRequest | Unset = UNSET,

) -> Response[ProblemDetails | RecordAppFieldsResult]:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu hỗ trợ. Chỉ dùng được bằng token của ứng dụng.

    Args:
        id (UUID):
        body (AppFieldsWriteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RecordAppFieldsResult]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AppFieldsWriteRequest | Unset = UNSET,

) -> ProblemDetails | RecordAppFieldsResult | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu hỗ trợ. Chỉ dùng được bằng token của ứng dụng.

    Args:
        id (UUID):
        body (AppFieldsWriteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RecordAppFieldsResult
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AppFieldsWriteRequest | Unset = UNSET,

) -> Response[ProblemDetails | RecordAppFieldsResult]:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu hỗ trợ. Chỉ dùng được bằng token của ứng dụng.

    Args:
        id (UUID):
        body (AppFieldsWriteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RecordAppFieldsResult]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AppFieldsWriteRequest | Unset = UNSET,

) -> ProblemDetails | RecordAppFieldsResult | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu hỗ trợ. Chỉ dùng được bằng token của ứng dụng.

    Args:
        id (UUID):
        body (AppFieldsWriteRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RecordAppFieldsResult
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
