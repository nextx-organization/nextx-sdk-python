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






T = TypeVar("T", bound="BankLineDto")



@_attrs_define
class BankLineDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    statement_id: UUID | Unset = UNSET
    """ Id sao kê ngân hàng """
    fund_account_id: UUID | Unset = UNSET
    """ Id quỹ hoặc tài khoản tiền """
    line_no: int | Unset = UNSET
    """ Số thứ tự dòng """
    tx_date: datetime.date | Unset = UNSET
    """ Ngày giao dịch """
    direction: None | str | Unset = UNSET
    """ Chiều """
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    description: None | str | Unset = UNSET
    """ Mô tả """
    reference: None | str | Unset = UNSET
    """ Mã tham chiếu """
    balance_after: float | None | Unset = UNSET
    """ Số dư sau giao dịch, VND """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    matched_tx_id: None | Unset | UUID = UNSET
    """ Id giao dịch đã khớp """
    matched_tx_date: datetime.date | None | Unset = UNSET
    """ Ngày của giao dịch đã khớp """
    matched_tx_description: None | str | Unset = UNSET
    """ Nội dung giao dịch đã khớp """
    voucher_id: None | Unset | UUID = UNSET
    """ Id chứng từ """
    voucher_number: None | str | Unset = UNSET
    """ Số chứng từ """
    counter_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản đối ứng """
    counter_account_number: None | str | Unset = UNSET
    """ Số tài khoản đối ứng """
    object_type: None | str | Unset = UNSET
    """ Loại đối tượng công nợ """
    object_id: None | Unset | UUID = UNSET
    """ Id đối tượng công nợ """
    rule_id: None | Unset | UUID = UNSET
    """ Id luật đã áp """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    object_name: None | str | Unset = UNSET
    """ Tên đối tượng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        statement_id: str | Unset = UNSET
        if not isinstance(self.statement_id, Unset):
            statement_id = str(self.statement_id)

        fund_account_id: str | Unset = UNSET
        if not isinstance(self.fund_account_id, Unset):
            fund_account_id = str(self.fund_account_id)

        line_no = self.line_no

        tx_date: str | Unset = UNSET
        if not isinstance(self.tx_date, Unset):
            tx_date = self.tx_date.isoformat()

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        amount = self.amount

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        balance_after: float | None | Unset
        if isinstance(self.balance_after, Unset):
            balance_after = UNSET
        else:
            balance_after = self.balance_after

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        matched_tx_id: None | str | Unset
        if isinstance(self.matched_tx_id, Unset):
            matched_tx_id = UNSET
        elif isinstance(self.matched_tx_id, UUID):
            matched_tx_id = str(self.matched_tx_id)
        else:
            matched_tx_id = self.matched_tx_id

        matched_tx_date: None | str | Unset
        if isinstance(self.matched_tx_date, Unset):
            matched_tx_date = UNSET
        elif isinstance(self.matched_tx_date, datetime.date):
            matched_tx_date = self.matched_tx_date.isoformat()
        else:
            matched_tx_date = self.matched_tx_date

        matched_tx_description: None | str | Unset
        if isinstance(self.matched_tx_description, Unset):
            matched_tx_description = UNSET
        else:
            matched_tx_description = self.matched_tx_description

        voucher_id: None | str | Unset
        if isinstance(self.voucher_id, Unset):
            voucher_id = UNSET
        elif isinstance(self.voucher_id, UUID):
            voucher_id = str(self.voucher_id)
        else:
            voucher_id = self.voucher_id

        voucher_number: None | str | Unset
        if isinstance(self.voucher_number, Unset):
            voucher_number = UNSET
        else:
            voucher_number = self.voucher_number

        counter_account_id: None | str | Unset
        if isinstance(self.counter_account_id, Unset):
            counter_account_id = UNSET
        elif isinstance(self.counter_account_id, UUID):
            counter_account_id = str(self.counter_account_id)
        else:
            counter_account_id = self.counter_account_id

        counter_account_number: None | str | Unset
        if isinstance(self.counter_account_number, Unset):
            counter_account_number = UNSET
        else:
            counter_account_number = self.counter_account_number

        object_type: None | str | Unset
        if isinstance(self.object_type, Unset):
            object_type = UNSET
        else:
            object_type = self.object_type

        object_id: None | str | Unset
        if isinstance(self.object_id, Unset):
            object_id = UNSET
        elif isinstance(self.object_id, UUID):
            object_id = str(self.object_id)
        else:
            object_id = self.object_id

        rule_id: None | str | Unset
        if isinstance(self.rule_id, Unset):
            rule_id = UNSET
        elif isinstance(self.rule_id, UUID):
            rule_id = str(self.rule_id)
        else:
            rule_id = self.rule_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        object_name: None | str | Unset
        if isinstance(self.object_name, Unset):
            object_name = UNSET
        else:
            object_name = self.object_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if statement_id is not UNSET:
            field_dict["statementId"] = statement_id
        if fund_account_id is not UNSET:
            field_dict["fundAccountId"] = fund_account_id
        if line_no is not UNSET:
            field_dict["lineNo"] = line_no
        if tx_date is not UNSET:
            field_dict["txDate"] = tx_date
        if direction is not UNSET:
            field_dict["direction"] = direction
        if amount is not UNSET:
            field_dict["amount"] = amount
        if description is not UNSET:
            field_dict["description"] = description
        if reference is not UNSET:
            field_dict["reference"] = reference
        if balance_after is not UNSET:
            field_dict["balanceAfter"] = balance_after
        if status is not UNSET:
            field_dict["status"] = status
        if matched_tx_id is not UNSET:
            field_dict["matchedTxId"] = matched_tx_id
        if matched_tx_date is not UNSET:
            field_dict["matchedTxDate"] = matched_tx_date
        if matched_tx_description is not UNSET:
            field_dict["matchedTxDescription"] = matched_tx_description
        if voucher_id is not UNSET:
            field_dict["voucherId"] = voucher_id
        if voucher_number is not UNSET:
            field_dict["voucherNumber"] = voucher_number
        if counter_account_id is not UNSET:
            field_dict["counterAccountId"] = counter_account_id
        if counter_account_number is not UNSET:
            field_dict["counterAccountNumber"] = counter_account_number
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if rule_id is not UNSET:
            field_dict["ruleId"] = rule_id
        if note is not UNSET:
            field_dict["note"] = note
        if object_name is not UNSET:
            field_dict["objectName"] = object_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _statement_id = d.pop("statementId", UNSET)
        statement_id: UUID | Unset
        if isinstance(_statement_id,  Unset):
            statement_id = UNSET
        else:
            statement_id = UUID(_statement_id)




        _fund_account_id = d.pop("fundAccountId", UNSET)
        fund_account_id: UUID | Unset
        if isinstance(_fund_account_id,  Unset):
            fund_account_id = UNSET
        else:
            fund_account_id = UUID(_fund_account_id)




        line_no = d.pop("lineNo", UNSET)

        _tx_date = d.pop("txDate", UNSET)
        tx_date: datetime.date | Unset
        if isinstance(_tx_date,  Unset):
            tx_date = UNSET
        else:
            tx_date = datetime.date.fromisoformat(_tx_date)




        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        amount = d.pop("amount", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        def _parse_balance_after(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance_after = _parse_balance_after(d.pop("balanceAfter", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_matched_tx_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                matched_tx_id_type_0 = UUID(data)



                return matched_tx_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        matched_tx_id = _parse_matched_tx_id(d.pop("matchedTxId", UNSET))


        def _parse_matched_tx_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                matched_tx_date_type_0 = datetime.date.fromisoformat(data)



                return matched_tx_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        matched_tx_date = _parse_matched_tx_date(d.pop("matchedTxDate", UNSET))


        def _parse_matched_tx_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        matched_tx_description = _parse_matched_tx_description(d.pop("matchedTxDescription", UNSET))


        def _parse_voucher_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                voucher_id_type_0 = UUID(data)



                return voucher_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        voucher_id = _parse_voucher_id(d.pop("voucherId", UNSET))


        def _parse_voucher_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        voucher_number = _parse_voucher_number(d.pop("voucherNumber", UNSET))


        def _parse_counter_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                counter_account_id_type_0 = UUID(data)



                return counter_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        counter_account_id = _parse_counter_account_id(d.pop("counterAccountId", UNSET))


        def _parse_counter_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        counter_account_number = _parse_counter_account_number(d.pop("counterAccountNumber", UNSET))


        def _parse_object_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_type = _parse_object_type(d.pop("objectType", UNSET))


        def _parse_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                object_id_type_0 = UUID(data)



                return object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        object_id = _parse_object_id(d.pop("objectId", UNSET))


        def _parse_rule_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rule_id_type_0 = UUID(data)



                return rule_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rule_id = _parse_rule_id(d.pop("ruleId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_object_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_name = _parse_object_name(d.pop("objectName", UNSET))


        bank_line_dto = cls(
            id=id,
            statement_id=statement_id,
            fund_account_id=fund_account_id,
            line_no=line_no,
            tx_date=tx_date,
            direction=direction,
            amount=amount,
            description=description,
            reference=reference,
            balance_after=balance_after,
            status=status,
            matched_tx_id=matched_tx_id,
            matched_tx_date=matched_tx_date,
            matched_tx_description=matched_tx_description,
            voucher_id=voucher_id,
            voucher_number=voucher_number,
            counter_account_id=counter_account_id,
            counter_account_number=counter_account_number,
            object_type=object_type,
            object_id=object_id,
            rule_id=rule_id,
            note=note,
            object_name=object_name,
        )

        return bank_line_dto

