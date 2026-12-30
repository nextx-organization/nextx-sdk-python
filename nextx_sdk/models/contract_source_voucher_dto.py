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






T = TypeVar("T", bound="ContractSourceVoucherDto")



@_attrs_define
class ContractSourceVoucherDto:
    

    type_: None | str
    """ Loại """
    id: UUID
    """ Id bản ghi """
    date: datetime.date
    """ Ngày """
    source_not_started: bool
    code: None | str | Unset = UNSET
    """ Mã """





    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        id = str(self.id)

        date = self.date.isoformat()

        source_not_started = self.source_not_started

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "type": type_,
            "id": id,
            "date": date,
            "sourceNotStarted": source_not_started,
        })
        if code is not UNSET:
            field_dict["code"] = code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        id = UUID(d.pop("id"))




        date = datetime.date.fromisoformat(d.pop("date"))




        source_not_started = d.pop("sourceNotStarted")

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        contract_source_voucher_dto = cls(
            type_=type_,
            id=id,
            date=date,
            source_not_started=source_not_started,
            code=code,
        )

        return contract_source_voucher_dto

