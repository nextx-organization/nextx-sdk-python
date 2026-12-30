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
  from ..models.carrier_capability_dto import CarrierCapabilityDto
  from ..models.shipment_carrier_details_dto import ShipmentCarrierDetailsDto
  from ..models.shipment_date_range_dto import ShipmentDateRangeDto
  from ..models.shipment_driver_dto import ShipmentDriverDto
  from ..models.shipment_order_money_dto import ShipmentOrderMoneyDto
  from ..models.tracking_event_dto import TrackingEventDto





T = TypeVar("T", bound="ShipmentDetailDto")



@_attrs_define
class ShipmentDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    tracking_code: None | str | Unset = UNSET
    """ Mã vận đơn """
    carrier_code: None | str | Unset = UNSET
    """ Mã đơn vị vận chuyển """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    order_id: UUID | Unset = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    sender_name: None | str | Unset = UNSET
    """ Tên người gửi """
    sender_phone: None | str | Unset = UNSET
    """ Số điện thoại người gửi """
    sender_address: None | str | Unset = UNSET
    """ Địa chỉ người gửi """
    receiver_name: None | str | Unset = UNSET
    """ Tên người nhận """
    receiver_phone: None | str | Unset = UNSET
    """ Số điện thoại người nhận """
    receiver_address: None | str | Unset = UNSET
    """ Địa chỉ người nhận """
    receiver_province: None | str | Unset = UNSET
    """ Mã tỉnh người nhận """
    receiver_district: None | str | Unset = UNSET
    """ Mã huyện người nhận """
    receiver_ward: None | str | Unset = UNSET
    """ Mã xã người nhận """
    cod_amount: float | Unset = UNSET
    """ Tiền thu hộ khi giao, VND """
    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    insurance_value: float | Unset = UNSET
    """ Giá trị khai bảo hiểm, VND """
    carrier_label_url: None | str | Unset = UNSET
    """ Đường dẫn nhãn in của hãng """
    delivered_at: datetime.datetime | None | Unset = UNSET
    """ Giao xong lúc """
    failed_reason: None | str | Unset = UNSET
    """ Lý do giao không thành công """
    tracking_events: list[TrackingEventDto] | None | Unset = UNSET
    """ Hành trình vận đơn """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    carrier_details: ShipmentCarrierDetailsDto | Unset = UNSET
    order_money: ShipmentOrderMoneyDto | Unset = UNSET
    customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong Bán hàng """
    customer_code: None | str | Unset = UNSET
    """ Mã khách hàng """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    weight_grams: int | None | Unset = UNSET
    """ Khối lượng, gam """
    length_cm: int | None | Unset = UNSET
    """ Chiều dài, cm """
    width_cm: int | None | Unset = UNSET
    """ Chiều rộng, cm """
    height_cm: int | None | Unset = UNSET
    """ Chiều cao, cm """
    service_type: None | str | Unset = UNSET
    """ Loại dịch vụ """
    payment_role: None | str | Unset = UNSET
    """ Bên trả phí giao """
    pickup_date: datetime.date | None | Unset = UNSET
    """ Ngày hẹn lấy hàng """
    picked_up_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hãng lấy hàng """
    expected_delivery_from: datetime.datetime | None | Unset = UNSET
    """ Dự kiến giao sớm nhất """
    expected_delivery_to: datetime.datetime | None | Unset = UNSET
    """ Dự kiến giao muộn nhất """
    has_partial_delivery: bool | Unset = UNSET
    """ `true` khi chỉ giao được một phần """
    service_code: None | str | Unset = UNSET
    """ Mã dịch vụ """
    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ giao hàng """
    return_pickup_address_id: None | Unset | UUID = UNSET
    """ Id địa chỉ nhận hàng hoàn """
    return_info: Any | Unset = UNSET
    """ Thông tin chặng hoàn hàng """
    expected_return: ShipmentDateRangeDto | Unset = UNSET
    has_pending_driver: bool | Unset = UNSET
    """ `true` khi đang tìm tài xế """
    driver: ShipmentDriverDto | Unset = UNSET
    eta_minutes: int | None | Unset = UNSET
    """ Còn bao nhiêu phút nữa tới """
    distance_km: float | None | Unset = UNSET
    """ Quãng đường, km """
    quote_expires_at: datetime.datetime | None | Unset = UNSET
    """ Báo giá giao hàng hết hạn lúc """
    search_deadline_at: datetime.datetime | None | Unset = UNSET
    """ Hạn tìm tài xế """
    cancel_reason_code: None | str | Unset = UNSET
    """ Mã lý do huỷ """
    cancel_reason_note: None | str | Unset = UNSET
    """ Ghi chú lý do huỷ """
    dispatch_attempt: int | Unset = UNSET
    """ Số lần tìm tài xế """
    capabilities: CarrierCapabilityDto | Unset = UNSET
    return_imminent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hãng báo sắp hoàn hàng """
    pickup_failed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm lấy hàng không thành công """
    carrier_update_count: int | Unset = UNSET
    """ Số lần hãng cập nhật """
    cod_transferred_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tiền thu hộ được chuyển về """





    def to_dict(self) -> dict[str, Any]:
        from ..models.carrier_capability_dto import CarrierCapabilityDto # noqa: PLC0415
        from ..models.shipment_carrier_details_dto import ShipmentCarrierDetailsDto # noqa: PLC0415
        from ..models.shipment_date_range_dto import ShipmentDateRangeDto # noqa: PLC0415
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
        from ..models.shipment_order_money_dto import ShipmentOrderMoneyDto # noqa: PLC0415
        from ..models.tracking_event_dto import TrackingEventDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        order_id: str | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = str(self.order_id)

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        sender_name: None | str | Unset
        if isinstance(self.sender_name, Unset):
            sender_name = UNSET
        else:
            sender_name = self.sender_name

        sender_phone: None | str | Unset
        if isinstance(self.sender_phone, Unset):
            sender_phone = UNSET
        else:
            sender_phone = self.sender_phone

        sender_address: None | str | Unset
        if isinstance(self.sender_address, Unset):
            sender_address = UNSET
        else:
            sender_address = self.sender_address

        receiver_name: None | str | Unset
        if isinstance(self.receiver_name, Unset):
            receiver_name = UNSET
        else:
            receiver_name = self.receiver_name

        receiver_phone: None | str | Unset
        if isinstance(self.receiver_phone, Unset):
            receiver_phone = UNSET
        else:
            receiver_phone = self.receiver_phone

        receiver_address: None | str | Unset
        if isinstance(self.receiver_address, Unset):
            receiver_address = UNSET
        else:
            receiver_address = self.receiver_address

        receiver_province: None | str | Unset
        if isinstance(self.receiver_province, Unset):
            receiver_province = UNSET
        else:
            receiver_province = self.receiver_province

        receiver_district: None | str | Unset
        if isinstance(self.receiver_district, Unset):
            receiver_district = UNSET
        else:
            receiver_district = self.receiver_district

        receiver_ward: None | str | Unset
        if isinstance(self.receiver_ward, Unset):
            receiver_ward = UNSET
        else:
            receiver_ward = self.receiver_ward

        cod_amount = self.cod_amount

        shipping_fee = self.shipping_fee

        insurance_value = self.insurance_value

        carrier_label_url: None | str | Unset
        if isinstance(self.carrier_label_url, Unset):
            carrier_label_url = UNSET
        else:
            carrier_label_url = self.carrier_label_url

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        failed_reason: None | str | Unset
        if isinstance(self.failed_reason, Unset):
            failed_reason = UNSET
        else:
            failed_reason = self.failed_reason

        tracking_events: list[dict[str, Any]] | None | Unset
        if isinstance(self.tracking_events, Unset):
            tracking_events = UNSET
        elif isinstance(self.tracking_events, list):
            tracking_events = []
            for tracking_events_type_0_item_data in self.tracking_events:
                tracking_events_type_0_item = tracking_events_type_0_item_data.to_dict()
                tracking_events.append(tracking_events_type_0_item)


        else:
            tracking_events = self.tracking_events

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        carrier_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier_details, Unset):
            carrier_details = self.carrier_details.to_dict()

        order_money: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_money, Unset):
            order_money = self.order_money.to_dict()

        customer_id: None | str | Unset
        if isinstance(self.customer_id, Unset):
            customer_id = UNSET
        elif isinstance(self.customer_id, UUID):
            customer_id = str(self.customer_id)
        else:
            customer_id = self.customer_id

        customer_code: None | str | Unset
        if isinstance(self.customer_code, Unset):
            customer_code = UNSET
        else:
            customer_code = self.customer_code

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        customer_phone: None | str | Unset
        if isinstance(self.customer_phone, Unset):
            customer_phone = UNSET
        else:
            customer_phone = self.customer_phone

        weight_grams: int | None | Unset
        if isinstance(self.weight_grams, Unset):
            weight_grams = UNSET
        else:
            weight_grams = self.weight_grams

        length_cm: int | None | Unset
        if isinstance(self.length_cm, Unset):
            length_cm = UNSET
        else:
            length_cm = self.length_cm

        width_cm: int | None | Unset
        if isinstance(self.width_cm, Unset):
            width_cm = UNSET
        else:
            width_cm = self.width_cm

        height_cm: int | None | Unset
        if isinstance(self.height_cm, Unset):
            height_cm = UNSET
        else:
            height_cm = self.height_cm

        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        else:
            service_type = self.service_type

        payment_role: None | str | Unset
        if isinstance(self.payment_role, Unset):
            payment_role = UNSET
        else:
            payment_role = self.payment_role

        pickup_date: None | str | Unset
        if isinstance(self.pickup_date, Unset):
            pickup_date = UNSET
        elif isinstance(self.pickup_date, datetime.date):
            pickup_date = self.pickup_date.isoformat()
        else:
            pickup_date = self.pickup_date

        picked_up_at: None | str | Unset
        if isinstance(self.picked_up_at, Unset):
            picked_up_at = UNSET
        elif isinstance(self.picked_up_at, datetime.datetime):
            picked_up_at = self.picked_up_at.isoformat()
        else:
            picked_up_at = self.picked_up_at

        expected_delivery_from: None | str | Unset
        if isinstance(self.expected_delivery_from, Unset):
            expected_delivery_from = UNSET
        elif isinstance(self.expected_delivery_from, datetime.datetime):
            expected_delivery_from = self.expected_delivery_from.isoformat()
        else:
            expected_delivery_from = self.expected_delivery_from

        expected_delivery_to: None | str | Unset
        if isinstance(self.expected_delivery_to, Unset):
            expected_delivery_to = UNSET
        elif isinstance(self.expected_delivery_to, datetime.datetime):
            expected_delivery_to = self.expected_delivery_to.isoformat()
        else:
            expected_delivery_to = self.expected_delivery_to

        has_partial_delivery = self.has_partial_delivery

        service_code: None | str | Unset
        if isinstance(self.service_code, Unset):
            service_code = UNSET
        else:
            service_code = self.service_code

        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        return_pickup_address_id: None | str | Unset
        if isinstance(self.return_pickup_address_id, Unset):
            return_pickup_address_id = UNSET
        elif isinstance(self.return_pickup_address_id, UUID):
            return_pickup_address_id = str(self.return_pickup_address_id)
        else:
            return_pickup_address_id = self.return_pickup_address_id

        return_info = self.return_info

        expected_return: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expected_return, Unset):
            expected_return = self.expected_return.to_dict()

        has_pending_driver = self.has_pending_driver

        driver: dict[str, Any] | Unset = UNSET
        if not isinstance(self.driver, Unset):
            driver = self.driver.to_dict()

        eta_minutes: int | None | Unset
        if isinstance(self.eta_minutes, Unset):
            eta_minutes = UNSET
        else:
            eta_minutes = self.eta_minutes

        distance_km: float | None | Unset
        if isinstance(self.distance_km, Unset):
            distance_km = UNSET
        else:
            distance_km = self.distance_km

        quote_expires_at: None | str | Unset
        if isinstance(self.quote_expires_at, Unset):
            quote_expires_at = UNSET
        elif isinstance(self.quote_expires_at, datetime.datetime):
            quote_expires_at = self.quote_expires_at.isoformat()
        else:
            quote_expires_at = self.quote_expires_at

        search_deadline_at: None | str | Unset
        if isinstance(self.search_deadline_at, Unset):
            search_deadline_at = UNSET
        elif isinstance(self.search_deadline_at, datetime.datetime):
            search_deadline_at = self.search_deadline_at.isoformat()
        else:
            search_deadline_at = self.search_deadline_at

        cancel_reason_code: None | str | Unset
        if isinstance(self.cancel_reason_code, Unset):
            cancel_reason_code = UNSET
        else:
            cancel_reason_code = self.cancel_reason_code

        cancel_reason_note: None | str | Unset
        if isinstance(self.cancel_reason_note, Unset):
            cancel_reason_note = UNSET
        else:
            cancel_reason_note = self.cancel_reason_note

        dispatch_attempt = self.dispatch_attempt

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        return_imminent_at: None | str | Unset
        if isinstance(self.return_imminent_at, Unset):
            return_imminent_at = UNSET
        elif isinstance(self.return_imminent_at, datetime.datetime):
            return_imminent_at = self.return_imminent_at.isoformat()
        else:
            return_imminent_at = self.return_imminent_at

        pickup_failed_at: None | str | Unset
        if isinstance(self.pickup_failed_at, Unset):
            pickup_failed_at = UNSET
        elif isinstance(self.pickup_failed_at, datetime.datetime):
            pickup_failed_at = self.pickup_failed_at.isoformat()
        else:
            pickup_failed_at = self.pickup_failed_at

        carrier_update_count = self.carrier_update_count

        cod_transferred_at: None | str | Unset
        if isinstance(self.cod_transferred_at, Unset):
            cod_transferred_at = UNSET
        elif isinstance(self.cod_transferred_at, datetime.datetime):
            cod_transferred_at = self.cod_transferred_at.isoformat()
        else:
            cod_transferred_at = self.cod_transferred_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if tracking_code is not UNSET:
            field_dict["trackingCode"] = tracking_code
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if status is not UNSET:
            field_dict["status"] = status
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if sender_name is not UNSET:
            field_dict["senderName"] = sender_name
        if sender_phone is not UNSET:
            field_dict["senderPhone"] = sender_phone
        if sender_address is not UNSET:
            field_dict["senderAddress"] = sender_address
        if receiver_name is not UNSET:
            field_dict["receiverName"] = receiver_name
        if receiver_phone is not UNSET:
            field_dict["receiverPhone"] = receiver_phone
        if receiver_address is not UNSET:
            field_dict["receiverAddress"] = receiver_address
        if receiver_province is not UNSET:
            field_dict["receiverProvince"] = receiver_province
        if receiver_district is not UNSET:
            field_dict["receiverDistrict"] = receiver_district
        if receiver_ward is not UNSET:
            field_dict["receiverWard"] = receiver_ward
        if cod_amount is not UNSET:
            field_dict["codAmount"] = cod_amount
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if insurance_value is not UNSET:
            field_dict["insuranceValue"] = insurance_value
        if carrier_label_url is not UNSET:
            field_dict["carrierLabelUrl"] = carrier_label_url
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if failed_reason is not UNSET:
            field_dict["failedReason"] = failed_reason
        if tracking_events is not UNSET:
            field_dict["trackingEvents"] = tracking_events
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if notes is not UNSET:
            field_dict["notes"] = notes
        if carrier_details is not UNSET:
            field_dict["carrierDetails"] = carrier_details
        if order_money is not UNSET:
            field_dict["orderMoney"] = order_money
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer_code is not UNSET:
            field_dict["customerCode"] = customer_code
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if weight_grams is not UNSET:
            field_dict["weightGrams"] = weight_grams
        if length_cm is not UNSET:
            field_dict["lengthCm"] = length_cm
        if width_cm is not UNSET:
            field_dict["widthCm"] = width_cm
        if height_cm is not UNSET:
            field_dict["heightCm"] = height_cm
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if payment_role is not UNSET:
            field_dict["paymentRole"] = payment_role
        if pickup_date is not UNSET:
            field_dict["pickupDate"] = pickup_date
        if picked_up_at is not UNSET:
            field_dict["pickedUpAt"] = picked_up_at
        if expected_delivery_from is not UNSET:
            field_dict["expectedDeliveryFrom"] = expected_delivery_from
        if expected_delivery_to is not UNSET:
            field_dict["expectedDeliveryTo"] = expected_delivery_to
        if has_partial_delivery is not UNSET:
            field_dict["hasPartialDelivery"] = has_partial_delivery
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if return_pickup_address_id is not UNSET:
            field_dict["returnPickupAddressId"] = return_pickup_address_id
        if return_info is not UNSET:
            field_dict["returnInfo"] = return_info
        if expected_return is not UNSET:
            field_dict["expectedReturn"] = expected_return
        if has_pending_driver is not UNSET:
            field_dict["hasPendingDriver"] = has_pending_driver
        if driver is not UNSET:
            field_dict["driver"] = driver
        if eta_minutes is not UNSET:
            field_dict["etaMinutes"] = eta_minutes
        if distance_km is not UNSET:
            field_dict["distanceKm"] = distance_km
        if quote_expires_at is not UNSET:
            field_dict["quoteExpiresAt"] = quote_expires_at
        if search_deadline_at is not UNSET:
            field_dict["searchDeadlineAt"] = search_deadline_at
        if cancel_reason_code is not UNSET:
            field_dict["cancelReasonCode"] = cancel_reason_code
        if cancel_reason_note is not UNSET:
            field_dict["cancelReasonNote"] = cancel_reason_note
        if dispatch_attempt is not UNSET:
            field_dict["dispatchAttempt"] = dispatch_attempt
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if return_imminent_at is not UNSET:
            field_dict["returnImminentAt"] = return_imminent_at
        if pickup_failed_at is not UNSET:
            field_dict["pickupFailedAt"] = pickup_failed_at
        if carrier_update_count is not UNSET:
            field_dict["carrierUpdateCount"] = carrier_update_count
        if cod_transferred_at is not UNSET:
            field_dict["codTransferredAt"] = cod_transferred_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.carrier_capability_dto import CarrierCapabilityDto # noqa: PLC0415
        from ..models.shipment_carrier_details_dto import ShipmentCarrierDetailsDto # noqa: PLC0415
        from ..models.shipment_date_range_dto import ShipmentDateRangeDto # noqa: PLC0415
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
        from ..models.shipment_order_money_dto import ShipmentOrderMoneyDto # noqa: PLC0415
        from ..models.tracking_event_dto import TrackingEventDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        def _parse_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_name = _parse_sender_name(d.pop("senderName", UNSET))


        def _parse_sender_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_phone = _parse_sender_phone(d.pop("senderPhone", UNSET))


        def _parse_sender_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_address = _parse_sender_address(d.pop("senderAddress", UNSET))


        def _parse_receiver_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_name = _parse_receiver_name(d.pop("receiverName", UNSET))


        def _parse_receiver_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_phone = _parse_receiver_phone(d.pop("receiverPhone", UNSET))


        def _parse_receiver_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_address = _parse_receiver_address(d.pop("receiverAddress", UNSET))


        def _parse_receiver_province(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_province = _parse_receiver_province(d.pop("receiverProvince", UNSET))


        def _parse_receiver_district(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_district = _parse_receiver_district(d.pop("receiverDistrict", UNSET))


        def _parse_receiver_ward(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_ward = _parse_receiver_ward(d.pop("receiverWard", UNSET))


        cod_amount = d.pop("codAmount", UNSET)

        shipping_fee = d.pop("shippingFee", UNSET)

        insurance_value = d.pop("insuranceValue", UNSET)

        def _parse_carrier_label_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_label_url = _parse_carrier_label_url(d.pop("carrierLabelUrl", UNSET))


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


        def _parse_failed_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failed_reason = _parse_failed_reason(d.pop("failedReason", UNSET))


        def _parse_tracking_events(data: object) -> list[TrackingEventDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tracking_events_type_0 = []
                _tracking_events_type_0 = data
                for tracking_events_type_0_item_data in (_tracking_events_type_0):
                    tracking_events_type_0_item = TrackingEventDto.from_dict(tracking_events_type_0_item_data)



                    tracking_events_type_0.append(tracking_events_type_0_item)

                return tracking_events_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrackingEventDto] | None | Unset, data)

        tracking_events = _parse_tracking_events(d.pop("trackingEvents", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _carrier_details = d.pop("carrierDetails", UNSET)
        carrier_details: ShipmentCarrierDetailsDto | Unset
        if isinstance(_carrier_details,  Unset):
            carrier_details = UNSET
        else:
            carrier_details = ShipmentCarrierDetailsDto.from_dict(_carrier_details)




        _order_money = d.pop("orderMoney", UNSET)
        order_money: ShipmentOrderMoneyDto | Unset
        if isinstance(_order_money,  Unset):
            order_money = UNSET
        else:
            order_money = ShipmentOrderMoneyDto.from_dict(_order_money)




        def _parse_customer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_id_type_0 = UUID(data)



                return customer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        customer_id = _parse_customer_id(d.pop("customerId", UNSET))


        def _parse_customer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_code = _parse_customer_code(d.pop("customerCode", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_customer_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_phone = _parse_customer_phone(d.pop("customerPhone", UNSET))


        def _parse_weight_grams(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        weight_grams = _parse_weight_grams(d.pop("weightGrams", UNSET))


        def _parse_length_cm(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        length_cm = _parse_length_cm(d.pop("lengthCm", UNSET))


        def _parse_width_cm(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        width_cm = _parse_width_cm(d.pop("widthCm", UNSET))


        def _parse_height_cm(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        height_cm = _parse_height_cm(d.pop("heightCm", UNSET))


        def _parse_service_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


        def _parse_payment_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_role = _parse_payment_role(d.pop("paymentRole", UNSET))


        def _parse_pickup_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pickup_date_type_0 = datetime.date.fromisoformat(data)



                return pickup_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        pickup_date = _parse_pickup_date(d.pop("pickupDate", UNSET))


        def _parse_picked_up_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                picked_up_at_type_0 = datetime.datetime.fromisoformat(data)



                return picked_up_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        picked_up_at = _parse_picked_up_at(d.pop("pickedUpAt", UNSET))


        def _parse_expected_delivery_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_delivery_from_type_0 = datetime.datetime.fromisoformat(data)



                return expected_delivery_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_delivery_from = _parse_expected_delivery_from(d.pop("expectedDeliveryFrom", UNSET))


        def _parse_expected_delivery_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_delivery_to_type_0 = datetime.datetime.fromisoformat(data)



                return expected_delivery_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_delivery_to = _parse_expected_delivery_to(d.pop("expectedDeliveryTo", UNSET))


        has_partial_delivery = d.pop("hasPartialDelivery", UNSET)

        def _parse_service_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_code = _parse_service_code(d.pop("serviceCode", UNSET))


        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))


        def _parse_return_pickup_address_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return_pickup_address_id_type_0 = UUID(data)



                return return_pickup_address_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        return_pickup_address_id = _parse_return_pickup_address_id(d.pop("returnPickupAddressId", UNSET))


        return_info = d.pop("returnInfo", UNSET)

        _expected_return = d.pop("expectedReturn", UNSET)
        expected_return: ShipmentDateRangeDto | Unset
        if isinstance(_expected_return,  Unset):
            expected_return = UNSET
        else:
            expected_return = ShipmentDateRangeDto.from_dict(_expected_return)




        has_pending_driver = d.pop("hasPendingDriver", UNSET)

        _driver = d.pop("driver", UNSET)
        driver: ShipmentDriverDto | Unset
        if isinstance(_driver,  Unset):
            driver = UNSET
        else:
            driver = ShipmentDriverDto.from_dict(_driver)




        def _parse_eta_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        eta_minutes = _parse_eta_minutes(d.pop("etaMinutes", UNSET))


        def _parse_distance_km(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        distance_km = _parse_distance_km(d.pop("distanceKm", UNSET))


        def _parse_quote_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                quote_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return quote_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        quote_expires_at = _parse_quote_expires_at(d.pop("quoteExpiresAt", UNSET))


        def _parse_search_deadline_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                search_deadline_at_type_0 = datetime.datetime.fromisoformat(data)



                return search_deadline_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        search_deadline_at = _parse_search_deadline_at(d.pop("searchDeadlineAt", UNSET))


        def _parse_cancel_reason_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason_code = _parse_cancel_reason_code(d.pop("cancelReasonCode", UNSET))


        def _parse_cancel_reason_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason_note = _parse_cancel_reason_note(d.pop("cancelReasonNote", UNSET))


        dispatch_attempt = d.pop("dispatchAttempt", UNSET)

        _capabilities = d.pop("capabilities", UNSET)
        capabilities: CarrierCapabilityDto | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = CarrierCapabilityDto.from_dict(_capabilities)




        def _parse_return_imminent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return_imminent_at_type_0 = datetime.datetime.fromisoformat(data)



                return return_imminent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        return_imminent_at = _parse_return_imminent_at(d.pop("returnImminentAt", UNSET))


        def _parse_pickup_failed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pickup_failed_at_type_0 = datetime.datetime.fromisoformat(data)



                return pickup_failed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        pickup_failed_at = _parse_pickup_failed_at(d.pop("pickupFailedAt", UNSET))


        carrier_update_count = d.pop("carrierUpdateCount", UNSET)

        def _parse_cod_transferred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cod_transferred_at_type_0 = datetime.datetime.fromisoformat(data)



                return cod_transferred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cod_transferred_at = _parse_cod_transferred_at(d.pop("codTransferredAt", UNSET))


        shipment_detail_dto = cls(
            id=id,
            tracking_code=tracking_code,
            carrier_code=carrier_code,
            status=status,
            order_id=order_id,
            order_code=order_code,
            sender_name=sender_name,
            sender_phone=sender_phone,
            sender_address=sender_address,
            receiver_name=receiver_name,
            receiver_phone=receiver_phone,
            receiver_address=receiver_address,
            receiver_province=receiver_province,
            receiver_district=receiver_district,
            receiver_ward=receiver_ward,
            cod_amount=cod_amount,
            shipping_fee=shipping_fee,
            insurance_value=insurance_value,
            carrier_label_url=carrier_label_url,
            delivered_at=delivered_at,
            failed_reason=failed_reason,
            tracking_events=tracking_events,
            created_at=created_at,
            updated_at=updated_at,
            notes=notes,
            carrier_details=carrier_details,
            order_money=order_money,
            customer_id=customer_id,
            customer_code=customer_code,
            customer_name=customer_name,
            customer_phone=customer_phone,
            weight_grams=weight_grams,
            length_cm=length_cm,
            width_cm=width_cm,
            height_cm=height_cm,
            service_type=service_type,
            payment_role=payment_role,
            pickup_date=pickup_date,
            picked_up_at=picked_up_at,
            expected_delivery_from=expected_delivery_from,
            expected_delivery_to=expected_delivery_to,
            has_partial_delivery=has_partial_delivery,
            service_code=service_code,
            service_name=service_name,
            return_pickup_address_id=return_pickup_address_id,
            return_info=return_info,
            expected_return=expected_return,
            has_pending_driver=has_pending_driver,
            driver=driver,
            eta_minutes=eta_minutes,
            distance_km=distance_km,
            quote_expires_at=quote_expires_at,
            search_deadline_at=search_deadline_at,
            cancel_reason_code=cancel_reason_code,
            cancel_reason_note=cancel_reason_note,
            dispatch_attempt=dispatch_attempt,
            capabilities=capabilities,
            return_imminent_at=return_imminent_at,
            pickup_failed_at=pickup_failed_at,
            carrier_update_count=carrier_update_count,
            cod_transferred_at=cod_transferred_at,
        )

        return shipment_detail_dto

