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






T = TypeVar("T", bound="ShipmentTicketDto")



@_attrs_define
class ShipmentTicketDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    shipment_id: UUID | Unset = UNSET
    """ Id vận đơn """
    carrier_code: None | str | Unset = UNSET
    """ Mã đơn vị vận chuyển """
    carrier_ticket_id: None | str | Unset = UNSET
    """ Mã yêu cầu hỗ trợ bên hãng giao hàng """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """
    description: None | str | Unset = UNSET
    """ Mô tả """
    status_id: int | Unset = UNSET
    """ Id trạng thái """
    status_label: None | str | Unset = UNSET
    """ Tên trạng thái """
    is_open: bool | Unset = UNSET
    """ Yêu cầu còn mở không """
    needs_reply: bool | Unset = UNSET
    """ Hãng đang chờ trả lời không """
    conversations: Any | Unset = UNSET
    """ Nội dung trao đổi với hãng """
    attachments: Any | Unset = UNSET
    """ Các tệp đính kèm """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    carrier_updated_at: datetime.datetime | None | Unset = UNSET
    """ Lần hãng cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        shipment_id: str | Unset = UNSET
        if not isinstance(self.shipment_id, Unset):
            shipment_id = str(self.shipment_id)

        carrier_code: None | str | Unset
        if isinstance(self.carrier_code, Unset):
            carrier_code = UNSET
        else:
            carrier_code = self.carrier_code

        carrier_ticket_id: None | str | Unset
        if isinstance(self.carrier_ticket_id, Unset):
            carrier_ticket_id = UNSET
        else:
            carrier_ticket_id = self.carrier_ticket_id

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        status_id = self.status_id

        status_label: None | str | Unset
        if isinstance(self.status_label, Unset):
            status_label = UNSET
        else:
            status_label = self.status_label

        is_open = self.is_open

        needs_reply = self.needs_reply

        conversations = self.conversations

        attachments = self.attachments

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        carrier_updated_at: None | str | Unset
        if isinstance(self.carrier_updated_at, Unset):
            carrier_updated_at = UNSET
        elif isinstance(self.carrier_updated_at, datetime.datetime):
            carrier_updated_at = self.carrier_updated_at.isoformat()
        else:
            carrier_updated_at = self.carrier_updated_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if carrier_ticket_id is not UNSET:
            field_dict["carrierTicketId"] = carrier_ticket_id
        if category is not UNSET:
            field_dict["category"] = category
        if description is not UNSET:
            field_dict["description"] = description
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if status_label is not UNSET:
            field_dict["statusLabel"] = status_label
        if is_open is not UNSET:
            field_dict["isOpen"] = is_open
        if needs_reply is not UNSET:
            field_dict["needsReply"] = needs_reply
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if carrier_updated_at is not UNSET:
            field_dict["carrierUpdatedAt"] = carrier_updated_at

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




        _shipment_id = d.pop("shipmentId", UNSET)
        shipment_id: UUID | Unset
        if isinstance(_shipment_id,  Unset):
            shipment_id = UNSET
        else:
            shipment_id = UUID(_shipment_id)




        def _parse_carrier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_code = _parse_carrier_code(d.pop("carrierCode", UNSET))


        def _parse_carrier_ticket_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_ticket_id = _parse_carrier_ticket_id(d.pop("carrierTicketId", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        status_id = d.pop("statusId", UNSET)

        def _parse_status_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_label = _parse_status_label(d.pop("statusLabel", UNSET))


        is_open = d.pop("isOpen", UNSET)

        needs_reply = d.pop("needsReply", UNSET)

        conversations = d.pop("conversations", UNSET)

        attachments = d.pop("attachments", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_carrier_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                carrier_updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return carrier_updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        carrier_updated_at = _parse_carrier_updated_at(d.pop("carrierUpdatedAt", UNSET))


        shipment_ticket_dto = cls(
            id=id,
            shipment_id=shipment_id,
            carrier_code=carrier_code,
            carrier_ticket_id=carrier_ticket_id,
            category=category,
            description=description,
            status_id=status_id,
            status_label=status_label,
            is_open=is_open,
            needs_reply=needs_reply,
            conversations=conversations,
            attachments=attachments,
            created_at=created_at,
            carrier_updated_at=carrier_updated_at,
        )

        return shipment_ticket_dto

