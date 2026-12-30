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






T = TypeVar("T", bound="BankStatementDto")



@_attrs_define
class BankStatementDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    fund_account_id: UUID | Unset = UNSET
    """ Id quỹ hoặc tài khoản tiền """
    fund_code: None | str | Unset = UNSET
    """ Mã quỹ """
    file_name: None | str | Unset = UNSET
    """ Tên tệp """
    period_from: datetime.date | Unset = UNSET
    """ Kỳ từ ngày """
    period_to: datetime.date | Unset = UNSET
    """ Kỳ đến ngày """
    opening_balance: float | None | Unset = UNSET
    """ Số dư đầu kỳ, VND """
    closing_balance: float | None | Unset = UNSET
    """ Số dư cuối kỳ, VND """
    line_count: int | Unset = UNSET
    """ Số dòng """
    duplicate_count: int | Unset = UNSET
    """ Số dòng trùng """
    matched: int | Unset = UNSET
    """ Số dòng đã khớp """
    posted: int | Unset = UNSET
    """ Số đã ghi sổ """
    unmatched: int | Unset = UNSET
    """ Số dòng chưa khớp """
    ignored: int | Unset = UNSET
    """ Số dòng bỏ qua """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    source: None | str | Unset = UNSET
    """ Nguồn """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        fund_account_id: str | Unset = UNSET
        if not isinstance(self.fund_account_id, Unset):
            fund_account_id = str(self.fund_account_id)

        fund_code: None | str | Unset
        if isinstance(self.fund_code, Unset):
            fund_code = UNSET
        else:
            fund_code = self.fund_code

        file_name: None | str | Unset
        if isinstance(self.file_name, Unset):
            file_name = UNSET
        else:
            file_name = self.file_name

        period_from: str | Unset = UNSET
        if not isinstance(self.period_from, Unset):
            period_from = self.period_from.isoformat()

        period_to: str | Unset = UNSET
        if not isinstance(self.period_to, Unset):
            period_to = self.period_to.isoformat()

        opening_balance: float | None | Unset
        if isinstance(self.opening_balance, Unset):
            opening_balance = UNSET
        else:
            opening_balance = self.opening_balance

        closing_balance: float | None | Unset
        if isinstance(self.closing_balance, Unset):
            closing_balance = UNSET
        else:
            closing_balance = self.closing_balance

        line_count = self.line_count

        duplicate_count = self.duplicate_count

        matched = self.matched

        posted = self.posted

        unmatched = self.unmatched

        ignored = self.ignored

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if fund_account_id is not UNSET:
            field_dict["fundAccountId"] = fund_account_id
        if fund_code is not UNSET:
            field_dict["fundCode"] = fund_code
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if period_from is not UNSET:
            field_dict["periodFrom"] = period_from
        if period_to is not UNSET:
            field_dict["periodTo"] = period_to
        if opening_balance is not UNSET:
            field_dict["openingBalance"] = opening_balance
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if line_count is not UNSET:
            field_dict["lineCount"] = line_count
        if duplicate_count is not UNSET:
            field_dict["duplicateCount"] = duplicate_count
        if matched is not UNSET:
            field_dict["matched"] = matched
        if posted is not UNSET:
            field_dict["posted"] = posted
        if unmatched is not UNSET:
            field_dict["unmatched"] = unmatched
        if ignored is not UNSET:
            field_dict["ignored"] = ignored
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if source is not UNSET:
            field_dict["source"] = source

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




        _fund_account_id = d.pop("fundAccountId", UNSET)
        fund_account_id: UUID | Unset
        if isinstance(_fund_account_id,  Unset):
            fund_account_id = UNSET
        else:
            fund_account_id = UUID(_fund_account_id)




        def _parse_fund_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fund_code = _parse_fund_code(d.pop("fundCode", UNSET))


        def _parse_file_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_name = _parse_file_name(d.pop("fileName", UNSET))


        _period_from = d.pop("periodFrom", UNSET)
        period_from: datetime.date | Unset
        if isinstance(_period_from,  Unset):
            period_from = UNSET
        else:
            period_from = datetime.date.fromisoformat(_period_from)




        _period_to = d.pop("periodTo", UNSET)
        period_to: datetime.date | Unset
        if isinstance(_period_to,  Unset):
            period_to = UNSET
        else:
            period_to = datetime.date.fromisoformat(_period_to)




        def _parse_opening_balance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        opening_balance = _parse_opening_balance(d.pop("openingBalance", UNSET))


        def _parse_closing_balance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        closing_balance = _parse_closing_balance(d.pop("closingBalance", UNSET))


        line_count = d.pop("lineCount", UNSET)

        duplicate_count = d.pop("duplicateCount", UNSET)

        matched = d.pop("matched", UNSET)

        posted = d.pop("posted", UNSET)

        unmatched = d.pop("unmatched", UNSET)

        ignored = d.pop("ignored", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        bank_statement_dto = cls(
            id=id,
            fund_account_id=fund_account_id,
            fund_code=fund_code,
            file_name=file_name,
            period_from=period_from,
            period_to=period_to,
            opening_balance=opening_balance,
            closing_balance=closing_balance,
            line_count=line_count,
            duplicate_count=duplicate_count,
            matched=matched,
            posted=posted,
            unmatched=unmatched,
            ignored=ignored,
            created_at=created_at,
            source=source,
        )

        return bank_statement_dto

