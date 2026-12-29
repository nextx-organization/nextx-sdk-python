from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contracts_paged_result_of_contract_summary_dto import ContractsPagedResultOfContractSummaryDto
from ...models.gym_contracts_list_column_filters import GymContractsListColumnFilters
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    expiring_within_days: int | Unset = UNSET,
    search: str | Unset = UNSET,
    activation_status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    expire_from: datetime.date | Unset = UNSET,
    expire_to: datetime.date | Unset = UNSET,
    registration_from: datetime.date | Unset = UNSET,
    registration_to: datetime.date | Unset = UNSET,
    contract_kind: str | Unset = UNSET,
    sessions_remaining_min: int | Unset = UNSET,
    sessions_remaining_max: int | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    sale_staff_id: UUID | Unset = UNSET,
    is_signed: bool | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    promotion_id: UUID | Unset = UNSET,
    member_source: str | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_channel: str | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    package_ids: list[UUID] | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    applicable_branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    debt_remaining_min: float | Unset = UNSET,
    debt_remaining_max: float | Unset = UNSET,
    f: str | Unset = UNSET,
    column_filters: GymContractsListColumnFilters | Unset = UNSET,
    approval_status: str | Unset = UNSET,
    created_at_from: datetime.date | Unset = UNSET,
    created_at_to: datetime.date | Unset = UNSET,
    esign_status: str | Unset = UNSET,
    signed_from: datetime.date | Unset = UNSET,
    signed_to: datetime.date | Unset = UNSET,
    sign_method: str | Unset = UNSET,
    sign_status: str | Unset = UNSET,
    activated_from: datetime.date | Unset = UNSET,
    activated_to: datetime.date | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    member_staff_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_gym_profile_id: str | Unset = UNSET
    if not isinstance(gym_profile_id, Unset):
        json_gym_profile_id = str(gym_profile_id)
    params["gymProfileId"] = json_gym_profile_id

    params["status"] = status

    params["packageType"] = package_type

    params["expiringWithinDays"] = expiring_within_days

    params["search"] = search

    params["activationStatus"] = activation_status

    json_category_id: str | Unset = UNSET
    if not isinstance(category_id, Unset):
        json_category_id = str(category_id)
    params["categoryId"] = json_category_id

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["createdFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["createdTo"] = json_created_to

    json_expire_from: str | Unset = UNSET
    if not isinstance(expire_from, Unset):
        json_expire_from = expire_from.isoformat()
    params["expireFrom"] = json_expire_from

    json_expire_to: str | Unset = UNSET
    if not isinstance(expire_to, Unset):
        json_expire_to = expire_to.isoformat()
    params["expireTo"] = json_expire_to

    json_registration_from: str | Unset = UNSET
    if not isinstance(registration_from, Unset):
        json_registration_from = registration_from.isoformat()
    params["registrationFrom"] = json_registration_from

    json_registration_to: str | Unset = UNSET
    if not isinstance(registration_to, Unset):
        json_registration_to = registration_to.isoformat()
    params["registrationTo"] = json_registration_to

    params["contractKind"] = contract_kind

    params["sessionsRemainingMin"] = sessions_remaining_min

    params["sessionsRemainingMax"] = sessions_remaining_max

    json_pt_id: str | Unset = UNSET
    if not isinstance(pt_id, Unset):
        json_pt_id = str(pt_id)
    params["ptId"] = json_pt_id

    json_sale_staff_id: str | Unset = UNSET
    if not isinstance(sale_staff_id, Unset):
        json_sale_staff_id = str(sale_staff_id)
    params["saleStaffId"] = json_sale_staff_id

    params["isSigned"] = is_signed

    params["paymentState"] = payment_state

    json_promotion_id: str | Unset = UNSET
    if not isinstance(promotion_id, Unset):
        json_promotion_id = str(promotion_id)
    params["promotionId"] = json_promotion_id

    params["memberSource"] = member_source

    json_created_by: str | Unset = UNSET
    if not isinstance(created_by, Unset):
        json_created_by = str(created_by)
    params["createdBy"] = json_created_by

    params["orderChannel"] = order_channel

    json_package_id: str | Unset = UNSET
    if not isinstance(package_id, Unset):
        json_package_id = str(package_id)
    params["packageId"] = json_package_id

    json_package_ids: list[str] | Unset = UNSET
    if not isinstance(package_ids, Unset):
        json_package_ids = []
        for package_ids_item_data in package_ids:
            package_ids_item = str(package_ids_item_data)
            json_package_ids.append(package_ids_item)


    params["packageIds"] = json_package_ids

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    json_applicable_branch_id: str | Unset = UNSET
    if not isinstance(applicable_branch_id, Unset):
        json_applicable_branch_id = str(applicable_branch_id)
    params["applicableBranchId"] = json_applicable_branch_id

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    params["debtRemainingMin"] = debt_remaining_min

    params["debtRemainingMax"] = debt_remaining_max

    params["f"] = f

    json_column_filters: dict[str, Any] | Unset = UNSET
    if not isinstance(column_filters, Unset):
        json_column_filters = column_filters.to_dict()
    if not isinstance(json_column_filters, Unset):
        params.update(json_column_filters)


    params["approvalStatus"] = approval_status

    json_created_at_from: str | Unset = UNSET
    if not isinstance(created_at_from, Unset):
        json_created_at_from = created_at_from.isoformat()
    params["createdAtFrom"] = json_created_at_from

    json_created_at_to: str | Unset = UNSET
    if not isinstance(created_at_to, Unset):
        json_created_at_to = created_at_to.isoformat()
    params["createdAtTo"] = json_created_at_to

    params["esignStatus"] = esign_status

    json_signed_from: str | Unset = UNSET
    if not isinstance(signed_from, Unset):
        json_signed_from = signed_from.isoformat()
    params["signedFrom"] = json_signed_from

    json_signed_to: str | Unset = UNSET
    if not isinstance(signed_to, Unset):
        json_signed_to = signed_to.isoformat()
    params["signedTo"] = json_signed_to

    params["signMethod"] = sign_method

    params["signStatus"] = sign_status

    json_activated_from: str | Unset = UNSET
    if not isinstance(activated_from, Unset):
        json_activated_from = activated_from.isoformat()
    params["activatedFrom"] = json_activated_from

    json_activated_to: str | Unset = UNSET
    if not isinstance(activated_to, Unset):
        json_activated_to = activated_to.isoformat()
    params["activatedTo"] = json_activated_to

    json_branch_ids: list[str] | Unset = UNSET
    if not isinstance(branch_ids, Unset):
        json_branch_ids = []
        for branch_ids_item_data in branch_ids:
            branch_ids_item = str(branch_ids_item_data)
            json_branch_ids.append(branch_ids_item)


    params["branchIds"] = json_branch_ids

    json_member_staff_id: str | Unset = UNSET
    if not isinstance(member_staff_id, Unset):
        json_member_staff_id = str(member_staff_id)
    params["memberStaffId"] = json_member_staff_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/contracts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ContractsPagedResultOfContractSummaryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = ContractsPagedResultOfContractSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ContractsPagedResultOfContractSummaryDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    expiring_within_days: int | Unset = UNSET,
    search: str | Unset = UNSET,
    activation_status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    expire_from: datetime.date | Unset = UNSET,
    expire_to: datetime.date | Unset = UNSET,
    registration_from: datetime.date | Unset = UNSET,
    registration_to: datetime.date | Unset = UNSET,
    contract_kind: str | Unset = UNSET,
    sessions_remaining_min: int | Unset = UNSET,
    sessions_remaining_max: int | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    sale_staff_id: UUID | Unset = UNSET,
    is_signed: bool | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    promotion_id: UUID | Unset = UNSET,
    member_source: str | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_channel: str | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    package_ids: list[UUID] | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    applicable_branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    debt_remaining_min: float | Unset = UNSET,
    debt_remaining_max: float | Unset = UNSET,
    f: str | Unset = UNSET,
    column_filters: GymContractsListColumnFilters | Unset = UNSET,
    approval_status: str | Unset = UNSET,
    created_at_from: datetime.date | Unset = UNSET,
    created_at_to: datetime.date | Unset = UNSET,
    esign_status: str | Unset = UNSET,
    signed_from: datetime.date | Unset = UNSET,
    signed_to: datetime.date | Unset = UNSET,
    sign_method: str | Unset = UNSET,
    sign_status: str | Unset = UNSET,
    activated_from: datetime.date | Unset = UNSET,
    activated_to: datetime.date | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    member_staff_id: UUID | Unset = UNSET,

) -> Response[ContractsPagedResultOfContractSummaryDto | ProblemDetails]:
    """ Liệt kê hợp đồng gym (mã HĐ, gói, hạn, đã thanh toán/còn nợ, NV sale).

    Args:
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        package_type (str | Unset):
        expiring_within_days (int | Unset):
        search (str | Unset):
        activation_status (str | Unset):
        category_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        expire_from (datetime.date | Unset):
        expire_to (datetime.date | Unset):
        registration_from (datetime.date | Unset):
        registration_to (datetime.date | Unset):
        contract_kind (str | Unset):
        sessions_remaining_min (int | Unset):
        sessions_remaining_max (int | Unset):
        pt_id (UUID | Unset):
        sale_staff_id (UUID | Unset):
        is_signed (bool | Unset):
        payment_state (str | Unset):
        promotion_id (UUID | Unset):
        member_source (str | Unset):
        created_by (UUID | Unset):
        order_channel (str | Unset):
        package_id (UUID | Unset):
        package_ids (list[UUID] | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        applicable_branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        debt_remaining_min (float | Unset):
        debt_remaining_max (float | Unset):
        f (str | Unset):
        column_filters (GymContractsListColumnFilters | Unset):
        approval_status (str | Unset):
        created_at_from (datetime.date | Unset):
        created_at_to (datetime.date | Unset):
        esign_status (str | Unset):
        signed_from (datetime.date | Unset):
        signed_to (datetime.date | Unset):
        sign_method (str | Unset):
        sign_status (str | Unset):
        activated_from (datetime.date | Unset):
        activated_to (datetime.date | Unset):
        branch_ids (list[UUID] | Unset):
        member_staff_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsPagedResultOfContractSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
status=status,
package_type=package_type,
expiring_within_days=expiring_within_days,
search=search,
activation_status=activation_status,
category_id=category_id,
created_from=created_from,
created_to=created_to,
expire_from=expire_from,
expire_to=expire_to,
registration_from=registration_from,
registration_to=registration_to,
contract_kind=contract_kind,
sessions_remaining_min=sessions_remaining_min,
sessions_remaining_max=sessions_remaining_max,
pt_id=pt_id,
sale_staff_id=sale_staff_id,
is_signed=is_signed,
payment_state=payment_state,
promotion_id=promotion_id,
member_source=member_source,
created_by=created_by,
order_channel=order_channel,
package_id=package_id,
package_ids=package_ids,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
applicable_branch_id=applicable_branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
debt_remaining_min=debt_remaining_min,
debt_remaining_max=debt_remaining_max,
f=f,
column_filters=column_filters,
approval_status=approval_status,
created_at_from=created_at_from,
created_at_to=created_at_to,
esign_status=esign_status,
signed_from=signed_from,
signed_to=signed_to,
sign_method=sign_method,
sign_status=sign_status,
activated_from=activated_from,
activated_to=activated_to,
branch_ids=branch_ids,
member_staff_id=member_staff_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    expiring_within_days: int | Unset = UNSET,
    search: str | Unset = UNSET,
    activation_status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    expire_from: datetime.date | Unset = UNSET,
    expire_to: datetime.date | Unset = UNSET,
    registration_from: datetime.date | Unset = UNSET,
    registration_to: datetime.date | Unset = UNSET,
    contract_kind: str | Unset = UNSET,
    sessions_remaining_min: int | Unset = UNSET,
    sessions_remaining_max: int | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    sale_staff_id: UUID | Unset = UNSET,
    is_signed: bool | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    promotion_id: UUID | Unset = UNSET,
    member_source: str | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_channel: str | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    package_ids: list[UUID] | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    applicable_branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    debt_remaining_min: float | Unset = UNSET,
    debt_remaining_max: float | Unset = UNSET,
    f: str | Unset = UNSET,
    column_filters: GymContractsListColumnFilters | Unset = UNSET,
    approval_status: str | Unset = UNSET,
    created_at_from: datetime.date | Unset = UNSET,
    created_at_to: datetime.date | Unset = UNSET,
    esign_status: str | Unset = UNSET,
    signed_from: datetime.date | Unset = UNSET,
    signed_to: datetime.date | Unset = UNSET,
    sign_method: str | Unset = UNSET,
    sign_status: str | Unset = UNSET,
    activated_from: datetime.date | Unset = UNSET,
    activated_to: datetime.date | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    member_staff_id: UUID | Unset = UNSET,

) -> ContractsPagedResultOfContractSummaryDto | ProblemDetails | None:
    """ Liệt kê hợp đồng gym (mã HĐ, gói, hạn, đã thanh toán/còn nợ, NV sale).

    Args:
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        package_type (str | Unset):
        expiring_within_days (int | Unset):
        search (str | Unset):
        activation_status (str | Unset):
        category_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        expire_from (datetime.date | Unset):
        expire_to (datetime.date | Unset):
        registration_from (datetime.date | Unset):
        registration_to (datetime.date | Unset):
        contract_kind (str | Unset):
        sessions_remaining_min (int | Unset):
        sessions_remaining_max (int | Unset):
        pt_id (UUID | Unset):
        sale_staff_id (UUID | Unset):
        is_signed (bool | Unset):
        payment_state (str | Unset):
        promotion_id (UUID | Unset):
        member_source (str | Unset):
        created_by (UUID | Unset):
        order_channel (str | Unset):
        package_id (UUID | Unset):
        package_ids (list[UUID] | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        applicable_branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        debt_remaining_min (float | Unset):
        debt_remaining_max (float | Unset):
        f (str | Unset):
        column_filters (GymContractsListColumnFilters | Unset):
        approval_status (str | Unset):
        created_at_from (datetime.date | Unset):
        created_at_to (datetime.date | Unset):
        esign_status (str | Unset):
        signed_from (datetime.date | Unset):
        signed_to (datetime.date | Unset):
        sign_method (str | Unset):
        sign_status (str | Unset):
        activated_from (datetime.date | Unset):
        activated_to (datetime.date | Unset):
        branch_ids (list[UUID] | Unset):
        member_staff_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsPagedResultOfContractSummaryDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
gym_profile_id=gym_profile_id,
status=status,
package_type=package_type,
expiring_within_days=expiring_within_days,
search=search,
activation_status=activation_status,
category_id=category_id,
created_from=created_from,
created_to=created_to,
expire_from=expire_from,
expire_to=expire_to,
registration_from=registration_from,
registration_to=registration_to,
contract_kind=contract_kind,
sessions_remaining_min=sessions_remaining_min,
sessions_remaining_max=sessions_remaining_max,
pt_id=pt_id,
sale_staff_id=sale_staff_id,
is_signed=is_signed,
payment_state=payment_state,
promotion_id=promotion_id,
member_source=member_source,
created_by=created_by,
order_channel=order_channel,
package_id=package_id,
package_ids=package_ids,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
applicable_branch_id=applicable_branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
debt_remaining_min=debt_remaining_min,
debt_remaining_max=debt_remaining_max,
f=f,
column_filters=column_filters,
approval_status=approval_status,
created_at_from=created_at_from,
created_at_to=created_at_to,
esign_status=esign_status,
signed_from=signed_from,
signed_to=signed_to,
sign_method=sign_method,
sign_status=sign_status,
activated_from=activated_from,
activated_to=activated_to,
branch_ids=branch_ids,
member_staff_id=member_staff_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    expiring_within_days: int | Unset = UNSET,
    search: str | Unset = UNSET,
    activation_status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    expire_from: datetime.date | Unset = UNSET,
    expire_to: datetime.date | Unset = UNSET,
    registration_from: datetime.date | Unset = UNSET,
    registration_to: datetime.date | Unset = UNSET,
    contract_kind: str | Unset = UNSET,
    sessions_remaining_min: int | Unset = UNSET,
    sessions_remaining_max: int | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    sale_staff_id: UUID | Unset = UNSET,
    is_signed: bool | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    promotion_id: UUID | Unset = UNSET,
    member_source: str | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_channel: str | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    package_ids: list[UUID] | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    applicable_branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    debt_remaining_min: float | Unset = UNSET,
    debt_remaining_max: float | Unset = UNSET,
    f: str | Unset = UNSET,
    column_filters: GymContractsListColumnFilters | Unset = UNSET,
    approval_status: str | Unset = UNSET,
    created_at_from: datetime.date | Unset = UNSET,
    created_at_to: datetime.date | Unset = UNSET,
    esign_status: str | Unset = UNSET,
    signed_from: datetime.date | Unset = UNSET,
    signed_to: datetime.date | Unset = UNSET,
    sign_method: str | Unset = UNSET,
    sign_status: str | Unset = UNSET,
    activated_from: datetime.date | Unset = UNSET,
    activated_to: datetime.date | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    member_staff_id: UUID | Unset = UNSET,

) -> Response[ContractsPagedResultOfContractSummaryDto | ProblemDetails]:
    """ Liệt kê hợp đồng gym (mã HĐ, gói, hạn, đã thanh toán/còn nợ, NV sale).

    Args:
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        package_type (str | Unset):
        expiring_within_days (int | Unset):
        search (str | Unset):
        activation_status (str | Unset):
        category_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        expire_from (datetime.date | Unset):
        expire_to (datetime.date | Unset):
        registration_from (datetime.date | Unset):
        registration_to (datetime.date | Unset):
        contract_kind (str | Unset):
        sessions_remaining_min (int | Unset):
        sessions_remaining_max (int | Unset):
        pt_id (UUID | Unset):
        sale_staff_id (UUID | Unset):
        is_signed (bool | Unset):
        payment_state (str | Unset):
        promotion_id (UUID | Unset):
        member_source (str | Unset):
        created_by (UUID | Unset):
        order_channel (str | Unset):
        package_id (UUID | Unset):
        package_ids (list[UUID] | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        applicable_branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        debt_remaining_min (float | Unset):
        debt_remaining_max (float | Unset):
        f (str | Unset):
        column_filters (GymContractsListColumnFilters | Unset):
        approval_status (str | Unset):
        created_at_from (datetime.date | Unset):
        created_at_to (datetime.date | Unset):
        esign_status (str | Unset):
        signed_from (datetime.date | Unset):
        signed_to (datetime.date | Unset):
        sign_method (str | Unset):
        sign_status (str | Unset):
        activated_from (datetime.date | Unset):
        activated_to (datetime.date | Unset):
        branch_ids (list[UUID] | Unset):
        member_staff_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsPagedResultOfContractSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        gym_profile_id=gym_profile_id,
status=status,
package_type=package_type,
expiring_within_days=expiring_within_days,
search=search,
activation_status=activation_status,
category_id=category_id,
created_from=created_from,
created_to=created_to,
expire_from=expire_from,
expire_to=expire_to,
registration_from=registration_from,
registration_to=registration_to,
contract_kind=contract_kind,
sessions_remaining_min=sessions_remaining_min,
sessions_remaining_max=sessions_remaining_max,
pt_id=pt_id,
sale_staff_id=sale_staff_id,
is_signed=is_signed,
payment_state=payment_state,
promotion_id=promotion_id,
member_source=member_source,
created_by=created_by,
order_channel=order_channel,
package_id=package_id,
package_ids=package_ids,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
applicable_branch_id=applicable_branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
debt_remaining_min=debt_remaining_min,
debt_remaining_max=debt_remaining_max,
f=f,
column_filters=column_filters,
approval_status=approval_status,
created_at_from=created_at_from,
created_at_to=created_at_to,
esign_status=esign_status,
signed_from=signed_from,
signed_to=signed_to,
sign_method=sign_method,
sign_status=sign_status,
activated_from=activated_from,
activated_to=activated_to,
branch_ids=branch_ids,
member_staff_id=member_staff_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gym_profile_id: UUID | Unset = UNSET,
    status: str | Unset = UNSET,
    package_type: str | Unset = UNSET,
    expiring_within_days: int | Unset = UNSET,
    search: str | Unset = UNSET,
    activation_status: str | Unset = UNSET,
    category_id: UUID | Unset = UNSET,
    created_from: datetime.date | Unset = UNSET,
    created_to: datetime.date | Unset = UNSET,
    expire_from: datetime.date | Unset = UNSET,
    expire_to: datetime.date | Unset = UNSET,
    registration_from: datetime.date | Unset = UNSET,
    registration_to: datetime.date | Unset = UNSET,
    contract_kind: str | Unset = UNSET,
    sessions_remaining_min: int | Unset = UNSET,
    sessions_remaining_max: int | Unset = UNSET,
    pt_id: UUID | Unset = UNSET,
    sale_staff_id: UUID | Unset = UNSET,
    is_signed: bool | Unset = UNSET,
    payment_state: str | Unset = UNSET,
    promotion_id: UUID | Unset = UNSET,
    member_source: str | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    order_channel: str | Unset = UNSET,
    package_id: UUID | Unset = UNSET,
    package_ids: list[UUID] | Unset = UNSET,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    applicable_branch_id: UUID | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    debt_remaining_min: float | Unset = UNSET,
    debt_remaining_max: float | Unset = UNSET,
    f: str | Unset = UNSET,
    column_filters: GymContractsListColumnFilters | Unset = UNSET,
    approval_status: str | Unset = UNSET,
    created_at_from: datetime.date | Unset = UNSET,
    created_at_to: datetime.date | Unset = UNSET,
    esign_status: str | Unset = UNSET,
    signed_from: datetime.date | Unset = UNSET,
    signed_to: datetime.date | Unset = UNSET,
    sign_method: str | Unset = UNSET,
    sign_status: str | Unset = UNSET,
    activated_from: datetime.date | Unset = UNSET,
    activated_to: datetime.date | Unset = UNSET,
    branch_ids: list[UUID] | Unset = UNSET,
    member_staff_id: UUID | Unset = UNSET,

) -> ContractsPagedResultOfContractSummaryDto | ProblemDetails | None:
    """ Liệt kê hợp đồng gym (mã HĐ, gói, hạn, đã thanh toán/còn nợ, NV sale).

    Args:
        gym_profile_id (UUID | Unset):
        status (str | Unset):
        package_type (str | Unset):
        expiring_within_days (int | Unset):
        search (str | Unset):
        activation_status (str | Unset):
        category_id (UUID | Unset):
        created_from (datetime.date | Unset):
        created_to (datetime.date | Unset):
        expire_from (datetime.date | Unset):
        expire_to (datetime.date | Unset):
        registration_from (datetime.date | Unset):
        registration_to (datetime.date | Unset):
        contract_kind (str | Unset):
        sessions_remaining_min (int | Unset):
        sessions_remaining_max (int | Unset):
        pt_id (UUID | Unset):
        sale_staff_id (UUID | Unset):
        is_signed (bool | Unset):
        payment_state (str | Unset):
        promotion_id (UUID | Unset):
        member_source (str | Unset):
        created_by (UUID | Unset):
        order_channel (str | Unset):
        package_id (UUID | Unset):
        package_ids (list[UUID] | Unset):
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        applicable_branch_id (UUID | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        debt_remaining_min (float | Unset):
        debt_remaining_max (float | Unset):
        f (str | Unset):
        column_filters (GymContractsListColumnFilters | Unset):
        approval_status (str | Unset):
        created_at_from (datetime.date | Unset):
        created_at_to (datetime.date | Unset):
        esign_status (str | Unset):
        signed_from (datetime.date | Unset):
        signed_to (datetime.date | Unset):
        sign_method (str | Unset):
        sign_status (str | Unset):
        activated_from (datetime.date | Unset):
        activated_to (datetime.date | Unset):
        branch_ids (list[UUID] | Unset):
        member_staff_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsPagedResultOfContractSummaryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
gym_profile_id=gym_profile_id,
status=status,
package_type=package_type,
expiring_within_days=expiring_within_days,
search=search,
activation_status=activation_status,
category_id=category_id,
created_from=created_from,
created_to=created_to,
expire_from=expire_from,
expire_to=expire_to,
registration_from=registration_from,
registration_to=registration_to,
contract_kind=contract_kind,
sessions_remaining_min=sessions_remaining_min,
sessions_remaining_max=sessions_remaining_max,
pt_id=pt_id,
sale_staff_id=sale_staff_id,
is_signed=is_signed,
payment_state=payment_state,
promotion_id=promotion_id,
member_source=member_source,
created_by=created_by,
order_channel=order_channel,
package_id=package_id,
package_ids=package_ids,
page_number=page_number,
page_size=page_size,
branch_id=branch_id,
all_branches=all_branches,
applicable_branch_id=applicable_branch_id,
sort_by=sort_by,
sort_dir=sort_dir,
debt_remaining_min=debt_remaining_min,
debt_remaining_max=debt_remaining_max,
f=f,
column_filters=column_filters,
approval_status=approval_status,
created_at_from=created_at_from,
created_at_to=created_at_to,
esign_status=esign_status,
signed_from=signed_from,
signed_to=signed_to,
sign_method=sign_method,
sign_status=sign_status,
activated_from=activated_from,
activated_to=activated_to,
branch_ids=branch_ids,
member_staff_id=member_staff_id,

    )).parsed
