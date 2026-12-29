from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_integration_package_dto import PagedResultOfIntegrationPackageDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["packageType"] = package_type

    params["isActive"] = is_active

    params["branchCode"] = branch_code

    params["pageNumber"] = page_number

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/integrations/packages",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfIntegrationPackageDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfIntegrationPackageDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfIntegrationPackageDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationPackageDto]:
    """ Các gói tập, lọc theo loại, trạng thái và mã chi nhánh.

    Args:
        q (str | Unset):
        package_type (str | Unset):
        is_active (bool | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationPackageDto]
     """


    kwargs = _get_kwargs(
        q=q,
package_type=package_type,
is_active=is_active,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationPackageDto | None:
    """ Các gói tập, lọc theo loại, trạng thái và mã chi nhánh.

    Args:
        q (str | Unset):
        package_type (str | Unset):
        is_active (bool | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationPackageDto
     """


    return sync_detailed(
        client=client,
q=q,
package_type=package_type,
is_active=is_active,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> Response[PagedResultOfIntegrationPackageDto]:
    """ Các gói tập, lọc theo loại, trạng thái và mã chi nhánh.

    Args:
        q (str | Unset):
        package_type (str | Unset):
        is_active (bool | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfIntegrationPackageDto]
     """


    kwargs = _get_kwargs(
        q=q,
package_type=package_type,
is_active=is_active,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    branch_code: str | Unset = UNSET,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = UNSET,

) -> PagedResultOfIntegrationPackageDto | None:
    """ Các gói tập, lọc theo loại, trạng thái và mã chi nhánh.

    Args:
        q (str | Unset):
        package_type (str | Unset):
        is_active (bool | Unset):
        branch_code (str | Unset):
        page_number (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfIntegrationPackageDto
     """


    return (await asyncio_detailed(
        client=client,
q=q,
package_type=package_type,
is_active=is_active,
branch_code=branch_code,
page_number=page_number,
page_size=page_size,

    )).parsed
