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





T = TypeVar("T", bound="ShipmentCarrierDetailsDto")



@_attrs_define
class ShipmentCarrierDetailsDto:
    

    carrier_config_id: None | Unset | UUID = UNSET
    """ Id cấu hình vận chuyển """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    pickup_address_id: None | Unset | UUID = UNSET
    """ Id địa chỉ lấy hàng """
    external_order_id: None | str | Unset = UNSET
    """ Mã đơn bên hãng giao hàng """
    carrier_status_code: None | str | Unset = UNSET
    """ Mã trạng thái của hãng """
    driver_name: None | str | Unset = UNSET
    """ Tên tài xế """
    driver_phone: None | str | Unset = UNSET
    """ Số điện thoại tài xế """
    driver_vehicle_type: None | str | Unset = UNSET
    """ Loại xe """
    driver_vehicle_plate: None | str | Unset = UNSET
    """ Biển số xe """
    actual_fee: float | None | Unset = UNSET
    """ Phí giao thực tế, VND """
    return_fee: float | None | Unset = UNSET
    """ Phí hoàn hàng, VND """
    receiver_latitude: float | None | Unset = UNSET
    """ Vĩ độ người nhận """
    receiver_longitude: float | None | Unset = UNSET
    """ Kinh độ người nhận """
    fee_breakdown: Any | Unset = UNSET
    """ Chi tiết phí giao dự kiến """
    proof_urls: Any | Unset = UNSET
    """ Ảnh xác nhận giao hàng """
    hold_info: Any | Unset = UNSET
    """ Thông tin khi đơn bị giữ """
    carrier_options: Any | Unset = UNSET
    """ Tuỳ chọn của đơn vị vận chuyển """
    reverse_tracking_code: None | str | Unset = UNSET
    """ Mã vận đơn chiều hoàn """
    tracking_link: None | str | Unset = UNSET
    """ Đường dẫn theo dõi """
    carrier_order_type: int | None | Unset = UNSET
    """ Loại đơn bên hãng """
    carrier_ticket_id: None | str | Unset = UNSET
    """ Mã yêu cầu hỗ trợ bên hãng giao hàng """
    collect_fee_status: None | str | Unset = UNSET
    """ Tình trạng thu phí do hãng báo """
    payment_status: None | str | Unset = UNSET
    """ Tình trạng thanh toán cước do hãng báo """
    chargeable_weight_grams: int | None | Unset = UNSET
    """ Khối lượng tính phí, gram """
    partial_delivery: Any | Unset = UNSET
    """ Chi tiết giao một phần """
    service_code: None | str | Unset = UNSET
    """ Mã dịch vụ """
    service_name: None | str | Unset = UNSET
    """ Tên dịch vụ giao hàng """
    return_pickup_address_id: None | Unset | UUID = UNSET
    """ Id địa chỉ nhận hàng hoàn """
    return_info: Any | Unset = UNSET
    """ Thông tin chặng hoàn hàng """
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
    actual_fee_breakdown: Any | Unset = UNSET
    """ Chi tiết phí giao thực tế """
    sort_codes: Any | Unset = UNSET
    """ Mã phân tuyến của hãng """
    return_imminent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hãng báo sắp hoàn hàng """
    pickup_failed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm lấy hàng không thành công """
    carrier_update_count: int | Unset = UNSET
    """ Số lần hãng cập nhật """
    cod_transferred_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tiền thu hộ được chuyển về """





    def to_dict(self) -> dict[str, Any]:
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
        carrier_config_id: None | str | Unset
        if isinstance(self.carrier_config_id, Unset):
            carrier_config_id = UNSET
        elif isinstance(self.carrier_config_id, UUID):
            carrier_config_id = str(self.carrier_config_id)
        else:
            carrier_config_id = self.carrier_config_id

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        pickup_address_id: None | str | Unset
        if isinstance(self.pickup_address_id, Unset):
            pickup_address_id = UNSET
        elif isinstance(self.pickup_address_id, UUID):
            pickup_address_id = str(self.pickup_address_id)
        else:
            pickup_address_id = self.pickup_address_id

        external_order_id: None | str | Unset
        if isinstance(self.external_order_id, Unset):
            external_order_id = UNSET
        else:
            external_order_id = self.external_order_id

        carrier_status_code: None | str | Unset
        if isinstance(self.carrier_status_code, Unset):
            carrier_status_code = UNSET
        else:
            carrier_status_code = self.carrier_status_code

        driver_name: None | str | Unset
        if isinstance(self.driver_name, Unset):
            driver_name = UNSET
        else:
            driver_name = self.driver_name

        driver_phone: None | str | Unset
        if isinstance(self.driver_phone, Unset):
            driver_phone = UNSET
        else:
            driver_phone = self.driver_phone

        driver_vehicle_type: None | str | Unset
        if isinstance(self.driver_vehicle_type, Unset):
            driver_vehicle_type = UNSET
        else:
            driver_vehicle_type = self.driver_vehicle_type

        driver_vehicle_plate: None | str | Unset
        if isinstance(self.driver_vehicle_plate, Unset):
            driver_vehicle_plate = UNSET
        else:
            driver_vehicle_plate = self.driver_vehicle_plate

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

        receiver_latitude: float | None | Unset
        if isinstance(self.receiver_latitude, Unset):
            receiver_latitude = UNSET
        else:
            receiver_latitude = self.receiver_latitude

        receiver_longitude: float | None | Unset
        if isinstance(self.receiver_longitude, Unset):
            receiver_longitude = UNSET
        else:
            receiver_longitude = self.receiver_longitude

        fee_breakdown = self.fee_breakdown

        proof_urls = self.proof_urls

        hold_info = self.hold_info

        carrier_options = self.carrier_options

        reverse_tracking_code: None | str | Unset
        if isinstance(self.reverse_tracking_code, Unset):
            reverse_tracking_code = UNSET
        else:
            reverse_tracking_code = self.reverse_tracking_code

        tracking_link: None | str | Unset
        if isinstance(self.tracking_link, Unset):
            tracking_link = UNSET
        else:
            tracking_link = self.tracking_link

        carrier_order_type: int | None | Unset
        if isinstance(self.carrier_order_type, Unset):
            carrier_order_type = UNSET
        else:
            carrier_order_type = self.carrier_order_type

        carrier_ticket_id: None | str | Unset
        if isinstance(self.carrier_ticket_id, Unset):
            carrier_ticket_id = UNSET
        else:
            carrier_ticket_id = self.carrier_ticket_id

        collect_fee_status: None | str | Unset
        if isinstance(self.collect_fee_status, Unset):
            collect_fee_status = UNSET
        else:
            collect_fee_status = self.collect_fee_status

        payment_status: None | str | Unset
        if isinstance(self.payment_status, Unset):
            payment_status = UNSET
        else:
            payment_status = self.payment_status

        chargeable_weight_grams: int | None | Unset
        if isinstance(self.chargeable_weight_grams, Unset):
            chargeable_weight_grams = UNSET
        else:
            chargeable_weight_grams = self.chargeable_weight_grams

        partial_delivery = self.partial_delivery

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

        actual_fee_breakdown = self.actual_fee_breakdown

        sort_codes = self.sort_codes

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
        if carrier_config_id is not UNSET:
            field_dict["carrierConfigId"] = carrier_config_id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if pickup_address_id is not UNSET:
            field_dict["pickupAddressId"] = pickup_address_id
        if external_order_id is not UNSET:
            field_dict["externalOrderId"] = external_order_id
        if carrier_status_code is not UNSET:
            field_dict["carrierStatusCode"] = carrier_status_code
        if driver_name is not UNSET:
            field_dict["driverName"] = driver_name
        if driver_phone is not UNSET:
            field_dict["driverPhone"] = driver_phone
        if driver_vehicle_type is not UNSET:
            field_dict["driverVehicleType"] = driver_vehicle_type
        if driver_vehicle_plate is not UNSET:
            field_dict["driverVehiclePlate"] = driver_vehicle_plate
        if actual_fee is not UNSET:
            field_dict["actualFee"] = actual_fee
        if return_fee is not UNSET:
            field_dict["returnFee"] = return_fee
        if receiver_latitude is not UNSET:
            field_dict["receiverLatitude"] = receiver_latitude
        if receiver_longitude is not UNSET:
            field_dict["receiverLongitude"] = receiver_longitude
        if fee_breakdown is not UNSET:
            field_dict["feeBreakdown"] = fee_breakdown
        if proof_urls is not UNSET:
            field_dict["proofUrls"] = proof_urls
        if hold_info is not UNSET:
            field_dict["holdInfo"] = hold_info
        if carrier_options is not UNSET:
            field_dict["carrierOptions"] = carrier_options
        if reverse_tracking_code is not UNSET:
            field_dict["reverseTrackingCode"] = reverse_tracking_code
        if tracking_link is not UNSET:
            field_dict["trackingLink"] = tracking_link
        if carrier_order_type is not UNSET:
            field_dict["carrierOrderType"] = carrier_order_type
        if carrier_ticket_id is not UNSET:
            field_dict["carrierTicketId"] = carrier_ticket_id
        if collect_fee_status is not UNSET:
            field_dict["collectFeeStatus"] = collect_fee_status
        if payment_status is not UNSET:
            field_dict["paymentStatus"] = payment_status
        if chargeable_weight_grams is not UNSET:
            field_dict["chargeableWeightGrams"] = chargeable_weight_grams
        if partial_delivery is not UNSET:
            field_dict["partialDelivery"] = partial_delivery
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if return_pickup_address_id is not UNSET:
            field_dict["returnPickupAddressId"] = return_pickup_address_id
        if return_info is not UNSET:
            field_dict["returnInfo"] = return_info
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
        if actual_fee_breakdown is not UNSET:
            field_dict["actualFeeBreakdown"] = actual_fee_breakdown
        if sort_codes is not UNSET:
            field_dict["sortCodes"] = sort_codes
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
        from ..models.shipment_driver_dto import ShipmentDriverDto # noqa: PLC0415
        d = dict(src_dict)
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


        def _parse_pickup_address_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pickup_address_id_type_0 = UUID(data)



                return pickup_address_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pickup_address_id = _parse_pickup_address_id(d.pop("pickupAddressId", UNSET))


        def _parse_external_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_order_id = _parse_external_order_id(d.pop("externalOrderId", UNSET))


        def _parse_carrier_status_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_status_code = _parse_carrier_status_code(d.pop("carrierStatusCode", UNSET))


        def _parse_driver_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driver_name = _parse_driver_name(d.pop("driverName", UNSET))


        def _parse_driver_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driver_phone = _parse_driver_phone(d.pop("driverPhone", UNSET))


        def _parse_driver_vehicle_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driver_vehicle_type = _parse_driver_vehicle_type(d.pop("driverVehicleType", UNSET))


        def _parse_driver_vehicle_plate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driver_vehicle_plate = _parse_driver_vehicle_plate(d.pop("driverVehiclePlate", UNSET))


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


        def _parse_receiver_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        receiver_latitude = _parse_receiver_latitude(d.pop("receiverLatitude", UNSET))


        def _parse_receiver_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        receiver_longitude = _parse_receiver_longitude(d.pop("receiverLongitude", UNSET))


        fee_breakdown = d.pop("feeBreakdown", UNSET)

        proof_urls = d.pop("proofUrls", UNSET)

        hold_info = d.pop("holdInfo", UNSET)

        carrier_options = d.pop("carrierOptions", UNSET)

        def _parse_reverse_tracking_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reverse_tracking_code = _parse_reverse_tracking_code(d.pop("reverseTrackingCode", UNSET))


        def _parse_tracking_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_link = _parse_tracking_link(d.pop("trackingLink", UNSET))


        def _parse_carrier_order_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        carrier_order_type = _parse_carrier_order_type(d.pop("carrierOrderType", UNSET))


        def _parse_carrier_ticket_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carrier_ticket_id = _parse_carrier_ticket_id(d.pop("carrierTicketId", UNSET))


        def _parse_collect_fee_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collect_fee_status = _parse_collect_fee_status(d.pop("collectFeeStatus", UNSET))


        def _parse_payment_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_status = _parse_payment_status(d.pop("paymentStatus", UNSET))


        def _parse_chargeable_weight_grams(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chargeable_weight_grams = _parse_chargeable_weight_grams(d.pop("chargeableWeightGrams", UNSET))


        partial_delivery = d.pop("partialDelivery", UNSET)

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

        actual_fee_breakdown = d.pop("actualFeeBreakdown", UNSET)

        sort_codes = d.pop("sortCodes", UNSET)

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


        shipment_carrier_details_dto = cls(
            carrier_config_id=carrier_config_id,
            branch_id=branch_id,
            pickup_address_id=pickup_address_id,
            external_order_id=external_order_id,
            carrier_status_code=carrier_status_code,
            driver_name=driver_name,
            driver_phone=driver_phone,
            driver_vehicle_type=driver_vehicle_type,
            driver_vehicle_plate=driver_vehicle_plate,
            actual_fee=actual_fee,
            return_fee=return_fee,
            receiver_latitude=receiver_latitude,
            receiver_longitude=receiver_longitude,
            fee_breakdown=fee_breakdown,
            proof_urls=proof_urls,
            hold_info=hold_info,
            carrier_options=carrier_options,
            reverse_tracking_code=reverse_tracking_code,
            tracking_link=tracking_link,
            carrier_order_type=carrier_order_type,
            carrier_ticket_id=carrier_ticket_id,
            collect_fee_status=collect_fee_status,
            payment_status=payment_status,
            chargeable_weight_grams=chargeable_weight_grams,
            partial_delivery=partial_delivery,
            service_code=service_code,
            service_name=service_name,
            return_pickup_address_id=return_pickup_address_id,
            return_info=return_info,
            has_pending_driver=has_pending_driver,
            driver=driver,
            eta_minutes=eta_minutes,
            distance_km=distance_km,
            quote_expires_at=quote_expires_at,
            search_deadline_at=search_deadline_at,
            cancel_reason_code=cancel_reason_code,
            cancel_reason_note=cancel_reason_note,
            dispatch_attempt=dispatch_attempt,
            actual_fee_breakdown=actual_fee_breakdown,
            sort_codes=sort_codes,
            return_imminent_at=return_imminent_at,
            pickup_failed_at=pickup_failed_at,
            carrier_update_count=carrier_update_count,
            cod_transferred_at=cod_transferred_at,
        )

        return shipment_carrier_details_dto

