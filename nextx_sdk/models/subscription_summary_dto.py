from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SubscriptionSummaryDto")



@_attrs_define
class SubscriptionSummaryDto:
    

    id: UUID
    contract_code: None | str
    package_name: None | str
    package_type: None | str
    status: None | str
    price_paid: float
    created_at: datetime.datetime
    is_group: bool
    max_members: int
    approval_status: None | str
    activation_status: None | str
    debt_remaining: float
    total_paid: float
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    sessions_total: int | None | Unset = UNSET
    sessions_used: int | None | Unset = UNSET
    group_member_count: int | None | Unset = UNSET
    group_role: None | str | Unset = UNSET
    pt_id: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        contract_code: None | str
        contract_code = self.contract_code

        package_name: None | str
        package_name = self.package_name

        package_type: None | str
        package_type = self.package_type

        status: None | str
        status = self.status

        price_paid = self.price_paid

        created_at = self.created_at.isoformat()

        is_group = self.is_group

        max_members = self.max_members

        approval_status: None | str
        approval_status = self.approval_status

        activation_status: None | str
        activation_status = self.activation_status

        debt_remaining = self.debt_remaining

        total_paid = self.total_paid

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        sessions_total: int | None | Unset
        if isinstance(self.sessions_total, Unset):
            sessions_total = UNSET
        else:
            sessions_total = self.sessions_total

        sessions_used: int | None | Unset
        if isinstance(self.sessions_used, Unset):
            sessions_used = UNSET
        else:
            sessions_used = self.sessions_used

        group_member_count: int | None | Unset
        if isinstance(self.group_member_count, Unset):
            group_member_count = UNSET
        else:
            group_member_count = self.group_member_count

        group_role: None | str | Unset
        if isinstance(self.group_role, Unset):
            group_role = UNSET
        else:
            group_role = self.group_role

        pt_id: None | str | Unset
        if isinstance(self.pt_id, Unset):
            pt_id = UNSET
        elif isinstance(self.pt_id, UUID):
            pt_id = str(self.pt_id)
        else:
            pt_id = self.pt_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "contractCode": contract_code,
            "packageName": package_name,
            "packageType": package_type,
            "status": status,
            "pricePaid": price_paid,
            "createdAt": created_at,
            "isGroup": is_group,
            "maxMembers": max_members,
            "approvalStatus": approval_status,
            "activationStatus": activation_status,
            "debtRemaining": debt_remaining,
            "totalPaid": total_paid,
        })
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if sessions_total is not UNSET:
            field_dict["sessionsTotal"] = sessions_total
        if sessions_used is not UNSET:
            field_dict["sessionsUsed"] = sessions_used
        if group_member_count is not UNSET:
            field_dict["groupMemberCount"] = group_member_count
        if group_role is not UNSET:
            field_dict["groupRole"] = group_role
        if pt_id is not UNSET:
            field_dict["ptId"] = pt_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_contract_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_code = _parse_contract_code(d.pop("contractCode"))


        def _parse_package_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_name = _parse_package_name(d.pop("packageName"))


        def _parse_package_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_type = _parse_package_type(d.pop("packageType"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        price_paid = d.pop("pricePaid")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        is_group = d.pop("isGroup")

        max_members = d.pop("maxMembers")

        def _parse_approval_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))


        def _parse_activation_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        activation_status = _parse_activation_status(d.pop("activationStatus"))


        debt_remaining = d.pop("debtRemaining")

        total_paid = d.pop("totalPaid")

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        def _parse_sessions_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_total = _parse_sessions_total(d.pop("sessionsTotal", UNSET))


        def _parse_sessions_used(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_used = _parse_sessions_used(d.pop("sessionsUsed", UNSET))


        def _parse_group_member_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group_member_count = _parse_group_member_count(d.pop("groupMemberCount", UNSET))


        def _parse_group_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_role = _parse_group_role(d.pop("groupRole", UNSET))


        def _parse_pt_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pt_id_type_0 = UUID(data)



                return pt_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pt_id = _parse_pt_id(d.pop("ptId", UNSET))


        subscription_summary_dto = cls(
            id=id,
            contract_code=contract_code,
            package_name=package_name,
            package_type=package_type,
            status=status,
            price_paid=price_paid,
            created_at=created_at,
            is_group=is_group,
            max_members=max_members,
            approval_status=approval_status,
            activation_status=activation_status,
            debt_remaining=debt_remaining,
            total_paid=total_paid,
            start_date=start_date,
            end_date=end_date,
            sessions_total=sessions_total,
            sessions_used=sessions_used,
            group_member_count=group_member_count,
            group_role=group_role,
            pt_id=pt_id,
        )

        return subscription_summary_dto

