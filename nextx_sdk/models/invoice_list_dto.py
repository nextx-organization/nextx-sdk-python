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
  from ..models.invoice_list_row_dto import InvoiceListRowDto





T = TypeVar("T", bound="InvoiceListDto")



@_attrs_define
class InvoiceListDto:
    

    legal_entity_id: UUID | Unset = UNSET
    """ Id pháp nhân """
    legal_entity_name: None | str | Unset = UNSET
    """ Tên pháp nhân """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    from_: datetime.date | None | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | None | Unset = UNSET
    """ Đến ngày """
    rows: list[InvoiceListRowDto] | None | Unset = UNSET
    """ Các dòng """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    vat_total: float | Unset = UNSET
    """ Tổng thuế GTGT, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    paid: float | Unset = UNSET
    """ Đã trả, VND """
    open_: float | Unset = UNSET
    """ Số đang mở """
    direction: None | str | Unset = UNSET
    """ Chiều """





    def to_dict(self) -> dict[str, Any]:
        from ..models.invoice_list_row_dto import InvoiceListRowDto # noqa: PLC0415
        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)

        legal_entity_name: None | str | Unset
        if isinstance(self.legal_entity_name, Unset):
            legal_entity_name = UNSET
        else:
            legal_entity_name = self.legal_entity_name

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        elif isinstance(self.from_, datetime.date):
            from_ = self.from_.isoformat()
        else:
            from_ = self.from_

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        elif isinstance(self.to, datetime.date):
            to = self.to.isoformat()
        else:
            to = self.to

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        subtotal = self.subtotal

        vat_total = self.vat_total

        total = self.total

        paid = self.paid

        open_ = self.open_

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if legal_entity_name is not UNSET:
            field_dict["legalEntityName"] = legal_entity_name
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rows is not UNSET:
            field_dict["rows"] = rows
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if vat_total is not UNSET:
            field_dict["vatTotal"] = vat_total
        if total is not UNSET:
            field_dict["total"] = total
        if paid is not UNSET:
            field_dict["paid"] = paid
        if open_ is not UNSET:
            field_dict["open"] = open_
        if direction is not UNSET:
            field_dict["direction"] = direction

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_list_row_dto import InvoiceListRowDto # noqa: PLC0415
        d = dict(src_dict)
        _legal_entity_id = d.pop("legalEntityId", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        def _parse_legal_entity_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        legal_entity_name = _parse_legal_entity_name(d.pop("legalEntityName", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        def _parse_from_(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_0 = datetime.date.fromisoformat(data)



                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))


        def _parse_to(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_type_0 = datetime.date.fromisoformat(data)



                return to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        to = _parse_to(d.pop("to", UNSET))


        def _parse_rows(data: object) -> list[InvoiceListRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = InvoiceListRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[InvoiceListRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        subtotal = d.pop("subtotal", UNSET)

        vat_total = d.pop("vatTotal", UNSET)

        total = d.pop("total", UNSET)

        paid = d.pop("paid", UNSET)

        open_ = d.pop("open", UNSET)

        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        invoice_list_dto = cls(
            legal_entity_id=legal_entity_id,
            legal_entity_name=legal_entity_name,
            tax_code=tax_code,
            from_=from_,
            to=to,
            rows=rows,
            subtotal=subtotal,
            vat_total=vat_total,
            total=total,
            paid=paid,
            open_=open_,
            direction=direction,
        )

        return invoice_list_dto

