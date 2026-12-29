from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_form_submission_dto import PagedResultOfFormSubmissionDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    platform: str | Unset = UNSET,
    crm_linked: bool | Unset = UNSET,
    email: str | Unset = UNSET,
    is_test: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["size"] = size

    params["search"] = search

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["platform"] = platform

    params["crmLinked"] = crm_linked

    params["email"] = email

    params["isTest"] = is_test


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/marketing/web-forms/{id}/submissions".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfFormSubmissionDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfFormSubmissionDto.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfFormSubmissionDto | ProblemDetails]:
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
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    platform: str | Unset = UNSET,
    crm_linked: bool | Unset = UNSET,
    email: str | Unset = UNSET,
    is_test: bool | Unset = False,

) -> Response[PagedResultOfFormSubmissionDto | ProblemDetails]:
    """ Các lượt gửi của một biểu mẫu. Mặc định không gồm lượt gửi thử.

    Args:
        id (UUID):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        platform (str | Unset):
        crm_linked (bool | Unset):
        email (str | Unset):
        is_test (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFormSubmissionDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page=page,
size=size,
search=search,
from_=from_,
to=to,
platform=platform,
crm_linked=crm_linked,
email=email,
is_test=is_test,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    platform: str | Unset = UNSET,
    crm_linked: bool | Unset = UNSET,
    email: str | Unset = UNSET,
    is_test: bool | Unset = False,

) -> PagedResultOfFormSubmissionDto | ProblemDetails | None:
    """ Các lượt gửi của một biểu mẫu. Mặc định không gồm lượt gửi thử.

    Args:
        id (UUID):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        platform (str | Unset):
        crm_linked (bool | Unset):
        email (str | Unset):
        is_test (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFormSubmissionDto | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
page=page,
size=size,
search=search,
from_=from_,
to=to,
platform=platform,
crm_linked=crm_linked,
email=email,
is_test=is_test,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    platform: str | Unset = UNSET,
    crm_linked: bool | Unset = UNSET,
    email: str | Unset = UNSET,
    is_test: bool | Unset = False,

) -> Response[PagedResultOfFormSubmissionDto | ProblemDetails]:
    """ Các lượt gửi của một biểu mẫu. Mặc định không gồm lượt gửi thử.

    Args:
        id (UUID):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        platform (str | Unset):
        crm_linked (bool | Unset):
        email (str | Unset):
        is_test (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfFormSubmissionDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
page=page,
size=size,
search=search,
from_=from_,
to=to,
platform=platform,
crm_linked=crm_linked,
email=email,
is_test=is_test,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    size: int | Unset = 20,
    search: str | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    platform: str | Unset = UNSET,
    crm_linked: bool | Unset = UNSET,
    email: str | Unset = UNSET,
    is_test: bool | Unset = False,

) -> PagedResultOfFormSubmissionDto | ProblemDetails | None:
    """ Các lượt gửi của một biểu mẫu. Mặc định không gồm lượt gửi thử.

    Args:
        id (UUID):
        page (int | Unset):  Default: 1.
        size (int | Unset):  Default: 20.
        search (str | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        platform (str | Unset):
        crm_linked (bool | Unset):
        email (str | Unset):
        is_test (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfFormSubmissionDto | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
page=page,
size=size,
search=search,
from_=from_,
to=to,
platform=platform,
crm_linked=crm_linked,
email=email,
is_test=is_test,

    )).parsed
