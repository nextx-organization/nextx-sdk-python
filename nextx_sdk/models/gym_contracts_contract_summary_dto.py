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
  from ..models.contract_category_dto import ContractCategoryDto
  from ..models.contract_esign_summary_dto import ContractEsignSummaryDto
  from ..models.contract_relation_dto import ContractRelationDto
  from ..models.contract_search_match_dto import ContractSearchMatchDto





T = TypeVar("T", bound="GymContractsContractSummaryDto")



@_attrs_define
class GymContractsContractSummaryDto:
    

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
    status: None | str
    """ Trạng thái """
    sessions_used: int
    """ Số buổi đã dùng """
    total_paid: float
    """ Tổng đã trả, VND """
    debt_remaining: float
    """ Nợ còn lại, VND """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    total_discount_amount: float
    """ Tổng giảm giá, VND """
    original_price: float
    """ Giá gốc, VND """
    total_with_vat: float
    """ Tổng gồm thuế, VND """
    duration_days: int
    """ Thời hạn, ngày """
    is_renewal: bool
    """ Là hợp đồng gia hạn """
    order_channel: None | str
    """ Kênh đặt: `STAFF` nhân viên, `MEMBER_APP` hội viên tự đặt trên ứng dụng """
    training_all_branches: bool
    """ Tập được ở mọi chi nhánh """
    bonus_months: int
    """ Số tháng tặng """
    bonus_days: int
    """ Số ngày tặng """
    bonus_sessions: int
    """ Số buổi tặng """
    carried_value_amount: float
    """ Giá trị chuyển từ hợp đồng cũ, VND """
    pure_discount_amount: float
    """ Tiền giảm giá, không gồm hàng tặng, VND """
    extension_value: float
    """ Mức gia hạn thêm """
    is_branch_transfer: bool
    """ Là hợp đồng chuyển chi nhánh """
    is_branch_transfer_target: bool
    """ Là hợp đồng nhận khi chuyển chi nhánh """
    is_session_exhausted: bool
    """ Đã hết buổi """
    approval_status: None | str
    """ Trạng thái duyệt """
    contract_kind: None | str
    """ Loại giao dịch: `NEW` mới, `RENEW` gia hạn, `UPGRADE` nâng gói, `DOWNGRADE` hạ gói, `CONVERT` chuyển đổi """
    is_signed: bool
    """ Đã ký """
    max_members: int
    """ Số thành viên tối đa """
    remaining_value: float
    """ Giá trị còn lại, VND """
    used_value: float
    """ Giá trị đã dùng, VND """
    consumed_freeze_days: int
    """ Số ngày bảo lưu đã dùng """
    invoice_requested: bool
    """ Khách yêu cầu hoá đơn """
    debt_written_off: float
    """ Nợ đã xoá, VND """
    sign_method: None | str
    """ Cách ký """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    scheduled_start_date: datetime.date | None | Unset = UNSET
    """ Ngày hẹn bắt đầu """
    sale_staff_id: None | Unset | UUID = UNSET
    """ Id nhân viên bán """
    sale_staff_name: None | str | Unset = UNSET
    """ Tên nhân viên bán """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    sessions_total: int | None | Unset = UNSET
    """ Tổng số buổi """
    contract_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    discount_percent: float | None | Unset = UNSET
    """ Phần trăm giảm giá """
    activation_status: None | str | Unset = UNSET
    """ Tình trạng kích hoạt hợp đồng, ví dụ `NOT_ACTIVATED`, `NOT_STARTED` """
    category: ContractCategoryDto | Unset = UNSET
    duration_months: int | None | Unset = UNSET
    """ Thời hạn, tháng """
    pt_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """
    pt_staff_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    member_url: None | str | Unset = UNSET
    """ Đường dẫn hồ sơ hội viên """
    registration_date: datetime.date | None | Unset = UNSET
    """ Ngày đăng ký """
    training_branch_names: list[str] | None | Unset = UNSET
    """ Tên các chi nhánh được tập """
    sale_staff_code: None | str | Unset = UNSET
    """ Mã nhân viên bán """
    pt_staff_code: None | str | Unset = UNSET
    """ Mã huấn luyện viên """
    search_matches: list[ContractSearchMatchDto] | None | Unset = UNSET
    """ Các chỗ khớp từ khoá """
    package_unit_snapshot: None | str | Unset = UNSET
    """ Đơn vị gói lúc ký """
    service_value: float | None | Unset = UNSET
    """ Giá trị dịch vụ, VND """
    allocation_base_snapshot: float | None | Unset = UNSET
    carried_from_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng cũ chuyển sang """
    relation_from: ContractRelationDto | Unset = UNSET
    relation_to: ContractRelationDto | Unset = UNSET
    member_date_of_birth: datetime.date | None | Unset = UNSET
    """ Ngày sinh hội viên """
    member_phone: None | str | Unset = UNSET
    """ Số điện thoại hội viên """
    member_email: None | str | Unset = UNSET
    """ Email hội viên """
    member_address: None | str | Unset = UNSET
    """ Địa chỉ hội viên """
    member_gender: None | str | Unset = UNSET
    """ Giới tính hội viên """
    member_group_name: None | str | Unset = UNSET
    """ Tên nhóm hội viên """
    member_source: None | str | Unset = UNSET
    """ Nguồn hội viên """
    member_device_pin: None | str | Unset = UNSET
    """ Mã PIN của hội viên trên thiết bị """
    member_card_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    activated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kích hoạt """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    promotion_name: None | str | Unset = UNSET
    """ Tên khuyến mãi """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ký """
    signed_by_name: None | str | Unset = UNSET
    """ Người ký """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    updated_by_name: None | str | Unset = UNSET
    """ Người cập nhật """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    group_member_names: list[str] | None | Unset = UNSET
    """ Tên các thành viên nhóm """
    allocation_per_unit: float | None | Unset = UNSET
    invoice_tax_code: None | str | Unset = UNSET
    """ Mã số thuế trên hoá đơn """
    invoice_company_name: None | str | Unset = UNSET
    """ Công ty trên hoá đơn """
    invoice_address: None | str | Unset = UNSET
    """ Địa chỉ trên hoá đơn """
    invoice_buyer_name: None | str | Unset = UNSET
    """ Người mua trên hoá đơn """
    invoice_email: None | str | Unset = UNSET
    """ Email nhận hoá đơn """
    auto_renew_status: None | str | Unset = UNSET
    """ Trạng thái tự gia hạn """
    member_foreign_phone: None | str | Unset = UNSET
    """ Số điện thoại nước ngoài của hội viên """
    debt_write_off_reason: None | str | Unset = UNSET
    """ Lý do xoá nợ """
    debt_written_off_at: datetime.datetime | None | Unset = UNSET
    """ Xoá nợ lúc """
    esign_status: None | str | Unset = UNSET
    """ Trạng thái ký điện tử """
    member_signed_at: datetime.datetime | None | Unset = UNSET
    """ Hội viên ký lúc """
    member_staff_name: None | str | Unset = UNSET
    """ Nhân viên phụ trách hội viên """
    sign_status: None | str | Unset = UNSET
    """ Trạng thái ký """
    last_esign: ContractEsignSummaryDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_category_dto import ContractCategoryDto # noqa: PLC0415
        from ..models.contract_esign_summary_dto import ContractEsignSummaryDto # noqa: PLC0415
        from ..models.contract_relation_dto import ContractRelationDto # noqa: PLC0415
        from ..models.contract_search_match_dto import ContractSearchMatchDto # noqa: PLC0415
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

        status: None | str
        status = self.status

        sessions_used = self.sessions_used

        total_paid = self.total_paid

        debt_remaining = self.debt_remaining

        created_at = self.created_at.isoformat()

        total_discount_amount = self.total_discount_amount

        original_price = self.original_price

        total_with_vat = self.total_with_vat

        duration_days = self.duration_days

        is_renewal = self.is_renewal

        order_channel: None | str
        order_channel = self.order_channel

        training_all_branches = self.training_all_branches

        bonus_months = self.bonus_months

        bonus_days = self.bonus_days

        bonus_sessions = self.bonus_sessions

        carried_value_amount = self.carried_value_amount

        pure_discount_amount = self.pure_discount_amount

        extension_value = self.extension_value

        is_branch_transfer = self.is_branch_transfer

        is_branch_transfer_target = self.is_branch_transfer_target

        is_session_exhausted = self.is_session_exhausted

        approval_status: None | str
        approval_status = self.approval_status

        contract_kind: None | str
        contract_kind = self.contract_kind

        is_signed = self.is_signed

        max_members = self.max_members

        remaining_value = self.remaining_value

        used_value = self.used_value

        consumed_freeze_days = self.consumed_freeze_days

        invoice_requested = self.invoice_requested

        debt_written_off = self.debt_written_off

        sign_method: None | str
        sign_method = self.sign_method

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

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

        contract_date: None | str | Unset
        if isinstance(self.contract_date, Unset):
            contract_date = UNSET
        elif isinstance(self.contract_date, datetime.date):
            contract_date = self.contract_date.isoformat()
        else:
            contract_date = self.contract_date

        discount_percent: float | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        activation_status: None | str | Unset
        if isinstance(self.activation_status, Unset):
            activation_status = UNSET
        else:
            activation_status = self.activation_status

        category: dict[str, Any] | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.to_dict()

        duration_months: int | None | Unset
        if isinstance(self.duration_months, Unset):
            duration_months = UNSET
        else:
            duration_months = self.duration_months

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

        member_url: None | str | Unset
        if isinstance(self.member_url, Unset):
            member_url = UNSET
        else:
            member_url = self.member_url

        registration_date: None | str | Unset
        if isinstance(self.registration_date, Unset):
            registration_date = UNSET
        elif isinstance(self.registration_date, datetime.date):
            registration_date = self.registration_date.isoformat()
        else:
            registration_date = self.registration_date

        training_branch_names: list[str] | None | Unset
        if isinstance(self.training_branch_names, Unset):
            training_branch_names = UNSET
        elif isinstance(self.training_branch_names, list):
            training_branch_names = self.training_branch_names


        else:
            training_branch_names = self.training_branch_names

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

        search_matches: list[dict[str, Any]] | None | Unset
        if isinstance(self.search_matches, Unset):
            search_matches = UNSET
        elif isinstance(self.search_matches, list):
            search_matches = []
            for search_matches_type_0_item_data in self.search_matches:
                search_matches_type_0_item = search_matches_type_0_item_data.to_dict()
                search_matches.append(search_matches_type_0_item)


        else:
            search_matches = self.search_matches

        package_unit_snapshot: None | str | Unset
        if isinstance(self.package_unit_snapshot, Unset):
            package_unit_snapshot = UNSET
        else:
            package_unit_snapshot = self.package_unit_snapshot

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

        carried_from_contract_code: None | str | Unset
        if isinstance(self.carried_from_contract_code, Unset):
            carried_from_contract_code = UNSET
        else:
            carried_from_contract_code = self.carried_from_contract_code

        relation_from: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relation_from, Unset):
            relation_from = self.relation_from.to_dict()

        relation_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relation_to, Unset):
            relation_to = self.relation_to.to_dict()

        member_date_of_birth: None | str | Unset
        if isinstance(self.member_date_of_birth, Unset):
            member_date_of_birth = UNSET
        elif isinstance(self.member_date_of_birth, datetime.date):
            member_date_of_birth = self.member_date_of_birth.isoformat()
        else:
            member_date_of_birth = self.member_date_of_birth

        member_phone: None | str | Unset
        if isinstance(self.member_phone, Unset):
            member_phone = UNSET
        else:
            member_phone = self.member_phone

        member_email: None | str | Unset
        if isinstance(self.member_email, Unset):
            member_email = UNSET
        else:
            member_email = self.member_email

        member_address: None | str | Unset
        if isinstance(self.member_address, Unset):
            member_address = UNSET
        else:
            member_address = self.member_address

        member_gender: None | str | Unset
        if isinstance(self.member_gender, Unset):
            member_gender = UNSET
        else:
            member_gender = self.member_gender

        member_group_name: None | str | Unset
        if isinstance(self.member_group_name, Unset):
            member_group_name = UNSET
        else:
            member_group_name = self.member_group_name

        member_source: None | str | Unset
        if isinstance(self.member_source, Unset):
            member_source = UNSET
        else:
            member_source = self.member_source

        member_device_pin: None | str | Unset
        if isinstance(self.member_device_pin, Unset):
            member_device_pin = UNSET
        else:
            member_device_pin = self.member_device_pin

        member_card_code: None | str | Unset
        if isinstance(self.member_card_code, Unset):
            member_card_code = UNSET
        else:
            member_card_code = self.member_card_code

        activated_at: None | str | Unset
        if isinstance(self.activated_at, Unset):
            activated_at = UNSET
        elif isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        promotion_name: None | str | Unset
        if isinstance(self.promotion_name, Unset):
            promotion_name = UNSET
        else:
            promotion_name = self.promotion_name

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        signed_by_name: None | str | Unset
        if isinstance(self.signed_by_name, Unset):
            signed_by_name = UNSET
        else:
            signed_by_name = self.signed_by_name

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        updated_by_name: None | str | Unset
        if isinstance(self.updated_by_name, Unset):
            updated_by_name = UNSET
        else:
            updated_by_name = self.updated_by_name

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        group_member_names: list[str] | None | Unset
        if isinstance(self.group_member_names, Unset):
            group_member_names = UNSET
        elif isinstance(self.group_member_names, list):
            group_member_names = self.group_member_names


        else:
            group_member_names = self.group_member_names

        allocation_per_unit: float | None | Unset
        if isinstance(self.allocation_per_unit, Unset):
            allocation_per_unit = UNSET
        else:
            allocation_per_unit = self.allocation_per_unit

        invoice_tax_code: None | str | Unset
        if isinstance(self.invoice_tax_code, Unset):
            invoice_tax_code = UNSET
        else:
            invoice_tax_code = self.invoice_tax_code

        invoice_company_name: None | str | Unset
        if isinstance(self.invoice_company_name, Unset):
            invoice_company_name = UNSET
        else:
            invoice_company_name = self.invoice_company_name

        invoice_address: None | str | Unset
        if isinstance(self.invoice_address, Unset):
            invoice_address = UNSET
        else:
            invoice_address = self.invoice_address

        invoice_buyer_name: None | str | Unset
        if isinstance(self.invoice_buyer_name, Unset):
            invoice_buyer_name = UNSET
        else:
            invoice_buyer_name = self.invoice_buyer_name

        invoice_email: None | str | Unset
        if isinstance(self.invoice_email, Unset):
            invoice_email = UNSET
        else:
            invoice_email = self.invoice_email

        auto_renew_status: None | str | Unset
        if isinstance(self.auto_renew_status, Unset):
            auto_renew_status = UNSET
        else:
            auto_renew_status = self.auto_renew_status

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

        esign_status: None | str | Unset
        if isinstance(self.esign_status, Unset):
            esign_status = UNSET
        else:
            esign_status = self.esign_status

        member_signed_at: None | str | Unset
        if isinstance(self.member_signed_at, Unset):
            member_signed_at = UNSET
        elif isinstance(self.member_signed_at, datetime.datetime):
            member_signed_at = self.member_signed_at.isoformat()
        else:
            member_signed_at = self.member_signed_at

        member_staff_name: None | str | Unset
        if isinstance(self.member_staff_name, Unset):
            member_staff_name = UNSET
        else:
            member_staff_name = self.member_staff_name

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
            "status": status,
            "sessionsUsed": sessions_used,
            "totalPaid": total_paid,
            "debtRemaining": debt_remaining,
            "createdAt": created_at,
            "totalDiscountAmount": total_discount_amount,
            "originalPrice": original_price,
            "totalWithVat": total_with_vat,
            "durationDays": duration_days,
            "isRenewal": is_renewal,
            "orderChannel": order_channel,
            "trainingAllBranches": training_all_branches,
            "bonusMonths": bonus_months,
            "bonusDays": bonus_days,
            "bonusSessions": bonus_sessions,
            "carriedValueAmount": carried_value_amount,
            "pureDiscountAmount": pure_discount_amount,
            "extensionValue": extension_value,
            "isBranchTransfer": is_branch_transfer,
            "isBranchTransferTarget": is_branch_transfer_target,
            "isSessionExhausted": is_session_exhausted,
            "approvalStatus": approval_status,
            "contractKind": contract_kind,
            "isSigned": is_signed,
            "maxMembers": max_members,
            "remainingValue": remaining_value,
            "usedValue": used_value,
            "consumedFreezeDays": consumed_freeze_days,
            "invoiceRequested": invoice_requested,
            "debtWrittenOff": debt_written_off,
            "signMethod": sign_method,
        })
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if scheduled_start_date is not UNSET:
            field_dict["scheduledStartDate"] = scheduled_start_date
        if sale_staff_id is not UNSET:
            field_dict["saleStaffId"] = sale_staff_id
        if sale_staff_name is not UNSET:
            field_dict["saleStaffName"] = sale_staff_name
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if sessions_total is not UNSET:
            field_dict["sessionsTotal"] = sessions_total
        if contract_date is not UNSET:
            field_dict["contractDate"] = contract_date
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if activation_status is not UNSET:
            field_dict["activationStatus"] = activation_status
        if category is not UNSET:
            field_dict["category"] = category
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if pt_id is not UNSET:
            field_dict["ptId"] = pt_id
        if pt_staff_name is not UNSET:
            field_dict["ptStaffName"] = pt_staff_name
        if member_url is not UNSET:
            field_dict["memberUrl"] = member_url
        if registration_date is not UNSET:
            field_dict["registrationDate"] = registration_date
        if training_branch_names is not UNSET:
            field_dict["trainingBranchNames"] = training_branch_names
        if sale_staff_code is not UNSET:
            field_dict["saleStaffCode"] = sale_staff_code
        if pt_staff_code is not UNSET:
            field_dict["ptStaffCode"] = pt_staff_code
        if search_matches is not UNSET:
            field_dict["searchMatches"] = search_matches
        if package_unit_snapshot is not UNSET:
            field_dict["packageUnitSnapshot"] = package_unit_snapshot
        if service_value is not UNSET:
            field_dict["serviceValue"] = service_value
        if allocation_base_snapshot is not UNSET:
            field_dict["allocationBaseSnapshot"] = allocation_base_snapshot
        if carried_from_contract_code is not UNSET:
            field_dict["carriedFromContractCode"] = carried_from_contract_code
        if relation_from is not UNSET:
            field_dict["relationFrom"] = relation_from
        if relation_to is not UNSET:
            field_dict["relationTo"] = relation_to
        if member_date_of_birth is not UNSET:
            field_dict["memberDateOfBirth"] = member_date_of_birth
        if member_phone is not UNSET:
            field_dict["memberPhone"] = member_phone
        if member_email is not UNSET:
            field_dict["memberEmail"] = member_email
        if member_address is not UNSET:
            field_dict["memberAddress"] = member_address
        if member_gender is not UNSET:
            field_dict["memberGender"] = member_gender
        if member_group_name is not UNSET:
            field_dict["memberGroupName"] = member_group_name
        if member_source is not UNSET:
            field_dict["memberSource"] = member_source
        if member_device_pin is not UNSET:
            field_dict["memberDevicePin"] = member_device_pin
        if member_card_code is not UNSET:
            field_dict["memberCardCode"] = member_card_code
        if activated_at is not UNSET:
            field_dict["activatedAt"] = activated_at
        if notes is not UNSET:
            field_dict["notes"] = notes
        if promotion_name is not UNSET:
            field_dict["promotionName"] = promotion_name
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if signed_by_name is not UNSET:
            field_dict["signedByName"] = signed_by_name
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if updated_by_name is not UNSET:
            field_dict["updatedByName"] = updated_by_name
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if group_member_names is not UNSET:
            field_dict["groupMemberNames"] = group_member_names
        if allocation_per_unit is not UNSET:
            field_dict["allocationPerUnit"] = allocation_per_unit
        if invoice_tax_code is not UNSET:
            field_dict["invoiceTaxCode"] = invoice_tax_code
        if invoice_company_name is not UNSET:
            field_dict["invoiceCompanyName"] = invoice_company_name
        if invoice_address is not UNSET:
            field_dict["invoiceAddress"] = invoice_address
        if invoice_buyer_name is not UNSET:
            field_dict["invoiceBuyerName"] = invoice_buyer_name
        if invoice_email is not UNSET:
            field_dict["invoiceEmail"] = invoice_email
        if auto_renew_status is not UNSET:
            field_dict["autoRenewStatus"] = auto_renew_status
        if member_foreign_phone is not UNSET:
            field_dict["memberForeignPhone"] = member_foreign_phone
        if debt_write_off_reason is not UNSET:
            field_dict["debtWriteOffReason"] = debt_write_off_reason
        if debt_written_off_at is not UNSET:
            field_dict["debtWrittenOffAt"] = debt_written_off_at
        if esign_status is not UNSET:
            field_dict["esignStatus"] = esign_status
        if member_signed_at is not UNSET:
            field_dict["memberSignedAt"] = member_signed_at
        if member_staff_name is not UNSET:
            field_dict["memberStaffName"] = member_staff_name
        if sign_status is not UNSET:
            field_dict["signStatus"] = sign_status
        if last_esign is not UNSET:
            field_dict["lastEsign"] = last_esign

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_category_dto import ContractCategoryDto # noqa: PLC0415
        from ..models.contract_esign_summary_dto import ContractEsignSummaryDto # noqa: PLC0415
        from ..models.contract_relation_dto import ContractRelationDto # noqa: PLC0415
        from ..models.contract_search_match_dto import ContractSearchMatchDto # noqa: PLC0415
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


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        sessions_used = d.pop("sessionsUsed")

        total_paid = d.pop("totalPaid")

        debt_remaining = d.pop("debtRemaining")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        total_discount_amount = d.pop("totalDiscountAmount")

        original_price = d.pop("originalPrice")

        total_with_vat = d.pop("totalWithVat")

        duration_days = d.pop("durationDays")

        is_renewal = d.pop("isRenewal")

        def _parse_order_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_channel = _parse_order_channel(d.pop("orderChannel"))


        training_all_branches = d.pop("trainingAllBranches")

        bonus_months = d.pop("bonusMonths")

        bonus_days = d.pop("bonusDays")

        bonus_sessions = d.pop("bonusSessions")

        carried_value_amount = d.pop("carriedValueAmount")

        pure_discount_amount = d.pop("pureDiscountAmount")

        extension_value = d.pop("extensionValue")

        is_branch_transfer = d.pop("isBranchTransfer")

        is_branch_transfer_target = d.pop("isBranchTransferTarget")

        is_session_exhausted = d.pop("isSessionExhausted")

        def _parse_approval_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))


        def _parse_contract_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_kind = _parse_contract_kind(d.pop("contractKind"))


        is_signed = d.pop("isSigned")

        max_members = d.pop("maxMembers")

        remaining_value = d.pop("remainingValue")

        used_value = d.pop("usedValue")

        consumed_freeze_days = d.pop("consumedFreezeDays")

        invoice_requested = d.pop("invoiceRequested")

        debt_written_off = d.pop("debtWrittenOff")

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


        def _parse_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))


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




        def _parse_duration_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_months = _parse_duration_months(d.pop("durationMonths", UNSET))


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


        def _parse_member_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_url = _parse_member_url(d.pop("memberUrl", UNSET))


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


        def _parse_training_branch_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                training_branch_names_type_0 = cast(list[str], data)

                return training_branch_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        training_branch_names = _parse_training_branch_names(d.pop("trainingBranchNames", UNSET))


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


        def _parse_search_matches(data: object) -> list[ContractSearchMatchDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                search_matches_type_0 = []
                _search_matches_type_0 = data
                for search_matches_type_0_item_data in (_search_matches_type_0):
                    search_matches_type_0_item = ContractSearchMatchDto.from_dict(search_matches_type_0_item_data)



                    search_matches_type_0.append(search_matches_type_0_item)

                return search_matches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractSearchMatchDto] | None | Unset, data)

        search_matches = _parse_search_matches(d.pop("searchMatches", UNSET))


        def _parse_package_unit_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_unit_snapshot = _parse_package_unit_snapshot(d.pop("packageUnitSnapshot", UNSET))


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


        def _parse_carried_from_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carried_from_contract_code = _parse_carried_from_contract_code(d.pop("carriedFromContractCode", UNSET))


        _relation_from = d.pop("relationFrom", UNSET)
        relation_from: ContractRelationDto | Unset
        if isinstance(_relation_from,  Unset):
            relation_from = UNSET
        else:
            relation_from = ContractRelationDto.from_dict(_relation_from)




        _relation_to = d.pop("relationTo", UNSET)
        relation_to: ContractRelationDto | Unset
        if isinstance(_relation_to,  Unset):
            relation_to = UNSET
        else:
            relation_to = ContractRelationDto.from_dict(_relation_to)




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


        def _parse_member_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_phone = _parse_member_phone(d.pop("memberPhone", UNSET))


        def _parse_member_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_email = _parse_member_email(d.pop("memberEmail", UNSET))


        def _parse_member_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_address = _parse_member_address(d.pop("memberAddress", UNSET))


        def _parse_member_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_gender = _parse_member_gender(d.pop("memberGender", UNSET))


        def _parse_member_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_group_name = _parse_member_group_name(d.pop("memberGroupName", UNSET))


        def _parse_member_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_source = _parse_member_source(d.pop("memberSource", UNSET))


        def _parse_member_device_pin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_device_pin = _parse_member_device_pin(d.pop("memberDevicePin", UNSET))


        def _parse_member_card_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_card_code = _parse_member_card_code(d.pop("memberCardCode", UNSET))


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


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_promotion_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_name = _parse_promotion_name(d.pop("promotionName", UNSET))


        def _parse_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        signed_at = _parse_signed_at(d.pop("signedAt", UNSET))


        def _parse_signed_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_by_name = _parse_signed_by_name(d.pop("signedByName", UNSET))


        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_updated_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_by_name = _parse_updated_by_name(d.pop("updatedByName", UNSET))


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


        def _parse_group_member_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_member_names_type_0 = cast(list[str], data)

                return group_member_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        group_member_names = _parse_group_member_names(d.pop("groupMemberNames", UNSET))


        def _parse_allocation_per_unit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        allocation_per_unit = _parse_allocation_per_unit(d.pop("allocationPerUnit", UNSET))


        def _parse_invoice_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_tax_code = _parse_invoice_tax_code(d.pop("invoiceTaxCode", UNSET))


        def _parse_invoice_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_company_name = _parse_invoice_company_name(d.pop("invoiceCompanyName", UNSET))


        def _parse_invoice_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_address = _parse_invoice_address(d.pop("invoiceAddress", UNSET))


        def _parse_invoice_buyer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_buyer_name = _parse_invoice_buyer_name(d.pop("invoiceBuyerName", UNSET))


        def _parse_invoice_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email = _parse_invoice_email(d.pop("invoiceEmail", UNSET))


        def _parse_auto_renew_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_renew_status = _parse_auto_renew_status(d.pop("autoRenewStatus", UNSET))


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


        def _parse_esign_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        esign_status = _parse_esign_status(d.pop("esignStatus", UNSET))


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


        def _parse_member_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_staff_name = _parse_member_staff_name(d.pop("memberStaffName", UNSET))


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




        gym_contracts_contract_summary_dto = cls(
            id=id,
            branch_id=branch_id,
            contract_code=contract_code,
            gym_profile_id=gym_profile_id,
            member_code=member_code,
            member_name=member_name,
            package_name=package_name,
            package_type=package_type,
            status=status,
            sessions_used=sessions_used,
            total_paid=total_paid,
            debt_remaining=debt_remaining,
            created_at=created_at,
            total_discount_amount=total_discount_amount,
            original_price=original_price,
            total_with_vat=total_with_vat,
            duration_days=duration_days,
            is_renewal=is_renewal,
            order_channel=order_channel,
            training_all_branches=training_all_branches,
            bonus_months=bonus_months,
            bonus_days=bonus_days,
            bonus_sessions=bonus_sessions,
            carried_value_amount=carried_value_amount,
            pure_discount_amount=pure_discount_amount,
            extension_value=extension_value,
            is_branch_transfer=is_branch_transfer,
            is_branch_transfer_target=is_branch_transfer_target,
            is_session_exhausted=is_session_exhausted,
            approval_status=approval_status,
            contract_kind=contract_kind,
            is_signed=is_signed,
            max_members=max_members,
            remaining_value=remaining_value,
            used_value=used_value,
            consumed_freeze_days=consumed_freeze_days,
            invoice_requested=invoice_requested,
            debt_written_off=debt_written_off,
            sign_method=sign_method,
            branch_name=branch_name,
            scheduled_start_date=scheduled_start_date,
            sale_staff_id=sale_staff_id,
            sale_staff_name=sale_staff_name,
            start_date=start_date,
            end_date=end_date,
            sessions_total=sessions_total,
            contract_date=contract_date,
            discount_percent=discount_percent,
            activation_status=activation_status,
            category=category,
            duration_months=duration_months,
            pt_id=pt_id,
            pt_staff_name=pt_staff_name,
            member_url=member_url,
            registration_date=registration_date,
            training_branch_names=training_branch_names,
            sale_staff_code=sale_staff_code,
            pt_staff_code=pt_staff_code,
            search_matches=search_matches,
            package_unit_snapshot=package_unit_snapshot,
            service_value=service_value,
            allocation_base_snapshot=allocation_base_snapshot,
            carried_from_contract_code=carried_from_contract_code,
            relation_from=relation_from,
            relation_to=relation_to,
            member_date_of_birth=member_date_of_birth,
            member_phone=member_phone,
            member_email=member_email,
            member_address=member_address,
            member_gender=member_gender,
            member_group_name=member_group_name,
            member_source=member_source,
            member_device_pin=member_device_pin,
            member_card_code=member_card_code,
            activated_at=activated_at,
            notes=notes,
            promotion_name=promotion_name,
            signed_at=signed_at,
            signed_by_name=signed_by_name,
            created_by_name=created_by_name,
            updated_by_name=updated_by_name,
            updated_at=updated_at,
            group_member_names=group_member_names,
            allocation_per_unit=allocation_per_unit,
            invoice_tax_code=invoice_tax_code,
            invoice_company_name=invoice_company_name,
            invoice_address=invoice_address,
            invoice_buyer_name=invoice_buyer_name,
            invoice_email=invoice_email,
            auto_renew_status=auto_renew_status,
            member_foreign_phone=member_foreign_phone,
            debt_write_off_reason=debt_write_off_reason,
            debt_written_off_at=debt_written_off_at,
            esign_status=esign_status,
            member_signed_at=member_signed_at,
            member_staff_name=member_staff_name,
            sign_status=sign_status,
            last_esign=last_esign,
        )

        return gym_contracts_contract_summary_dto

