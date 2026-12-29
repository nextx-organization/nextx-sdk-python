from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.campaign_contact_dto_paged_result import CampaignContactDtoPagedResult
from ...models.campaigns_contacts_list_status_item import CampaignsContactsListStatusItem
from ...models.campaigns_contacts_list_status_item import check_campaigns_contacts_list_status_item
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    status: list[CampaignsContactsListStatusItem] | Unset = UNSET,
    import_batch_id: UUID | Unset = UNSET,
    owner_user_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 25,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_import_batch_id: str | Unset = UNSET
    if not isinstance(import_batch_id, Unset):
        json_import_batch_id = str(import_batch_id)
    params["importBatchId"] = json_import_batch_id

    json_owner_user_id: str | Unset = UNSET
    if not isinstance(owner_user_id, Unset):
        json_owner_user_id = str(owner_user_id)
    params["ownerUserId"] = json_owner_user_id

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/call/campaigns/{id}/contacts".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CampaignContactDtoPagedResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = CampaignContactDtoPagedResult.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CampaignContactDtoPagedResult | ProblemDetails]:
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
    status: list[CampaignsContactsListStatusItem] | Unset = UNSET,
    import_batch_id: UUID | Unset = UNSET,
    owner_user_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 25,

) -> Response[CampaignContactDtoPagedResult | ProblemDetails]:
    """ Danh sách khách trong chiến dịch, lọc theo trạng thái, đợt nhập, người phụ trách hoặc tên/số điện
    thoại.

    Args:
        id (UUID):
        status (list[CampaignsContactsListStatusItem] | Unset):
        import_batch_id (UUID | Unset):
        owner_user_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignContactDtoPagedResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,
import_batch_id=import_batch_id,
owner_user_id=owner_user_id,
search=search,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: list[CampaignsContactsListStatusItem] | Unset = UNSET,
    import_batch_id: UUID | Unset = UNSET,
    owner_user_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 25,

) -> CampaignContactDtoPagedResult | ProblemDetails | None:
    """ Danh sách khách trong chiến dịch, lọc theo trạng thái, đợt nhập, người phụ trách hoặc tên/số điện
    thoại.

    Args:
        id (UUID):
        status (list[CampaignsContactsListStatusItem] | Unset):
        import_batch_id (UUID | Unset):
        owner_user_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignContactDtoPagedResult | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
status=status,
import_batch_id=import_batch_id,
owner_user_id=owner_user_id,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: list[CampaignsContactsListStatusItem] | Unset = UNSET,
    import_batch_id: UUID | Unset = UNSET,
    owner_user_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 25,

) -> Response[CampaignContactDtoPagedResult | ProblemDetails]:
    """ Danh sách khách trong chiến dịch, lọc theo trạng thái, đợt nhập, người phụ trách hoặc tên/số điện
    thoại.

    Args:
        id (UUID):
        status (list[CampaignsContactsListStatusItem] | Unset):
        import_batch_id (UUID | Unset):
        owner_user_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CampaignContactDtoPagedResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,
import_batch_id=import_batch_id,
owner_user_id=owner_user_id,
search=search,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: list[CampaignsContactsListStatusItem] | Unset = UNSET,
    import_batch_id: UUID | Unset = UNSET,
    owner_user_id: UUID | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 25,

) -> CampaignContactDtoPagedResult | ProblemDetails | None:
    """ Danh sách khách trong chiến dịch, lọc theo trạng thái, đợt nhập, người phụ trách hoặc tên/số điện
    thoại.

    Args:
        id (UUID):
        status (list[CampaignsContactsListStatusItem] | Unset):
        import_batch_id (UUID | Unset):
        owner_user_id (UUID | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CampaignContactDtoPagedResult | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
status=status,
import_batch_id=import_batch_id,
owner_user_id=owner_user_id,
search=search,
page=page,
page_size=page_size,

    )).parsed
