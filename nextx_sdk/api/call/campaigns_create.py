from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.campaign_detail_dto import CampaignDetailDto
from ...models.create_campaign_request import CreateCampaignRequest
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateCampaignRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/call/campaigns",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CampaignDetailDto | ProblemDetails | None:
    if response.status_code == 201:
        response_201 = CampaignDetailDto.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CampaignDetailDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCampaignRequest | Unset = UNSET,

) -> Response[CampaignDetailDto | ProblemDetails]:
    """ Tạo chiến dịch gọi ở trạng thái nháp. Đầu số gọi ra phải đang hoạt động và thuộc công ty bạn.

    Args:
        body (CreateCampaignRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignDetailDto | ProblemDetails]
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
    body: CreateCampaignRequest | Unset = UNSET,

) -> CampaignDetailDto | ProblemDetails | None:
    """ Tạo chiến dịch gọi ở trạng thái nháp. Đầu số gọi ra phải đang hoạt động và thuộc công ty bạn.

    Args:
        body (CreateCampaignRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignDetailDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCampaignRequest | Unset = UNSET,

) -> Response[CampaignDetailDto | ProblemDetails]:
    """ Tạo chiến dịch gọi ở trạng thái nháp. Đầu số gọi ra phải đang hoạt động và thuộc công ty bạn.

    Args:
        body (CreateCampaignRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignDetailDto | ProblemDetails]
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
    body: CreateCampaignRequest | Unset = UNSET,

) -> CampaignDetailDto | ProblemDetails | None:
    """ Tạo chiến dịch gọi ở trạng thái nháp. Đầu số gọi ra phải đang hoạt động và thuộc công ty bạn.

    Args:
        body (CreateCampaignRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignDetailDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
