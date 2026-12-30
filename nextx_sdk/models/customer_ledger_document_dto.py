from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.customer_ledger_document_entry_dto import CustomerLedgerDocumentEntryDto





T = TypeVar("T", bound="CustomerLedgerDocumentDto")



@_attrs_define
class CustomerLedgerDocumentDto:
    

    doc_type: None | str | Unset = UNSET
    """ Loại chứng từ: `ORDER`, `RETURN`, `RECEIPT`, `OPENING`, `CONTRACT`, `VOUCHER`, `OTHER` """
    doc_code: None | str | Unset = UNSET
    """ Mã chứng từ """
    doc_date: datetime.datetime | Unset = UNSET
    """ Ngày chứng từ """
    last_activity_at: datetime.datetime | None | Unset = UNSET
    """ Hoạt động gần nhất lúc """
    gross_amount: float | Unset = UNSET
    """ Giá trị chứng từ, VND """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    remaining: float | Unset = UNSET
    """ Còn nợ, VND """
    running_balance: float | Unset = UNSET
    """ Số dư luỹ kế, VND """
    entries: list[CustomerLedgerDocumentEntryDto] | None | Unset = UNSET
    """ Các bút toán của chứng từ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_ledger_document_entry_dto import CustomerLedgerDocumentEntryDto # noqa: PLC0415
        doc_type: None | str | Unset
        if isinstance(self.doc_type, Unset):
            doc_type = UNSET
        else:
            doc_type = self.doc_type

        doc_code: None | str | Unset
        if isinstance(self.doc_code, Unset):
            doc_code = UNSET
        else:
            doc_code = self.doc_code

        doc_date: str | Unset = UNSET
        if not isinstance(self.doc_date, Unset):
            doc_date = self.doc_date.isoformat()

        last_activity_at: None | str | Unset
        if isinstance(self.last_activity_at, Unset):
            last_activity_at = UNSET
        elif isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        gross_amount = self.gross_amount

        paid_amount = self.paid_amount

        remaining = self.remaining

        running_balance = self.running_balance

        entries: list[dict[str, Any]] | None | Unset
        if isinstance(self.entries, Unset):
            entries = UNSET
        elif isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = entries_type_0_item_data.to_dict()
                entries.append(entries_type_0_item)


        else:
            entries = self.entries


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if doc_type is not UNSET:
            field_dict["docType"] = doc_type
        if doc_code is not UNSET:
            field_dict["docCode"] = doc_code
        if doc_date is not UNSET:
            field_dict["docDate"] = doc_date
        if last_activity_at is not UNSET:
            field_dict["lastActivityAt"] = last_activity_at
        if gross_amount is not UNSET:
            field_dict["grossAmount"] = gross_amount
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if running_balance is not UNSET:
            field_dict["runningBalance"] = running_balance
        if entries is not UNSET:
            field_dict["entries"] = entries

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_ledger_document_entry_dto import CustomerLedgerDocumentEntryDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_doc_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        doc_type = _parse_doc_type(d.pop("docType", UNSET))


        def _parse_doc_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        doc_code = _parse_doc_code(d.pop("docCode", UNSET))


        _doc_date = d.pop("docDate", UNSET)
        doc_date: datetime.datetime | Unset
        if isinstance(_doc_date,  Unset):
            doc_date = UNSET
        else:
            doc_date = datetime.datetime.fromisoformat(_doc_date)




        def _parse_last_activity_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_activity_at = _parse_last_activity_at(d.pop("lastActivityAt", UNSET))


        gross_amount = d.pop("grossAmount", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        remaining = d.pop("remaining", UNSET)

        running_balance = d.pop("runningBalance", UNSET)

        def _parse_entries(data: object) -> list[CustomerLedgerDocumentEntryDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in (_entries_type_0):
                    entries_type_0_item = CustomerLedgerDocumentEntryDto.from_dict(entries_type_0_item_data)



                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomerLedgerDocumentEntryDto] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))


        customer_ledger_document_dto = cls(
            doc_type=doc_type,
            doc_code=doc_code,
            doc_date=doc_date,
            last_activity_at=last_activity_at,
            gross_amount=gross_amount,
            paid_amount=paid_amount,
            remaining=remaining,
            running_balance=running_balance,
            entries=entries,
        )

        return customer_ledger_document_dto

