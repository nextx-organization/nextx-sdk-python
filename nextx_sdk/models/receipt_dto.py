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
  from ..models.payment_detail_dto import PaymentDetailDto





T = TypeVar("T", bound="ReceiptDto")



@_attrs_define
class ReceiptDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu """
    receipt_type: None | str | Unset = UNSET
    """ Loại phiếu thu """
    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    member_name: None | str | Unset = UNSET
    """ Tên hội viên """
    membership_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    total_amount: int | Unset = UNSET
    """ Tổng tiền, VND """
    payment_details: list[PaymentDetailDto] | None | Unset = UNSET
    """ Chi tiết thanh toán """
    source_ref: None | str | Unset = UNSET
    """ Mã tham chiếu của nguồn """
    receipt_date: datetime.date | Unset = UNSET
    """ Ngày thu """
    einvoice_status: None | str | Unset = UNSET
    """ Trạng thái hoá đơn điện tử """
    einvoice_number: None | str | Unset = UNSET
    """ Số hoá đơn điện tử """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    vat_percent: int | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_amount: int | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    subtotal_amount: int | Unset = UNSET
    """ Tạm tính, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.payment_detail_dto import PaymentDetailDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        receipt_code: None | str | Unset
        if isinstance(self.receipt_code, Unset):
            receipt_code = UNSET
        else:
            receipt_code = self.receipt_code

        receipt_type: None | str | Unset
        if isinstance(self.receipt_type, Unset):
            receipt_type = UNSET
        else:
            receipt_type = self.receipt_type

        member_id: None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        elif isinstance(self.member_id, UUID):
            member_id = str(self.member_id)
        else:
            member_id = self.member_id

        member_name: None | str | Unset
        if isinstance(self.member_name, Unset):
            member_name = UNSET
        else:
            member_name = self.member_name

        membership_code: None | str | Unset
        if isinstance(self.membership_code, Unset):
            membership_code = UNSET
        else:
            membership_code = self.membership_code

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

        total_amount = self.total_amount

        payment_details: list[dict[str, Any]] | None | Unset
        if isinstance(self.payment_details, Unset):
            payment_details = UNSET
        elif isinstance(self.payment_details, list):
            payment_details = []
            for payment_details_type_0_item_data in self.payment_details:
                payment_details_type_0_item = payment_details_type_0_item_data.to_dict()
                payment_details.append(payment_details_type_0_item)


        else:
            payment_details = self.payment_details

        source_ref: None | str | Unset
        if isinstance(self.source_ref, Unset):
            source_ref = UNSET
        else:
            source_ref = self.source_ref

        receipt_date: str | Unset = UNSET
        if not isinstance(self.receipt_date, Unset):
            receipt_date = self.receipt_date.isoformat()

        einvoice_status: None | str | Unset
        if isinstance(self.einvoice_status, Unset):
            einvoice_status = UNSET
        else:
            einvoice_status = self.einvoice_status

        einvoice_number: None | str | Unset
        if isinstance(self.einvoice_number, Unset):
            einvoice_number = UNSET
        else:
            einvoice_number = self.einvoice_number

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        vat_percent: int | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        vat_amount = self.vat_amount

        subtotal_amount = self.subtotal_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if receipt_code is not UNSET:
            field_dict["receiptCode"] = receipt_code
        if receipt_type is not UNSET:
            field_dict["receiptType"] = receipt_type
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if member_name is not UNSET:
            field_dict["memberName"] = member_name
        if membership_code is not UNSET:
            field_dict["membershipCode"] = membership_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if payment_details is not UNSET:
            field_dict["paymentDetails"] = payment_details
        if source_ref is not UNSET:
            field_dict["sourceRef"] = source_ref
        if receipt_date is not UNSET:
            field_dict["receiptDate"] = receipt_date
        if einvoice_status is not UNSET:
            field_dict["einvoiceStatus"] = einvoice_status
        if einvoice_number is not UNSET:
            field_dict["einvoiceNumber"] = einvoice_number
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if subtotal_amount is not UNSET:
            field_dict["subtotalAmount"] = subtotal_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_detail_dto import PaymentDetailDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_code = _parse_receipt_code(d.pop("receiptCode", UNSET))


        def _parse_receipt_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_type = _parse_receipt_type(d.pop("receiptType", UNSET))


        def _parse_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_id_type_0 = UUID(data)



                return member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        member_id = _parse_member_id(d.pop("memberId", UNSET))


        def _parse_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_name = _parse_member_name(d.pop("memberName", UNSET))


        def _parse_membership_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        membership_code = _parse_membership_code(d.pop("membershipCode", UNSET))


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


        total_amount = d.pop("totalAmount", UNSET)

        def _parse_payment_details(data: object) -> list[PaymentDetailDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payment_details_type_0 = []
                _payment_details_type_0 = data
                for payment_details_type_0_item_data in (_payment_details_type_0):
                    payment_details_type_0_item = PaymentDetailDto.from_dict(payment_details_type_0_item_data)



                    payment_details_type_0.append(payment_details_type_0_item)

                return payment_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PaymentDetailDto] | None | Unset, data)

        payment_details = _parse_payment_details(d.pop("paymentDetails", UNSET))


        def _parse_source_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_ref = _parse_source_ref(d.pop("sourceRef", UNSET))


        _receipt_date = d.pop("receiptDate", UNSET)
        receipt_date: datetime.date | Unset
        if isinstance(_receipt_date,  Unset):
            receipt_date = UNSET
        else:
            receipt_date = datetime.date.fromisoformat(_receipt_date)




        def _parse_einvoice_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        einvoice_status = _parse_einvoice_status(d.pop("einvoiceStatus", UNSET))


        def _parse_einvoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        einvoice_number = _parse_einvoice_number(d.pop("einvoiceNumber", UNSET))


        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_vat_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        vat_amount = d.pop("vatAmount", UNSET)

        subtotal_amount = d.pop("subtotalAmount", UNSET)

        receipt_dto = cls(
            id=id,
            receipt_code=receipt_code,
            receipt_type=receipt_type,
            member_id=member_id,
            member_name=member_name,
            membership_code=membership_code,
            branch_id=branch_id,
            branch_name=branch_name,
            total_amount=total_amount,
            payment_details=payment_details,
            source_ref=source_ref,
            receipt_date=receipt_date,
            einvoice_status=einvoice_status,
            einvoice_number=einvoice_number,
            created_by=created_by,
            created_by_name=created_by_name,
            created_at=created_at,
            vat_percent=vat_percent,
            vat_amount=vat_amount,
            subtotal_amount=subtotal_amount,
        )

        return receipt_dto

