from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.usage_decision_dto_kind import check_usage_decision_dto_kind
from ..models.usage_decision_dto_kind import UsageDecisionDtoKind
from ..models.usage_decision_dto_status import check_usage_decision_dto_status
from ..models.usage_decision_dto_status import UsageDecisionDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="UsageDecisionDto")



@_attrs_define
class UsageDecisionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    kind: UsageDecisionDtoKind | Unset = UNSET
    """ Cách xử lý hàng """
    qty: float | Unset = UNSET
    """ Số lượng """
    doc_date: datetime.date | Unset = UNSET
    """ Ngày chứng từ """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    order_id: None | Unset | UUID = UNSET
    """ Id lệnh làm lại """
    order_code: None | str | Unset = UNSET
    """ Mã lệnh làm lại """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    decided_by: UUID | Unset = UNSET
    """ Id người quyết định """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    status: UsageDecisionDtoStatus | Unset = UNSET
    """ Trạng thái """
    waiting_release: bool | Unset = UNSET
    """ `true` khi lệnh làm lại chưa phát, hàng vẫn khoá """
    stock_document_code: None | str | Unset = UNSET
    """ Mã phiếu kho được tạo """
    error: None | str | Unset = UNSET
    """ Nội dung lỗi """
    suggested_date: datetime.date | None | Unset = UNSET
    """ Ngày đề xuất """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        qty = self.qty

        doc_date: str | Unset = UNSET
        if not isinstance(self.doc_date, Unset):
            doc_date = self.doc_date.isoformat()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        decided_by: str | Unset = UNSET
        if not isinstance(self.decided_by, Unset):
            decided_by = str(self.decided_by)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        waiting_release = self.waiting_release

        stock_document_code: None | str | Unset
        if isinstance(self.stock_document_code, Unset):
            stock_document_code = UNSET
        else:
            stock_document_code = self.stock_document_code

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        suggested_date: None | str | Unset
        if isinstance(self.suggested_date, Unset):
            suggested_date = UNSET
        elif isinstance(self.suggested_date, datetime.date):
            suggested_date = self.suggested_date.isoformat()
        else:
            suggested_date = self.suggested_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if qty is not UNSET:
            field_dict["qty"] = qty
        if doc_date is not UNSET:
            field_dict["docDate"] = doc_date
        if note is not UNSET:
            field_dict["note"] = note
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if decided_by is not UNSET:
            field_dict["decidedBy"] = decided_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if status is not UNSET:
            field_dict["status"] = status
        if waiting_release is not UNSET:
            field_dict["waitingRelease"] = waiting_release
        if stock_document_code is not UNSET:
            field_dict["stockDocumentCode"] = stock_document_code
        if error is not UNSET:
            field_dict["error"] = error
        if suggested_date is not UNSET:
            field_dict["suggestedDate"] = suggested_date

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




        _kind = d.pop("kind", UNSET)
        kind: UsageDecisionDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_usage_decision_dto_kind(_kind)




        qty = d.pop("qty", UNSET)

        _doc_date = d.pop("docDate", UNSET)
        doc_date: datetime.date | Unset
        if isinstance(_doc_date,  Unset):
            doc_date = UNSET
        else:
            doc_date = datetime.date.fromisoformat(_doc_date)




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_supplier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supplier_id_type_0 = UUID(data)



                return supplier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supplier_id = _parse_supplier_id(d.pop("supplierId", UNSET))


        _decided_by = d.pop("decidedBy", UNSET)
        decided_by: UUID | Unset
        if isinstance(_decided_by,  Unset):
            decided_by = UNSET
        else:
            decided_by = UUID(_decided_by)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _status = d.pop("status", UNSET)
        status: UsageDecisionDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_usage_decision_dto_status(_status)




        waiting_release = d.pop("waitingRelease", UNSET)

        def _parse_stock_document_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stock_document_code = _parse_stock_document_code(d.pop("stockDocumentCode", UNSET))


        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        def _parse_suggested_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suggested_date_type_0 = datetime.date.fromisoformat(data)



                return suggested_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        suggested_date = _parse_suggested_date(d.pop("suggestedDate", UNSET))


        usage_decision_dto = cls(
            id=id,
            kind=kind,
            qty=qty,
            doc_date=doc_date,
            note=note,
            order_id=order_id,
            order_code=order_code,
            supplier_id=supplier_id,
            decided_by=decided_by,
            created_at=created_at,
            status=status,
            waiting_release=waiting_release,
            stock_document_code=stock_document_code,
            error=error,
            suggested_date=suggested_date,
        )

        return usage_decision_dto

