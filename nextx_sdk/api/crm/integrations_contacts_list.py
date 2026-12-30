from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_integration_contact_dto import PagedResultOfIntegrationContactDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    from_date: str | Unset = UNSET,
    to_date: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    by_updated_at: bool | Unset = UNSET,
    phone: str | Unset = UNSET,
    sort_by_custom_field: str | Unset = UNSET,
    sort_descending: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["FromDate"] = from_date

    params["ToDate"] = to_date

    params["Page"] = page

    params["PageSize"] = page_size

    params["ByUpdatedAt"] = by_updated_at

    params["Phone"] = phone

    params["SortByCustomField"] = sort_by_custom_field

    params["SortDescending"] = sort_descending


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/integrations/contacts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfIntegrationContactDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfIntegrationContactDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails.from_dict(response.json())



        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfIntegrationContactDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_date: str | Unset = UNSET,
    to_date: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    by_updated_at: bool | Unset = UNSET,
    phone: str | Unset = UNSET,
    sort_by_custom_field: str | Unset = UNSET,
    sort_descending: bool | Unset = UNSET,

) -> Response[PagedResultOfIntegrationContactDto | ProblemDetails]:
    """ Lấy khách hàng về hệ thống của bạn, lọc theo ngày tạo; byUpdatedAt=true thì lọc theo ngày sửa.

    Args:
        from_date (str | Unset):
        to_date (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        by_updated_at (bool | Unset):
        phone (str | Unset):
        sort_by_custom_field (str | Unset):
        sort_descending (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationContactDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
by_updated_at=by_updated_at,
phone=phone,
sort_by_custom_field=sort_by_custom_field,
sort_descending=sort_descending,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_date: str | Unset = UNSET,
    to_date: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    by_updated_at: bool | Unset = UNSET,
    phone: str | Unset = UNSET,
    sort_by_custom_field: str | Unset = UNSET,
    sort_descending: bool | Unset = UNSET,

) -> PagedResultOfIntegrationContactDto | ProblemDetails | None:
    """ Lấy khách hàng về hệ thống của bạn, lọc theo ngày tạo; byUpdatedAt=true thì lọc theo ngày sửa.

    Args:
        from_date (str | Unset):
        to_date (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        by_updated_at (bool | Unset):
        phone (str | Unset):
        sort_by_custom_field (str | Unset):
        sort_descending (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationContactDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
by_updated_at=by_updated_at,
phone=phone,
sort_by_custom_field=sort_by_custom_field,
sort_descending=sort_descending,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_date: str | Unset = UNSET,
    to_date: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    by_updated_at: bool | Unset = UNSET,
    phone: str | Unset = UNSET,
    sort_by_custom_field: str | Unset = UNSET,
    sort_descending: bool | Unset = UNSET,

) -> Response[PagedResultOfIntegrationContactDto | ProblemDetails]:
    """ Lấy khách hàng về hệ thống của bạn, lọc theo ngày tạo; byUpdatedAt=true thì lọc theo ngày sửa.

    Args:
        from_date (str | Unset):
        to_date (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        by_updated_at (bool | Unset):
        phone (str | Unset):
        sort_by_custom_field (str | Unset):
        sort_descending (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationContactDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
by_updated_at=by_updated_at,
phone=phone,
sort_by_custom_field=sort_by_custom_field,
sort_descending=sort_descending,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_date: str | Unset = UNSET,
    to_date: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    by_updated_at: bool | Unset = UNSET,
    phone: str | Unset = UNSET,
    sort_by_custom_field: str | Unset = UNSET,
    sort_descending: bool | Unset = UNSET,

) -> PagedResultOfIntegrationContactDto | ProblemDetails | None:
    """ Lấy khách hàng về hệ thống của bạn, lọc theo ngày tạo; byUpdatedAt=true thì lọc theo ngày sửa.

    Args:
        from_date (str | Unset):
        to_date (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        by_updated_at (bool | Unset):
        phone (str | Unset):
        sort_by_custom_field (str | Unset):
        sort_descending (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationContactDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
from_date=from_date,
to_date=to_date,
page=page,
page_size=page_size,
by_updated_at=by_updated_at,
phone=phone,
sort_by_custom_field=sort_by_custom_field,
sort_descending=sort_descending,

    )).parsed
