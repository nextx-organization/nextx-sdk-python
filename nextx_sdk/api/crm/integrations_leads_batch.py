from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_integration_leads_batch_request import CreateIntegrationLeadsBatchRequest
from ...models.problem_details import ProblemDetails
from ...models.submit_lead_batch_response import SubmitLeadBatchResponse
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateIntegrationLeadsBatchRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/crm/integrations/leads/batch",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | SubmitLeadBatchResponse | None:
    if response.status_code == 202:
        response_202 = SubmitLeadBatchResponse.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 429:
        response_429 = ProblemDetails.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | SubmitLeadBatchResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateIntegrationLeadsBatchRequest | Unset = UNSET,

) -> Response[ProblemDetails | SubmitLeadBatchResponse]:
    """ Đẩy tối đa 500 khách tiềm năng một lượt. Trả 202 kèm jobId rồi xử lý nền.

    Args:
        body (CreateIntegrationLeadsBatchRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SubmitLeadBatchResponse]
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
    body: CreateIntegrationLeadsBatchRequest | Unset = UNSET,

) -> ProblemDetails | SubmitLeadBatchResponse | None:
    """ Đẩy tối đa 500 khách tiềm năng một lượt. Trả 202 kèm jobId rồi xử lý nền.

    Args:
        body (CreateIntegrationLeadsBatchRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SubmitLeadBatchResponse
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateIntegrationLeadsBatchRequest | Unset = UNSET,

) -> Response[ProblemDetails | SubmitLeadBatchResponse]:
    """ Đẩy tối đa 500 khách tiềm năng một lượt. Trả 202 kèm jobId rồi xử lý nền.

    Args:
        body (CreateIntegrationLeadsBatchRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SubmitLeadBatchResponse]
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
    body: CreateIntegrationLeadsBatchRequest | Unset = UNSET,

) -> ProblemDetails | SubmitLeadBatchResponse | None:
    """ Đẩy tối đa 500 khách tiềm năng một lượt. Trả 202 kèm jobId rồi xử lý nền.

    Args:
        body (CreateIntegrationLeadsBatchRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SubmitLeadBatchResponse
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
