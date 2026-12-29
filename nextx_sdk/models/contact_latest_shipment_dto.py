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






T = TypeVar("T", bound="ContactLatestShipmentDto")



@_attrs_define
class ContactLatestShipmentDto:
    

    shipment_id: UUID | Unset = UNSET
    """ Id vận đơn """
    tracking_code: None | str | Unset = UNSET
    """ Mã vận đơn """
    carrier_code: None | str | Unset = UNSET
    """ Mã đơn vị vận chuyển """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    shipment_count: int | Unset = UNSET
    """ Số vận đơn """





    def to_dict(self) -> dict[str, Any]:
        shipment_id: str | Unset = UNSET
        if not isinstance(self.shipment_id, Unset):
            shipment_id = str(self.shipment_id)

        tracking_code: None | str | Unset
        if isinstance(self.tracking_code, Unset):
            tracking_code = UNSET
        else:
            tracking_code = self.tracking_code

        carrier_code: None | str | Unset
        if isinstance(self.carrier_code, Unset):
            carrier_code = UNSET
        else:
            carrier_code = self.carrier_code

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        shipment_count = self.shipment_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if tracking_code is not UNSET:
            field_dict["trackingCode"] = tracking_code
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if shipment_count is not UNSET:
            field_dict["shipmentCount"] = shipment_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _shipment_id = d.pop("shipmentId", UNSET)
        shipment_id: UUID | Unset
        if isinstance(_shipment_id,  Unset):
            shipment_id = UNSET
        else:
            shipment_id = UUID(_shipment_id)




        def _parse_tracking_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_code = _parse_tracking_code(d.pop("trackingCode", UNSET))


        def _parse_carrier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_code = _parse_carrier_code(d.pop("carrierCode", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        shipment_count = d.pop("shipmentCount", UNSET)

        contact_latest_shipment_dto = cls(
            shipment_id=shipment_id,
            tracking_code=tracking_code,
            carrier_code=carrier_code,
            status=status,
            created_at=created_at,
            shipment_count=shipment_count,
        )

        return contact_latest_shipment_dto

