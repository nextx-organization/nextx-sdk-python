from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.pipeline_campaign_report_dto import PipelineCampaignReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    pipeline_id: UUID | Unset = UNSET,
    campaign_id: UUID | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    pivot_dimension: str | Unset = 'assignee',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_pipeline_id: str | Unset = UNSET
    if not isinstance(pipeline_id, Unset):
        json_pipeline_id = str(pipeline_id)
    params["pipelineId"] = json_pipeline_id

    json_campaign_id: str | Unset = UNSET
    if not isinstance(campaign_id, Unset):
        json_campaign_id = str(campaign_id)
    params["campaignId"] = json_campaign_id

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["pivotDimension"] = pivot_dimension


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/reports/pipeline-campaign",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PipelineCampaignReportDto | None:
    if response.status_code == 200:
        response_200 = PipelineCampaignReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PipelineCampaignReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    pipeline_id: UUID | Unset = UNSET,
    campaign_id: UUID | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    pivot_dimension: str | Unset = 'assignee',

) -> Response[PipelineCampaignReportDto]:
    """ Phễu bán hàng và kết quả chiến dịch, chia theo người phụ trách, chiến dịch hoặc quy trình.

    Args:
        pipeline_id (UUID | Unset):
        campaign_id (UUID | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        pivot_dimension (str | Unset):  Default: 'assignee'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PipelineCampaignReportDto]
     """


    kwargs = _get_kwargs(
        pipeline_id=pipeline_id,
campaign_id=campaign_id,
from_=from_,
to=to,
pivot_dimension=pivot_dimension,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    pipeline_id: UUID | Unset = UNSET,
    campaign_id: UUID | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    pivot_dimension: str | Unset = 'assignee',

) -> PipelineCampaignReportDto | None:
    """ Phễu bán hàng và kết quả chiến dịch, chia theo người phụ trách, chiến dịch hoặc quy trình.

    Args:
        pipeline_id (UUID | Unset):
        campaign_id (UUID | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        pivot_dimension (str | Unset):  Default: 'assignee'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PipelineCampaignReportDto
     """


    return sync_detailed(
        client=client,
pipeline_id=pipeline_id,
campaign_id=campaign_id,
from_=from_,
to=to,
pivot_dimension=pivot_dimension,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    pipeline_id: UUID | Unset = UNSET,
    campaign_id: UUID | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    pivot_dimension: str | Unset = 'assignee',

) -> Response[PipelineCampaignReportDto]:
    """ Phễu bán hàng và kết quả chiến dịch, chia theo người phụ trách, chiến dịch hoặc quy trình.

    Args:
        pipeline_id (UUID | Unset):
        campaign_id (UUID | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        pivot_dimension (str | Unset):  Default: 'assignee'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PipelineCampaignReportDto]
     """


    kwargs = _get_kwargs(
        pipeline_id=pipeline_id,
campaign_id=campaign_id,
from_=from_,
to=to,
pivot_dimension=pivot_dimension,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    pipeline_id: UUID | Unset = UNSET,
    campaign_id: UUID | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    pivot_dimension: str | Unset = 'assignee',

) -> PipelineCampaignReportDto | None:
    """ Phễu bán hàng và kết quả chiến dịch, chia theo người phụ trách, chiến dịch hoặc quy trình.

    Args:
        pipeline_id (UUID | Unset):
        campaign_id (UUID | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        pivot_dimension (str | Unset):  Default: 'assignee'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PipelineCampaignReportDto
     """


    return (await asyncio_detailed(
        client=client,
pipeline_id=pipeline_id,
campaign_id=campaign_id,
from_=from_,
to=to,
pivot_dimension=pivot_dimension,

    )).parsed
