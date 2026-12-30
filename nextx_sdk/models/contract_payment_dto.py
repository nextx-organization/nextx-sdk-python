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
  from ..models.contract_payment_fund_receipt_dto import ContractPaymentFundReceiptDto
  from ..models.payment_sale_allocation_dto import PaymentSaleAllocationDto





T = TypeVar("T", bound="ContractPaymentDto")



@_attrs_define
class ContractPaymentDto:
    

    id: UUID
    """ Id bản ghi """
    payment_number: int
    """ Số lần thanh toán """
    amount: float
    """ Số tiền, VND """
    payment_method: None | str
    """ Cách thanh toán """
    created_by: UUID
    """ Id người tạo """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    payment_code: None | str
    """ Mã thanh toán """
    status: None | str
    """ Trạng thái """
    is_deleted: bool
    """ Đã xoá """
    advance_amount: float
    """ Tiền trả trước, VND """
    advance_used: float
    """ Tiền trả trước đã dùng, VND """
    is_advance_application: bool
    """ Là lần dùng tiền trả trước """
    commission_settled: bool
    """ Đã tính hoa hồng """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    e_invoice_transaction_id: None | Unset | UUID = UNSET
    """ Mã giao dịch hoá đơn điện tử """
    payment_breakdown_json: None | str | Unset = UNSET
    """ Chia tiền theo cách trả, dạng JSON """
    fund_receipt_code: None | str | Unset = UNSET
    """ Mã phiếu thu quỹ """
    payment_date: datetime.date | None | Unset = UNSET
    """ Ngày thanh toán """
    collected_date: datetime.date | None | Unset = UNSET
    """ Ngày thu """
    sale_allocations: list[PaymentSaleAllocationDto] | None | Unset = UNSET
    """ Chia doanh số cho nhân viên bán """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    payment_kind: None | str | Unset = UNSET
    """ Loại thanh toán """
    payment_kind_index: int | None | Unset = UNSET
    fund_receipts: list[ContractPaymentFundReceiptDto] | None | Unset = UNSET
    """ Các phiếu thu quỹ """
    source_gateway: None | str | Unset = UNSET
    """ Cổng thanh toán """
    payment_instrument_detail: None | str | Unset = UNSET
    bank_reference: None | str | Unset = UNSET
    """ Mã tham chiếu ngân hàng """
    counter_account_name: None | str | Unset = UNSET
    """ Tên tài khoản đối ứng """
    bank_transaction_id: None | Unset | UUID = UNSET
    """ Mã giao dịch ngân hàng """
    is_partial_payment: bool | None | Unset = UNSET
    """ Là thanh toán một phần """
    paid_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm thanh toán """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_payment_fund_receipt_dto import ContractPaymentFundReceiptDto # noqa: PLC0415
        from ..models.payment_sale_allocation_dto import PaymentSaleAllocationDto # noqa: PLC0415
        id = str(self.id)

        payment_number = self.payment_number

        amount = self.amount

        payment_method: None | str
        payment_method = self.payment_method

        created_by = str(self.created_by)

        created_at = self.created_at.isoformat()

        payment_code: None | str
        payment_code = self.payment_code

        status: None | str
        status = self.status

        is_deleted = self.is_deleted

        advance_amount = self.advance_amount

        advance_used = self.advance_used

        is_advance_application = self.is_advance_application

        commission_settled = self.commission_settled

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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

        e_invoice_transaction_id: None | str | Unset
        if isinstance(self.e_invoice_transaction_id, Unset):
            e_invoice_transaction_id = UNSET
        elif isinstance(self.e_invoice_transaction_id, UUID):
            e_invoice_transaction_id = str(self.e_invoice_transaction_id)
        else:
            e_invoice_transaction_id = self.e_invoice_transaction_id

        payment_breakdown_json: None | str | Unset
        if isinstance(self.payment_breakdown_json, Unset):
            payment_breakdown_json = UNSET
        else:
            payment_breakdown_json = self.payment_breakdown_json

        fund_receipt_code: None | str | Unset
        if isinstance(self.fund_receipt_code, Unset):
            fund_receipt_code = UNSET
        else:
            fund_receipt_code = self.fund_receipt_code

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        elif isinstance(self.payment_date, datetime.date):
            payment_date = self.payment_date.isoformat()
        else:
            payment_date = self.payment_date

        collected_date: None | str | Unset
        if isinstance(self.collected_date, Unset):
            collected_date = UNSET
        elif isinstance(self.collected_date, datetime.date):
            collected_date = self.collected_date.isoformat()
        else:
            collected_date = self.collected_date

        sale_allocations: list[dict[str, Any]] | None | Unset
        if isinstance(self.sale_allocations, Unset):
            sale_allocations = UNSET
        elif isinstance(self.sale_allocations, list):
            sale_allocations = []
            for sale_allocations_type_0_item_data in self.sale_allocations:
                sale_allocations_type_0_item = sale_allocations_type_0_item_data.to_dict()
                sale_allocations.append(sale_allocations_type_0_item)


        else:
            sale_allocations = self.sale_allocations

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        payment_kind: None | str | Unset
        if isinstance(self.payment_kind, Unset):
            payment_kind = UNSET
        else:
            payment_kind = self.payment_kind

        payment_kind_index: int | None | Unset
        if isinstance(self.payment_kind_index, Unset):
            payment_kind_index = UNSET
        else:
            payment_kind_index = self.payment_kind_index

        fund_receipts: list[dict[str, Any]] | None | Unset
        if isinstance(self.fund_receipts, Unset):
            fund_receipts = UNSET
        elif isinstance(self.fund_receipts, list):
            fund_receipts = []
            for fund_receipts_type_0_item_data in self.fund_receipts:
                fund_receipts_type_0_item = fund_receipts_type_0_item_data.to_dict()
                fund_receipts.append(fund_receipts_type_0_item)


        else:
            fund_receipts = self.fund_receipts

        source_gateway: None | str | Unset
        if isinstance(self.source_gateway, Unset):
            source_gateway = UNSET
        else:
            source_gateway = self.source_gateway

        payment_instrument_detail: None | str | Unset
        if isinstance(self.payment_instrument_detail, Unset):
            payment_instrument_detail = UNSET
        else:
            payment_instrument_detail = self.payment_instrument_detail

        bank_reference: None | str | Unset
        if isinstance(self.bank_reference, Unset):
            bank_reference = UNSET
        else:
            bank_reference = self.bank_reference

        counter_account_name: None | str | Unset
        if isinstance(self.counter_account_name, Unset):
            counter_account_name = UNSET
        else:
            counter_account_name = self.counter_account_name

        bank_transaction_id: None | str | Unset
        if isinstance(self.bank_transaction_id, Unset):
            bank_transaction_id = UNSET
        elif isinstance(self.bank_transaction_id, UUID):
            bank_transaction_id = str(self.bank_transaction_id)
        else:
            bank_transaction_id = self.bank_transaction_id

        is_partial_payment: bool | None | Unset
        if isinstance(self.is_partial_payment, Unset):
            is_partial_payment = UNSET
        else:
            is_partial_payment = self.is_partial_payment

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        elif isinstance(self.paid_at, datetime.datetime):
            paid_at = self.paid_at.isoformat()
        else:
            paid_at = self.paid_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "paymentNumber": payment_number,
            "amount": amount,
            "paymentMethod": payment_method,
            "createdBy": created_by,
            "createdAt": created_at,
            "paymentCode": payment_code,
            "status": status,
            "isDeleted": is_deleted,
            "advanceAmount": advance_amount,
            "advanceUsed": advance_used,
            "isAdvanceApplication": is_advance_application,
            "commissionSettled": commission_settled,
        })
        if notes is not UNSET:
            field_dict["notes"] = notes
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if e_invoice_transaction_id is not UNSET:
            field_dict["eInvoiceTransactionId"] = e_invoice_transaction_id
        if payment_breakdown_json is not UNSET:
            field_dict["paymentBreakdownJson"] = payment_breakdown_json
        if fund_receipt_code is not UNSET:
            field_dict["fundReceiptCode"] = fund_receipt_code
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if collected_date is not UNSET:
            field_dict["collectedDate"] = collected_date
        if sale_allocations is not UNSET:
            field_dict["saleAllocations"] = sale_allocations
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if payment_kind is not UNSET:
            field_dict["paymentKind"] = payment_kind
        if payment_kind_index is not UNSET:
            field_dict["paymentKindIndex"] = payment_kind_index
        if fund_receipts is not UNSET:
            field_dict["fundReceipts"] = fund_receipts
        if source_gateway is not UNSET:
            field_dict["sourceGateway"] = source_gateway
        if payment_instrument_detail is not UNSET:
            field_dict["paymentInstrumentDetail"] = payment_instrument_detail
        if bank_reference is not UNSET:
            field_dict["bankReference"] = bank_reference
        if counter_account_name is not UNSET:
            field_dict["counterAccountName"] = counter_account_name
        if bank_transaction_id is not UNSET:
            field_dict["bankTransactionId"] = bank_transaction_id
        if is_partial_payment is not UNSET:
            field_dict["isPartialPayment"] = is_partial_payment
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_payment_fund_receipt_dto import ContractPaymentFundReceiptDto # noqa: PLC0415
        from ..models.payment_sale_allocation_dto import PaymentSaleAllocationDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        payment_number = d.pop("paymentNumber")

        amount = d.pop("amount")

        def _parse_payment_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod"))


        created_by = UUID(d.pop("createdBy"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_payment_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payment_code = _parse_payment_code(d.pop("paymentCode"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        is_deleted = d.pop("isDeleted")

        advance_amount = d.pop("advanceAmount")

        advance_used = d.pop("advanceUsed")

        is_advance_application = d.pop("isAdvanceApplication")

        commission_settled = d.pop("commissionSettled")

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_e_invoice_transaction_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                e_invoice_transaction_id_type_0 = UUID(data)



                return e_invoice_transaction_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        e_invoice_transaction_id = _parse_e_invoice_transaction_id(d.pop("eInvoiceTransactionId", UNSET))


        def _parse_payment_breakdown_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_breakdown_json = _parse_payment_breakdown_json(d.pop("paymentBreakdownJson", UNSET))


        def _parse_fund_receipt_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fund_receipt_code = _parse_fund_receipt_code(d.pop("fundReceiptCode", UNSET))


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


        def _parse_collected_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                collected_date_type_0 = datetime.date.fromisoformat(data)



                return collected_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        collected_date = _parse_collected_date(d.pop("collectedDate", UNSET))


        def _parse_sale_allocations(data: object) -> list[PaymentSaleAllocationDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sale_allocations_type_0 = []
                _sale_allocations_type_0 = data
                for sale_allocations_type_0_item_data in (_sale_allocations_type_0):
                    sale_allocations_type_0_item = PaymentSaleAllocationDto.from_dict(sale_allocations_type_0_item_data)



                    sale_allocations_type_0.append(sale_allocations_type_0_item)

                return sale_allocations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PaymentSaleAllocationDto] | None | Unset, data)

        sale_allocations = _parse_sale_allocations(d.pop("saleAllocations", UNSET))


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


        def _parse_payment_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_kind = _parse_payment_kind(d.pop("paymentKind", UNSET))


        def _parse_payment_kind_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payment_kind_index = _parse_payment_kind_index(d.pop("paymentKindIndex", UNSET))


        def _parse_fund_receipts(data: object) -> list[ContractPaymentFundReceiptDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fund_receipts_type_0 = []
                _fund_receipts_type_0 = data
                for fund_receipts_type_0_item_data in (_fund_receipts_type_0):
                    fund_receipts_type_0_item = ContractPaymentFundReceiptDto.from_dict(fund_receipts_type_0_item_data)



                    fund_receipts_type_0.append(fund_receipts_type_0_item)

                return fund_receipts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractPaymentFundReceiptDto] | None | Unset, data)

        fund_receipts = _parse_fund_receipts(d.pop("fundReceipts", UNSET))


        def _parse_source_gateway(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_gateway = _parse_source_gateway(d.pop("sourceGateway", UNSET))


        def _parse_payment_instrument_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_instrument_detail = _parse_payment_instrument_detail(d.pop("paymentInstrumentDetail", UNSET))


        def _parse_bank_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_reference = _parse_bank_reference(d.pop("bankReference", UNSET))


        def _parse_counter_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        counter_account_name = _parse_counter_account_name(d.pop("counterAccountName", UNSET))


        def _parse_bank_transaction_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bank_transaction_id_type_0 = UUID(data)



                return bank_transaction_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bank_transaction_id = _parse_bank_transaction_id(d.pop("bankTransactionId", UNSET))


        def _parse_is_partial_payment(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_partial_payment = _parse_is_partial_payment(d.pop("isPartialPayment", UNSET))


        def _parse_paid_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_at_type_0 = datetime.datetime.fromisoformat(data)



                return paid_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paid_at = _parse_paid_at(d.pop("paidAt", UNSET))


        contract_payment_dto = cls(
            id=id,
            payment_number=payment_number,
            amount=amount,
            payment_method=payment_method,
            created_by=created_by,
            created_at=created_at,
            payment_code=payment_code,
            status=status,
            is_deleted=is_deleted,
            advance_amount=advance_amount,
            advance_used=advance_used,
            is_advance_application=is_advance_application,
            commission_settled=commission_settled,
            notes=notes,
            cancelled_at=cancelled_at,
            cancel_reason=cancel_reason,
            e_invoice_transaction_id=e_invoice_transaction_id,
            payment_breakdown_json=payment_breakdown_json,
            fund_receipt_code=fund_receipt_code,
            payment_date=payment_date,
            collected_date=collected_date,
            sale_allocations=sale_allocations,
            branch_id=branch_id,
            payment_kind=payment_kind,
            payment_kind_index=payment_kind_index,
            fund_receipts=fund_receipts,
            source_gateway=source_gateway,
            payment_instrument_detail=payment_instrument_detail,
            bank_reference=bank_reference,
            counter_account_name=counter_account_name,
            bank_transaction_id=bank_transaction_id,
            is_partial_payment=is_partial_payment,
            paid_at=paid_at,
        )

        return contract_payment_dto

