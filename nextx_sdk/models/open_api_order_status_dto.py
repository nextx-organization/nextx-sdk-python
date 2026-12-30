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
  from ..models.open_api_converted_order_dto import OpenApiConvertedOrderDto
  from ..models.open_api_order_shipment_dto import OpenApiOrderShipmentDto
  from ..models.order_line_snapshot import OrderLineSnapshot





T = TypeVar("T", bound="OpenApiOrderStatusDto")



@_attrs_define
class OpenApiOrderStatusDto:
    

    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    external_order_id: None | str | Unset = UNSET
    """ Mã đơn bên hệ thống của bạn; gửi lại cùng mã thì không tạo đơn mới """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total: float | Unset = UNSET
    """ Tổng cộng """
    paid_amount: float | Unset = UNSET
    """ Số tiền đã trả, VND """
    debt_amount: float | Unset = UNSET
    """ Số tiền còn nợ, VND """
    payment_status: None | str | Unset = UNSET
    """ Tình trạng thanh toán: `UNPAID` chưa trả, `PARTIAL` một phần, `PAID` đủ """
    delivery_status: None | str | Unset = UNSET
    """ Trạng thái giao """
    delivered_at: datetime.datetime | None | Unset = UNSET
    """ Giao xong lúc """
    shipment: OpenApiOrderShipmentDto | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    idempotent_replay: bool | Unset = UNSET
    """ Đơn đã có từ lần gửi trước, không tạo mới """
    order_type: None | str | Unset = UNSET
    """ Loại đơn, ví dụ `SALE` đơn bán, `PRE_ORDER` đơn đặt """
    deposit_amount: float | Unset = UNSET
    """ Tiền đặt cọc, VND """
    expected_delivery_date: datetime.datetime | None | Unset = UNSET
    """ Ngày giao dự kiến """
    converted_orders: list[OpenApiConvertedOrderDto] | None | Unset = UNSET
    """ Các đơn đã tạo từ đơn đặt """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    source: None | str | Unset = UNSET
    """ Nguồn """
    created_via: None | str | Unset = UNSET
    """ Đơn được tạo bằng cách nào, ví dụ `OPEN_API`, `CHAT`; lặp lại tham số để chọn nhiều """
    source_name: None | str | Unset = UNSET
    """ Tên nguồn """
    items: list[OrderLineSnapshot] | None | Unset = UNSET
    """ Các dòng hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_converted_order_dto import OpenApiConvertedOrderDto # noqa: PLC0415
        from ..models.open_api_order_shipment_dto import OpenApiOrderShipmentDto # noqa: PLC0415
        from ..models.order_line_snapshot import OrderLineSnapshot # noqa: PLC0415
        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        external_order_id: None | str | Unset
        if isinstance(self.external_order_id, Unset):
            external_order_id = UNSET
        else:
            external_order_id = self.external_order_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total = self.total

        paid_amount = self.paid_amount

        debt_amount = self.debt_amount

        payment_status: None | str | Unset
        if isinstance(self.payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = self.payment_status

        delivery_status: None | str | Unset
        if isinstance(self.delivery_status, Unset):
            delivery_status = UNSET
        else:
            delivery_status = self.delivery_status

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        shipment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipment, Unset):
            shipment = self.shipment.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        idempotent_replay = self.idempotent_replay

        order_type: None | str | Unset
        if isinstance(self.order_type, Unset):
            order_type = UNSET
        else:
            order_type = self.order_type

        deposit_amount = self.deposit_amount

        expected_delivery_date: None | str | Unset
        if isinstance(self.expected_delivery_date, Unset):
            expected_delivery_date = UNSET
        elif isinstance(self.expected_delivery_date, datetime.datetime):
            expected_delivery_date = self.expected_delivery_date.isoformat()
        else:
            expected_delivery_date = self.expected_delivery_date

        converted_orders: list[dict[str, Any]] | None | Unset
        if isinstance(self.converted_orders, Unset):
            converted_orders = UNSET
        elif isinstance(self.converted_orders, list):
            converted_orders = []
            for converted_orders_type_0_item_data in self.converted_orders:
                converted_orders_type_0_item = converted_orders_type_0_item_data.to_dict()
                converted_orders.append(converted_orders_type_0_item)


        else:
            converted_orders = self.converted_orders

        subtotal = self.subtotal

        discount_amount = self.discount_amount

        shipping_fee = self.shipping_fee

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        created_via: None | str | Unset
        if isinstance(self.created_via, Unset):
            created_via = UNSET
        else:
            created_via = self.created_via

        source_name: None | str | Unset
        if isinstance(self.source_name, Unset):
            source_name = UNSET
        else:
            source_name = self.source_name

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if external_order_id is not UNSET:
            field_dict["externalOrderId"] = external_order_id
        if status is not UNSET:
            field_dict["status"] = status
        if total is not UNSET:
            field_dict["total"] = total
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if debt_amount is not UNSET:
            field_dict["debtAmount"] = debt_amount
        if payment_status is not UNSET:
            field_dict["paymentStatus"] = payment_status
        if delivery_status is not UNSET:
            field_dict["deliveryStatus"] = delivery_status
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if shipment is not UNSET:
            field_dict["shipment"] = shipment
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if idempotent_replay is not UNSET:
            field_dict["idempotentReplay"] = idempotent_replay
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if deposit_amount is not UNSET:
            field_dict["depositAmount"] = deposit_amount
        if expected_delivery_date is not UNSET:
            field_dict["expectedDeliveryDate"] = expected_delivery_date
        if converted_orders is not UNSET:
            field_dict["convertedOrders"] = converted_orders
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if source is not UNSET:
            field_dict["source"] = source
        if created_via is not UNSET:
            field_dict["createdVia"] = created_via
        if source_name is not UNSET:
            field_dict["sourceName"] = source_name
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_converted_order_dto import OpenApiConvertedOrderDto # noqa: PLC0415
        from ..models.open_api_order_shipment_dto import OpenApiOrderShipmentDto # noqa: PLC0415
        from ..models.order_line_snapshot import OrderLineSnapshot # noqa: PLC0415
        d = dict(src_dict)
        _order_id = d.pop("orderId", UNSET)
        order_id: UUID | Unset
        if isinstance(_order_id,  Unset):
            order_id = UNSET
        else:
            order_id = UUID(_order_id)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_external_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_order_id = _parse_external_order_id(d.pop("externalOrderId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total = d.pop("total", UNSET)

        paid_amount = d.pop("paidAmount", UNSET)

        debt_amount = d.pop("debtAmount", UNSET)

        def _parse_payment_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_status = _parse_payment_status(d.pop("paymentStatus", UNSET))


        def _parse_delivery_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_status = _parse_delivery_status(d.pop("deliveryStatus", UNSET))


        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt", UNSET))


        _shipment = d.pop("shipment", UNSET)
        shipment: OpenApiOrderShipmentDto | Unset
        if isinstance(_shipment,  Unset):
            shipment = UNSET
        else:
            shipment = OpenApiOrderShipmentDto.from_dict(_shipment)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        idempotent_replay = d.pop("idempotentReplay", UNSET)

        def _parse_order_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_type = _parse_order_type(d.pop("orderType", UNSET))


        deposit_amount = d.pop("depositAmount", UNSET)

        def _parse_expected_delivery_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_delivery_date_type_0 = datetime.datetime.fromisoformat(data)



                return expected_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_delivery_date = _parse_expected_delivery_date(d.pop("expectedDeliveryDate", UNSET))


        def _parse_converted_orders(data: object) -> list[OpenApiConvertedOrderDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                converted_orders_type_0 = []
                _converted_orders_type_0 = data
                for converted_orders_type_0_item_data in (_converted_orders_type_0):
                    converted_orders_type_0_item = OpenApiConvertedOrderDto.from_dict(converted_orders_type_0_item_data)



                    converted_orders_type_0.append(converted_orders_type_0_item)

                return converted_orders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiConvertedOrderDto] | None | Unset, data)

        converted_orders = _parse_converted_orders(d.pop("convertedOrders", UNSET))


        subtotal = d.pop("subtotal", UNSET)

        discount_amount = d.pop("discountAmount", UNSET)

        shipping_fee = d.pop("shippingFee", UNSET)

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_created_via(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_via = _parse_created_via(d.pop("createdVia", UNSET))


        def _parse_source_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_name = _parse_source_name(d.pop("sourceName", UNSET))


        def _parse_items(data: object) -> list[OrderLineSnapshot] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OrderLineSnapshot.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderLineSnapshot] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        open_api_order_status_dto = cls(
            order_id=order_id,
            order_code=order_code,
            external_order_id=external_order_id,
            status=status,
            total=total,
            paid_amount=paid_amount,
            debt_amount=debt_amount,
            payment_status=payment_status,
            delivery_status=delivery_status,
            delivered_at=delivered_at,
            shipment=shipment,
            created_at=created_at,
            updated_at=updated_at,
            idempotent_replay=idempotent_replay,
            order_type=order_type,
            deposit_amount=deposit_amount,
            expected_delivery_date=expected_delivery_date,
            converted_orders=converted_orders,
            subtotal=subtotal,
            discount_amount=discount_amount,
            shipping_fee=shipping_fee,
            source=source,
            created_via=created_via,
            source_name=source_name,
            items=items,
        )

        return open_api_order_status_dto

