from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_package_summary_dto import PagedResultOfPackageSummaryDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_type: str | Unset = UNSET,
    package_mode: str | Unset = UNSET,
    package_unit: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    branch_strict: bool | Unset = False,
    all_branches: bool | Unset = False,
    show_on_consumer_app: bool | Unset = UNSET,
    rental_benefit_type: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["packageType"] = package_type

    params["packageMode"] = package_mode

    params["packageUnit"] = package_unit

    params["isActive"] = is_active

    params["search"] = search

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_branch_ids: list[str] | Unset = UNSET
    if not isinstance(branch_ids, Unset):
        json_branch_ids = []
        for branch_ids_item_data in branch_ids:
            branch_ids_item = str(branch_ids_item_data)
            json_branch_ids.append(branch_ids_item)


    params["branchIds"] = json_branch_ids

    params["branchStrict"] = branch_strict

    params["allBranches"] = all_branches

    params["showOnConsumerApp"] = show_on_consumer_app

    params["rentalBenefitType"] = rental_benefit_type


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/packages",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfPackageSummaryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PagedResultOfPackageSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfPackageSummaryDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_type: str | Unset = UNSET,
    package_mode: str | Unset = UNSET,
    package_unit: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    branch_strict: bool | Unset = False,
    all_branches: bool | Unset = False,
    show_on_consumer_app: bool | Unset = UNSET,
    rental_benefit_type: str | Unset = UNSET,

) -> Response[PagedResultOfPackageSummaryDto | ProblemDetails]:
    """ Danh sách gói tập, lọc theo loại, cách tính, trạng thái và chi nhánh.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_type (str | Unset):
        package_mode (str | Unset):
        package_unit (str | Unset):
        is_active (bool | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (list[UUID] | Unset):
        branch_strict (bool | Unset):  Default: False.
        all_branches (bool | Unset):  Default: False.
        show_on_consumer_app (bool | Unset):
        rental_benefit_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPackageSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
package_type=package_type,
package_mode=package_mode,
package_unit=package_unit,
is_active=is_active,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,
branch_strict=branch_strict,
all_branches=all_branches,
show_on_consumer_app=show_on_consumer_app,
rental_benefit_type=rental_benefit_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_type: str | Unset = UNSET,
    package_mode: str | Unset = UNSET,
    package_unit: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    branch_strict: bool | Unset = False,
    all_branches: bool | Unset = False,
    show_on_consumer_app: bool | Unset = UNSET,
    rental_benefit_type: str | Unset = UNSET,

) -> PagedResultOfPackageSummaryDto | ProblemDetails | None:
    """ Danh sách gói tập, lọc theo loại, cách tính, trạng thái và chi nhánh.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_type (str | Unset):
        package_mode (str | Unset):
        package_unit (str | Unset):
        is_active (bool | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (list[UUID] | Unset):
        branch_strict (bool | Unset):  Default: False.
        all_branches (bool | Unset):  Default: False.
        show_on_consumer_app (bool | Unset):
        rental_benefit_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPackageSummaryDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
package_type=package_type,
package_mode=package_mode,
package_unit=package_unit,
is_active=is_active,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,
branch_strict=branch_strict,
all_branches=all_branches,
show_on_consumer_app=show_on_consumer_app,
rental_benefit_type=rental_benefit_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_type: str | Unset = UNSET,
    package_mode: str | Unset = UNSET,
    package_unit: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    branch_strict: bool | Unset = False,
    all_branches: bool | Unset = False,
    show_on_consumer_app: bool | Unset = UNSET,
    rental_benefit_type: str | Unset = UNSET,

) -> Response[PagedResultOfPackageSummaryDto | ProblemDetails]:
    """ Danh sách gói tập, lọc theo loại, cách tính, trạng thái và chi nhánh.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_type (str | Unset):
        package_mode (str | Unset):
        package_unit (str | Unset):
        is_active (bool | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (list[UUID] | Unset):
        branch_strict (bool | Unset):  Default: False.
        all_branches (bool | Unset):  Default: False.
        show_on_consumer_app (bool | Unset):
        rental_benefit_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfPackageSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
package_type=package_type,
package_mode=package_mode,
package_unit=package_unit,
is_active=is_active,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,
branch_strict=branch_strict,
all_branches=all_branches,
show_on_consumer_app=show_on_consumer_app,
rental_benefit_type=rental_benefit_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    package_type: str | Unset = UNSET,
    package_mode: str | Unset = UNSET,
    package_unit: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    search: str | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    branch_strict: bool | Unset = False,
    all_branches: bool | Unset = False,
    show_on_consumer_app: bool | Unset = UNSET,
    rental_benefit_type: str | Unset = UNSET,

) -> PagedResultOfPackageSummaryDto | ProblemDetails | None:
    """ Danh sách gói tập, lọc theo loại, cách tính, trạng thái và chi nhánh.

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        package_type (str | Unset):
        package_mode (str | Unset):
        package_unit (str | Unset):
        is_active (bool | Unset):
        search (str | Unset):
        branch_id (UUID | Unset):
        branch_ids (list[UUID] | Unset):
        branch_strict (bool | Unset):  Default: False.
        all_branches (bool | Unset):  Default: False.
        show_on_consumer_app (bool | Unset):
        rental_benefit_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfPackageSummaryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
package_type=package_type,
package_mode=package_mode,
package_unit=package_unit,
is_active=is_active,
search=search,
branch_id=branch_id,
branch_ids=branch_ids,
branch_strict=branch_strict,
all_branches=all_branches,
show_on_consumer_app=show_on_consumer_app,
rental_benefit_type=rental_benefit_type,

    )).parsed
