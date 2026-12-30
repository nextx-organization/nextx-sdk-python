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
  from ..models.warranty_exchange_dto import WarrantyExchangeDto





T = TypeVar("T", bound="WarrantyDetailDto")



@_attrs_define
class WarrantyDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    warranty_code: None | str | Unset = UNSET
    """ Mã bảo hành """
    policy_id: None | Unset | UUID = UNSET
    """ Id chính sách bảo hành """
    order_id: None | Unset | UUID = UNSET
    """ Id đơn hàng """
    order_item_id: None | Unset | UUID = UNSET
    """ Id dòng đơn hàng """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    serial_number: None | str | Unset = UNSET
    """ Số sê-ri của sản phẩm """
    customer_id: UUID | Unset = UNSET
    """ Id khách hàng trong Bán hàng """
    duration_months: int | Unset = UNSET
    """ Thời hạn, tháng """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    claim_count: int | Unset = UNSET
    """ Số lần bảo hành """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    is_manual: bool | Unset = UNSET
    """ Nhập tay """
    exchanges: list[WarrantyExchangeDto] | None | Unset = UNSET
    """ Các lần đổi hàng """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    customer_phone: None | str | Unset = UNSET
    """ Số điện thoại khách """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.warranty_exchange_dto import WarrantyExchangeDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        warranty_code: None | str | Unset
        if isinstance(self.warranty_code, Unset):
            warranty_code = UNSET
        else:
            warranty_code = self.warranty_code

        policy_id: None | str | Unset
        if isinstance(self.policy_id, Unset):
            policy_id = UNSET
        elif isinstance(self.policy_id, UUID):
            policy_id = str(self.policy_id)
        else:
            policy_id = self.policy_id

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_item_id: None | str | Unset
        if isinstance(self.order_item_id, Unset):
            order_item_id = UNSET
        elif isinstance(self.order_item_id, UUID):
            order_item_id = str(self.order_item_id)
        else:
            order_item_id = self.order_item_id

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        serial_number: None | str | Unset
        if isinstance(self.serial_number, Unset):
            serial_number = UNSET
        else:
            serial_number = self.serial_number

        customer_id: str | Unset = UNSET
        if not isinstance(self.customer_id, Unset):
            customer_id = str(self.customer_id)

        duration_months = self.duration_months

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        claim_count = self.claim_count

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        is_manual = self.is_manual

        exchanges: list[dict[str, Any]] | None | Unset
        if isinstance(self.exchanges, Unset):
            exchanges = UNSET
        elif isinstance(self.exchanges, list):
            exchanges = []
            for exchanges_type_0_item_data in self.exchanges:
                exchanges_type_0_item = exchanges_type_0_item_data.to_dict()
                exchanges.append(exchanges_type_0_item)


        else:
            exchanges = self.exchanges

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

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

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if warranty_code is not UNSET:
            field_dict["warrantyCode"] = warranty_code
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_item_id is not UNSET:
            field_dict["orderItemId"] = order_item_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if serial_number is not UNSET:
            field_dict["serialNumber"] = serial_number
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if status is not UNSET:
            field_dict["status"] = status
        if claim_count is not UNSET:
            field_dict["claimCount"] = claim_count
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if is_manual is not UNSET:
            field_dict["isManual"] = is_manual
        if exchanges is not UNSET:
            field_dict["exchanges"] = exchanges
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if customer_phone is not UNSET:
            field_dict["customerPhone"] = customer_phone
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.warranty_exchange_dto import WarrantyExchangeDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_warranty_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warranty_code = _parse_warranty_code(d.pop("warrantyCode", UNSET))


        def _parse_policy_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                policy_id_type_0 = UUID(data)



                return policy_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        policy_id = _parse_policy_id(d.pop("policyId", UNSET))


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


        def _parse_order_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_item_id_type_0 = UUID(data)



                return order_item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_item_id = _parse_order_item_id(d.pop("orderItemId", UNSET))


        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_serial_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_number = _parse_serial_number(d.pop("serialNumber", UNSET))


        _customer_id = d.pop("customerId", UNSET)
        customer_id: UUID | Unset
        if isinstance(_customer_id,  Unset):
            customer_id = UNSET
        else:
            customer_id = UUID(_customer_id)




        duration_months = d.pop("durationMonths", UNSET)

        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        claim_count = d.pop("claimCount", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        is_manual = d.pop("isManual", UNSET)

        def _parse_exchanges(data: object) -> list[WarrantyExchangeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exchanges_type_0 = []
                _exchanges_type_0 = data
                for exchanges_type_0_item_data in (_exchanges_type_0):
                    exchanges_type_0_item = WarrantyExchangeDto.from_dict(exchanges_type_0_item_data)



                    exchanges_type_0.append(exchanges_type_0_item)

                return exchanges_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WarrantyExchangeDto] | None | Unset, data)

        exchanges = _parse_exchanges(d.pop("exchanges", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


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


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        warranty_detail_dto = cls(
            id=id,
            warranty_code=warranty_code,
            policy_id=policy_id,
            order_id=order_id,
            order_item_id=order_item_id,
            product_id=product_id,
            variant_id=variant_id,
            serial_number=serial_number,
            customer_id=customer_id,
            duration_months=duration_months,
            start_date=start_date,
            end_date=end_date,
            status=status,
            claim_count=claim_count,
            notes=notes,
            created_at=created_at,
            is_manual=is_manual,
            exchanges=exchanges,
            product_name=product_name,
            customer_name=customer_name,
            customer_phone=customer_phone,
            order_code=order_code,
        )

        return warranty_detail_dto

