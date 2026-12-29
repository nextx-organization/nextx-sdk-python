from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.receipt_app_fields_dto import ReceiptAppFieldsDto
from ...models.set_app_fields_request import SetAppFieldsRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: SetAppFieldsRequest | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_version, Unset):
        headers["X-Api-Version"] = x_api_version



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/finance/cashbook/receipts/{id}/app-fields".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | ReceiptAppFieldsDto | None:
    if response.status_code == 200:
        response_200 = ReceiptAppFieldsDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | ReceiptAppFieldsDto]:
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
    body: SetAppFieldsRequest | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[ProblemDetails | ReceiptAppFieldsDto]:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu thu, không đổi số tiền. Chỉ dùng được bằng token
    của ứng dụng.

    Args:
        id (UUID):
        x_api_version (str | Unset):
        body (SetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ReceiptAppFieldsDto]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetAppFieldsRequest | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> ProblemDetails | ReceiptAppFieldsDto | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu thu, không đổi số tiền. Chỉ dùng được bằng token
    của ứng dụng.

    Args:
        id (UUID):
        x_api_version (str | Unset):
        body (SetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ReceiptAppFieldsDto
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetAppFieldsRequest | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[ProblemDetails | ReceiptAppFieldsDto]:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu thu, không đổi số tiền. Chỉ dùng được bằng token
    của ứng dụng.

    Args:
        id (UUID):
        x_api_version (str | Unset):
        body (SetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | ReceiptAppFieldsDto]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetAppFieldsRequest | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> ProblemDetails | ReceiptAppFieldsDto | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên phiếu thu, không đổi số tiền. Chỉ dùng được bằng token
    của ứng dụng.

    Args:
        id (UUID):
        x_api_version (str | Unset):
        body (SetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | ReceiptAppFieldsDto
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
x_api_version=x_api_version,

    )).parsed
