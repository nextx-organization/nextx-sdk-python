from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.attach_contract_documents_result import AttachContractDocumentsResult
from ...models.contracts_documents_create_body import ContractsDocumentsCreateBody
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: ContractsDocumentsCreateBody | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/contract/contracts/{id}/documents".format(id=quote(str(id), safe=""),),
    }

    if not isinstance(body, Unset):
        _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AttachContractDocumentsResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = AttachContractDocumentsResult.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())



        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[AttachContractDocumentsResult | ProblemDetails]:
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
    body: ContractsDocumentsCreateBody | Unset = UNSET,

) -> Response[AttachContractDocumentsResult | ProblemDetails]:
    """ Tải lên nhiều tệp cần ký cho một hợp đồng. Mỗi lượt gọi thay toàn bộ các tệp cũ.

    Args:
        id (UUID):
        body (ContractsDocumentsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttachContractDocumentsResult | ProblemDetails]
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
    body: ContractsDocumentsCreateBody | Unset = UNSET,

) -> AttachContractDocumentsResult | ProblemDetails | None:
    """ Tải lên nhiều tệp cần ký cho một hợp đồng. Mỗi lượt gọi thay toàn bộ các tệp cũ.

    Args:
        id (UUID):
        body (ContractsDocumentsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttachContractDocumentsResult | ProblemDetails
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
    body: ContractsDocumentsCreateBody | Unset = UNSET,

) -> Response[AttachContractDocumentsResult | ProblemDetails]:
    """ Tải lên nhiều tệp cần ký cho một hợp đồng. Mỗi lượt gọi thay toàn bộ các tệp cũ.

    Args:
        id (UUID):
        body (ContractsDocumentsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttachContractDocumentsResult | ProblemDetails]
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
    body: ContractsDocumentsCreateBody | Unset = UNSET,

) -> AttachContractDocumentsResult | ProblemDetails | None:
    """ Tải lên nhiều tệp cần ký cho một hợp đồng. Mỗi lượt gọi thay toàn bộ các tệp cũ.

    Args:
        id (UUID):
        body (ContractsDocumentsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttachContractDocumentsResult | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
