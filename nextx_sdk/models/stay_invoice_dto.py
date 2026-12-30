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






T = TypeVar("T", bound="StayInvoiceDto")



@_attrs_define
class StayInvoiceDto:
    

    reservation_id: UUID | Unset = UNSET
    """ Id đặt phòng """
    reservation_code: None | str | Unset = UNSET
    """ Mã đặt phòng """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    checked_out_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm trả phòng """
    folio_id: UUID | Unset = UNSET
    """ Id phiếu tính tiền """
    folio_number: int | Unset = UNSET
    """ Số thứ tự phiếu tính tiền """
    payer_name: None | str | Unset = UNSET
    """ Tên người trả tiền """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    total: float | Unset = UNSET
    """ Tổng tiền, VND """
    debt: float | Unset = UNSET
    """ Nợ còn lại, VND """
    state: None | str | Unset = UNSET
    """ Tình trạng hoá đơn: `issued` đã phát hành, `error` lỗi, `cancelled` đã huỷ, `waiting` đang chờ """
    invoice_id: None | Unset | UUID = UNSET
    """ Id hoá đơn điện tử """
    number: None | str | Unset = UNSET
    """ Số hoá đơn """
    issued_at: datetime.datetime | None | Unset = UNSET
    """ Phát hành lúc """
    error: None | str | Unset = UNSET
    """ Nội dung lỗi """





    def to_dict(self) -> dict[str, Any]:
        reservation_id: str | Unset = UNSET
        if not isinstance(self.reservation_id, Unset):
            reservation_id = str(self.reservation_id)

        reservation_code: None | str | Unset
        if isinstance(self.reservation_code, Unset):
            reservation_code = UNSET
        else:
            reservation_code = self.reservation_code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        checked_out_at: None | str | Unset
        if isinstance(self.checked_out_at, Unset):
            checked_out_at = UNSET
        elif isinstance(self.checked_out_at, datetime.datetime):
            checked_out_at = self.checked_out_at.isoformat()
        else:
            checked_out_at = self.checked_out_at

        folio_id: str | Unset = UNSET
        if not isinstance(self.folio_id, Unset):
            folio_id = str(self.folio_id)

        folio_number = self.folio_number

        payer_name: None | str | Unset
        if isinstance(self.payer_name, Unset):
            payer_name = UNSET
        else:
            payer_name = self.payer_name

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        total = self.total

        debt = self.debt

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        invoice_id: None | str | Unset
        if isinstance(self.invoice_id, Unset):
            invoice_id = UNSET
        elif isinstance(self.invoice_id, UUID):
            invoice_id = str(self.invoice_id)
        else:
            invoice_id = self.invoice_id

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        issued_at: None | str | Unset
        if isinstance(self.issued_at, Unset):
            issued_at = UNSET
        elif isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if reservation_id is not UNSET:
            field_dict["reservationId"] = reservation_id
        if reservation_code is not UNSET:
            field_dict["reservationCode"] = reservation_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if checked_out_at is not UNSET:
            field_dict["checkedOutAt"] = checked_out_at
        if folio_id is not UNSET:
            field_dict["folioId"] = folio_id
        if folio_number is not UNSET:
            field_dict["folioNumber"] = folio_number
        if payer_name is not UNSET:
            field_dict["payerName"] = payer_name
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if total is not UNSET:
            field_dict["total"] = total
        if debt is not UNSET:
            field_dict["debt"] = debt
        if state is not UNSET:
            field_dict["state"] = state
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if number is not UNSET:
            field_dict["number"] = number
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _reservation_id = d.pop("reservationId", UNSET)
        reservation_id: UUID | Unset
        if isinstance(_reservation_id,  Unset):
            reservation_id = UNSET
        else:
            reservation_id = UUID(_reservation_id)




        def _parse_reservation_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_code = _parse_reservation_code(d.pop("reservationCode", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_checked_out_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_out_at_type_0 = datetime.datetime.fromisoformat(data)



                return checked_out_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checked_out_at = _parse_checked_out_at(d.pop("checkedOutAt", UNSET))


        _folio_id = d.pop("folioId", UNSET)
        folio_id: UUID | Unset
        if isinstance(_folio_id,  Unset):
            folio_id = UNSET
        else:
            folio_id = UUID(_folio_id)




        folio_number = d.pop("folioNumber", UNSET)

        def _parse_payer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payer_name = _parse_payer_name(d.pop("payerName", UNSET))


        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        total = d.pop("total", UNSET)

        debt = d.pop("debt", UNSET)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))


        def _parse_invoice_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_id_type_0 = UUID(data)



                return invoice_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        invoice_id = _parse_invoice_id(d.pop("invoiceId", UNSET))


        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        def _parse_issued_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_at_type_0 = datetime.datetime.fromisoformat(data)



                return issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        issued_at = _parse_issued_at(d.pop("issuedAt", UNSET))


        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        stay_invoice_dto = cls(
            reservation_id=reservation_id,
            reservation_code=reservation_code,
            branch_id=branch_id,
            checked_out_at=checked_out_at,
            folio_id=folio_id,
            folio_number=folio_number,
            payer_name=payer_name,
            contact_id=contact_id,
            order_id=order_id,
            order_code=order_code,
            total=total,
            debt=debt,
            state=state,
            invoice_id=invoice_id,
            number=number,
            issued_at=issued_at,
            error=error,
        )

        return stay_invoice_dto

