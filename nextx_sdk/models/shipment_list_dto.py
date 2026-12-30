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
  from ..models.shipment_driver_dto import ShipmentDriverDto





T = TypeVar("T", bound="ShipmentListDto")



@_attrs_define
class ShipmentListDto:
    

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
    receiver_name: None | str | Unset = UNSET
    """ Tên người nhận """
    receiver_phone: None | str | Unset = UNSET
    """ Số điện thoại người nhận """
    cod_amount: float | Unset = UNSET
    """ Tiền thu hộ khi giao, VND """
    shipping_fee: float | Unset = UNSET
    """ Phí giao hàng, VND """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong Bán hàng """
    customer_code: None | str | Unset = UNSET
    """ Mã khách hàng """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    receiver_address: None | str | Unset = UNSET
    """ Địa chỉ người nhận """
    receiver_province: None | str | Unset = UNSET
    """ Mã tỉnh người nhận """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    delivered_at: datetime.datetime | None | Unset = UNSET
    """ Giao xong lúc """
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
    service_type: None | str | Unset = UNSET
    """ Loại dịch vụ """
    service_code: None | str | Unset = UNSET
    """ Mã dịch vụ """
    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ giao hàng """
    carrier_status_code: None | str | Unset = UNSET
    """ Mã trạng thái của hãng """
    eta_minutes: int | None | Unset = UNSET
    """ Còn bao nhiêu phút nữa tới """
    has_pending_driver: bool | Unset = UNSET
    """ `true` khi đang tìm tài xế """
    driver: ShipmentDriverDto | Unset = UNSET
    return_pickup_address_id: None | Unset | UUID = UNSET
    """ Id địa chỉ nhận hàng hoàn """
    search_deadline_at: datetime.datetime | None | Unset = UNSET
    """ Hạn tìm tài xế """
    return_imminent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hãng báo sắp hoàn hàng """
    pickup_failed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm lấy hàng không thành công """
    carrier_config_id: None | Unset | UUID = UNSET
    """ Id cấu hình vận chuyển """
    partner_name: None | str | Unset = UNSET
    """ Tên đối tác giao hàng """
    actual_fee: float | None | Unset = UNSET
    """ Phí giao thực tế, VND """
    return_fee: float | None | Unset = UNSET
    """ Phí hoàn hàng, VND """
    cod_settled_amount: float | Unset = UNSET
    """ Tiền thu hộ đã nộp về, VND """
    fee_settled_amount: float | Unset = UNSET
    """ Phí giao đã đối soát, VND """
    order_debt: float | Unset = UNSET
    """ Đơn hàng còn nợ, VND """
    order_total: float | Unset = UNSET
    """ Tổng tiền đơn hàng, VND """
    order_paid: float | Unset = UNSET
    """ Đơn hàng đã trả, VND """
    sender_name: None | str | Unset = UNSET
    """ Tên người gửi """
    sender_phone: None | str | Unset = UNSET
    """ Số điện thoại người gửi """
    cod_transferred_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tiền thu hộ được chuyển về """
    created_by: None | Unset | UUID = UNSET
    """ Id người tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    order_assigned_to: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách đơn hàng """
    order_assigned_to_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách đơn hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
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

        cod_amount = self.cod_amount

        shipping_fee = self.shipping_fee

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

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

        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        else:
            service_type = self.service_type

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

        carrier_status_code: None | str | Unset
        if isinstance(self.carrier_status_code, Unset):
            carrier_status_code = UNSET
        else:
            carrier_status_code = self.carrier_status_code

        eta_minutes: int | None | Unset
        if isinstance(self.eta_minutes, Unset):
            eta_minutes = UNSET
        else:
            eta_minutes = self.eta_minutes

        has_pending_driver = self.has_pending_driver

        driver: dict[str, Any] | Unset = UNSET
        if not isinstance(self.driver, Unset):
            driver = self.driver.to_dict()

        return_pickup_address_id: None | str | Unset
        if isinstance(self.return_pickup_address_id, Unset):
            return_pickup_address_id = UNSET
        elif isinstance(self.return_pickup_address_id, UUID):
            return_pickup_address_id = str(self.return_pickup_address_id)
        else:
            return_pickup_address_id = self.return_pickup_address_id

        search_deadline_at: None | str | Unset
        if isinstance(self.search_deadline_at, Unset):
            search_deadline_at = UNSET
        elif isinstance(self.search_deadline_at, datetime.datetime):
            search_deadline_at = self.search_deadline_at.isoformat()
        else:
            search_deadline_at = self.search_deadline_at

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

        carrier_config_id: None | str | Unset
        if isinstance(self.carrier_config_id, Unset):
            carrier_config_id = UNSET
        elif isinstance(self.carrier_config_id, UUID):
            carrier_config_id = str(self.carrier_config_id)
        else:
            carrier_config_id = self.carrier_config_id

        partner_name: None | str | Unset
        if isinstance(self.partner_name, Unset):
            partner_name = UNSET
        else:
            partner_name = self.partner_name

        actual_fee: float | None | Unset
        if isinstance(self.actual_fee, Unset):
            actual_fee = UNSET
        else:
            actual_fee = self.actual_fee

        return_fee: float | None | Unset
        if isinstance(self.return_fee, Unset):
            return_fee = UNSET
        else:
            return_fee = self.return_fee

        cod_settled_amount = self.cod_settled_amount

        fee_settled_amount = self.fee_settled_amount

        order_debt = self.order_debt

        order_total = self.order_total

        order_paid = self.order_paid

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

        cod_transferred_at: None | str | Unset
        if isinstance(self.cod_transferred_at, Unset):
            cod_transferred_at = UNSET
        elif isinstance(self.cod_transferred_at, datetime.datetime):
            cod_transferred_at = self.cod_transferred_at.isoformat()
        else:
            cod_transferred_at = self.cod_transferred_at

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        order_assigned_to: None | str | Unset
        if isinstance(self.order_assigned_to, Unset):
            order_assigned_to = UNSET
        elif isinstance(self.order_assigned_to, UUID):
            order_assigned_to = str(self.order_assigned_to)
        else:
            order_assigned_to = self.order_assigned_to

        order_assigned_to_name: None | str | Unset
        if isinstance(self.order_assigned_to_name, Unset):
            order_assigned_to_name = UNSET
        else:
            order_assigned_to_name = self.order_assigned_to_name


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
        if receiver_name is not UNSET:
            field_dict["receiverName"] = receiver_name
        if receiver_phone is not UNSET:
            field_dict["receiverPhone"] = receiver_phone
        if cod_amount is not UNSET:
            field_dict["codAmount"] = cod_amount
        if shipping_fee is not UNSET:
            field_dict["shippingFee"] = shipping_fee
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if notes is not UNSET:
            field_dict["notes"] = notes
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer_code is not UNSET:
            field_dict["customerCode"] = customer_code
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if receiver_address is not UNSET:
            field_dict["receiverAddress"] = receiver_address
        if receiver_province is not UNSET:
            field_dict["receiverProvince"] = receiver_province
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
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
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if carrier_status_code is not UNSET:
            field_dict["carrierStatusCode"] = carrier_status_code
        if eta_minutes is not UNSET:
            field_dict["etaMinutes"] = eta_minutes
        if has_pending_driver is not UNSET:
            field_dict["hasPendingDriver"] = has_pending_driver
        if driver is not UNSET:
            field_dict["driver"] = driver
        if return_pickup_address_id is not UNSET:
            field_dict["returnPickupAddressId"] = return_pickup_address_id
        if search_deadline_at is not UNSET:
            field_dict["searchDeadlineAt"] = search_deadline_at
        if return_imminent_at is not UNSET:
            field_dict["returnImminentAt"] = return_imminent_at
        if pickup_failed_at is not UNSET:
            field_dict["pickupFailedAt"] = pickup_failed_at
        if carrier_config_id is not UNSET:
            field_dict["carrierConfigId"] = carrier_config_id
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if actual_fee is not UNSET:
            field_dict["actualFee"] = actual_fee
        if return_fee is not UNSET:
            field_dict["returnFee"] = return_fee
        if cod_settled_amount is not UNSET:
            field_dict["codSettledAmount"] = cod_settled_amount
        if fee_settled_amount is not UNSET:
            field_dict["feeSettledAmount"] = fee_settled_amount
        if order_debt is not UNSET:
            field_dict["orderDebt"] = order_debt
        if order_total is not UNSET:
            field_dict["orderTotal"] = order_total
        if order_paid is not UNSET:
            field_dict["orderPaid"] = order_paid
        if sender_name is not UNSET:
            field_dict["senderName"] = sender_name
        if sender_phone is not UNSET:
            field_dict["senderPhone"] = sender_phone
        if cod_transferred_at is not UNSET:
            field_dict["codTransferredAt"] = cod_transferred_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if order_assigned_to is not UNSET:
            field_dict["orderAssignedTo"] = order_assigned_to
        if order_assigned_to_name is not UNSET:
            field_dict["orderAssignedToName"] = order_assigned_to_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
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


        cod_amount = d.pop("codAmount", UNSET)

        shipping_fee = d.pop("shippingFee", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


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

        def _parse_service_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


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


        def _parse_carrier_status_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_status_code = _parse_carrier_status_code(d.pop("carrierStatusCode", UNSET))


        def _parse_eta_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        eta_minutes = _parse_eta_minutes(d.pop("etaMinutes", UNSET))


        has_pending_driver = d.pop("hasPendingDriver", UNSET)

        _driver = d.pop("driver", UNSET)
        driver: ShipmentDriverDto | Unset
        if isinstance(_driver,  Unset):
            driver = UNSET
        else:
            driver = ShipmentDriverDto.from_dict(_driver)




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


        def _parse_carrier_config_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                carrier_config_id_type_0 = UUID(data)



                return carrier_config_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        carrier_config_id = _parse_carrier_config_id(d.pop("carrierConfigId", UNSET))


        def _parse_partner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_name = _parse_partner_name(d.pop("partnerName", UNSET))


        def _parse_actual_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        actual_fee = _parse_actual_fee(d.pop("actualFee", UNSET))


        def _parse_return_fee(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        return_fee = _parse_return_fee(d.pop("returnFee", UNSET))


        cod_settled_amount = d.pop("codSettledAmount", UNSET)

        fee_settled_amount = d.pop("feeSettledAmount", UNSET)

        order_debt = d.pop("orderDebt", UNSET)

        order_total = d.pop("orderTotal", UNSET)

        order_paid = d.pop("orderPaid", UNSET)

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


        def _parse_created_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)



                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_order_assigned_to(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_assigned_to_type_0 = UUID(data)



                return order_assigned_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_assigned_to = _parse_order_assigned_to(d.pop("orderAssignedTo", UNSET))


        def _parse_order_assigned_to_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_assigned_to_name = _parse_order_assigned_to_name(d.pop("orderAssignedToName", UNSET))


        shipment_list_dto = cls(
            id=id,
            tracking_code=tracking_code,
            carrier_code=carrier_code,
            status=status,
            order_id=order_id,
            order_code=order_code,
            receiver_name=receiver_name,
            receiver_phone=receiver_phone,
            cod_amount=cod_amount,
            shipping_fee=shipping_fee,
            created_at=created_at,
            notes=notes,
            customer_id=customer_id,
            customer_code=customer_code,
            customer_name=customer_name,
            customer_phone=customer_phone,
            receiver_address=receiver_address,
            receiver_province=receiver_province,
            branch_id=branch_id,
            updated_at=updated_at,
            delivered_at=delivered_at,
            pickup_date=pickup_date,
            picked_up_at=picked_up_at,
            expected_delivery_from=expected_delivery_from,
            expected_delivery_to=expected_delivery_to,
            has_partial_delivery=has_partial_delivery,
            service_type=service_type,
            service_code=service_code,
            service_name=service_name,
            carrier_status_code=carrier_status_code,
            eta_minutes=eta_minutes,
            has_pending_driver=has_pending_driver,
            driver=driver,
            return_pickup_address_id=return_pickup_address_id,
            search_deadline_at=search_deadline_at,
            return_imminent_at=return_imminent_at,
            pickup_failed_at=pickup_failed_at,
            carrier_config_id=carrier_config_id,
            partner_name=partner_name,
            actual_fee=actual_fee,
            return_fee=return_fee,
            cod_settled_amount=cod_settled_amount,
            fee_settled_amount=fee_settled_amount,
            order_debt=order_debt,
            order_total=order_total,
            order_paid=order_paid,
            sender_name=sender_name,
            sender_phone=sender_phone,
            cod_transferred_at=cod_transferred_at,
            created_by=created_by,
            created_by_name=created_by_name,
            order_assigned_to=order_assigned_to,
            order_assigned_to_name=order_assigned_to_name,
        )

        return shipment_list_dto

