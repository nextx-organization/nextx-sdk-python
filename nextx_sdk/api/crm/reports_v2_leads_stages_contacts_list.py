from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.lead_stage_contacts_dto import LeadStageContactsDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    compare: str | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    staff_ids: list[UUID] | Unset = UNSET,
    sources: list[str] | Unset = UNSET,
    staff: str | Unset = UNSET,
    stage: str | Unset = UNSET,
    lifecycle: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    basis: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["compare"] = compare

    json_branch_ids: list[str] | Unset = UNSET
    if not isinstance(branch_ids, Unset):
        json_branch_ids = []
        for branch_ids_item_data in branch_ids:
            branch_ids_item = str(branch_ids_item_data)
            json_branch_ids.append(branch_ids_item)


    params["branchIds"] = json_branch_ids

    json_staff_ids: list[str] | Unset = UNSET
    if not isinstance(staff_ids, Unset):
        json_staff_ids = []
        for staff_ids_item_data in staff_ids:
            staff_ids_item = str(staff_ids_item_data)
            json_staff_ids.append(staff_ids_item)


    params["staffIds"] = json_staff_ids

    json_sources: list[str] | Unset = UNSET
    if not isinstance(sources, Unset):
        json_sources = sources


    params["sources"] = json_sources

    params["staff"] = staff

    params["stage"] = stage

    params["lifecycle"] = lifecycle

    params["page"] = page

    params["pageSize"] = page_size

    params["basis"] = basis


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/reports/v2/leads/stages/contacts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> LeadStageContactsDto | None:
    if response.status_code == 200:
        response_200 = LeadStageContactsDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[LeadStageContactsDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    compare: str | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    staff_ids: list[UUID] | Unset = UNSET,
    sources: list[str] | Unset = UNSET,
    staff: str | Unset = UNSET,
    stage: str | Unset = UNSET,
    lifecycle: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    basis: str | Unset = UNSET,

) -> Response[LeadStageContactsDto]:
    """ Danh sách khách đứng sau một con số trong báo cáo khách tiềm năng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        compare (str | Unset):
        branch_ids (list[UUID] | Unset):
        staff_ids (list[UUID] | Unset):
        sources (list[str] | Unset):
        staff (str | Unset):
        stage (str | Unset):
        lifecycle (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        basis (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LeadStageContactsDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
compare=compare,
branch_ids=branch_ids,
staff_ids=staff_ids,
sources=sources,
staff=staff,
stage=stage,
lifecycle=lifecycle,
page=page,
page_size=page_size,
basis=basis,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    compare: str | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    staff_ids: list[UUID] | Unset = UNSET,
    sources: list[str] | Unset = UNSET,
    staff: str | Unset = UNSET,
    stage: str | Unset = UNSET,
    lifecycle: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    basis: str | Unset = UNSET,

) -> LeadStageContactsDto | None:
    """ Danh sách khách đứng sau một con số trong báo cáo khách tiềm năng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        compare (str | Unset):
        branch_ids (list[UUID] | Unset):
        staff_ids (list[UUID] | Unset):
        sources (list[str] | Unset):
        staff (str | Unset):
        stage (str | Unset):
        lifecycle (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        basis (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LeadStageContactsDto
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
compare=compare,
branch_ids=branch_ids,
staff_ids=staff_ids,
sources=sources,
staff=staff,
stage=stage,
lifecycle=lifecycle,
page=page,
page_size=page_size,
basis=basis,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    compare: str | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    staff_ids: list[UUID] | Unset = UNSET,
    sources: list[str] | Unset = UNSET,
    staff: str | Unset = UNSET,
    stage: str | Unset = UNSET,
    lifecycle: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    basis: str | Unset = UNSET,

) -> Response[LeadStageContactsDto]:
    """ Danh sách khách đứng sau một con số trong báo cáo khách tiềm năng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        compare (str | Unset):
        branch_ids (list[UUID] | Unset):
        staff_ids (list[UUID] | Unset):
        sources (list[str] | Unset):
        staff (str | Unset):
        stage (str | Unset):
        lifecycle (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        basis (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LeadStageContactsDto]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
compare=compare,
branch_ids=branch_ids,
staff_ids=staff_ids,
sources=sources,
staff=staff,
stage=stage,
lifecycle=lifecycle,
page=page,
page_size=page_size,
basis=basis,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    compare: str | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    staff_ids: list[UUID] | Unset = UNSET,
    sources: list[str] | Unset = UNSET,
    staff: str | Unset = UNSET,
    stage: str | Unset = UNSET,
    lifecycle: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    basis: str | Unset = UNSET,

) -> LeadStageContactsDto | None:
    """ Danh sách khách đứng sau một con số trong báo cáo khách tiềm năng.

    Args:
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        compare (str | Unset):
        branch_ids (list[UUID] | Unset):
        staff_ids (list[UUID] | Unset):
        sources (list[str] | Unset):
        staff (str | Unset):
        stage (str | Unset):
        lifecycle (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        basis (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LeadStageContactsDto
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
compare=compare,
branch_ids=branch_ids,
staff_ids=staff_ids,
sources=sources,
staff=staff,
stage=stage,
lifecycle=lifecycle,
page=page,
page_size=page_size,
basis=basis,

    )).parsed
