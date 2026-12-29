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
  from ..models.auto_renew_dto import AutoRenewDto
  from ..models.contract_category_dto import ContractCategoryDto
  from ..models.contract_esign_summary_dto import ContractEsignSummaryDto
  from ..models.contract_source_voucher_dto import ContractSourceVoucherDto
  from ..models.contract_staff_share_dto import ContractStaffShareDto
  from ..models.freeze_record_dto import FreezeRecordDto
  from ..models.invoice_info import InvoiceInfo
  from ..models.subscription_service_line_dto import SubscriptionServiceLineDto





T = TypeVar("T", bound="ContractsContractDetailDto")



@_attrs_define
class ContractsContractDetailDto:
    

    id: UUID
    """ Id bản ghi """
    branch_id: UUID
    """ Id chi nhánh """
    contract_code: None | str
    """ Mã hợp đồng """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    member_code: None | str
    """ Mã hội viên """
    member_name: None | str
    """ Tên hội viên """
    package_name: None | str
    """ Tên gói """
    package_type: None | str
    """ Loại gói: `STANDARD` tập thường, `PT` huấn luyện viên, `CLASS` lớp """
    package_price: float
    """ Giá gói, VND """
    status: None | str
    """ Trạng thái """
    sessions_used: int
    """ Số buổi đã dùng """
    price_paid: float
    """ Số tiền đã trả, VND """
    discount_amount: float
    """ Tiền giảm giá, VND """
    freezes_used: int
    """ Số lần bảo lưu đã dùng """
    freeze_days_used: int
    """ Số ngày bảo lưu đã dùng """
    total_paid: float
    """ Tổng đã trả, VND """
    debt_remaining: float
    """ Nợ còn lại, VND """
    grace_days: int
    """ Số ngày gia hạn thêm """
    bonus_days: int
    """ Số ngày tặng """
    bonus_sessions: int
    """ Số buổi tặng """
    vat_included: bool
    """ Giá đã gồm thuế GTGT """
    vat_amount: float
    """ Tiền thuế GTGT, VND """
    total_with_vat: float
    """ Tổng gồm thuế, VND """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    freeze_records: list[FreezeRecordDto] | None
    """ Các lần bảo lưu """
    total_discount_amount: float
    """ Tổng giảm giá, VND """
    carried_value_amount: float
    """ Giá trị chuyển từ hợp đồng cũ, VND """
    pure_discount_amount: float
    """ Tiền giảm giá, không gồm hàng tặng, VND """
    carried_debt: float
    """ Nợ chuyển từ hợp đồng cũ, VND """
    extension_value: float
    """ Mức gia hạn thêm """
    consumed_freeze_days: int
    """ Số ngày bảo lưu đã dùng """
    freeze_days_elapsed: int
    """ Số ngày bảo lưu đã trôi qua """
    duration_days: int
    """ Thời hạn, ngày """
    is_signed: bool
    """ Đã ký """
    is_continuation_linked: bool
    """ Có nối với hợp đồng khác """
    max_members: int
    """ Số thành viên tối đa """
    is_group: bool
    """ Là nhóm chat """
    bonus_months: int
    """ Số tháng tặng """
    checkin_count: int
    """ Số lượt vào """
    is_branch_transfer: bool
    """ Là hợp đồng chuyển chi nhánh """
    is_branch_transfer_target: bool
    """ Là hợp đồng nhận khi chuyển chi nhánh """
    is_session_exhausted: bool
    """ Đã hết buổi """
    approval_status: None | str
    """ Trạng thái duyệt """
    initial_used_sessions: int
    """ Số buổi đã dùng trước khi nhập """
    has_member_signature: bool
    """ Hội viên đã ký """
    has_gym_signature: bool
    """ Phòng tập đã ký """
    invoice_info_locked: bool
    """ Thông tin hoá đơn đã khoá """
    debt_written_off: float
    """ Nợ đã xoá, VND """
    member_self_activation_enabled: bool
    """ Hội viên tự kích hoạt được """
    sign_method: None | str
    """ Cách ký """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    package_mode_snapshot: None | str | Unset = UNSET
    """ Hình thức gói lúc ký """
    package_unit_snapshot: None | str | Unset = UNSET
    """ Đơn vị gói lúc ký """
    unit_price_snapshot: float | None | Unset = UNSET
    """ Đơn giá lúc ký, VND """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    scheduled_start_date: datetime.date | None | Unset = UNSET
    """ Ngày hẹn bắt đầu """
    sale_staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên bán """
    sale_staff_name: None | str | Unset = UNSET
    """ Tên nhân viên bán """
    sessions_total: int | None | Unset = UNSET
    """ Tổng số buổi """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    contract_terms: None | str | Unset = UNSET
    """ Điều khoản hợp đồng """
    activated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kích hoạt """
    expired_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hết hạn """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    cancelled_by: None | Unset | UUID = UNSET
    """ Id người huỷ """
    paid_until_date: datetime.date | None | Unset = UNSET
    """ Đã trả tiền đến ngày """
    contract_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    payment_collected_date: datetime.date | None | Unset = UNSET
    """ Ngày thu tiền """
    payment_url: None | str | Unset = UNSET
    """ Đường dẫn thanh toán """
    qr_code_data: None | str | Unset = UNSET
    """ Nội dung mã QR """
    payment_intent_id: None | Unset | UUID = UNSET
    """ Id yêu cầu thanh toán """
    discount_percent: float | None | Unset = UNSET
    """ Phần trăm giảm giá """
    carried_from_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng cũ chuyển sang """
    initial_unit_price: float | None | Unset = UNSET
    """ Đơn giá ban đầu, VND """
    activation_status: None | str | Unset = UNSET
    """ Tình trạng kích hoạt hợp đồng, ví dụ `NOT_ACTIVATED`, `NOT_STARTED` """
    category: ContractCategoryDto | Unset = UNSET
    promotion_id: None | Unset | UUID = UNSET
    """ Id chương trình khuyến mãi """
    promotion_name: None | str | Unset = UNSET
    """ Tên khuyến mãi """
    gift_package_id: None | Unset | UUID = UNSET
    """ Id gói tặng """
    gift_package_name: None | str | Unset = UNSET
    """ Tên gói tặng """
    gift_package_type: None | str | Unset = UNSET
    """ Loại gói tặng """
    gift_package_duration_months: int | None | Unset = UNSET
    """ Thời hạn gói tặng, tháng """
    gift_package_session_count: int | None | Unset = UNSET
    """ Số buổi của gói tặng """
    duration_months_snapshot: int | None | Unset = UNSET
    """ Thời hạn lúc ký, tháng """
    session_count_snapshot: int | None | Unset = UNSET
    """ Số buổi lúc ký """
    registration_date: datetime.date | None | Unset = UNSET
    """ Ngày đăng ký """
    continued_from_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng được nối tiếp """
    continued_from_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng được nối tiếp """
    continuation_expected_start_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến bắt đầu hợp đồng nối tiếp """
    next_continuation_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng nối tiếp """
    next_continuation_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng nối tiếp """
    next_continuation_status: None | str | Unset = UNSET
    """ Trạng thái hợp đồng nối tiếp """
    member_avatar_url: None | str | Unset = UNSET
    """ Ảnh hội viên """
    member_phone: None | str | Unset = UNSET
    """ Số điện thoại hội viên """
    member_date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh hội viên """
    pt_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """
    pt_staff_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    service_lines: list[SubscriptionServiceLineDto] | None | Unset = UNSET
    """ Các dòng dịch vụ """
    sale_staff_list: list[ContractStaffShareDto] | None | Unset = UNSET
    """ Các nhân viên bán """
    pt_staff_list: list[ContractStaffShareDto] | None | Unset = UNSET
    """ Các huấn luyện viên """
    sale_staff_code: None | str | Unset = UNSET
    """ Mã nhân viên bán """
    pt_staff_code: None | str | Unset = UNSET
    """ Mã huấn luyện viên """
    service_value: float | None | Unset = UNSET
    """ Giá trị dịch vụ, VND """
    allocation_base_snapshot: float | None | Unset = UNSET
    package_id: None | Unset | UUID = UNSET
    """ Id gói """
    member_signed_at: datetime.datetime | None | Unset = UNSET
    """ Hội viên ký lúc """
    signed_on: datetime.date | None | Unset = UNSET
    """ Ngày ký """
    signed_by_staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên ký """
    signed_note: None | str | Unset = UNSET
    """ Ghi chú khi ký """
    payment_notes: None | str | Unset = UNSET
    """ Ghi chú thanh toán """
    upgraded_from_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng trước khi nâng gói """
    superseded_by_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng thay thế """
    superseded_by_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng thay thế """
    invoice_info: InvoiceInfo | Unset = UNSET
    invoice_info_source: None | str | Unset = UNSET
    """ Thông tin hoá đơn lấy từ đâu """
    invoice_info_updated_at: datetime.datetime | None | Unset = UNSET
    """ Cập nhật thông tin hoá đơn lúc """
    auto_renew: AutoRenewDto | Unset = UNSET
    member_foreign_phone: None | str | Unset = UNSET
    """ Số điện thoại nước ngoài của hội viên """
    debt_write_off_reason: None | str | Unset = UNSET
    """ Lý do xoá nợ """
    debt_written_off_at: datetime.datetime | None | Unset = UNSET
    """ Xoá nợ lúc """
    source_voucher: ContractSourceVoucherDto | Unset = UNSET
    activated_via: None | str | Unset = UNSET
    """ Kích hoạt bằng cách nào """
    self_activation_deadline: datetime.date | None | Unset = UNSET
    """ Hạn hội viên tự kích hoạt """
    sign_status: None | str | Unset = UNSET
    """ Trạng thái ký """
    last_esign: ContractEsignSummaryDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.auto_renew_dto import AutoRenewDto # noqa: PLC0415
        from ..models.contract_category_dto import ContractCategoryDto # noqa: PLC0415
        from ..models.contract_esign_summary_dto import ContractEsignSummaryDto # noqa: PLC0415
        from ..models.contract_source_voucher_dto import ContractSourceVoucherDto # noqa: PLC0415
        from ..models.contract_staff_share_dto import ContractStaffShareDto # noqa: PLC0415
        from ..models.freeze_record_dto import FreezeRecordDto # noqa: PLC0415
        from ..models.invoice_info import InvoiceInfo # noqa: PLC0415
        from ..models.subscription_service_line_dto import SubscriptionServiceLineDto # noqa: PLC0415
        id = str(self.id)

        branch_id = str(self.branch_id)

        contract_code: None | str
        contract_code = self.contract_code

        gym_profile_id = str(self.gym_profile_id)

        member_code: None | str
        member_code = self.member_code

        member_name: None | str
        member_name = self.member_name

        package_name: None | str
        package_name = self.package_name

        package_type: None | str
        package_type = self.package_type

        package_price = self.package_price

        status: None | str
        status = self.status

        sessions_used = self.sessions_used

        price_paid = self.price_paid

        discount_amount = self.discount_amount

        freezes_used = self.freezes_used

        freeze_days_used = self.freeze_days_used

        total_paid = self.total_paid

        debt_remaining = self.debt_remaining

        grace_days = self.grace_days

        bonus_days = self.bonus_days

        bonus_sessions = self.bonus_sessions

        vat_included = self.vat_included

        vat_amount = self.vat_amount

        total_with_vat = self.total_with_vat

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        freeze_records: list[dict[str, Any]] | None
        if isinstance(self.freeze_records, list):
            freeze_records = []
            for freeze_records_type_0_item_data in self.freeze_records:
                freeze_records_type_0_item = freeze_records_type_0_item_data.to_dict()
                freeze_records.append(freeze_records_type_0_item)


        else:
            freeze_records = self.freeze_records

        total_discount_amount = self.total_discount_amount

        carried_value_amount = self.carried_value_amount

        pure_discount_amount = self.pure_discount_amount

        carried_debt = self.carried_debt

        extension_value = self.extension_value

        consumed_freeze_days = self.consumed_freeze_days

        freeze_days_elapsed = self.freeze_days_elapsed

        duration_days = self.duration_days

        is_signed = self.is_signed

        is_continuation_linked = self.is_continuation_linked

        max_members = self.max_members

        is_group = self.is_group

        bonus_months = self.bonus_months

        checkin_count = self.checkin_count

        is_branch_transfer = self.is_branch_transfer

        is_branch_transfer_target = self.is_branch_transfer_target

        is_session_exhausted = self.is_session_exhausted

        approval_status: None | str
        approval_status = self.approval_status

        initial_used_sessions = self.initial_used_sessions

        has_member_signature = self.has_member_signature

        has_gym_signature = self.has_gym_signature

        invoice_info_locked = self.invoice_info_locked

        debt_written_off = self.debt_written_off

        member_self_activation_enabled = self.member_self_activation_enabled

        sign_method: None | str
        sign_method = self.sign_method

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        package_mode_snapshot: None | str | Unset
        if isinstance(self.package_mode_snapshot, Unset):
            package_mode_snapshot = UNSET
        else:
            package_mode_snapshot = self.package_mode_snapshot

        package_unit_snapshot: None | str | Unset
        if isinstance(self.package_unit_snapshot, Unset):
            package_unit_snapshot = UNSET
        else:
            package_unit_snapshot = self.package_unit_snapshot

        unit_price_snapshot: float | None | Unset
        if isinstance(self.unit_price_snapshot, Unset):
            unit_price_snapshot = UNSET
        else:
            unit_price_snapshot = self.unit_price_snapshot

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

        scheduled_start_date: None | str | Unset
        if isinstance(self.scheduled_start_date, Unset):
            scheduled_start_date = UNSET
        elif isinstance(self.scheduled_start_date, datetime.date):
            scheduled_start_date = self.scheduled_start_date.isoformat()
        else:
            scheduled_start_date = self.scheduled_start_date

        sale_staff_id: None | str | Unset
        if isinstance(self.sale_staff_id, Unset):
            sale_staff_id = UNSET
        elif isinstance(self.sale_staff_id, UUID):
            sale_staff_id = str(self.sale_staff_id)
        else:
            sale_staff_id = self.sale_staff_id

        sale_staff_name: None | str | Unset
        if isinstance(self.sale_staff_name, Unset):
            sale_staff_name = UNSET
        else:
            sale_staff_name = self.sale_staff_name

        sessions_total: int | None | Unset
        if isinstance(self.sessions_total, Unset):
            sessions_total = UNSET
        else:
            sessions_total = self.sessions_total

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        contract_terms: None | str | Unset
        if isinstance(self.contract_terms, Unset):
            contract_terms = UNSET
        else:
            contract_terms = self.contract_terms

        activated_at: None | str | Unset
        if isinstance(self.activated_at, Unset):
            activated_at = UNSET
        elif isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        expired_at: None | str | Unset
        if isinstance(self.expired_at, Unset):
            expired_at = UNSET
        elif isinstance(self.expired_at, datetime.datetime):
            expired_at = self.expired_at.isoformat()
        else:
            expired_at = self.expired_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        cancelled_by: None | str | Unset
        if isinstance(self.cancelled_by, Unset):
            cancelled_by = UNSET
        elif isinstance(self.cancelled_by, UUID):
            cancelled_by = str(self.cancelled_by)
        else:
            cancelled_by = self.cancelled_by

        paid_until_date: None | str | Unset
        if isinstance(self.paid_until_date, Unset):
            paid_until_date = UNSET
        elif isinstance(self.paid_until_date, datetime.date):
            paid_until_date = self.paid_until_date.isoformat()
        else:
            paid_until_date = self.paid_until_date

        contract_date: None | str | Unset
        if isinstance(self.contract_date, Unset):
            contract_date = UNSET
        elif isinstance(self.contract_date, datetime.date):
            contract_date = self.contract_date.isoformat()
        else:
            contract_date = self.contract_date

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        payment_collected_date: None | str | Unset
        if isinstance(self.payment_collected_date, Unset):
            payment_collected_date = UNSET
        elif isinstance(self.payment_collected_date, datetime.date):
            payment_collected_date = self.payment_collected_date.isoformat()
        else:
            payment_collected_date = self.payment_collected_date

        payment_url: None | str | Unset
        if isinstance(self.payment_url, Unset):
            payment_url = UNSET
        else:
            payment_url = self.payment_url

        qr_code_data: None | str | Unset
        if isinstance(self.qr_code_data, Unset):
            qr_code_data = UNSET
        else:
            qr_code_data = self.qr_code_data

        payment_intent_id: None | str | Unset
        if isinstance(self.payment_intent_id, Unset):
            payment_intent_id = UNSET
        elif isinstance(self.payment_intent_id, UUID):
            payment_intent_id = str(self.payment_intent_id)
        else:
            payment_intent_id = self.payment_intent_id

        discount_percent: float | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        carried_from_contract_code: None | str | Unset
        if isinstance(self.carried_from_contract_code, Unset):
            carried_from_contract_code = UNSET
        else:
            carried_from_contract_code = self.carried_from_contract_code

        initial_unit_price: float | None | Unset
        if isinstance(self.initial_unit_price, Unset):
            initial_unit_price = UNSET
        else:
            initial_unit_price = self.initial_unit_price

        activation_status: None | str | Unset
        if isinstance(self.activation_status, Unset):
            activation_status = UNSET
        else:
            activation_status = self.activation_status

        category: dict[str, Any] | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.to_dict()

        promotion_id: None | str | Unset
        if isinstance(self.promotion_id, Unset):
            promotion_id = UNSET
        elif isinstance(self.promotion_id, UUID):
            promotion_id = str(self.promotion_id)
        else:
            promotion_id = self.promotion_id

        promotion_name: None | str | Unset
        if isinstance(self.promotion_name, Unset):
            promotion_name = UNSET
        else:
            promotion_name = self.promotion_name

        gift_package_id: None | str | Unset
        if isinstance(self.gift_package_id, Unset):
            gift_package_id = UNSET
        elif isinstance(self.gift_package_id, UUID):
            gift_package_id = str(self.gift_package_id)
        else:
            gift_package_id = self.gift_package_id

        gift_package_name: None | str | Unset
        if isinstance(self.gift_package_name, Unset):
            gift_package_name = UNSET
        else:
            gift_package_name = self.gift_package_name

        gift_package_type: None | str | Unset
        if isinstance(self.gift_package_type, Unset):
            gift_package_type = UNSET
        else:
            gift_package_type = self.gift_package_type

        gift_package_duration_months: int | None | Unset
        if isinstance(self.gift_package_duration_months, Unset):
            gift_package_duration_months = UNSET
        else:
            gift_package_duration_months = self.gift_package_duration_months

        gift_package_session_count: int | None | Unset
        if isinstance(self.gift_package_session_count, Unset):
            gift_package_session_count = UNSET
        else:
            gift_package_session_count = self.gift_package_session_count

        duration_months_snapshot: int | None | Unset
        if isinstance(self.duration_months_snapshot, Unset):
            duration_months_snapshot = UNSET
        else:
            duration_months_snapshot = self.duration_months_snapshot

        session_count_snapshot: int | None | Unset
        if isinstance(self.session_count_snapshot, Unset):
            session_count_snapshot = UNSET
        else:
            session_count_snapshot = self.session_count_snapshot

        registration_date: None | str | Unset
        if isinstance(self.registration_date, Unset):
            registration_date = UNSET
        elif isinstance(self.registration_date, datetime.date):
            registration_date = self.registration_date.isoformat()
        else:
            registration_date = self.registration_date

        continued_from_contract_id: None | str | Unset
        if isinstance(self.continued_from_contract_id, Unset):
            continued_from_contract_id = UNSET
        elif isinstance(self.continued_from_contract_id, UUID):
            continued_from_contract_id = str(self.continued_from_contract_id)
        else:
            continued_from_contract_id = self.continued_from_contract_id

        continued_from_contract_code: None | str | Unset
        if isinstance(self.continued_from_contract_code, Unset):
            continued_from_contract_code = UNSET
        else:
            continued_from_contract_code = self.continued_from_contract_code

        continuation_expected_start_date: None | str | Unset
        if isinstance(self.continuation_expected_start_date, Unset):
            continuation_expected_start_date = UNSET
        elif isinstance(self.continuation_expected_start_date, datetime.date):
            continuation_expected_start_date = self.continuation_expected_start_date.isoformat()
        else:
            continuation_expected_start_date = self.continuation_expected_start_date

        next_continuation_contract_id: None | str | Unset
        if isinstance(self.next_continuation_contract_id, Unset):
            next_continuation_contract_id = UNSET
        elif isinstance(self.next_continuation_contract_id, UUID):
            next_continuation_contract_id = str(self.next_continuation_contract_id)
        else:
            next_continuation_contract_id = self.next_continuation_contract_id

        next_continuation_contract_code: None | str | Unset
        if isinstance(self.next_continuation_contract_code, Unset):
            next_continuation_contract_code = UNSET
        else:
            next_continuation_contract_code = self.next_continuation_contract_code

        next_continuation_status: None | str | Unset
        if isinstance(self.next_continuation_status, Unset):
            next_continuation_status = UNSET
        else:
            next_continuation_status = self.next_continuation_status

        member_avatar_url: None | str | Unset
        if isinstance(self.member_avatar_url, Unset):
            member_avatar_url = UNSET
        else:
            member_avatar_url = self.member_avatar_url

        member_phone: None | str | Unset
        if isinstance(self.member_phone, Unset):
            member_phone = UNSET
        else:
            member_phone = self.member_phone

        member_date_of_birth: None | str | Unset
        if isinstance(self.member_date_of_birth, Unset):
            member_date_of_birth = UNSET
        elif isinstance(self.member_date_of_birth, datetime.date):
            member_date_of_birth = self.member_date_of_birth.isoformat()
        else:
            member_date_of_birth = self.member_date_of_birth

        pt_id: None | str | Unset
        if isinstance(self.pt_id, Unset):
            pt_id = UNSET
        elif isinstance(self.pt_id, UUID):
            pt_id = str(self.pt_id)
        else:
            pt_id = self.pt_id

        pt_staff_name: None | str | Unset
        if isinstance(self.pt_staff_name, Unset):
            pt_staff_name = UNSET
        else:
            pt_staff_name = self.pt_staff_name

        service_lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.service_lines, Unset):
            service_lines = UNSET
        elif isinstance(self.service_lines, list):
            service_lines = []
            for service_lines_type_0_item_data in self.service_lines:
                service_lines_type_0_item = service_lines_type_0_item_data.to_dict()
                service_lines.append(service_lines_type_0_item)


        else:
            service_lines = self.service_lines

        sale_staff_list: list[dict[str, Any]] | None | Unset
        if isinstance(self.sale_staff_list, Unset):
            sale_staff_list = UNSET
        elif isinstance(self.sale_staff_list, list):
            sale_staff_list = []
            for sale_staff_list_type_0_item_data in self.sale_staff_list:
                sale_staff_list_type_0_item = sale_staff_list_type_0_item_data.to_dict()
                sale_staff_list.append(sale_staff_list_type_0_item)


        else:
            sale_staff_list = self.sale_staff_list

        pt_staff_list: list[dict[str, Any]] | None | Unset
        if isinstance(self.pt_staff_list, Unset):
            pt_staff_list = UNSET
        elif isinstance(self.pt_staff_list, list):
            pt_staff_list = []
            for pt_staff_list_type_0_item_data in self.pt_staff_list:
                pt_staff_list_type_0_item = pt_staff_list_type_0_item_data.to_dict()
                pt_staff_list.append(pt_staff_list_type_0_item)


        else:
            pt_staff_list = self.pt_staff_list

        sale_staff_code: None | str | Unset
        if isinstance(self.sale_staff_code, Unset):
            sale_staff_code = UNSET
        else:
            sale_staff_code = self.sale_staff_code

        pt_staff_code: None | str | Unset
        if isinstance(self.pt_staff_code, Unset):
            pt_staff_code = UNSET
        else:
            pt_staff_code = self.pt_staff_code

        service_value: float | None | Unset
        if isinstance(self.service_value, Unset):
            service_value = UNSET
        else:
            service_value = self.service_value

        allocation_base_snapshot: float | None | Unset
        if isinstance(self.allocation_base_snapshot, Unset):
            allocation_base_snapshot = UNSET
        else:
            allocation_base_snapshot = self.allocation_base_snapshot

        package_id: None | str | Unset
        if isinstance(self.package_id, Unset):
            package_id = UNSET
        elif isinstance(self.package_id, UUID):
            package_id = str(self.package_id)
        else:
            package_id = self.package_id

        member_signed_at: None | str | Unset
        if isinstance(self.member_signed_at, Unset):
            member_signed_at = UNSET
        elif isinstance(self.member_signed_at, datetime.datetime):
            member_signed_at = self.member_signed_at.isoformat()
        else:
            member_signed_at = self.member_signed_at

        signed_on: None | str | Unset
        if isinstance(self.signed_on, Unset):
            signed_on = UNSET
        elif isinstance(self.signed_on, datetime.date):
            signed_on = self.signed_on.isoformat()
        else:
            signed_on = self.signed_on

        signed_by_staff_id: None | str | Unset
        if isinstance(self.signed_by_staff_id, Unset):
            signed_by_staff_id = UNSET
        elif isinstance(self.signed_by_staff_id, UUID):
            signed_by_staff_id = str(self.signed_by_staff_id)
        else:
            signed_by_staff_id = self.signed_by_staff_id

        signed_note: None | str | Unset
        if isinstance(self.signed_note, Unset):
            signed_note = UNSET
        else:
            signed_note = self.signed_note

        payment_notes: None | str | Unset
        if isinstance(self.payment_notes, Unset):
            payment_notes = UNSET
        else:
            payment_notes = self.payment_notes

        upgraded_from_contract_code: None | str | Unset
        if isinstance(self.upgraded_from_contract_code, Unset):
            upgraded_from_contract_code = UNSET
        else:
            upgraded_from_contract_code = self.upgraded_from_contract_code

        superseded_by_contract_id: None | str | Unset
        if isinstance(self.superseded_by_contract_id, Unset):
            superseded_by_contract_id = UNSET
        elif isinstance(self.superseded_by_contract_id, UUID):
            superseded_by_contract_id = str(self.superseded_by_contract_id)
        else:
            superseded_by_contract_id = self.superseded_by_contract_id

        superseded_by_contract_code: None | str | Unset
        if isinstance(self.superseded_by_contract_code, Unset):
            superseded_by_contract_code = UNSET
        else:
            superseded_by_contract_code = self.superseded_by_contract_code

        invoice_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invoice_info, Unset):
            invoice_info = self.invoice_info.to_dict()

        invoice_info_source: None | str | Unset
        if isinstance(self.invoice_info_source, Unset):
            invoice_info_source = UNSET
        else:
            invoice_info_source = self.invoice_info_source

        invoice_info_updated_at: None | str | Unset
        if isinstance(self.invoice_info_updated_at, Unset):
            invoice_info_updated_at = UNSET
        elif isinstance(self.invoice_info_updated_at, datetime.datetime):
            invoice_info_updated_at = self.invoice_info_updated_at.isoformat()
        else:
            invoice_info_updated_at = self.invoice_info_updated_at

        auto_renew: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_renew, Unset):
            auto_renew = self.auto_renew.to_dict()

        member_foreign_phone: None | str | Unset
        if isinstance(self.member_foreign_phone, Unset):
            member_foreign_phone = UNSET
        else:
            member_foreign_phone = self.member_foreign_phone

        debt_write_off_reason: None | str | Unset
        if isinstance(self.debt_write_off_reason, Unset):
            debt_write_off_reason = UNSET
        else:
            debt_write_off_reason = self.debt_write_off_reason

        debt_written_off_at: None | str | Unset
        if isinstance(self.debt_written_off_at, Unset):
            debt_written_off_at = UNSET
        elif isinstance(self.debt_written_off_at, datetime.datetime):
            debt_written_off_at = self.debt_written_off_at.isoformat()
        else:
            debt_written_off_at = self.debt_written_off_at

        source_voucher: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_voucher, Unset):
            source_voucher = self.source_voucher.to_dict()

        activated_via: None | str | Unset
        if isinstance(self.activated_via, Unset):
            activated_via = UNSET
        else:
            activated_via = self.activated_via

        self_activation_deadline: None | str | Unset
        if isinstance(self.self_activation_deadline, Unset):
            self_activation_deadline = UNSET
        elif isinstance(self.self_activation_deadline, datetime.date):
            self_activation_deadline = self.self_activation_deadline.isoformat()
        else:
            self_activation_deadline = self.self_activation_deadline

        sign_status: None | str | Unset
        if isinstance(self.sign_status, Unset):
            sign_status = UNSET
        else:
            sign_status = self.sign_status

        last_esign: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_esign, Unset):
            last_esign = self.last_esign.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "branchId": branch_id,
            "contractCode": contract_code,
            "gymProfileId": gym_profile_id,
            "memberCode": member_code,
            "memberName": member_name,
            "packageName": package_name,
            "packageType": package_type,
            "packagePrice": package_price,
            "status": status,
            "sessionsUsed": sessions_used,
            "pricePaid": price_paid,
            "discountAmount": discount_amount,
            "freezesUsed": freezes_used,
            "freezeDaysUsed": freeze_days_used,
            "totalPaid": total_paid,
            "debtRemaining": debt_remaining,
            "graceDays": grace_days,
            "bonusDays": bonus_days,
            "bonusSessions": bonus_sessions,
            "vatIncluded": vat_included,
            "vatAmount": vat_amount,
            "totalWithVat": total_with_vat,
            "createdAt": created_at,
            "updatedAt": updated_at,
            "freezeRecords": freeze_records,
            "totalDiscountAmount": total_discount_amount,
            "carriedValueAmount": carried_value_amount,
            "pureDiscountAmount": pure_discount_amount,
            "carriedDebt": carried_debt,
            "extensionValue": extension_value,
            "consumedFreezeDays": consumed_freeze_days,
            "freezeDaysElapsed": freeze_days_elapsed,
            "durationDays": duration_days,
            "isSigned": is_signed,
            "isContinuationLinked": is_continuation_linked,
            "maxMembers": max_members,
            "isGroup": is_group,
            "bonusMonths": bonus_months,
            "checkinCount": checkin_count,
            "isBranchTransfer": is_branch_transfer,
            "isBranchTransferTarget": is_branch_transfer_target,
            "isSessionExhausted": is_session_exhausted,
            "approvalStatus": approval_status,
            "initialUsedSessions": initial_used_sessions,
            "hasMemberSignature": has_member_signature,
            "hasGymSignature": has_gym_signature,
            "invoiceInfoLocked": invoice_info_locked,
            "debtWrittenOff": debt_written_off,
            "memberSelfActivationEnabled": member_self_activation_enabled,
            "signMethod": sign_method,
        })
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if package_mode_snapshot is not UNSET:
            field_dict["packageModeSnapshot"] = package_mode_snapshot
        if package_unit_snapshot is not UNSET:
            field_dict["packageUnitSnapshot"] = package_unit_snapshot
        if unit_price_snapshot is not UNSET:
            field_dict["unitPriceSnapshot"] = unit_price_snapshot
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if scheduled_start_date is not UNSET:
            field_dict["scheduledStartDate"] = scheduled_start_date
        if sale_staff_id is not UNSET:
            field_dict["saleStaffId"] = sale_staff_id
        if sale_staff_name is not UNSET:
            field_dict["saleStaffName"] = sale_staff_name
        if sessions_total is not UNSET:
            field_dict["sessionsTotal"] = sessions_total
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if contract_terms is not UNSET:
            field_dict["contractTerms"] = contract_terms
        if activated_at is not UNSET:
            field_dict["activatedAt"] = activated_at
        if expired_at is not UNSET:
            field_dict["expiredAt"] = expired_at
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if cancelled_by is not UNSET:
            field_dict["cancelledBy"] = cancelled_by
        if paid_until_date is not UNSET:
            field_dict["paidUntilDate"] = paid_until_date
        if contract_date is not UNSET:
            field_dict["contractDate"] = contract_date
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if payment_collected_date is not UNSET:
            field_dict["paymentCollectedDate"] = payment_collected_date
        if payment_url is not UNSET:
            field_dict["paymentUrl"] = payment_url
        if qr_code_data is not UNSET:
            field_dict["qrCodeData"] = qr_code_data
        if payment_intent_id is not UNSET:
            field_dict["paymentIntentId"] = payment_intent_id
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if carried_from_contract_code is not UNSET:
            field_dict["carriedFromContractCode"] = carried_from_contract_code
        if initial_unit_price is not UNSET:
            field_dict["initialUnitPrice"] = initial_unit_price
        if activation_status is not UNSET:
            field_dict["activationStatus"] = activation_status
        if category is not UNSET:
            field_dict["category"] = category
        if promotion_id is not UNSET:
            field_dict["promotionId"] = promotion_id
        if promotion_name is not UNSET:
            field_dict["promotionName"] = promotion_name
        if gift_package_id is not UNSET:
            field_dict["giftPackageId"] = gift_package_id
        if gift_package_name is not UNSET:
            field_dict["giftPackageName"] = gift_package_name
        if gift_package_type is not UNSET:
            field_dict["giftPackageType"] = gift_package_type
        if gift_package_duration_months is not UNSET:
            field_dict["giftPackageDurationMonths"] = gift_package_duration_months
        if gift_package_session_count is not UNSET:
            field_dict["giftPackageSessionCount"] = gift_package_session_count
        if duration_months_snapshot is not UNSET:
            field_dict["durationMonthsSnapshot"] = duration_months_snapshot
        if session_count_snapshot is not UNSET:
            field_dict["sessionCountSnapshot"] = session_count_snapshot
        if registration_date is not UNSET:
            field_dict["registrationDate"] = registration_date
        if continued_from_contract_id is not UNSET:
            field_dict["continuedFromContractId"] = continued_from_contract_id
        if continued_from_contract_code is not UNSET:
            field_dict["continuedFromContractCode"] = continued_from_contract_code
        if continuation_expected_start_date is not UNSET:
            field_dict["continuationExpectedStartDate"] = continuation_expected_start_date
        if next_continuation_contract_id is not UNSET:
            field_dict["nextContinuationContractId"] = next_continuation_contract_id
        if next_continuation_contract_code is not UNSET:
            field_dict["nextContinuationContractCode"] = next_continuation_contract_code
        if next_continuation_status is not UNSET:
            field_dict["nextContinuationStatus"] = next_continuation_status
        if member_avatar_url is not UNSET:
            field_dict["memberAvatarUrl"] = member_avatar_url
        if member_phone is not UNSET:
            field_dict["memberPhone"] = member_phone
        if member_date_of_birth is not UNSET:
            field_dict["memberDateOfBirth"] = member_date_of_birth
        if pt_id is not UNSET:
            field_dict["ptId"] = pt_id
        if pt_staff_name is not UNSET:
            field_dict["ptStaffName"] = pt_staff_name
        if service_lines is not UNSET:
            field_dict["serviceLines"] = service_lines
        if sale_staff_list is not UNSET:
            field_dict["saleStaffList"] = sale_staff_list
        if pt_staff_list is not UNSET:
            field_dict["ptStaffList"] = pt_staff_list
        if sale_staff_code is not UNSET:
            field_dict["saleStaffCode"] = sale_staff_code
        if pt_staff_code is not UNSET:
            field_dict["ptStaffCode"] = pt_staff_code
        if service_value is not UNSET:
            field_dict["serviceValue"] = service_value
        if allocation_base_snapshot is not UNSET:
            field_dict["allocationBaseSnapshot"] = allocation_base_snapshot
        if package_id is not UNSET:
            field_dict["packageId"] = package_id
        if member_signed_at is not UNSET:
            field_dict["memberSignedAt"] = member_signed_at
        if signed_on is not UNSET:
            field_dict["signedOn"] = signed_on
        if signed_by_staff_id is not UNSET:
            field_dict["signedByStaffId"] = signed_by_staff_id
        if signed_note is not UNSET:
            field_dict["signedNote"] = signed_note
        if payment_notes is not UNSET:
            field_dict["paymentNotes"] = payment_notes
        if upgraded_from_contract_code is not UNSET:
            field_dict["upgradedFromContractCode"] = upgraded_from_contract_code
        if superseded_by_contract_id is not UNSET:
            field_dict["supersededByContractId"] = superseded_by_contract_id
        if superseded_by_contract_code is not UNSET:
            field_dict["supersededByContractCode"] = superseded_by_contract_code
        if invoice_info is not UNSET:
            field_dict["invoiceInfo"] = invoice_info
        if invoice_info_source is not UNSET:
            field_dict["invoiceInfoSource"] = invoice_info_source
        if invoice_info_updated_at is not UNSET:
            field_dict["invoiceInfoUpdatedAt"] = invoice_info_updated_at
        if auto_renew is not UNSET:
            field_dict["autoRenew"] = auto_renew
        if member_foreign_phone is not UNSET:
            field_dict["memberForeignPhone"] = member_foreign_phone
        if debt_write_off_reason is not UNSET:
            field_dict["debtWriteOffReason"] = debt_write_off_reason
        if debt_written_off_at is not UNSET:
            field_dict["debtWrittenOffAt"] = debt_written_off_at
        if source_voucher is not UNSET:
            field_dict["sourceVoucher"] = source_voucher
        if activated_via is not UNSET:
            field_dict["activatedVia"] = activated_via
        if self_activation_deadline is not UNSET:
            field_dict["selfActivationDeadline"] = self_activation_deadline
        if sign_status is not UNSET:
            field_dict["signStatus"] = sign_status
        if last_esign is not UNSET:
            field_dict["lastEsign"] = last_esign

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_renew_dto import AutoRenewDto # noqa: PLC0415
        from ..models.contract_category_dto import ContractCategoryDto # noqa: PLC0415
        from ..models.contract_esign_summary_dto import ContractEsignSummaryDto # noqa: PLC0415
        from ..models.contract_source_voucher_dto import ContractSourceVoucherDto # noqa: PLC0415
        from ..models.contract_staff_share_dto import ContractStaffShareDto # noqa: PLC0415
        from ..models.freeze_record_dto import FreezeRecordDto # noqa: PLC0415
        from ..models.invoice_info import InvoiceInfo # noqa: PLC0415
        from ..models.subscription_service_line_dto import SubscriptionServiceLineDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        branch_id = UUID(d.pop("branchId"))




        def _parse_contract_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_code = _parse_contract_code(d.pop("contractCode"))


        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_member_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_code = _parse_member_code(d.pop("memberCode"))


        def _parse_member_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_name = _parse_member_name(d.pop("memberName"))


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


        package_price = d.pop("packagePrice")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        sessions_used = d.pop("sessionsUsed")

        price_paid = d.pop("pricePaid")

        discount_amount = d.pop("discountAmount")

        freezes_used = d.pop("freezesUsed")

        freeze_days_used = d.pop("freezeDaysUsed")

        total_paid = d.pop("totalPaid")

        debt_remaining = d.pop("debtRemaining")

        grace_days = d.pop("graceDays")

        bonus_days = d.pop("bonusDays")

        bonus_sessions = d.pop("bonusSessions")

        vat_included = d.pop("vatIncluded")

        vat_amount = d.pop("vatAmount")

        total_with_vat = d.pop("totalWithVat")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        def _parse_freeze_records(data: object) -> list[FreezeRecordDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                freeze_records_type_0 = []
                _freeze_records_type_0 = data
                for freeze_records_type_0_item_data in (_freeze_records_type_0):
                    freeze_records_type_0_item = FreezeRecordDto.from_dict(freeze_records_type_0_item_data)



                    freeze_records_type_0.append(freeze_records_type_0_item)

                return freeze_records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FreezeRecordDto] | None, data)

        freeze_records = _parse_freeze_records(d.pop("freezeRecords"))


        total_discount_amount = d.pop("totalDiscountAmount")

        carried_value_amount = d.pop("carriedValueAmount")

        pure_discount_amount = d.pop("pureDiscountAmount")

        carried_debt = d.pop("carriedDebt")

        extension_value = d.pop("extensionValue")

        consumed_freeze_days = d.pop("consumedFreezeDays")

        freeze_days_elapsed = d.pop("freezeDaysElapsed")

        duration_days = d.pop("durationDays")

        is_signed = d.pop("isSigned")

        is_continuation_linked = d.pop("isContinuationLinked")

        max_members = d.pop("maxMembers")

        is_group = d.pop("isGroup")

        bonus_months = d.pop("bonusMonths")

        checkin_count = d.pop("checkinCount")

        is_branch_transfer = d.pop("isBranchTransfer")

        is_branch_transfer_target = d.pop("isBranchTransferTarget")

        is_session_exhausted = d.pop("isSessionExhausted")

        def _parse_approval_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))


        initial_used_sessions = d.pop("initialUsedSessions")

        has_member_signature = d.pop("hasMemberSignature")

        has_gym_signature = d.pop("hasGymSignature")

        invoice_info_locked = d.pop("invoiceInfoLocked")

        debt_written_off = d.pop("debtWrittenOff")

        member_self_activation_enabled = d.pop("memberSelfActivationEnabled")

        def _parse_sign_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sign_method = _parse_sign_method(d.pop("signMethod"))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_package_mode_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_mode_snapshot = _parse_package_mode_snapshot(d.pop("packageModeSnapshot", UNSET))


        def _parse_package_unit_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_unit_snapshot = _parse_package_unit_snapshot(d.pop("packageUnitSnapshot", UNSET))


        def _parse_unit_price_snapshot(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price_snapshot = _parse_unit_price_snapshot(d.pop("unitPriceSnapshot", UNSET))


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


        def _parse_scheduled_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_start_date_type_0 = datetime.date.fromisoformat(data)



                return scheduled_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        scheduled_start_date = _parse_scheduled_start_date(d.pop("scheduledStartDate", UNSET))


        def _parse_sale_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sale_staff_id_type_0 = UUID(data)



                return sale_staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sale_staff_id = _parse_sale_staff_id(d.pop("saleStaffId", UNSET))


        def _parse_sale_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sale_staff_name = _parse_sale_staff_name(d.pop("saleStaffName", UNSET))


        def _parse_sessions_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sessions_total = _parse_sessions_total(d.pop("sessionsTotal", UNSET))


        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_contract_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_terms = _parse_contract_terms(d.pop("contractTerms", UNSET))


        def _parse_activated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activated_at_type_0 = datetime.datetime.fromisoformat(data)



                return activated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        activated_at = _parse_activated_at(d.pop("activatedAt", UNSET))


        def _parse_expired_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expired_at_type_0 = datetime.datetime.fromisoformat(data)



                return expired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expired_at = _parse_expired_at(d.pop("expiredAt", UNSET))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        def _parse_cancelled_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_by_type_0 = UUID(data)



                return cancelled_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cancelled_by = _parse_cancelled_by(d.pop("cancelledBy", UNSET))


        def _parse_paid_until_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_until_date_type_0 = datetime.date.fromisoformat(data)



                return paid_until_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        paid_until_date = _parse_paid_until_date(d.pop("paidUntilDate", UNSET))


        def _parse_contract_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_date_type_0 = datetime.date.fromisoformat(data)



                return contract_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_date = _parse_contract_date(d.pop("contractDate", UNSET))


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_payment_collected_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_collected_date_type_0 = datetime.date.fromisoformat(data)



                return payment_collected_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        payment_collected_date = _parse_payment_collected_date(d.pop("paymentCollectedDate", UNSET))


        def _parse_payment_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_url = _parse_payment_url(d.pop("paymentUrl", UNSET))


        def _parse_qr_code_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qr_code_data = _parse_qr_code_data(d.pop("qrCodeData", UNSET))


        def _parse_payment_intent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_intent_id_type_0 = UUID(data)



                return payment_intent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        payment_intent_id = _parse_payment_intent_id(d.pop("paymentIntentId", UNSET))


        def _parse_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))


        def _parse_carried_from_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carried_from_contract_code = _parse_carried_from_contract_code(d.pop("carriedFromContractCode", UNSET))


        def _parse_initial_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        initial_unit_price = _parse_initial_unit_price(d.pop("initialUnitPrice", UNSET))


        def _parse_activation_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activation_status = _parse_activation_status(d.pop("activationStatus", UNSET))


        _category = d.pop("category", UNSET)
        category: ContractCategoryDto | Unset
        if isinstance(_category,  Unset):
            category = UNSET
        else:
            category = ContractCategoryDto.from_dict(_category)




        def _parse_promotion_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                promotion_id_type_0 = UUID(data)



                return promotion_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        promotion_id = _parse_promotion_id(d.pop("promotionId", UNSET))


        def _parse_promotion_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_name = _parse_promotion_name(d.pop("promotionName", UNSET))


        def _parse_gift_package_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gift_package_id_type_0 = UUID(data)



                return gift_package_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        gift_package_id = _parse_gift_package_id(d.pop("giftPackageId", UNSET))


        def _parse_gift_package_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gift_package_name = _parse_gift_package_name(d.pop("giftPackageName", UNSET))


        def _parse_gift_package_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gift_package_type = _parse_gift_package_type(d.pop("giftPackageType", UNSET))


        def _parse_gift_package_duration_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gift_package_duration_months = _parse_gift_package_duration_months(d.pop("giftPackageDurationMonths", UNSET))


        def _parse_gift_package_session_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gift_package_session_count = _parse_gift_package_session_count(d.pop("giftPackageSessionCount", UNSET))


        def _parse_duration_months_snapshot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_months_snapshot = _parse_duration_months_snapshot(d.pop("durationMonthsSnapshot", UNSET))


        def _parse_session_count_snapshot(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_count_snapshot = _parse_session_count_snapshot(d.pop("sessionCountSnapshot", UNSET))


        def _parse_registration_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                registration_date_type_0 = datetime.date.fromisoformat(data)



                return registration_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        registration_date = _parse_registration_date(d.pop("registrationDate", UNSET))


        def _parse_continued_from_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                continued_from_contract_id_type_0 = UUID(data)



                return continued_from_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        continued_from_contract_id = _parse_continued_from_contract_id(d.pop("continuedFromContractId", UNSET))


        def _parse_continued_from_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        continued_from_contract_code = _parse_continued_from_contract_code(d.pop("continuedFromContractCode", UNSET))


        def _parse_continuation_expected_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                continuation_expected_start_date_type_0 = datetime.date.fromisoformat(data)



                return continuation_expected_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        continuation_expected_start_date = _parse_continuation_expected_start_date(d.pop("continuationExpectedStartDate", UNSET))


        def _parse_next_continuation_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_continuation_contract_id_type_0 = UUID(data)



                return next_continuation_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        next_continuation_contract_id = _parse_next_continuation_contract_id(d.pop("nextContinuationContractId", UNSET))


        def _parse_next_continuation_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_continuation_contract_code = _parse_next_continuation_contract_code(d.pop("nextContinuationContractCode", UNSET))


        def _parse_next_continuation_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_continuation_status = _parse_next_continuation_status(d.pop("nextContinuationStatus", UNSET))


        def _parse_member_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_avatar_url = _parse_member_avatar_url(d.pop("memberAvatarUrl", UNSET))


        def _parse_member_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_phone = _parse_member_phone(d.pop("memberPhone", UNSET))


        def _parse_member_date_of_birth(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_date_of_birth_type_0 = datetime.date.fromisoformat(data)



                return member_date_of_birth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        member_date_of_birth = _parse_member_date_of_birth(d.pop("memberDateOfBirth", UNSET))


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


        def _parse_pt_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_staff_name = _parse_pt_staff_name(d.pop("ptStaffName", UNSET))


        def _parse_service_lines(data: object) -> list[SubscriptionServiceLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                service_lines_type_0 = []
                _service_lines_type_0 = data
                for service_lines_type_0_item_data in (_service_lines_type_0):
                    service_lines_type_0_item = SubscriptionServiceLineDto.from_dict(service_lines_type_0_item_data)



                    service_lines_type_0.append(service_lines_type_0_item)

                return service_lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SubscriptionServiceLineDto] | None | Unset, data)

        service_lines = _parse_service_lines(d.pop("serviceLines", UNSET))


        def _parse_sale_staff_list(data: object) -> list[ContractStaffShareDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sale_staff_list_type_0 = []
                _sale_staff_list_type_0 = data
                for sale_staff_list_type_0_item_data in (_sale_staff_list_type_0):
                    sale_staff_list_type_0_item = ContractStaffShareDto.from_dict(sale_staff_list_type_0_item_data)



                    sale_staff_list_type_0.append(sale_staff_list_type_0_item)

                return sale_staff_list_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractStaffShareDto] | None | Unset, data)

        sale_staff_list = _parse_sale_staff_list(d.pop("saleStaffList", UNSET))


        def _parse_pt_staff_list(data: object) -> list[ContractStaffShareDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                pt_staff_list_type_0 = []
                _pt_staff_list_type_0 = data
                for pt_staff_list_type_0_item_data in (_pt_staff_list_type_0):
                    pt_staff_list_type_0_item = ContractStaffShareDto.from_dict(pt_staff_list_type_0_item_data)



                    pt_staff_list_type_0.append(pt_staff_list_type_0_item)

                return pt_staff_list_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractStaffShareDto] | None | Unset, data)

        pt_staff_list = _parse_pt_staff_list(d.pop("ptStaffList", UNSET))


        def _parse_sale_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sale_staff_code = _parse_sale_staff_code(d.pop("saleStaffCode", UNSET))


        def _parse_pt_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_staff_code = _parse_pt_staff_code(d.pop("ptStaffCode", UNSET))


        def _parse_service_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        service_value = _parse_service_value(d.pop("serviceValue", UNSET))


        def _parse_allocation_base_snapshot(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        allocation_base_snapshot = _parse_allocation_base_snapshot(d.pop("allocationBaseSnapshot", UNSET))


        def _parse_package_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                package_id_type_0 = UUID(data)



                return package_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        package_id = _parse_package_id(d.pop("packageId", UNSET))


        def _parse_member_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return member_signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        member_signed_at = _parse_member_signed_at(d.pop("memberSignedAt", UNSET))


        def _parse_signed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_on_type_0 = datetime.date.fromisoformat(data)



                return signed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        signed_on = _parse_signed_on(d.pop("signedOn", UNSET))


        def _parse_signed_by_staff_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_by_staff_id_type_0 = UUID(data)



                return signed_by_staff_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        signed_by_staff_id = _parse_signed_by_staff_id(d.pop("signedByStaffId", UNSET))


        def _parse_signed_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_note = _parse_signed_note(d.pop("signedNote", UNSET))


        def _parse_payment_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_notes = _parse_payment_notes(d.pop("paymentNotes", UNSET))


        def _parse_upgraded_from_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        upgraded_from_contract_code = _parse_upgraded_from_contract_code(d.pop("upgradedFromContractCode", UNSET))


        def _parse_superseded_by_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                superseded_by_contract_id_type_0 = UUID(data)



                return superseded_by_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        superseded_by_contract_id = _parse_superseded_by_contract_id(d.pop("supersededByContractId", UNSET))


        def _parse_superseded_by_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        superseded_by_contract_code = _parse_superseded_by_contract_code(d.pop("supersededByContractCode", UNSET))


        _invoice_info = d.pop("invoiceInfo", UNSET)
        invoice_info: InvoiceInfo | Unset
        if isinstance(_invoice_info,  Unset):
            invoice_info = UNSET
        else:
            invoice_info = InvoiceInfo.from_dict(_invoice_info)




        def _parse_invoice_info_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_info_source = _parse_invoice_info_source(d.pop("invoiceInfoSource", UNSET))


        def _parse_invoice_info_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_info_updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return invoice_info_updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        invoice_info_updated_at = _parse_invoice_info_updated_at(d.pop("invoiceInfoUpdatedAt", UNSET))


        _auto_renew = d.pop("autoRenew", UNSET)
        auto_renew: AutoRenewDto | Unset
        if isinstance(_auto_renew,  Unset):
            auto_renew = UNSET
        else:
            auto_renew = AutoRenewDto.from_dict(_auto_renew)




        def _parse_member_foreign_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_foreign_phone = _parse_member_foreign_phone(d.pop("memberForeignPhone", UNSET))


        def _parse_debt_write_off_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        debt_write_off_reason = _parse_debt_write_off_reason(d.pop("debtWriteOffReason", UNSET))


        def _parse_debt_written_off_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                debt_written_off_at_type_0 = datetime.datetime.fromisoformat(data)



                return debt_written_off_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        debt_written_off_at = _parse_debt_written_off_at(d.pop("debtWrittenOffAt", UNSET))


        _source_voucher = d.pop("sourceVoucher", UNSET)
        source_voucher: ContractSourceVoucherDto | Unset
        if isinstance(_source_voucher,  Unset):
            source_voucher = UNSET
        else:
            source_voucher = ContractSourceVoucherDto.from_dict(_source_voucher)




        def _parse_activated_via(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activated_via = _parse_activated_via(d.pop("activatedVia", UNSET))


        def _parse_self_activation_deadline(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                self_activation_deadline_type_0 = datetime.date.fromisoformat(data)



                return self_activation_deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        self_activation_deadline = _parse_self_activation_deadline(d.pop("selfActivationDeadline", UNSET))


        def _parse_sign_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sign_status = _parse_sign_status(d.pop("signStatus", UNSET))


        _last_esign = d.pop("lastEsign", UNSET)
        last_esign: ContractEsignSummaryDto | Unset
        if isinstance(_last_esign,  Unset):
            last_esign = UNSET
        else:
            last_esign = ContractEsignSummaryDto.from_dict(_last_esign)




        contracts_contract_detail_dto = cls(
            id=id,
            branch_id=branch_id,
            contract_code=contract_code,
            gym_profile_id=gym_profile_id,
            member_code=member_code,
            member_name=member_name,
            package_name=package_name,
            package_type=package_type,
            package_price=package_price,
            status=status,
            sessions_used=sessions_used,
            price_paid=price_paid,
            discount_amount=discount_amount,
            freezes_used=freezes_used,
            freeze_days_used=freeze_days_used,
            total_paid=total_paid,
            debt_remaining=debt_remaining,
            grace_days=grace_days,
            bonus_days=bonus_days,
            bonus_sessions=bonus_sessions,
            vat_included=vat_included,
            vat_amount=vat_amount,
            total_with_vat=total_with_vat,
            created_at=created_at,
            updated_at=updated_at,
            freeze_records=freeze_records,
            total_discount_amount=total_discount_amount,
            carried_value_amount=carried_value_amount,
            pure_discount_amount=pure_discount_amount,
            carried_debt=carried_debt,
            extension_value=extension_value,
            consumed_freeze_days=consumed_freeze_days,
            freeze_days_elapsed=freeze_days_elapsed,
            duration_days=duration_days,
            is_signed=is_signed,
            is_continuation_linked=is_continuation_linked,
            max_members=max_members,
            is_group=is_group,
            bonus_months=bonus_months,
            checkin_count=checkin_count,
            is_branch_transfer=is_branch_transfer,
            is_branch_transfer_target=is_branch_transfer_target,
            is_session_exhausted=is_session_exhausted,
            approval_status=approval_status,
            initial_used_sessions=initial_used_sessions,
            has_member_signature=has_member_signature,
            has_gym_signature=has_gym_signature,
            invoice_info_locked=invoice_info_locked,
            debt_written_off=debt_written_off,
            member_self_activation_enabled=member_self_activation_enabled,
            sign_method=sign_method,
            branch_name=branch_name,
            package_mode_snapshot=package_mode_snapshot,
            package_unit_snapshot=package_unit_snapshot,
            unit_price_snapshot=unit_price_snapshot,
            start_date=start_date,
            end_date=end_date,
            scheduled_start_date=scheduled_start_date,
            sale_staff_id=sale_staff_id,
            sale_staff_name=sale_staff_name,
            sessions_total=sessions_total,
            payment_method=payment_method,
            notes=notes,
            contract_terms=contract_terms,
            activated_at=activated_at,
            expired_at=expired_at,
            cancelled_at=cancelled_at,
            cancel_reason=cancel_reason,
            cancelled_by=cancelled_by,
            paid_until_date=paid_until_date,
            contract_date=contract_date,
            vat_percent=vat_percent,
            payment_collected_date=payment_collected_date,
            payment_url=payment_url,
            qr_code_data=qr_code_data,
            payment_intent_id=payment_intent_id,
            discount_percent=discount_percent,
            carried_from_contract_code=carried_from_contract_code,
            initial_unit_price=initial_unit_price,
            activation_status=activation_status,
            category=category,
            promotion_id=promotion_id,
            promotion_name=promotion_name,
            gift_package_id=gift_package_id,
            gift_package_name=gift_package_name,
            gift_package_type=gift_package_type,
            gift_package_duration_months=gift_package_duration_months,
            gift_package_session_count=gift_package_session_count,
            duration_months_snapshot=duration_months_snapshot,
            session_count_snapshot=session_count_snapshot,
            registration_date=registration_date,
            continued_from_contract_id=continued_from_contract_id,
            continued_from_contract_code=continued_from_contract_code,
            continuation_expected_start_date=continuation_expected_start_date,
            next_continuation_contract_id=next_continuation_contract_id,
            next_continuation_contract_code=next_continuation_contract_code,
            next_continuation_status=next_continuation_status,
            member_avatar_url=member_avatar_url,
            member_phone=member_phone,
            member_date_of_birth=member_date_of_birth,
            pt_id=pt_id,
            pt_staff_name=pt_staff_name,
            service_lines=service_lines,
            sale_staff_list=sale_staff_list,
            pt_staff_list=pt_staff_list,
            sale_staff_code=sale_staff_code,
            pt_staff_code=pt_staff_code,
            service_value=service_value,
            allocation_base_snapshot=allocation_base_snapshot,
            package_id=package_id,
            member_signed_at=member_signed_at,
            signed_on=signed_on,
            signed_by_staff_id=signed_by_staff_id,
            signed_note=signed_note,
            payment_notes=payment_notes,
            upgraded_from_contract_code=upgraded_from_contract_code,
            superseded_by_contract_id=superseded_by_contract_id,
            superseded_by_contract_code=superseded_by_contract_code,
            invoice_info=invoice_info,
            invoice_info_source=invoice_info_source,
            invoice_info_updated_at=invoice_info_updated_at,
            auto_renew=auto_renew,
            member_foreign_phone=member_foreign_phone,
            debt_write_off_reason=debt_write_off_reason,
            debt_written_off_at=debt_written_off_at,
            source_voucher=source_voucher,
            activated_via=activated_via,
            self_activation_deadline=self_activation_deadline,
            sign_status=sign_status,
            last_esign=last_esign,
        )

        return contracts_contract_detail_dto

