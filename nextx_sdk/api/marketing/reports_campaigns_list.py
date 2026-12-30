from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_automation_report_dto import PagedResultOfAutomationReportDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    channel: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["channel"] = channel

    params["from"] = from_

    params["to"] = to

    params["page"] = page

    params["size"] = size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketing/reports/campaigns",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfAutomationReportDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfAutomationReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfAutomationReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    channel: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> Response[PagedResultOfAutomationReportDto]:
    """ Hiệu quả từng chiến dịch trong một khoảng thời gian.

    Args:
        channel (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAutomationReportDto]
     """


    kwargs = _get_kwargs(
        channel=channel,
from_=from_,
to=to,
page=page,
size=size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    channel: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> PagedResultOfAutomationReportDto | None:
    """ Hiệu quả từng chiến dịch trong một khoảng thời gian.

    Args:
        channel (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAutomationReportDto
     """


    return sync_detailed(
        client=client,
channel=channel,
from_=from_,
to=to,
page=page,
size=size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    channel: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> Response[PagedResultOfAutomationReportDto]:
    """ Hiệu quả từng chiến dịch trong một khoảng thời gian.

    Args:
        channel (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfAutomationReportDto]
     """


    kwargs = _get_kwargs(
        channel=channel,
from_=from_,
to=to,
page=page,
size=size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    channel: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    size: int | Unset = 20,

) -> PagedResultOfAutomationReportDto | None:
    """ Hiệu quả từng chiến dịch trong một khoảng thời gian.

    Args:
        channel (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfAutomationReportDto
     """


    return (await asyncio_detailed(
        client=client,
channel=channel,
from_=from_,
to=to,
page=page,
size=size,

    )).parsed
