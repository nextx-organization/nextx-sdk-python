from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.gym_members_list_member_status import check_gym_members_list_member_status
from ...models.gym_members_list_member_status import GymMembersListMemberStatus
from ...models.members_paged_result_of_member_summary_dto import MembersPagedResultOfMemberSummaryDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    joined_from: datetime.date | Unset = UNSET,
    joined_to: datetime.date | Unset = UNSET,
    source: str | Unset = UNSET,
    end_date_from: datetime.date | Unset = UNSET,
    end_date_to: datetime.date | Unset = UNSET,
    is_expiring_soon: bool | Unset = UNSET,
    has_no_contract: bool | Unset = UNSET,
    assigned_staff_id: UUID | Unset = UNSET,
    dob_from: datetime.date | Unset = UNSET,
    dob_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    home_branch_id: UUID | Unset = UNSET,
    training_branch_id: UUID | Unset = UNSET,
    referrer_id: UUID | Unset = UNSET,
    has_loyalty_points: bool | Unset = UNSET,
    card_tier_id: UUID | Unset = UNSET,
    member_status: GymMembersListMemberStatus | Unset = UNSET,
    expiring_in_days: int | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    gender: str | Unset = UNSET,
    has_active_standard: bool | Unset = UNSET,
    has_active_class: bool | Unset = UNSET,
    has_active_pt: bool | Unset = UNSET,
    type_expiry_type: str | Unset = UNSET,
    type_expiry_from: datetime.date | Unset = UNSET,
    type_expiry_to: datetime.date | Unset = UNSET,
    funnel_stage: str | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    credential_type: str | Unset = UNSET,
    no_checkin_days: int | Unset = UNSET,
    never_checked_in: bool | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    f: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["search"] = search

    params["isActive"] = is_active

    json_joined_from: str | Unset = UNSET
    if not isinstance(joined_from, Unset):
        json_joined_from = joined_from.isoformat()
    params["joinedFrom"] = json_joined_from

    json_joined_to: str | Unset = UNSET
    if not isinstance(joined_to, Unset):
        json_joined_to = joined_to.isoformat()
    params["joinedTo"] = json_joined_to

    params["source"] = source

    json_end_date_from: str | Unset = UNSET
    if not isinstance(end_date_from, Unset):
        json_end_date_from = end_date_from.isoformat()
    params["endDateFrom"] = json_end_date_from

    json_end_date_to: str | Unset = UNSET
    if not isinstance(end_date_to, Unset):
        json_end_date_to = end_date_to.isoformat()
    params["endDateTo"] = json_end_date_to

    params["isExpiringSoon"] = is_expiring_soon

    params["hasNoContract"] = has_no_contract

    json_assigned_staff_id: str | Unset = UNSET
    if not isinstance(assigned_staff_id, Unset):
        json_assigned_staff_id = str(assigned_staff_id)
    params["assignedStaffId"] = json_assigned_staff_id

    json_dob_from: str | Unset = UNSET
    if not isinstance(dob_from, Unset):
        json_dob_from = dob_from.isoformat()
    params["dobFrom"] = json_dob_from

    json_dob_to: str | Unset = UNSET
    if not isinstance(dob_to, Unset):
        json_dob_to = dob_to.isoformat()
    params["dobTo"] = json_dob_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    params["allBranches"] = all_branches

    json_home_branch_id: str | Unset = UNSET
    if not isinstance(home_branch_id, Unset):
        json_home_branch_id = str(home_branch_id)
    params["homeBranchId"] = json_home_branch_id

    json_training_branch_id: str | Unset = UNSET
    if not isinstance(training_branch_id, Unset):
        json_training_branch_id = str(training_branch_id)
    params["trainingBranchId"] = json_training_branch_id

    json_referrer_id: str | Unset = UNSET
    if not isinstance(referrer_id, Unset):
        json_referrer_id = str(referrer_id)
    params["referrerId"] = json_referrer_id

    params["hasLoyaltyPoints"] = has_loyalty_points

    json_card_tier_id: str | Unset = UNSET
    if not isinstance(card_tier_id, Unset):
        json_card_tier_id = str(card_tier_id)
    params["cardTierId"] = json_card_tier_id

    json_member_status: str | Unset = UNSET
    if not isinstance(member_status, Unset):
        json_member_status = member_status

    params["memberStatus"] = json_member_status

    params["expiringInDays"] = expiring_in_days

    json_source_id: str | Unset = UNSET
    if not isinstance(source_id, Unset):
        json_source_id = str(source_id)
    params["sourceId"] = json_source_id

    json_customer_group_id: str | Unset = UNSET
    if not isinstance(customer_group_id, Unset):
        json_customer_group_id = str(customer_group_id)
    params["customerGroupId"] = json_customer_group_id

    params["gender"] = gender

    params["hasActiveStandard"] = has_active_standard

    params["hasActiveClass"] = has_active_class

    params["hasActivePt"] = has_active_pt

    params["typeExpiryType"] = type_expiry_type

    json_type_expiry_from: str | Unset = UNSET
    if not isinstance(type_expiry_from, Unset):
        json_type_expiry_from = type_expiry_from.isoformat()
    params["typeExpiryFrom"] = json_type_expiry_from

    json_type_expiry_to: str | Unset = UNSET
    if not isinstance(type_expiry_to, Unset):
        json_type_expiry_to = type_expiry_to.isoformat()
    params["typeExpiryTo"] = json_type_expiry_to

    params["funnelStage"] = funnel_stage

    json_birthday_from: str | Unset = UNSET
    if not isinstance(birthday_from, Unset):
        json_birthday_from = birthday_from.isoformat()
    params["birthdayFrom"] = json_birthday_from

    json_birthday_to: str | Unset = UNSET
    if not isinstance(birthday_to, Unset):
        json_birthday_to = birthday_to.isoformat()
    params["birthdayTo"] = json_birthday_to

    params["credentialType"] = credential_type

    params["noCheckinDays"] = no_checkin_days

    params["neverCheckedIn"] = never_checked_in

    params["sortBy"] = sort_by

    params["sortDir"] = sort_dir

    params["f"] = f


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MembersPagedResultOfMemberSummaryDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = MembersPagedResultOfMemberSummaryDto.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MembersPagedResultOfMemberSummaryDto | ProblemDetails]:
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
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    joined_from: datetime.date | Unset = UNSET,
    joined_to: datetime.date | Unset = UNSET,
    source: str | Unset = UNSET,
    end_date_from: datetime.date | Unset = UNSET,
    end_date_to: datetime.date | Unset = UNSET,
    is_expiring_soon: bool | Unset = UNSET,
    has_no_contract: bool | Unset = UNSET,
    assigned_staff_id: UUID | Unset = UNSET,
    dob_from: datetime.date | Unset = UNSET,
    dob_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    home_branch_id: UUID | Unset = UNSET,
    training_branch_id: UUID | Unset = UNSET,
    referrer_id: UUID | Unset = UNSET,
    has_loyalty_points: bool | Unset = UNSET,
    card_tier_id: UUID | Unset = UNSET,
    member_status: GymMembersListMemberStatus | Unset = UNSET,
    expiring_in_days: int | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    gender: str | Unset = UNSET,
    has_active_standard: bool | Unset = UNSET,
    has_active_class: bool | Unset = UNSET,
    has_active_pt: bool | Unset = UNSET,
    type_expiry_type: str | Unset = UNSET,
    type_expiry_from: datetime.date | Unset = UNSET,
    type_expiry_to: datetime.date | Unset = UNSET,
    funnel_stage: str | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    credential_type: str | Unset = UNSET,
    no_checkin_days: int | Unset = UNSET,
    never_checked_in: bool | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    f: str | Unset = UNSET,

) -> Response[MembersPagedResultOfMemberSummaryDto | ProblemDetails]:
    """ Liệt kê hội viên gym (kèm SĐT, hạn gói, tổng đã thanh toán, NV phụ trách, lần check-in gần nhất).

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        joined_from (datetime.date | Unset):
        joined_to (datetime.date | Unset):
        source (str | Unset):
        end_date_from (datetime.date | Unset):
        end_date_to (datetime.date | Unset):
        is_expiring_soon (bool | Unset):
        has_no_contract (bool | Unset):
        assigned_staff_id (UUID | Unset):
        dob_from (datetime.date | Unset):
        dob_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        home_branch_id (UUID | Unset):
        training_branch_id (UUID | Unset):
        referrer_id (UUID | Unset):
        has_loyalty_points (bool | Unset):
        card_tier_id (UUID | Unset):
        member_status (GymMembersListMemberStatus | Unset):
        expiring_in_days (int | Unset):
        source_id (UUID | Unset):
        customer_group_id (UUID | Unset):
        gender (str | Unset):
        has_active_standard (bool | Unset):
        has_active_class (bool | Unset):
        has_active_pt (bool | Unset):
        type_expiry_type (str | Unset):
        type_expiry_from (datetime.date | Unset):
        type_expiry_to (datetime.date | Unset):
        funnel_stage (str | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        credential_type (str | Unset):
        no_checkin_days (int | Unset):
        never_checked_in (bool | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MembersPagedResultOfMemberSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
search=search,
is_active=is_active,
joined_from=joined_from,
joined_to=joined_to,
source=source,
end_date_from=end_date_from,
end_date_to=end_date_to,
is_expiring_soon=is_expiring_soon,
has_no_contract=has_no_contract,
assigned_staff_id=assigned_staff_id,
dob_from=dob_from,
dob_to=dob_to,
branch_id=branch_id,
all_branches=all_branches,
home_branch_id=home_branch_id,
training_branch_id=training_branch_id,
referrer_id=referrer_id,
has_loyalty_points=has_loyalty_points,
card_tier_id=card_tier_id,
member_status=member_status,
expiring_in_days=expiring_in_days,
source_id=source_id,
customer_group_id=customer_group_id,
gender=gender,
has_active_standard=has_active_standard,
has_active_class=has_active_class,
has_active_pt=has_active_pt,
type_expiry_type=type_expiry_type,
type_expiry_from=type_expiry_from,
type_expiry_to=type_expiry_to,
funnel_stage=funnel_stage,
birthday_from=birthday_from,
birthday_to=birthday_to,
credential_type=credential_type,
no_checkin_days=no_checkin_days,
never_checked_in=never_checked_in,
sort_by=sort_by,
sort_dir=sort_dir,
f=f,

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
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    joined_from: datetime.date | Unset = UNSET,
    joined_to: datetime.date | Unset = UNSET,
    source: str | Unset = UNSET,
    end_date_from: datetime.date | Unset = UNSET,
    end_date_to: datetime.date | Unset = UNSET,
    is_expiring_soon: bool | Unset = UNSET,
    has_no_contract: bool | Unset = UNSET,
    assigned_staff_id: UUID | Unset = UNSET,
    dob_from: datetime.date | Unset = UNSET,
    dob_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    home_branch_id: UUID | Unset = UNSET,
    training_branch_id: UUID | Unset = UNSET,
    referrer_id: UUID | Unset = UNSET,
    has_loyalty_points: bool | Unset = UNSET,
    card_tier_id: UUID | Unset = UNSET,
    member_status: GymMembersListMemberStatus | Unset = UNSET,
    expiring_in_days: int | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    gender: str | Unset = UNSET,
    has_active_standard: bool | Unset = UNSET,
    has_active_class: bool | Unset = UNSET,
    has_active_pt: bool | Unset = UNSET,
    type_expiry_type: str | Unset = UNSET,
    type_expiry_from: datetime.date | Unset = UNSET,
    type_expiry_to: datetime.date | Unset = UNSET,
    funnel_stage: str | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    credential_type: str | Unset = UNSET,
    no_checkin_days: int | Unset = UNSET,
    never_checked_in: bool | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    f: str | Unset = UNSET,

) -> MembersPagedResultOfMemberSummaryDto | ProblemDetails | None:
    """ Liệt kê hội viên gym (kèm SĐT, hạn gói, tổng đã thanh toán, NV phụ trách, lần check-in gần nhất).

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        joined_from (datetime.date | Unset):
        joined_to (datetime.date | Unset):
        source (str | Unset):
        end_date_from (datetime.date | Unset):
        end_date_to (datetime.date | Unset):
        is_expiring_soon (bool | Unset):
        has_no_contract (bool | Unset):
        assigned_staff_id (UUID | Unset):
        dob_from (datetime.date | Unset):
        dob_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        home_branch_id (UUID | Unset):
        training_branch_id (UUID | Unset):
        referrer_id (UUID | Unset):
        has_loyalty_points (bool | Unset):
        card_tier_id (UUID | Unset):
        member_status (GymMembersListMemberStatus | Unset):
        expiring_in_days (int | Unset):
        source_id (UUID | Unset):
        customer_group_id (UUID | Unset):
        gender (str | Unset):
        has_active_standard (bool | Unset):
        has_active_class (bool | Unset):
        has_active_pt (bool | Unset):
        type_expiry_type (str | Unset):
        type_expiry_from (datetime.date | Unset):
        type_expiry_to (datetime.date | Unset):
        funnel_stage (str | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        credential_type (str | Unset):
        no_checkin_days (int | Unset):
        never_checked_in (bool | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MembersPagedResultOfMemberSummaryDto | ProblemDetails
     """


    return sync_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
search=search,
is_active=is_active,
joined_from=joined_from,
joined_to=joined_to,
source=source,
end_date_from=end_date_from,
end_date_to=end_date_to,
is_expiring_soon=is_expiring_soon,
has_no_contract=has_no_contract,
assigned_staff_id=assigned_staff_id,
dob_from=dob_from,
dob_to=dob_to,
branch_id=branch_id,
all_branches=all_branches,
home_branch_id=home_branch_id,
training_branch_id=training_branch_id,
referrer_id=referrer_id,
has_loyalty_points=has_loyalty_points,
card_tier_id=card_tier_id,
member_status=member_status,
expiring_in_days=expiring_in_days,
source_id=source_id,
customer_group_id=customer_group_id,
gender=gender,
has_active_standard=has_active_standard,
has_active_class=has_active_class,
has_active_pt=has_active_pt,
type_expiry_type=type_expiry_type,
type_expiry_from=type_expiry_from,
type_expiry_to=type_expiry_to,
funnel_stage=funnel_stage,
birthday_from=birthday_from,
birthday_to=birthday_to,
credential_type=credential_type,
no_checkin_days=no_checkin_days,
never_checked_in=never_checked_in,
sort_by=sort_by,
sort_dir=sort_dir,
f=f,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_number: int | Unset = 1,
    page_size: int | Unset = 20,
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    joined_from: datetime.date | Unset = UNSET,
    joined_to: datetime.date | Unset = UNSET,
    source: str | Unset = UNSET,
    end_date_from: datetime.date | Unset = UNSET,
    end_date_to: datetime.date | Unset = UNSET,
    is_expiring_soon: bool | Unset = UNSET,
    has_no_contract: bool | Unset = UNSET,
    assigned_staff_id: UUID | Unset = UNSET,
    dob_from: datetime.date | Unset = UNSET,
    dob_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    home_branch_id: UUID | Unset = UNSET,
    training_branch_id: UUID | Unset = UNSET,
    referrer_id: UUID | Unset = UNSET,
    has_loyalty_points: bool | Unset = UNSET,
    card_tier_id: UUID | Unset = UNSET,
    member_status: GymMembersListMemberStatus | Unset = UNSET,
    expiring_in_days: int | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    gender: str | Unset = UNSET,
    has_active_standard: bool | Unset = UNSET,
    has_active_class: bool | Unset = UNSET,
    has_active_pt: bool | Unset = UNSET,
    type_expiry_type: str | Unset = UNSET,
    type_expiry_from: datetime.date | Unset = UNSET,
    type_expiry_to: datetime.date | Unset = UNSET,
    funnel_stage: str | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    credential_type: str | Unset = UNSET,
    no_checkin_days: int | Unset = UNSET,
    never_checked_in: bool | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    f: str | Unset = UNSET,

) -> Response[MembersPagedResultOfMemberSummaryDto | ProblemDetails]:
    """ Liệt kê hội viên gym (kèm SĐT, hạn gói, tổng đã thanh toán, NV phụ trách, lần check-in gần nhất).

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        joined_from (datetime.date | Unset):
        joined_to (datetime.date | Unset):
        source (str | Unset):
        end_date_from (datetime.date | Unset):
        end_date_to (datetime.date | Unset):
        is_expiring_soon (bool | Unset):
        has_no_contract (bool | Unset):
        assigned_staff_id (UUID | Unset):
        dob_from (datetime.date | Unset):
        dob_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        home_branch_id (UUID | Unset):
        training_branch_id (UUID | Unset):
        referrer_id (UUID | Unset):
        has_loyalty_points (bool | Unset):
        card_tier_id (UUID | Unset):
        member_status (GymMembersListMemberStatus | Unset):
        expiring_in_days (int | Unset):
        source_id (UUID | Unset):
        customer_group_id (UUID | Unset):
        gender (str | Unset):
        has_active_standard (bool | Unset):
        has_active_class (bool | Unset):
        has_active_pt (bool | Unset):
        type_expiry_type (str | Unset):
        type_expiry_from (datetime.date | Unset):
        type_expiry_to (datetime.date | Unset):
        funnel_stage (str | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        credential_type (str | Unset):
        no_checkin_days (int | Unset):
        never_checked_in (bool | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MembersPagedResultOfMemberSummaryDto | ProblemDetails]
     """


    kwargs = _get_kwargs(
        page_number=page_number,
page_size=page_size,
search=search,
is_active=is_active,
joined_from=joined_from,
joined_to=joined_to,
source=source,
end_date_from=end_date_from,
end_date_to=end_date_to,
is_expiring_soon=is_expiring_soon,
has_no_contract=has_no_contract,
assigned_staff_id=assigned_staff_id,
dob_from=dob_from,
dob_to=dob_to,
branch_id=branch_id,
all_branches=all_branches,
home_branch_id=home_branch_id,
training_branch_id=training_branch_id,
referrer_id=referrer_id,
has_loyalty_points=has_loyalty_points,
card_tier_id=card_tier_id,
member_status=member_status,
expiring_in_days=expiring_in_days,
source_id=source_id,
customer_group_id=customer_group_id,
gender=gender,
has_active_standard=has_active_standard,
has_active_class=has_active_class,
has_active_pt=has_active_pt,
type_expiry_type=type_expiry_type,
type_expiry_from=type_expiry_from,
type_expiry_to=type_expiry_to,
funnel_stage=funnel_stage,
birthday_from=birthday_from,
birthday_to=birthday_to,
credential_type=credential_type,
no_checkin_days=no_checkin_days,
never_checked_in=never_checked_in,
sort_by=sort_by,
sort_dir=sort_dir,
f=f,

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
    search: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    joined_from: datetime.date | Unset = UNSET,
    joined_to: datetime.date | Unset = UNSET,
    source: str | Unset = UNSET,
    end_date_from: datetime.date | Unset = UNSET,
    end_date_to: datetime.date | Unset = UNSET,
    is_expiring_soon: bool | Unset = UNSET,
    has_no_contract: bool | Unset = UNSET,
    assigned_staff_id: UUID | Unset = UNSET,
    dob_from: datetime.date | Unset = UNSET,
    dob_to: datetime.date | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    all_branches: bool | Unset = False,
    home_branch_id: UUID | Unset = UNSET,
    training_branch_id: UUID | Unset = UNSET,
    referrer_id: UUID | Unset = UNSET,
    has_loyalty_points: bool | Unset = UNSET,
    card_tier_id: UUID | Unset = UNSET,
    member_status: GymMembersListMemberStatus | Unset = UNSET,
    expiring_in_days: int | Unset = UNSET,
    source_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,
    gender: str | Unset = UNSET,
    has_active_standard: bool | Unset = UNSET,
    has_active_class: bool | Unset = UNSET,
    has_active_pt: bool | Unset = UNSET,
    type_expiry_type: str | Unset = UNSET,
    type_expiry_from: datetime.date | Unset = UNSET,
    type_expiry_to: datetime.date | Unset = UNSET,
    funnel_stage: str | Unset = UNSET,
    birthday_from: datetime.date | Unset = UNSET,
    birthday_to: datetime.date | Unset = UNSET,
    credential_type: str | Unset = UNSET,
    no_checkin_days: int | Unset = UNSET,
    never_checked_in: bool | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_dir: str | Unset = UNSET,
    f: str | Unset = UNSET,

) -> MembersPagedResultOfMemberSummaryDto | ProblemDetails | None:
    """ Liệt kê hội viên gym (kèm SĐT, hạn gói, tổng đã thanh toán, NV phụ trách, lần check-in gần nhất).

    Args:
        page_number (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.
        search (str | Unset):
        is_active (bool | Unset):
        joined_from (datetime.date | Unset):
        joined_to (datetime.date | Unset):
        source (str | Unset):
        end_date_from (datetime.date | Unset):
        end_date_to (datetime.date | Unset):
        is_expiring_soon (bool | Unset):
        has_no_contract (bool | Unset):
        assigned_staff_id (UUID | Unset):
        dob_from (datetime.date | Unset):
        dob_to (datetime.date | Unset):
        branch_id (UUID | Unset):
        all_branches (bool | Unset):  Default: False.
        home_branch_id (UUID | Unset):
        training_branch_id (UUID | Unset):
        referrer_id (UUID | Unset):
        has_loyalty_points (bool | Unset):
        card_tier_id (UUID | Unset):
        member_status (GymMembersListMemberStatus | Unset):
        expiring_in_days (int | Unset):
        source_id (UUID | Unset):
        customer_group_id (UUID | Unset):
        gender (str | Unset):
        has_active_standard (bool | Unset):
        has_active_class (bool | Unset):
        has_active_pt (bool | Unset):
        type_expiry_type (str | Unset):
        type_expiry_from (datetime.date | Unset):
        type_expiry_to (datetime.date | Unset):
        funnel_stage (str | Unset):
        birthday_from (datetime.date | Unset):
        birthday_to (datetime.date | Unset):
        credential_type (str | Unset):
        no_checkin_days (int | Unset):
        never_checked_in (bool | Unset):
        sort_by (str | Unset):
        sort_dir (str | Unset):
        f (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MembersPagedResultOfMemberSummaryDto | ProblemDetails
     """


    return (await asyncio_detailed(
        client=client,
page_number=page_number,
page_size=page_size,
search=search,
is_active=is_active,
joined_from=joined_from,
joined_to=joined_to,
source=source,
end_date_from=end_date_from,
end_date_to=end_date_to,
is_expiring_soon=is_expiring_soon,
has_no_contract=has_no_contract,
assigned_staff_id=assigned_staff_id,
dob_from=dob_from,
dob_to=dob_to,
branch_id=branch_id,
all_branches=all_branches,
home_branch_id=home_branch_id,
training_branch_id=training_branch_id,
referrer_id=referrer_id,
has_loyalty_points=has_loyalty_points,
card_tier_id=card_tier_id,
member_status=member_status,
expiring_in_days=expiring_in_days,
source_id=source_id,
customer_group_id=customer_group_id,
gender=gender,
has_active_standard=has_active_standard,
has_active_class=has_active_class,
has_active_pt=has_active_pt,
type_expiry_type=type_expiry_type,
type_expiry_from=type_expiry_from,
type_expiry_to=type_expiry_to,
funnel_stage=funnel_stage,
birthday_from=birthday_from,
birthday_to=birthday_to,
credential_type=credential_type,
no_checkin_days=no_checkin_days,
never_checked_in=never_checked_in,
sort_by=sort_by,
sort_dir=sort_dir,
f=f,

    )).parsed
