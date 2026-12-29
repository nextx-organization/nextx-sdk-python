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
  from ..models.activity_impact_snapshot_dto import ActivityImpactSnapshotDto





T = TypeVar("T", bound="FreezeRecordDto")



@_attrs_define
class FreezeRecordDto:
    

    id: UUID
    """ Id bản ghi """
    subscription_id: UUID
    """ Id gói đã đăng ký """
    freeze_number: int
    """ Số phiếu bảo lưu """
    freeze_start: datetime.date
    """ Bảo lưu từ ngày """
    freeze_end: datetime.date
    """ Bảo lưu đến ngày """
    freeze_days: int
    """ Số ngày bảo lưu """
    status: None | str
    """ Trạng thái """
    is_scheduled: bool
    """ Đã lên lịch """
    freeze_fee: float
    """ Phí bảo lưu, VND """
    vat_enabled: bool
    """ Có tính thuế GTGT """
    vat_included: bool
    """ Giá đã gồm thuế GTGT """
    vat_amount: float
    """ Tiền thuế GTGT, VND """
    total_with_vat: float
    """ Tổng gồm thuế, VND """
    collected_amount: float
    """ Số tiền đã thu, VND """
    outstanding_amount: float
    """ Số tiền còn thiếu, VND """
    is_active: bool
    """ Đang dùng """
    is_cancelled: bool
    """ Đã huỷ """
    created_by: UUID
    """ Id người tạo """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    actual_resume_date: datetime.date | None | Unset = UNSET
    """ Ngày tập lại thật """
    reason: None | str | Unset = UNSET
    """ Lý do """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancelled_by_user_id: None | Unset | UUID = UNSET
    """ Id người huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    refund_amount: float | None | Unset = UNSET
    """ Số tiền hoàn, VND """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    member_name: None | str | Unset = UNSET
    """ Tên hội viên """
    member_phone: None | str | Unset = UNSET
    """ Số điện thoại hội viên """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    package_name: None | str | Unset = UNSET
    """ Tên gói """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    code: None | str | Unset = UNSET
    """ Mã """
    created_by_code: None | str | Unset = UNSET
    """ Mã người tạo """
    payment_id: None | Unset | UUID = UNSET
    """ Id thanh toán """
    payment_code: None | str | Unset = UNSET
    """ Mã thanh toán """
    payment_date: datetime.date | None | Unset = UNSET
    """ Ngày thanh toán """
    contract_terms: None | str | Unset = UNSET
    """ Điều khoản hợp đồng """
    contract_terms_html: None | str | Unset = UNSET
    """ Điều khoản dạng HTML """
    sale_staff_name: None | str | Unset = UNSET
    """ Tên nhân viên bán """
    sale_staff_code: None | str | Unset = UNSET
    """ Mã nhân viên bán """
    pt_staff_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    pt_staff_code: None | str | Unset = UNSET
    """ Mã huấn luyện viên """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    updated_by_name: None | str | Unset = UNSET
    """ Người cập nhật """
    impact_before: ActivityImpactSnapshotDto | Unset = UNSET
    impact_after: ActivityImpactSnapshotDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.activity_impact_snapshot_dto import ActivityImpactSnapshotDto # noqa: PLC0415
        id = str(self.id)

        subscription_id = str(self.subscription_id)

        freeze_number = self.freeze_number

        freeze_start = self.freeze_start.isoformat()

        freeze_end = self.freeze_end.isoformat()

        freeze_days = self.freeze_days

        status: None | str
        status = self.status

        is_scheduled = self.is_scheduled

        freeze_fee = self.freeze_fee

        vat_enabled = self.vat_enabled

        vat_included = self.vat_included

        vat_amount = self.vat_amount

        total_with_vat = self.total_with_vat

        collected_amount = self.collected_amount

        outstanding_amount = self.outstanding_amount

        is_active = self.is_active

        is_cancelled = self.is_cancelled

        created_by = str(self.created_by)

        created_at = self.created_at.isoformat()

        actual_resume_date: None | str | Unset
        if isinstance(self.actual_resume_date, Unset):
            actual_resume_date = UNSET
        elif isinstance(self.actual_resume_date, datetime.date):
            actual_resume_date = self.actual_resume_date.isoformat()
        else:
            actual_resume_date = self.actual_resume_date

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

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

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancelled_by_user_id: None | str | Unset
        if isinstance(self.cancelled_by_user_id, Unset):
            cancelled_by_user_id = UNSET
        elif isinstance(self.cancelled_by_user_id, UUID):
            cancelled_by_user_id = str(self.cancelled_by_user_id)
        else:
            cancelled_by_user_id = self.cancelled_by_user_id

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        refund_amount: float | None | Unset
        if isinstance(self.refund_amount, Unset):
            refund_amount = UNSET
        else:
            refund_amount = self.refund_amount

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        member_name: None | str | Unset
        if isinstance(self.member_name, Unset):
            member_name = UNSET
        else:
            member_name = self.member_name

        member_phone: None | str | Unset
        if isinstance(self.member_phone, Unset):
            member_phone = UNSET
        else:
            member_phone = self.member_phone

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

        package_name: None | str | Unset
        if isinstance(self.package_name, Unset):
            package_name = UNSET
        else:
            package_name = self.package_name

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        created_by_code: None | str | Unset
        if isinstance(self.created_by_code, Unset):
            created_by_code = UNSET
        else:
            created_by_code = self.created_by_code

        payment_id: None | str | Unset
        if isinstance(self.payment_id, Unset):
            payment_id = UNSET
        elif isinstance(self.payment_id, UUID):
            payment_id = str(self.payment_id)
        else:
            payment_id = self.payment_id

        payment_code: None | str | Unset
        if isinstance(self.payment_code, Unset):
            payment_code = UNSET
        else:
            payment_code = self.payment_code

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        elif isinstance(self.payment_date, datetime.date):
            payment_date = self.payment_date.isoformat()
        else:
            payment_date = self.payment_date

        contract_terms: None | str | Unset
        if isinstance(self.contract_terms, Unset):
            contract_terms = UNSET
        else:
            contract_terms = self.contract_terms

        contract_terms_html: None | str | Unset
        if isinstance(self.contract_terms_html, Unset):
            contract_terms_html = UNSET
        else:
            contract_terms_html = self.contract_terms_html

        sale_staff_name: None | str | Unset
        if isinstance(self.sale_staff_name, Unset):
            sale_staff_name = UNSET
        else:
            sale_staff_name = self.sale_staff_name

        sale_staff_code: None | str | Unset
        if isinstance(self.sale_staff_code, Unset):
            sale_staff_code = UNSET
        else:
            sale_staff_code = self.sale_staff_code

        pt_staff_name: None | str | Unset
        if isinstance(self.pt_staff_name, Unset):
            pt_staff_name = UNSET
        else:
            pt_staff_name = self.pt_staff_name

        pt_staff_code: None | str | Unset
        if isinstance(self.pt_staff_code, Unset):
            pt_staff_code = UNSET
        else:
            pt_staff_code = self.pt_staff_code

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        updated_by_name: None | str | Unset
        if isinstance(self.updated_by_name, Unset):
            updated_by_name = UNSET
        else:
            updated_by_name = self.updated_by_name

        impact_before: dict[str, Any] | Unset = UNSET
        if not isinstance(self.impact_before, Unset):
            impact_before = self.impact_before.to_dict()

        impact_after: dict[str, Any] | Unset = UNSET
        if not isinstance(self.impact_after, Unset):
            impact_after = self.impact_after.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "subscriptionId": subscription_id,
            "freezeNumber": freeze_number,
            "freezeStart": freeze_start,
            "freezeEnd": freeze_end,
            "freezeDays": freeze_days,
            "status": status,
            "isScheduled": is_scheduled,
            "freezeFee": freeze_fee,
            "vatEnabled": vat_enabled,
            "vatIncluded": vat_included,
            "vatAmount": vat_amount,
            "totalWithVat": total_with_vat,
            "collectedAmount": collected_amount,
            "outstandingAmount": outstanding_amount,
            "isActive": is_active,
            "isCancelled": is_cancelled,
            "createdBy": created_by,
            "createdAt": created_at,
        })
        if actual_resume_date is not UNSET:
            field_dict["actualResumeDate"] = actual_resume_date
        if reason is not UNSET:
            field_dict["reason"] = reason
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancelled_by_user_id is not UNSET:
            field_dict["cancelledByUserId"] = cancelled_by_user_id
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if refund_amount is not UNSET:
            field_dict["refundAmount"] = refund_amount
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if member_name is not UNSET:
            field_dict["memberName"] = member_name
        if member_phone is not UNSET:
            field_dict["memberPhone"] = member_phone
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if package_name is not UNSET:
            field_dict["packageName"] = package_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if code is not UNSET:
            field_dict["code"] = code
        if created_by_code is not UNSET:
            field_dict["createdByCode"] = created_by_code
        if payment_id is not UNSET:
            field_dict["paymentId"] = payment_id
        if payment_code is not UNSET:
            field_dict["paymentCode"] = payment_code
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if contract_terms is not UNSET:
            field_dict["contractTerms"] = contract_terms
        if contract_terms_html is not UNSET:
            field_dict["contractTermsHtml"] = contract_terms_html
        if sale_staff_name is not UNSET:
            field_dict["saleStaffName"] = sale_staff_name
        if sale_staff_code is not UNSET:
            field_dict["saleStaffCode"] = sale_staff_code
        if pt_staff_name is not UNSET:
            field_dict["ptStaffName"] = pt_staff_name
        if pt_staff_code is not UNSET:
            field_dict["ptStaffCode"] = pt_staff_code
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if updated_by_name is not UNSET:
            field_dict["updatedByName"] = updated_by_name
        if impact_before is not UNSET:
            field_dict["impactBefore"] = impact_before
        if impact_after is not UNSET:
            field_dict["impactAfter"] = impact_after

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.activity_impact_snapshot_dto import ActivityImpactSnapshotDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        subscription_id = UUID(d.pop("subscriptionId"))




        freeze_number = d.pop("freezeNumber")

        freeze_start = datetime.date.fromisoformat(d.pop("freezeStart"))




        freeze_end = datetime.date.fromisoformat(d.pop("freezeEnd"))




        freeze_days = d.pop("freezeDays")

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        is_scheduled = d.pop("isScheduled")

        freeze_fee = d.pop("freezeFee")

        vat_enabled = d.pop("vatEnabled")

        vat_included = d.pop("vatIncluded")

        vat_amount = d.pop("vatAmount")

        total_with_vat = d.pop("totalWithVat")

        collected_amount = d.pop("collectedAmount")

        outstanding_amount = d.pop("outstandingAmount")

        is_active = d.pop("isActive")

        is_cancelled = d.pop("isCancelled")

        created_by = UUID(d.pop("createdBy"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_actual_resume_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                actual_resume_date_type_0 = datetime.date.fromisoformat(data)



                return actual_resume_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        actual_resume_date = _parse_actual_resume_date(d.pop("actualResumeDate", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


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


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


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


        def _parse_cancelled_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_by_user_id_type_0 = UUID(data)



                return cancelled_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cancelled_by_user_id = _parse_cancelled_by_user_id(d.pop("cancelledByUserId", UNSET))


        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        def _parse_refund_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        refund_amount = _parse_refund_amount(d.pop("refundAmount", UNSET))


        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_name = _parse_member_name(d.pop("memberName", UNSET))


        def _parse_member_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_phone = _parse_member_phone(d.pop("memberPhone", UNSET))


        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


        def _parse_package_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_name = _parse_package_name(d.pop("packageName", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_created_by_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_code = _parse_created_by_code(d.pop("createdByCode", UNSET))


        def _parse_payment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_id_type_0 = UUID(data)



                return payment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        payment_id = _parse_payment_id(d.pop("paymentId", UNSET))


        def _parse_payment_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_code = _parse_payment_code(d.pop("paymentCode", UNSET))


        def _parse_payment_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_date_type_0 = datetime.date.fromisoformat(data)



                return payment_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        payment_date = _parse_payment_date(d.pop("paymentDate", UNSET))


        def _parse_contract_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_terms = _parse_contract_terms(d.pop("contractTerms", UNSET))


        def _parse_contract_terms_html(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_terms_html = _parse_contract_terms_html(d.pop("contractTermsHtml", UNSET))


        def _parse_sale_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sale_staff_name = _parse_sale_staff_name(d.pop("saleStaffName", UNSET))


        def _parse_sale_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sale_staff_code = _parse_sale_staff_code(d.pop("saleStaffCode", UNSET))


        def _parse_pt_staff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_staff_name = _parse_pt_staff_name(d.pop("ptStaffName", UNSET))


        def _parse_pt_staff_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_staff_code = _parse_pt_staff_code(d.pop("ptStaffCode", UNSET))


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


        def _parse_updated_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_by_name = _parse_updated_by_name(d.pop("updatedByName", UNSET))


        _impact_before = d.pop("impactBefore", UNSET)
        impact_before: ActivityImpactSnapshotDto | Unset
        if isinstance(_impact_before,  Unset):
            impact_before = UNSET
        else:
            impact_before = ActivityImpactSnapshotDto.from_dict(_impact_before)




        _impact_after = d.pop("impactAfter", UNSET)
        impact_after: ActivityImpactSnapshotDto | Unset
        if isinstance(_impact_after,  Unset):
            impact_after = UNSET
        else:
            impact_after = ActivityImpactSnapshotDto.from_dict(_impact_after)




        freeze_record_dto = cls(
            id=id,
            subscription_id=subscription_id,
            freeze_number=freeze_number,
            freeze_start=freeze_start,
            freeze_end=freeze_end,
            freeze_days=freeze_days,
            status=status,
            is_scheduled=is_scheduled,
            freeze_fee=freeze_fee,
            vat_enabled=vat_enabled,
            vat_included=vat_included,
            vat_amount=vat_amount,
            total_with_vat=total_with_vat,
            collected_amount=collected_amount,
            outstanding_amount=outstanding_amount,
            is_active=is_active,
            is_cancelled=is_cancelled,
            created_by=created_by,
            created_at=created_at,
            actual_resume_date=actual_resume_date,
            reason=reason,
            payment_method=payment_method,
            notes=notes,
            vat_percent=vat_percent,
            cancelled_at=cancelled_at,
            cancelled_by_user_id=cancelled_by_user_id,
            cancel_reason=cancel_reason,
            refund_amount=refund_amount,
            created_by_name=created_by_name,
            member_code=member_code,
            member_name=member_name,
            member_phone=member_phone,
            contract_code=contract_code,
            package_name=package_name,
            branch_id=branch_id,
            branch_name=branch_name,
            code=code,
            created_by_code=created_by_code,
            payment_id=payment_id,
            payment_code=payment_code,
            payment_date=payment_date,
            contract_terms=contract_terms,
            contract_terms_html=contract_terms_html,
            sale_staff_name=sale_staff_name,
            sale_staff_code=sale_staff_code,
            pt_staff_name=pt_staff_name,
            pt_staff_code=pt_staff_code,
            updated_at=updated_at,
            updated_by_name=updated_by_name,
            impact_before=impact_before,
            impact_after=impact_after,
        )

        return freeze_record_dto

