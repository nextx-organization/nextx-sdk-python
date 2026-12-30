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

if TYPE_CHECKING:
  from ..models.card_tier_badge_dto import CardTierBadgeDto
  from ..models.package_rental_benefit_dto import PackageRentalBenefitDto
  from ..models.package_service_line_dto import PackageServiceLineDto





T = TypeVar("T", bound="PackageSummaryDto")



@_attrs_define
class PackageSummaryDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    package_type: None | str
    """ Loại gói: `STANDARD` tập thường, `PT` huấn luyện viên, `CLASS` lớp """
    package_mode: None | str
    """ Hình thức gói, ví dụ `FLEXIBLE` linh hoạt """
    package_unit: None | str
    """ Đơn vị tính của gói """
    price: float
    """ Giá, VND """
    grace_days: int
    """ Số ngày gia hạn thêm """
    max_members: int
    """ Số thành viên tối đa """
    is_active: bool
    """ Đang dùng """
    display_order: int
    """ Thứ tự hiển thị """
    active_subscription_count: int
    """ Số gói đang hiệu lực """
    applicable_timeslot_ids: list[UUID] | None
    """ Id các khung giờ áp dụng """
    applicable_branch_ids: list[UUID] | None
    """ Id các chi nhánh áp dụng """
    applicable_days_of_week: list[str] | None
    """ Các thứ áp dụng """
    applicable_zone_ids: list[UUID] | None
    """ Id các khu vực áp dụng """
    can_freeze: bool
    """ Được bảo lưu """
    can_transfer: bool
    """ Được chuyển nhượng """
    can_transfer_branch: bool
    """ Được chuyển chi nhánh """
    branch_scope: None | str
    """ Phạm vi chi nhánh """
    vat_enabled: bool
    """ Có tính thuế GTGT """
    vat_included: bool
    """ Giá đã gồm thuế GTGT """
    show_on_consumer_app: bool
    """ Hiện trên ứng dụng hội viên """
    auto_payment_enabled: bool
    """ Cho thanh toán tự động """
    auto_payment_lead_days: int
    """ Thu tự động trước hạn, ngày """
    counter_payment_only: bool
    """ Chỉ thanh toán tại quầy """
    max_scheduled_activation_days: int
    """ Hẹn kích hoạt xa nhất, ngày """
    booking_ignore_close_hours: bool
    """ Không áp giờ ngừng nhận đặt """
    member_self_activation_enabled: bool
    """ Hội viên tự kích hoạt được """
    round_duration_to_months: bool
    """ Làm tròn thời hạn theo tháng """
    duration_days: int | None | Unset = UNSET
    """ Thời hạn, ngày """
    duration_months: int | None | Unset = UNSET
    """ Thời hạn, tháng """
    session_count: int | None | Unset = UNSET
    """ Số buổi """
    unit_price: float | None | Unset = UNSET
    """ Đơn giá, VND """
    max_freeze_times: int | None | Unset = UNSET
    """ Số lần bảo lưu tối đa """
    max_freeze_days: int | None | Unset = UNSET
    """ Số ngày bảo lưu tối đa """
    days_per_session: int | None | Unset = UNSET
    benefits: None | str | Unset = UNSET
    """ Quyền lợi """
    description: None | str | Unset = UNSET
    """ Mô tả """
    sale_commission_rate: float | None | Unset = UNSET
    """ Mức hoa hồng nhân viên bán """
    sale_commission_type: None | str | Unset = UNSET
    """ Cách tính hoa hồng nhân viên bán """
    sale_commission_threshold_percent: float | None | Unset = UNSET
    """ Ngưỡng thu tiền để tính hoa hồng, % """
    pt_commission_per_session: float | None | Unset = UNSET
    """ Hoa hồng huấn luyện viên mỗi buổi """
    pt_commission_type: None | str | Unset = UNSET
    """ Cách tính hoa hồng huấn luyện viên """
    created_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    max_transfer_times: int | None | Unset = UNSET
    """ Số lần chuyển nhượng tối đa """
    contract_template_id: None | Unset | UUID = UNSET
    """ Id mẫu hợp đồng """
    services: list[PackageServiceLineDto] | None | Unset = UNSET
    """ Các dịch vụ """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    transformation_program_id: None | Unset | UUID = UNSET
    """ Id chương trình thay đổi vóc dáng """
    card_tier_id: None | Unset | UUID = UNSET
    """ Id hạng thẻ """
    card_tier: CardTierBadgeDto | Unset = UNSET
    bonus_months: int | None | Unset = UNSET
    """ Số tháng tặng """
    bonus_days: int | None | Unset = UNSET
    """ Số ngày tặng """
    bonus_sessions: int | None | Unset = UNSET
    """ Số buổi tặng """
    advance_booking_hours: int | None | Unset = UNSET
    """ Đặt trước tối thiểu, giờ """
    max_future_bookings: int | None | Unset = UNSET
    """ Số lượt đặt trước tối đa """
    rental_benefits: list[PackageRentalBenefitDto] | None | Unset = UNSET
    """ Các quyền lợi thuê """
    referrer_commission_percent: float | None | Unset = UNSET
    """ Hoa hồng người giới thiệu, % """
    booking_early_open_days: int | None | Unset = UNSET
    """ Được đặt sớm hơn, ngày """
    self_activation_deadline_days: int | None | Unset = UNSET
    """ Hạn tự kích hoạt, ngày """
    advance_booking_minutes: int | None | Unset = UNSET
    """ Đặt trước tối thiểu, phút """
    booking_close_minutes_before: int | None | Unset = UNSET
    """ Ngừng nhận đặt trước giờ, phút """





    def to_dict(self) -> dict[str, Any]:
        from ..models.card_tier_badge_dto import CardTierBadgeDto # noqa: PLC0415
        from ..models.package_rental_benefit_dto import PackageRentalBenefitDto # noqa: PLC0415
        from ..models.package_service_line_dto import PackageServiceLineDto # noqa: PLC0415
        id = str(self.id)

        name: None | str
        name = self.name

        package_type: None | str
        package_type = self.package_type

        package_mode: None | str
        package_mode = self.package_mode

        package_unit: None | str
        package_unit = self.package_unit

        price = self.price

        grace_days = self.grace_days

        max_members = self.max_members

        is_active = self.is_active

        display_order = self.display_order

        active_subscription_count = self.active_subscription_count

        applicable_timeslot_ids: list[str] | None
        if isinstance(self.applicable_timeslot_ids, list):
            applicable_timeslot_ids = []
            for applicable_timeslot_ids_type_0_item_data in self.applicable_timeslot_ids:
                applicable_timeslot_ids_type_0_item = str(applicable_timeslot_ids_type_0_item_data)
                applicable_timeslot_ids.append(applicable_timeslot_ids_type_0_item)


        else:
            applicable_timeslot_ids = self.applicable_timeslot_ids

        applicable_branch_ids: list[str] | None
        if isinstance(self.applicable_branch_ids, list):
            applicable_branch_ids = []
            for applicable_branch_ids_type_0_item_data in self.applicable_branch_ids:
                applicable_branch_ids_type_0_item = str(applicable_branch_ids_type_0_item_data)
                applicable_branch_ids.append(applicable_branch_ids_type_0_item)


        else:
            applicable_branch_ids = self.applicable_branch_ids

        applicable_days_of_week: list[str] | None
        if isinstance(self.applicable_days_of_week, list):
            applicable_days_of_week = self.applicable_days_of_week


        else:
            applicable_days_of_week = self.applicable_days_of_week

        applicable_zone_ids: list[str] | None
        if isinstance(self.applicable_zone_ids, list):
            applicable_zone_ids = []
            for applicable_zone_ids_type_0_item_data in self.applicable_zone_ids:
                applicable_zone_ids_type_0_item = str(applicable_zone_ids_type_0_item_data)
                applicable_zone_ids.append(applicable_zone_ids_type_0_item)


        else:
            applicable_zone_ids = self.applicable_zone_ids

        can_freeze = self.can_freeze

        can_transfer = self.can_transfer

        can_transfer_branch = self.can_transfer_branch

        branch_scope: None | str
        branch_scope = self.branch_scope

        vat_enabled = self.vat_enabled

        vat_included = self.vat_included

        show_on_consumer_app = self.show_on_consumer_app

        auto_payment_enabled = self.auto_payment_enabled

        auto_payment_lead_days = self.auto_payment_lead_days

        counter_payment_only = self.counter_payment_only

        max_scheduled_activation_days = self.max_scheduled_activation_days

        booking_ignore_close_hours = self.booking_ignore_close_hours

        member_self_activation_enabled = self.member_self_activation_enabled

        round_duration_to_months = self.round_duration_to_months

        duration_days: int | None | Unset
        if isinstance(self.duration_days, Unset):
            duration_days = UNSET
        else:
            duration_days = self.duration_days

        duration_months: int | None | Unset
        if isinstance(self.duration_months, Unset):
            duration_months = UNSET
        else:
            duration_months = self.duration_months

        session_count: int | None | Unset
        if isinstance(self.session_count, Unset):
            session_count = UNSET
        else:
            session_count = self.session_count

        unit_price: float | None | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        max_freeze_times: int | None | Unset
        if isinstance(self.max_freeze_times, Unset):
            max_freeze_times = UNSET
        else:
            max_freeze_times = self.max_freeze_times

        max_freeze_days: int | None | Unset
        if isinstance(self.max_freeze_days, Unset):
            max_freeze_days = UNSET
        else:
            max_freeze_days = self.max_freeze_days

        days_per_session: int | None | Unset
        if isinstance(self.days_per_session, Unset):
            days_per_session = UNSET
        else:
            days_per_session = self.days_per_session

        benefits: None | str | Unset
        if isinstance(self.benefits, Unset):
            benefits = UNSET
        else:
            benefits = self.benefits

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        sale_commission_rate: float | None | Unset
        if isinstance(self.sale_commission_rate, Unset):
            sale_commission_rate = UNSET
        else:
            sale_commission_rate = self.sale_commission_rate

        sale_commission_type: None | str | Unset
        if isinstance(self.sale_commission_type, Unset):
            sale_commission_type = UNSET
        else:
            sale_commission_type = self.sale_commission_type

        sale_commission_threshold_percent: float | None | Unset
        if isinstance(self.sale_commission_threshold_percent, Unset):
            sale_commission_threshold_percent = UNSET
        else:
            sale_commission_threshold_percent = self.sale_commission_threshold_percent

        pt_commission_per_session: float | None | Unset
        if isinstance(self.pt_commission_per_session, Unset):
            pt_commission_per_session = UNSET
        else:
            pt_commission_per_session = self.pt_commission_per_session

        pt_commission_type: None | str | Unset
        if isinstance(self.pt_commission_type, Unset):
            pt_commission_type = UNSET
        else:
            pt_commission_type = self.pt_commission_type

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        max_transfer_times: int | None | Unset
        if isinstance(self.max_transfer_times, Unset):
            max_transfer_times = UNSET
        else:
            max_transfer_times = self.max_transfer_times

        contract_template_id: None | str | Unset
        if isinstance(self.contract_template_id, Unset):
            contract_template_id = UNSET
        elif isinstance(self.contract_template_id, UUID):
            contract_template_id = str(self.contract_template_id)
        else:
            contract_template_id = self.contract_template_id

        services: list[dict[str, Any]] | None | Unset
        if isinstance(self.services, Unset):
            services = UNSET
        elif isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item = services_type_0_item_data.to_dict()
                services.append(services_type_0_item)


        else:
            services = self.services

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        transformation_program_id: None | str | Unset
        if isinstance(self.transformation_program_id, Unset):
            transformation_program_id = UNSET
        elif isinstance(self.transformation_program_id, UUID):
            transformation_program_id = str(self.transformation_program_id)
        else:
            transformation_program_id = self.transformation_program_id

        card_tier_id: None | str | Unset
        if isinstance(self.card_tier_id, Unset):
            card_tier_id = UNSET
        elif isinstance(self.card_tier_id, UUID):
            card_tier_id = str(self.card_tier_id)
        else:
            card_tier_id = self.card_tier_id

        card_tier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_tier, Unset):
            card_tier = self.card_tier.to_dict()

        bonus_months: int | None | Unset
        if isinstance(self.bonus_months, Unset):
            bonus_months = UNSET
        else:
            bonus_months = self.bonus_months

        bonus_days: int | None | Unset
        if isinstance(self.bonus_days, Unset):
            bonus_days = UNSET
        else:
            bonus_days = self.bonus_days

        bonus_sessions: int | None | Unset
        if isinstance(self.bonus_sessions, Unset):
            bonus_sessions = UNSET
        else:
            bonus_sessions = self.bonus_sessions

        advance_booking_hours: int | None | Unset
        if isinstance(self.advance_booking_hours, Unset):
            advance_booking_hours = UNSET
        else:
            advance_booking_hours = self.advance_booking_hours

        max_future_bookings: int | None | Unset
        if isinstance(self.max_future_bookings, Unset):
            max_future_bookings = UNSET
        else:
            max_future_bookings = self.max_future_bookings

        rental_benefits: list[dict[str, Any]] | None | Unset
        if isinstance(self.rental_benefits, Unset):
            rental_benefits = UNSET
        elif isinstance(self.rental_benefits, list):
            rental_benefits = []
            for rental_benefits_type_0_item_data in self.rental_benefits:
                rental_benefits_type_0_item = rental_benefits_type_0_item_data.to_dict()
                rental_benefits.append(rental_benefits_type_0_item)


        else:
            rental_benefits = self.rental_benefits

        referrer_commission_percent: float | None | Unset
        if isinstance(self.referrer_commission_percent, Unset):
            referrer_commission_percent = UNSET
        else:
            referrer_commission_percent = self.referrer_commission_percent

        booking_early_open_days: int | None | Unset
        if isinstance(self.booking_early_open_days, Unset):
            booking_early_open_days = UNSET
        else:
            booking_early_open_days = self.booking_early_open_days

        self_activation_deadline_days: int | None | Unset
        if isinstance(self.self_activation_deadline_days, Unset):
            self_activation_deadline_days = UNSET
        else:
            self_activation_deadline_days = self.self_activation_deadline_days

        advance_booking_minutes: int | None | Unset
        if isinstance(self.advance_booking_minutes, Unset):
            advance_booking_minutes = UNSET
        else:
            advance_booking_minutes = self.advance_booking_minutes

        booking_close_minutes_before: int | None | Unset
        if isinstance(self.booking_close_minutes_before, Unset):
            booking_close_minutes_before = UNSET
        else:
            booking_close_minutes_before = self.booking_close_minutes_before


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "packageType": package_type,
            "packageMode": package_mode,
            "packageUnit": package_unit,
            "price": price,
            "graceDays": grace_days,
            "maxMembers": max_members,
            "isActive": is_active,
            "displayOrder": display_order,
            "activeSubscriptionCount": active_subscription_count,
            "applicableTimeslotIds": applicable_timeslot_ids,
            "applicableBranchIds": applicable_branch_ids,
            "applicableDaysOfWeek": applicable_days_of_week,
            "applicableZoneIds": applicable_zone_ids,
            "canFreeze": can_freeze,
            "canTransfer": can_transfer,
            "canTransferBranch": can_transfer_branch,
            "branchScope": branch_scope,
            "vatEnabled": vat_enabled,
            "vatIncluded": vat_included,
            "showOnConsumerApp": show_on_consumer_app,
            "autoPaymentEnabled": auto_payment_enabled,
            "autoPaymentLeadDays": auto_payment_lead_days,
            "counterPaymentOnly": counter_payment_only,
            "maxScheduledActivationDays": max_scheduled_activation_days,
            "bookingIgnoreCloseHours": booking_ignore_close_hours,
            "memberSelfActivationEnabled": member_self_activation_enabled,
            "roundDurationToMonths": round_duration_to_months,
        })
        if duration_days is not UNSET:
            field_dict["durationDays"] = duration_days
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if session_count is not UNSET:
            field_dict["sessionCount"] = session_count
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if max_freeze_times is not UNSET:
            field_dict["maxFreezeTimes"] = max_freeze_times
        if max_freeze_days is not UNSET:
            field_dict["maxFreezeDays"] = max_freeze_days
        if days_per_session is not UNSET:
            field_dict["daysPerSession"] = days_per_session
        if benefits is not UNSET:
            field_dict["benefits"] = benefits
        if description is not UNSET:
            field_dict["description"] = description
        if sale_commission_rate is not UNSET:
            field_dict["saleCommissionRate"] = sale_commission_rate
        if sale_commission_type is not UNSET:
            field_dict["saleCommissionType"] = sale_commission_type
        if sale_commission_threshold_percent is not UNSET:
            field_dict["saleCommissionThresholdPercent"] = sale_commission_threshold_percent
        if pt_commission_per_session is not UNSET:
            field_dict["ptCommissionPerSession"] = pt_commission_per_session
        if pt_commission_type is not UNSET:
            field_dict["ptCommissionType"] = pt_commission_type
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if max_transfer_times is not UNSET:
            field_dict["maxTransferTimes"] = max_transfer_times
        if contract_template_id is not UNSET:
            field_dict["contractTemplateId"] = contract_template_id
        if services is not UNSET:
            field_dict["services"] = services
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if transformation_program_id is not UNSET:
            field_dict["transformationProgramId"] = transformation_program_id
        if card_tier_id is not UNSET:
            field_dict["cardTierId"] = card_tier_id
        if card_tier is not UNSET:
            field_dict["cardTier"] = card_tier
        if bonus_months is not UNSET:
            field_dict["bonusMonths"] = bonus_months
        if bonus_days is not UNSET:
            field_dict["bonusDays"] = bonus_days
        if bonus_sessions is not UNSET:
            field_dict["bonusSessions"] = bonus_sessions
        if advance_booking_hours is not UNSET:
            field_dict["advanceBookingHours"] = advance_booking_hours
        if max_future_bookings is not UNSET:
            field_dict["maxFutureBookings"] = max_future_bookings
        if rental_benefits is not UNSET:
            field_dict["rentalBenefits"] = rental_benefits
        if referrer_commission_percent is not UNSET:
            field_dict["referrerCommissionPercent"] = referrer_commission_percent
        if booking_early_open_days is not UNSET:
            field_dict["bookingEarlyOpenDays"] = booking_early_open_days
        if self_activation_deadline_days is not UNSET:
            field_dict["selfActivationDeadlineDays"] = self_activation_deadline_days
        if advance_booking_minutes is not UNSET:
            field_dict["advanceBookingMinutes"] = advance_booking_minutes
        if booking_close_minutes_before is not UNSET:
            field_dict["bookingCloseMinutesBefore"] = booking_close_minutes_before

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_tier_badge_dto import CardTierBadgeDto # noqa: PLC0415
        from ..models.package_rental_benefit_dto import PackageRentalBenefitDto # noqa: PLC0415
        from ..models.package_service_line_dto import PackageServiceLineDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_package_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_type = _parse_package_type(d.pop("packageType"))


        def _parse_package_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_mode = _parse_package_mode(d.pop("packageMode"))


        def _parse_package_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_unit = _parse_package_unit(d.pop("packageUnit"))


        price = d.pop("price")

        grace_days = d.pop("graceDays")

        max_members = d.pop("maxMembers")

        is_active = d.pop("isActive")

        display_order = d.pop("displayOrder")

        active_subscription_count = d.pop("activeSubscriptionCount")

        def _parse_applicable_timeslot_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_timeslot_ids_type_0 = []
                _applicable_timeslot_ids_type_0 = data
                for applicable_timeslot_ids_type_0_item_data in (_applicable_timeslot_ids_type_0):
                    applicable_timeslot_ids_type_0_item = UUID(applicable_timeslot_ids_type_0_item_data)



                    applicable_timeslot_ids_type_0.append(applicable_timeslot_ids_type_0_item)

                return applicable_timeslot_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        applicable_timeslot_ids = _parse_applicable_timeslot_ids(d.pop("applicableTimeslotIds"))


        def _parse_applicable_branch_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_branch_ids_type_0 = []
                _applicable_branch_ids_type_0 = data
                for applicable_branch_ids_type_0_item_data in (_applicable_branch_ids_type_0):
                    applicable_branch_ids_type_0_item = UUID(applicable_branch_ids_type_0_item_data)



                    applicable_branch_ids_type_0.append(applicable_branch_ids_type_0_item)

                return applicable_branch_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        applicable_branch_ids = _parse_applicable_branch_ids(d.pop("applicableBranchIds"))


        def _parse_applicable_days_of_week(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_days_of_week_type_0 = cast(list[str], data)

                return applicable_days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        applicable_days_of_week = _parse_applicable_days_of_week(d.pop("applicableDaysOfWeek"))


        def _parse_applicable_zone_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_zone_ids_type_0 = []
                _applicable_zone_ids_type_0 = data
                for applicable_zone_ids_type_0_item_data in (_applicable_zone_ids_type_0):
                    applicable_zone_ids_type_0_item = UUID(applicable_zone_ids_type_0_item_data)



                    applicable_zone_ids_type_0.append(applicable_zone_ids_type_0_item)

                return applicable_zone_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        applicable_zone_ids = _parse_applicable_zone_ids(d.pop("applicableZoneIds"))


        can_freeze = d.pop("canFreeze")

        can_transfer = d.pop("canTransfer")

        can_transfer_branch = d.pop("canTransferBranch")

        def _parse_branch_scope(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        branch_scope = _parse_branch_scope(d.pop("branchScope"))


        vat_enabled = d.pop("vatEnabled")

        vat_included = d.pop("vatIncluded")

        show_on_consumer_app = d.pop("showOnConsumerApp")

        auto_payment_enabled = d.pop("autoPaymentEnabled")

        auto_payment_lead_days = d.pop("autoPaymentLeadDays")

        counter_payment_only = d.pop("counterPaymentOnly")

        max_scheduled_activation_days = d.pop("maxScheduledActivationDays")

        booking_ignore_close_hours = d.pop("bookingIgnoreCloseHours")

        member_self_activation_enabled = d.pop("memberSelfActivationEnabled")

        round_duration_to_months = d.pop("roundDurationToMonths")

        def _parse_duration_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_days = _parse_duration_days(d.pop("durationDays", UNSET))


        def _parse_duration_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_months = _parse_duration_months(d.pop("durationMonths", UNSET))


        def _parse_session_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_count = _parse_session_count(d.pop("sessionCount", UNSET))


        def _parse_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))


        def _parse_max_freeze_times(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_freeze_times = _parse_max_freeze_times(d.pop("maxFreezeTimes", UNSET))


        def _parse_max_freeze_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_freeze_days = _parse_max_freeze_days(d.pop("maxFreezeDays", UNSET))


        def _parse_days_per_session(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_per_session = _parse_days_per_session(d.pop("daysPerSession", UNSET))


        def _parse_benefits(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        benefits = _parse_benefits(d.pop("benefits", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_sale_commission_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sale_commission_rate = _parse_sale_commission_rate(d.pop("saleCommissionRate", UNSET))


        def _parse_sale_commission_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sale_commission_type = _parse_sale_commission_type(d.pop("saleCommissionType", UNSET))


        def _parse_sale_commission_threshold_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sale_commission_threshold_percent = _parse_sale_commission_threshold_percent(d.pop("saleCommissionThresholdPercent", UNSET))


        def _parse_pt_commission_per_session(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pt_commission_per_session = _parse_pt_commission_per_session(d.pop("ptCommissionPerSession", UNSET))


        def _parse_pt_commission_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_commission_type = _parse_pt_commission_type(d.pop("ptCommissionType", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_max_transfer_times(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_transfer_times = _parse_max_transfer_times(d.pop("maxTransferTimes", UNSET))


        def _parse_contract_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_template_id_type_0 = UUID(data)



                return contract_template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contract_template_id = _parse_contract_template_id(d.pop("contractTemplateId", UNSET))


        def _parse_services(data: object) -> list[PackageServiceLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in (_services_type_0):
                    services_type_0_item = PackageServiceLineDto.from_dict(services_type_0_item_data)



                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PackageServiceLineDto] | None | Unset, data)

        services = _parse_services(d.pop("services", UNSET))


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_transformation_program_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transformation_program_id_type_0 = UUID(data)



                return transformation_program_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        transformation_program_id = _parse_transformation_program_id(d.pop("transformationProgramId", UNSET))


        def _parse_card_tier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                card_tier_id_type_0 = UUID(data)



                return card_tier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        card_tier_id = _parse_card_tier_id(d.pop("cardTierId", UNSET))


        _card_tier = d.pop("cardTier", UNSET)
        card_tier: CardTierBadgeDto | Unset
        if isinstance(_card_tier,  Unset):
            card_tier = UNSET
        else:
            card_tier = CardTierBadgeDto.from_dict(_card_tier)




        def _parse_bonus_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_months = _parse_bonus_months(d.pop("bonusMonths", UNSET))


        def _parse_bonus_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_days = _parse_bonus_days(d.pop("bonusDays", UNSET))


        def _parse_bonus_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_sessions = _parse_bonus_sessions(d.pop("bonusSessions", UNSET))


        def _parse_advance_booking_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        advance_booking_hours = _parse_advance_booking_hours(d.pop("advanceBookingHours", UNSET))


        def _parse_max_future_bookings(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_future_bookings = _parse_max_future_bookings(d.pop("maxFutureBookings", UNSET))


        def _parse_rental_benefits(data: object) -> list[PackageRentalBenefitDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rental_benefits_type_0 = []
                _rental_benefits_type_0 = data
                for rental_benefits_type_0_item_data in (_rental_benefits_type_0):
                    rental_benefits_type_0_item = PackageRentalBenefitDto.from_dict(rental_benefits_type_0_item_data)



                    rental_benefits_type_0.append(rental_benefits_type_0_item)

                return rental_benefits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PackageRentalBenefitDto] | None | Unset, data)

        rental_benefits = _parse_rental_benefits(d.pop("rentalBenefits", UNSET))


        def _parse_referrer_commission_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        referrer_commission_percent = _parse_referrer_commission_percent(d.pop("referrerCommissionPercent", UNSET))


        def _parse_booking_early_open_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_early_open_days = _parse_booking_early_open_days(d.pop("bookingEarlyOpenDays", UNSET))


        def _parse_self_activation_deadline_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        self_activation_deadline_days = _parse_self_activation_deadline_days(d.pop("selfActivationDeadlineDays", UNSET))


        def _parse_advance_booking_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        advance_booking_minutes = _parse_advance_booking_minutes(d.pop("advanceBookingMinutes", UNSET))


        def _parse_booking_close_minutes_before(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_close_minutes_before = _parse_booking_close_minutes_before(d.pop("bookingCloseMinutesBefore", UNSET))


        package_summary_dto = cls(
            id=id,
            name=name,
            package_type=package_type,
            package_mode=package_mode,
            package_unit=package_unit,
            price=price,
            grace_days=grace_days,
            max_members=max_members,
            is_active=is_active,
            display_order=display_order,
            active_subscription_count=active_subscription_count,
            applicable_timeslot_ids=applicable_timeslot_ids,
            applicable_branch_ids=applicable_branch_ids,
            applicable_days_of_week=applicable_days_of_week,
            applicable_zone_ids=applicable_zone_ids,
            can_freeze=can_freeze,
            can_transfer=can_transfer,
            can_transfer_branch=can_transfer_branch,
            branch_scope=branch_scope,
            vat_enabled=vat_enabled,
            vat_included=vat_included,
            show_on_consumer_app=show_on_consumer_app,
            auto_payment_enabled=auto_payment_enabled,
            auto_payment_lead_days=auto_payment_lead_days,
            counter_payment_only=counter_payment_only,
            max_scheduled_activation_days=max_scheduled_activation_days,
            booking_ignore_close_hours=booking_ignore_close_hours,
            member_self_activation_enabled=member_self_activation_enabled,
            round_duration_to_months=round_duration_to_months,
            duration_days=duration_days,
            duration_months=duration_months,
            session_count=session_count,
            unit_price=unit_price,
            max_freeze_times=max_freeze_times,
            max_freeze_days=max_freeze_days,
            days_per_session=days_per_session,
            benefits=benefits,
            description=description,
            sale_commission_rate=sale_commission_rate,
            sale_commission_type=sale_commission_type,
            sale_commission_threshold_percent=sale_commission_threshold_percent,
            pt_commission_per_session=pt_commission_per_session,
            pt_commission_type=pt_commission_type,
            created_at=created_at,
            updated_at=updated_at,
            max_transfer_times=max_transfer_times,
            contract_template_id=contract_template_id,
            services=services,
            vat_percent=vat_percent,
            transformation_program_id=transformation_program_id,
            card_tier_id=card_tier_id,
            card_tier=card_tier,
            bonus_months=bonus_months,
            bonus_days=bonus_days,
            bonus_sessions=bonus_sessions,
            advance_booking_hours=advance_booking_hours,
            max_future_bookings=max_future_bookings,
            rental_benefits=rental_benefits,
            referrer_commission_percent=referrer_commission_percent,
            booking_early_open_days=booking_early_open_days,
            self_activation_deadline_days=self_activation_deadline_days,
            advance_booking_minutes=advance_booking_minutes,
            booking_close_minutes_before=booking_close_minutes_before,
        )

        return package_summary_dto

