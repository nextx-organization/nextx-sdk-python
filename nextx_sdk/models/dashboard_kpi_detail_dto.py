from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.active_contracts_kpi_dto import ActiveContractsKpiDto
  from ..models.active_now_kpi_dto import ActiveNowKpiDto
  from ..models.check_in_kpi_dto import CheckInKpiDto
  from ..models.class_booking_kpi_dto import ClassBookingKpiDto
  from ..models.expiring_buckets_kpi_dto import ExpiringBucketsKpiDto
  from ..models.member_kpi_dto import MemberKpiDto
  from ..models.pt_booking_kpi_dto import PtBookingKpiDto
  from ..models.pt_checkin_kpi_dto import PtCheckinKpiDto
  from ..models.revenue_kpi_dto import RevenueKpiDto





T = TypeVar("T", bound="DashboardKpiDetailDto")



@_attrs_define
class DashboardKpiDetailDto:
    

    revenue: RevenueKpiDto
    new_members: MemberKpiDto
    check_ins: CheckInKpiDto
    active_contracts: int
    """ Số hợp đồng đang hiệu lực """
    expiring_this_week: int
    """ Số hết hạn trong tuần """
    active_contracts_detail: ActiveContractsKpiDto | Unset = UNSET
    expiring_buckets: ExpiringBucketsKpiDto | Unset = UNSET
    active_now: ActiveNowKpiDto | Unset = UNSET
    pt_checkins: PtCheckinKpiDto | Unset = UNSET
    pt_bookings: PtBookingKpiDto | Unset = UNSET
    class_bookings: ClassBookingKpiDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.active_contracts_kpi_dto import ActiveContractsKpiDto # noqa: PLC0415
        from ..models.active_now_kpi_dto import ActiveNowKpiDto # noqa: PLC0415
        from ..models.check_in_kpi_dto import CheckInKpiDto # noqa: PLC0415
        from ..models.class_booking_kpi_dto import ClassBookingKpiDto # noqa: PLC0415
        from ..models.expiring_buckets_kpi_dto import ExpiringBucketsKpiDto # noqa: PLC0415
        from ..models.member_kpi_dto import MemberKpiDto # noqa: PLC0415
        from ..models.pt_booking_kpi_dto import PtBookingKpiDto # noqa: PLC0415
        from ..models.pt_checkin_kpi_dto import PtCheckinKpiDto # noqa: PLC0415
        from ..models.revenue_kpi_dto import RevenueKpiDto # noqa: PLC0415
        revenue = self.revenue.to_dict()

        new_members = self.new_members.to_dict()

        check_ins = self.check_ins.to_dict()

        active_contracts = self.active_contracts

        expiring_this_week = self.expiring_this_week

        active_contracts_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.active_contracts_detail, Unset):
            active_contracts_detail = self.active_contracts_detail.to_dict()

        expiring_buckets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiring_buckets, Unset):
            expiring_buckets = self.expiring_buckets.to_dict()

        active_now: dict[str, Any] | Unset = UNSET
        if not isinstance(self.active_now, Unset):
            active_now = self.active_now.to_dict()

        pt_checkins: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pt_checkins, Unset):
            pt_checkins = self.pt_checkins.to_dict()

        pt_bookings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pt_bookings, Unset):
            pt_bookings = self.pt_bookings.to_dict()

        class_bookings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.class_bookings, Unset):
            class_bookings = self.class_bookings.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "revenue": revenue,
            "newMembers": new_members,
            "checkIns": check_ins,
            "activeContracts": active_contracts,
            "expiringThisWeek": expiring_this_week,
        })
        if active_contracts_detail is not UNSET:
            field_dict["activeContractsDetail"] = active_contracts_detail
        if expiring_buckets is not UNSET:
            field_dict["expiringBuckets"] = expiring_buckets
        if active_now is not UNSET:
            field_dict["activeNow"] = active_now
        if pt_checkins is not UNSET:
            field_dict["ptCheckins"] = pt_checkins
        if pt_bookings is not UNSET:
            field_dict["ptBookings"] = pt_bookings
        if class_bookings is not UNSET:
            field_dict["classBookings"] = class_bookings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.active_contracts_kpi_dto import ActiveContractsKpiDto # noqa: PLC0415
        from ..models.active_now_kpi_dto import ActiveNowKpiDto # noqa: PLC0415
        from ..models.check_in_kpi_dto import CheckInKpiDto # noqa: PLC0415
        from ..models.class_booking_kpi_dto import ClassBookingKpiDto # noqa: PLC0415
        from ..models.expiring_buckets_kpi_dto import ExpiringBucketsKpiDto # noqa: PLC0415
        from ..models.member_kpi_dto import MemberKpiDto # noqa: PLC0415
        from ..models.pt_booking_kpi_dto import PtBookingKpiDto # noqa: PLC0415
        from ..models.pt_checkin_kpi_dto import PtCheckinKpiDto # noqa: PLC0415
        from ..models.revenue_kpi_dto import RevenueKpiDto # noqa: PLC0415
        d = dict(src_dict)
        revenue = RevenueKpiDto.from_dict(d.pop("revenue"))




        new_members = MemberKpiDto.from_dict(d.pop("newMembers"))




        check_ins = CheckInKpiDto.from_dict(d.pop("checkIns"))




        active_contracts = d.pop("activeContracts")

        expiring_this_week = d.pop("expiringThisWeek")

        _active_contracts_detail = d.pop("activeContractsDetail", UNSET)
        active_contracts_detail: ActiveContractsKpiDto | Unset
        if isinstance(_active_contracts_detail,  Unset):
            active_contracts_detail = UNSET
        else:
            active_contracts_detail = ActiveContractsKpiDto.from_dict(_active_contracts_detail)




        _expiring_buckets = d.pop("expiringBuckets", UNSET)
        expiring_buckets: ExpiringBucketsKpiDto | Unset
        if isinstance(_expiring_buckets,  Unset):
            expiring_buckets = UNSET
        else:
            expiring_buckets = ExpiringBucketsKpiDto.from_dict(_expiring_buckets)




        _active_now = d.pop("activeNow", UNSET)
        active_now: ActiveNowKpiDto | Unset
        if isinstance(_active_now,  Unset):
            active_now = UNSET
        else:
            active_now = ActiveNowKpiDto.from_dict(_active_now)




        _pt_checkins = d.pop("ptCheckins", UNSET)
        pt_checkins: PtCheckinKpiDto | Unset
        if isinstance(_pt_checkins,  Unset):
            pt_checkins = UNSET
        else:
            pt_checkins = PtCheckinKpiDto.from_dict(_pt_checkins)




        _pt_bookings = d.pop("ptBookings", UNSET)
        pt_bookings: PtBookingKpiDto | Unset
        if isinstance(_pt_bookings,  Unset):
            pt_bookings = UNSET
        else:
            pt_bookings = PtBookingKpiDto.from_dict(_pt_bookings)




        _class_bookings = d.pop("classBookings", UNSET)
        class_bookings: ClassBookingKpiDto | Unset
        if isinstance(_class_bookings,  Unset):
            class_bookings = UNSET
        else:
            class_bookings = ClassBookingKpiDto.from_dict(_class_bookings)




        dashboard_kpi_detail_dto = cls(
            revenue=revenue,
            new_members=new_members,
            check_ins=check_ins,
            active_contracts=active_contracts,
            expiring_this_week=expiring_this_week,
            active_contracts_detail=active_contracts_detail,
            expiring_buckets=expiring_buckets,
            active_now=active_now,
            pt_checkins=pt_checkins,
            pt_bookings=pt_bookings,
            class_bookings=class_bookings,
        )

        return dashboard_kpi_detail_dto

