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
  from ..models.voucher_line_dto import VoucherLineDto





T = TypeVar("T", bound="VoucherDetailDto")



@_attrs_define
class VoucherDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    legal_entity_id: UUID | Unset = UNSET
    """ Id pháp nhân """
    type_: None | str | Unset = UNSET
    """ Loại """
    number: None | str | Unset = UNSET
    """ Số """
    voucher_date: datetime.date | Unset = UNSET
    """ Ngày chứng từ """
    posting_date: datetime.date | Unset = UNSET
    """ Ngày hạch toán """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    description: None | str | Unset = UNSET
    """ Mô tả """
    object_type: None | str | Unset = UNSET
    """ Loại đối tượng công nợ """
    object_id: None | Unset | UUID = UNSET
    """ Id đối tượng công nợ """
    source_service: None | str | Unset = UNSET
    """ Phân hệ nguồn """
    source_type: None | str | Unset = UNSET
    """ Loại nguồn """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """
    cash_document_id: None | Unset | UUID = UNSET
    """ Id phiếu thu chi """
    reverse_of_id: None | Unset | UUID = UNSET
    """ Id chứng từ bị đảo """
    posted_by: None | Unset | UUID = UNSET
    """ Id người ghi sổ """
    posted_at: datetime.datetime | None | Unset = UNSET
    """ Ghi sổ lúc """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    lines: list[VoucherLineDto] | None | Unset = UNSET
    """ Các dòng """
    attachment_count: int | Unset = UNSET
    """ Số tệp đính kèm """
    party_name: None | str | Unset = UNSET
    """ Tên bên ký """
    party_address: None | str | Unset = UNSET
    """ Địa chỉ người giao dịch """
    attached_doc_count: int | None | Unset = UNSET
    """ Số chứng từ gốc kèm theo """
    cash_document_number: None | str | Unset = UNSET
    """ Số phiếu thu chi """
    object_name: None | str | Unset = UNSET
    """ Tên đối tượng """
    object_address: None | str | Unset = UNSET
    """ Địa chỉ đối tượng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.voucher_line_dto import VoucherLineDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        voucher_date: str | Unset = UNSET
        if not isinstance(self.voucher_date, Unset):
            voucher_date = self.voucher_date.isoformat()

        posting_date: str | Unset = UNSET
        if not isinstance(self.posting_date, Unset):
            posting_date = self.posting_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        source_service: None | str | Unset
        if isinstance(self.source_service, Unset):
            source_service = UNSET
        else:
            source_service = self.source_service

        source_type: None | str | Unset
        if isinstance(self.source_type, Unset):
            source_type = UNSET
        else:
            source_type = self.source_type

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id

        cash_document_id: None | str | Unset
        if isinstance(self.cash_document_id, Unset):
            cash_document_id = UNSET
        elif isinstance(self.cash_document_id, UUID):
            cash_document_id = str(self.cash_document_id)
        else:
            cash_document_id = self.cash_document_id

        reverse_of_id: None | str | Unset
        if isinstance(self.reverse_of_id, Unset):
            reverse_of_id = UNSET
        elif isinstance(self.reverse_of_id, UUID):
            reverse_of_id = str(self.reverse_of_id)
        else:
            reverse_of_id = self.reverse_of_id

        posted_by: None | str | Unset
        if isinstance(self.posted_by, Unset):
            posted_by = UNSET
        elif isinstance(self.posted_by, UUID):
            posted_by = str(self.posted_by)
        else:
            posted_by = self.posted_by

        posted_at: None | str | Unset
        if isinstance(self.posted_at, Unset):
            posted_at = UNSET
        elif isinstance(self.posted_at, datetime.datetime):
            posted_at = self.posted_at.isoformat()
        else:
            posted_at = self.posted_at

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)


        else:
            lines = self.lines

        attachment_count = self.attachment_count

        party_name: None | str | Unset
        if isinstance(self.party_name, Unset):
            party_name = UNSET
        else:
            party_name = self.party_name

        party_address: None | str | Unset
        if isinstance(self.party_address, Unset):
            party_address = UNSET
        else:
            party_address = self.party_address

        attached_doc_count: int | None | Unset
        if isinstance(self.attached_doc_count, Unset):
            attached_doc_count = UNSET
        else:
            attached_doc_count = self.attached_doc_count

        cash_document_number: None | str | Unset
        if isinstance(self.cash_document_number, Unset):
            cash_document_number = UNSET
        else:
            cash_document_number = self.cash_document_number

        object_name: None | str | Unset
        if isinstance(self.object_name, Unset):
            object_name = UNSET
        else:
            object_name = self.object_name

        object_address: None | str | Unset
        if isinstance(self.object_address, Unset):
            object_address = UNSET
        else:
            object_address = self.object_address


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if number is not UNSET:
            field_dict["number"] = number
        if voucher_date is not UNSET:
            field_dict["voucherDate"] = voucher_date
        if posting_date is not UNSET:
            field_dict["postingDate"] = posting_date
        if status is not UNSET:
            field_dict["status"] = status
        if description is not UNSET:
            field_dict["description"] = description
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if source_service is not UNSET:
            field_dict["sourceService"] = source_service
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if cash_document_id is not UNSET:
            field_dict["cashDocumentId"] = cash_document_id
        if reverse_of_id is not UNSET:
            field_dict["reverseOfId"] = reverse_of_id
        if posted_by is not UNSET:
            field_dict["postedBy"] = posted_by
        if posted_at is not UNSET:
            field_dict["postedAt"] = posted_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if lines is not UNSET:
            field_dict["lines"] = lines
        if attachment_count is not UNSET:
            field_dict["attachmentCount"] = attachment_count
        if party_name is not UNSET:
            field_dict["partyName"] = party_name
        if party_address is not UNSET:
            field_dict["partyAddress"] = party_address
        if attached_doc_count is not UNSET:
            field_dict["attachedDocCount"] = attached_doc_count
        if cash_document_number is not UNSET:
            field_dict["cashDocumentNumber"] = cash_document_number
        if object_name is not UNSET:
            field_dict["objectName"] = object_name
        if object_address is not UNSET:
            field_dict["objectAddress"] = object_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voucher_line_dto import VoucherLineDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _legal_entity_id = d.pop("legalEntityId", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        _voucher_date = d.pop("voucherDate", UNSET)
        voucher_date: datetime.date | Unset
        if isinstance(_voucher_date,  Unset):
            voucher_date = UNSET
        else:
            voucher_date = datetime.date.fromisoformat(_voucher_date)




        _posting_date = d.pop("postingDate", UNSET)
        posting_date: datetime.date | Unset
        if isinstance(_posting_date,  Unset):
            posting_date = UNSET
        else:
            posting_date = datetime.date.fromisoformat(_posting_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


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


        def _parse_source_service(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_service = _parse_source_service(d.pop("sourceService", UNSET))


        def _parse_source_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_type = _parse_source_type(d.pop("sourceType", UNSET))


        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)



                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("sourceId", UNSET))


        def _parse_cash_document_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cash_document_id_type_0 = UUID(data)



                return cash_document_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cash_document_id = _parse_cash_document_id(d.pop("cashDocumentId", UNSET))


        def _parse_reverse_of_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reverse_of_id_type_0 = UUID(data)



                return reverse_of_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reverse_of_id = _parse_reverse_of_id(d.pop("reverseOfId", UNSET))


        def _parse_posted_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                posted_by_type_0 = UUID(data)



                return posted_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        posted_by = _parse_posted_by(d.pop("postedBy", UNSET))


        def _parse_posted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                posted_at_type_0 = datetime.datetime.fromisoformat(data)



                return posted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        posted_at = _parse_posted_at(d.pop("postedAt", UNSET))


        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_lines(data: object) -> list[VoucherLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in (_lines_type_0):
                    lines_type_0_item = VoucherLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[VoucherLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        attachment_count = d.pop("attachmentCount", UNSET)

        def _parse_party_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_name = _parse_party_name(d.pop("partyName", UNSET))


        def _parse_party_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_address = _parse_party_address(d.pop("partyAddress", UNSET))


        def _parse_attached_doc_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        attached_doc_count = _parse_attached_doc_count(d.pop("attachedDocCount", UNSET))


        def _parse_cash_document_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cash_document_number = _parse_cash_document_number(d.pop("cashDocumentNumber", UNSET))


        def _parse_object_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_name = _parse_object_name(d.pop("objectName", UNSET))


        def _parse_object_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_address = _parse_object_address(d.pop("objectAddress", UNSET))


        voucher_detail_dto = cls(
            id=id,
            legal_entity_id=legal_entity_id,
            type_=type_,
            number=number,
            voucher_date=voucher_date,
            posting_date=posting_date,
            status=status,
            description=description,
            object_type=object_type,
            object_id=object_id,
            source_service=source_service,
            source_type=source_type,
            source_id=source_id,
            cash_document_id=cash_document_id,
            reverse_of_id=reverse_of_id,
            posted_by=posted_by,
            posted_at=posted_at,
            created_by=created_by,
            created_at=created_at,
            lines=lines,
            attachment_count=attachment_count,
            party_name=party_name,
            party_address=party_address,
            attached_doc_count=attached_doc_count,
            cash_document_number=cash_document_number,
            object_name=object_name,
            object_address=object_address,
        )

        return voucher_detail_dto

