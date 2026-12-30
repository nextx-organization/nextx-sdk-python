from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contracts_create_contract_request import ContractsCreateContractRequest
from ...models.contracts_create_contract_result import ContractsCreateContractResult
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: ContractsCreateContractRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/crm/contracts",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ContractsCreateContractResult | ProblemDetails | None:
    if response.status_code == 201:
        response_201 = ContractsCreateContractResult.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ContractsCreateContractResult | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ContractsCreateContractRequest | Unset = UNSET,

) -> Response[ContractsCreateContractResult | ProblemDetails]:
    """ Tạo hợp đồng ở trạng thái nháp, số hợp đồng tự sinh. Ngày hiệu lực phải trước ngày hết hạn.

    Args:
        body (ContractsCreateContractRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsCreateContractResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ContractsCreateContractRequest | Unset = UNSET,

) -> ContractsCreateContractResult | ProblemDetails | None:
    """ Tạo hợp đồng ở trạng thái nháp, số hợp đồng tự sinh. Ngày hiệu lực phải trước ngày hết hạn.

    Args:
        body (ContractsCreateContractRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsCreateContractResult | ProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ContractsCreateContractRequest | Unset = UNSET,

) -> Response[ContractsCreateContractResult | ProblemDetails]:
    """ Tạo hợp đồng ở trạng thái nháp, số hợp đồng tự sinh. Ngày hiệu lực phải trước ngày hết hạn.

    Args:
        body (ContractsCreateContractRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsCreateContractResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ContractsCreateContractRequest | Unset = UNSET,

) -> ContractsCreateContractResult | ProblemDetails | None:
    """ Tạo hợp đồng ở trạng thái nháp, số hợp đồng tự sinh. Ngày hiệu lực phải trước ngày hết hạn.

    Args:
        body (ContractsCreateContractRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsCreateContractResult | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
