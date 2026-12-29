from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_shipment_event_dto import OpenApiShipmentEventDto





T = TypeVar("T", bound="OpenApiOrderShipmentDto")



@_attrs_define
class OpenApiOrderShipmentDto:
    

    carrier_code: None | str | Unset = UNSET
    """ Mã đơn vị vận chuyển """
    tracking_code: None | str | Unset = UNSET
    """ Mã vận đơn """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    cod_amount: float | None | Unset = UNSET
    """ Tiền thu hộ khi giao, VND """
    status_text: None | str | Unset = UNSET
    """ Tên trạng thái """
    tracking_url: None | str | Unset = UNSET
    """ Đường dẫn theo dõi vận đơn """
    events: list[OpenApiShipmentEventDto] | None | Unset = UNSET
    """ Các sự kiện """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_shipment_event_dto import OpenApiShipmentEventDto # noqa: PLC0415
        carrier_code: None | str | Unset
        if isinstance(self.carrier_code, Unset):
            carrier_code = UNSET
        else:
            carrier_code = self.carrier_code

        tracking_code: None | str | Unset
        if isinstance(self.tracking_code, Unset):
            tracking_code = UNSET
        else:
            tracking_code = self.tracking_code

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        shipping_fee = self.shipping_fee

        cod_amount: float | None | Unset
        if isinstance(self.cod_amount, Unset):
            cod_amount = UNSET
        else:
            cod_amount = self.cod_amount

        status_text: None | str | Unset
        if isinstance(self.status_text, Unset):
            status_text = UNSET
        else:
            status_text = self.status_text

        tracking_url: None | str | Unset
        if isinstance(self.tracking_url, Unset):
            tracking_url = UNSET
        else:
            tracking_url = self.tracking_url

        events: list[dict[str, Any]] | None | Unset
        if isinstance(self.events, Unset):
            events = UNSET
        elif isinstance(self.events, list):
            events = []
            for events_type_0_item_data in self.events:
                events_type_0_item = events_type_0_item_data.to_dict()
                events.append(events_type_0_item)


        else:
            events = self.events


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if tracking_code is not UNSET:
            field_dict["trackingCode"] = tracking_code
        if status is not UNSET:
            field_dict["status"] = status
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if cod_amount is not UNSET:
            field_dict["codAmount"] = cod_amount
        if status_text is not UNSET:
            field_dict["statusText"] = status_text
        if tracking_url is not UNSET:
            field_dict["trackingUrl"] = tracking_url
        if events is not UNSET:
            field_dict["events"] = events

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_shipment_event_dto import OpenApiShipmentEventDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_carrier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_code = _parse_carrier_code(d.pop("carrierCode", UNSET))


        def _parse_tracking_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_code = _parse_tracking_code(d.pop("trackingCode", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        shipping_fee = d.pop("shippingFee", UNSET)

        def _parse_cod_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cod_amount = _parse_cod_amount(d.pop("codAmount", UNSET))


        def _parse_status_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_text = _parse_status_text(d.pop("statusText", UNSET))


        def _parse_tracking_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_url = _parse_tracking_url(d.pop("trackingUrl", UNSET))


        def _parse_events(data: object) -> list[OpenApiShipmentEventDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                events_type_0 = []
                _events_type_0 = data
                for events_type_0_item_data in (_events_type_0):
                    events_type_0_item = OpenApiShipmentEventDto.from_dict(events_type_0_item_data)



                    events_type_0.append(events_type_0_item)

                return events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiShipmentEventDto] | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))


        open_api_order_shipment_dto = cls(
            carrier_code=carrier_code,
            tracking_code=tracking_code,
            status=status,
            shipping_fee=shipping_fee,
            cod_amount=cod_amount,
            status_text=status_text,
            tracking_url=tracking_url,
            events=events,
        )

        return open_api_order_shipment_dto

