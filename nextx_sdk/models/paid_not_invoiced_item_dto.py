from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.paid_not_invoiced_item_dto_status import check_paid_not_invoiced_item_dto_status
from ..models.paid_not_invoiced_item_dto_status import PaidNotInvoicedItemDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PaidNotInvoicedItemDto")



@_attrs_define
class PaidNotInvoicedItemDto:
    

    invoice_id: UUID | Unset = UNSET
    reference_type: None | str | Unset = UNSET
    """ Loại chứng từ liên quan """
    reference_id: UUID | Unset = UNSET
    """ Id chứng từ liên quan """
    reference_code: None | str | Unset = UNSET
    """ Mã chứng từ liên quan """
    buyer_name: None | str | Unset = UNSET
    """ Tên người mua """
    total: float | Unset = UNSET
    """ Tổng cộng """
    status: PaidNotInvoicedItemDtoStatus | Unset = UNSET
    """ Trạng thái """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    error_message: None | str | Unset = UNSET
    """ Nội dung lỗi """
    stuck_reason: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        invoice_id: str | Unset = UNSET
        if not isinstance(self.invoice_id, Unset):
            invoice_id = str(self.invoice_id)

        reference_type: None | str | Unset
        if isinstance(self.reference_type, Unset):
            reference_type = UNSET
        else:
            reference_type = self.reference_type

        reference_id: str | Unset = UNSET
        if not isinstance(self.reference_id, Unset):
            reference_id = str(self.reference_id)

        reference_code: None | str | Unset
        if isinstance(self.reference_code, Unset):
            reference_code = UNSET
        else:
            reference_code = self.reference_code

        buyer_name: None | str | Unset
        if isinstance(self.buyer_name, Unset):
            buyer_name = UNSET
        else:
            buyer_name = self.buyer_name

        total = self.total

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        stuck_reason: None | str | Unset
        if isinstance(self.stuck_reason, Unset):
            stuck_reason = UNSET
        else:
            stuck_reason = self.stuck_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if reference_type is not UNSET:
            field_dict["referenceType"] = reference_type
        if reference_id is not UNSET:
            field_dict["referenceId"] = reference_id
        if reference_code is not UNSET:
            field_dict["referenceCode"] = reference_code
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if total is not UNSET:
            field_dict["total"] = total
        if status is not UNSET:
            field_dict["status"] = status
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if stuck_reason is not UNSET:
            field_dict["stuckReason"] = stuck_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _invoice_id = d.pop("invoiceId", UNSET)
        invoice_id: UUID | Unset
        if isinstance(_invoice_id,  Unset):
            invoice_id = UNSET
        else:
            invoice_id = UUID(_invoice_id)




        def _parse_reference_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_type = _parse_reference_type(d.pop("referenceType", UNSET))


        _reference_id = d.pop("referenceId", UNSET)
        reference_id: UUID | Unset
        if isinstance(_reference_id,  Unset):
            reference_id = UNSET
        else:
            reference_id = UUID(_reference_id)




        def _parse_reference_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_code = _parse_reference_code(d.pop("referenceCode", UNSET))


        def _parse_buyer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buyer_name = _parse_buyer_name(d.pop("buyerName", UNSET))


        total = d.pop("total", UNSET)

        _status = d.pop("status", UNSET)
        status: PaidNotInvoicedItemDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_paid_not_invoiced_item_dto_status(_status)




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


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        def _parse_stuck_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stuck_reason = _parse_stuck_reason(d.pop("stuckReason", UNSET))


        paid_not_invoiced_item_dto = cls(
            invoice_id=invoice_id,
            reference_type=reference_type,
            reference_id=reference_id,
            reference_code=reference_code,
            buyer_name=buyer_name,
            total=total,
            status=status,
            branch_id=branch_id,
            created_at=created_at,
            error_message=error_message,
            stuck_reason=stuck_reason,
        )

        return paid_not_invoiced_item_dto

