from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.kit_component_return_line import KitComponentReturnLine
  from ..models.return_lot_entry import ReturnLotEntry
  from ..models.return_serial_entry import ReturnSerialEntry





T = TypeVar("T", bound="OrderReturnItemDto")



@_attrs_define
class OrderReturnItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    order_item_id: UUID | Unset = UNSET
    """ Id dòng đơn hàng """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    unit_code: None | str | Unset = UNSET
    """ Mã đơn vị tính """
    quantity: float | Unset = UNSET
    """ Số lượng """
    unit_price: float | Unset = UNSET
    """ Đơn giá, VND """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    condition: None | str | Unset = UNSET
    """ Điều kiện """
    reason: None | str | Unset = UNSET
    """ Lý do """
    restock: bool | Unset = UNSET
    """ Nhập lại kho """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_rate: float | None | Unset = UNSET
    """ Tỷ lệ giảm, % """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    tax_rate: float | Unset = UNSET
    """ Thuế suất, % """
    tax_amount: float | Unset = UNSET
    """ Tiền thuế, VND """
    product_type: None | str | Unset = UNSET
    """ Loại sản phẩm: `SIMPLE` đơn, `VARIANT` có biến thể """
    sku: None | str | Unset = UNSET
    """ Mã hàng """
    sku_code: None | str | Unset = UNSET
    """ Mã hàng """
    loss_value: float | None | Unset = UNSET
    """ Giá trị hao hụt, VND """
    receiving_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh nhận hàng trả """
    stock_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh nhập kho """
    lot_id: None | Unset | UUID = UNSET
    """ Id lô hàng """
    kit_component_returns: list[KitComponentReturnLine] | None | Unset = UNSET
    """ Thành phần combo được trả """
    serials: list[ReturnSerialEntry] | None | Unset = UNSET
    """ Các số serial """
    tracking_type: None | str | Unset = UNSET
    """ Cách quản lý tồn, ví dụ `STANDARD` thường, `LOT` theo lô, `SERVICE` dịch vụ """
    lots: list[ReturnLotEntry] | None | Unset = UNSET
    """ Các lô """





    def to_dict(self) -> dict[str, Any]:
        from ..models.kit_component_return_line import KitComponentReturnLine # noqa: PLC0415
        from ..models.return_lot_entry import ReturnLotEntry # noqa: PLC0415
        from ..models.return_serial_entry import ReturnSerialEntry # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        order_item_id: str | Unset = UNSET
        if not isinstance(self.order_item_id, Unset):
            order_item_id = str(self.order_item_id)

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

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        unit_code: None | str | Unset
        if isinstance(self.unit_code, Unset):
            unit_code = UNSET
        else:
            unit_code = self.unit_code

        quantity = self.quantity

        unit_price = self.unit_price

        subtotal = self.subtotal

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        restock = self.restock

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_rate: float | None | Unset
        if isinstance(self.discount_rate, Unset):
            discount_rate = UNSET
        else:
            discount_rate = self.discount_rate

        discount_amount = self.discount_amount

        tax_rate = self.tax_rate

        tax_amount = self.tax_amount

        product_type: None | str | Unset
        if isinstance(self.product_type, Unset):
            product_type = UNSET
        else:
            product_type = self.product_type

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        sku_code: None | str | Unset
        if isinstance(self.sku_code, Unset):
            sku_code = UNSET
        else:
            sku_code = self.sku_code

        loss_value: float | None | Unset
        if isinstance(self.loss_value, Unset):
            loss_value = UNSET
        else:
            loss_value = self.loss_value

        receiving_branch_id: None | str | Unset
        if isinstance(self.receiving_branch_id, Unset):
            receiving_branch_id = UNSET
        elif isinstance(self.receiving_branch_id, UUID):
            receiving_branch_id = str(self.receiving_branch_id)
        else:
            receiving_branch_id = self.receiving_branch_id

        stock_branch_id: None | str | Unset
        if isinstance(self.stock_branch_id, Unset):
            stock_branch_id = UNSET
        elif isinstance(self.stock_branch_id, UUID):
            stock_branch_id = str(self.stock_branch_id)
        else:
            stock_branch_id = self.stock_branch_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        elif isinstance(self.lot_id, UUID):
            lot_id = str(self.lot_id)
        else:
            lot_id = self.lot_id

        kit_component_returns: list[dict[str, Any]] | None | Unset
        if isinstance(self.kit_component_returns, Unset):
            kit_component_returns = UNSET
        elif isinstance(self.kit_component_returns, list):
            kit_component_returns = []
            for kit_component_returns_type_0_item_data in self.kit_component_returns:
                kit_component_returns_type_0_item = kit_component_returns_type_0_item_data.to_dict()
                kit_component_returns.append(kit_component_returns_type_0_item)


        else:
            kit_component_returns = self.kit_component_returns

        serials: list[dict[str, Any]] | None | Unset
        if isinstance(self.serials, Unset):
            serials = UNSET
        elif isinstance(self.serials, list):
            serials = []
            for serials_type_0_item_data in self.serials:
                serials_type_0_item = serials_type_0_item_data.to_dict()
                serials.append(serials_type_0_item)


        else:
            serials = self.serials

        tracking_type: None | str | Unset
        if isinstance(self.tracking_type, Unset):
            tracking_type = UNSET
        else:
            tracking_type = self.tracking_type

        lots: list[dict[str, Any]] | None | Unset
        if isinstance(self.lots, Unset):
            lots = UNSET
        elif isinstance(self.lots, list):
            lots = []
            for lots_type_0_item_data in self.lots:
                lots_type_0_item = lots_type_0_item_data.to_dict()
                lots.append(lots_type_0_item)


        else:
            lots = self.lots


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_item_id is not UNSET:
            field_dict["orderItemId"] = order_item_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if unit_code is not UNSET:
            field_dict["unitCode"] = unit_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if condition is not UNSET:
            field_dict["condition"] = condition
        if reason is not UNSET:
            field_dict["reason"] = reason
        if restock is not UNSET:
            field_dict["restock"] = restock
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_rate is not UNSET:
            field_dict["discountRate"] = discount_rate
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if sku is not UNSET:
            field_dict["sku"] = sku
        if sku_code is not UNSET:
            field_dict["skuCode"] = sku_code
        if loss_value is not UNSET:
            field_dict["lossValue"] = loss_value
        if receiving_branch_id is not UNSET:
            field_dict["receivingBranchId"] = receiving_branch_id
        if stock_branch_id is not UNSET:
            field_dict["stockBranchId"] = stock_branch_id
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if kit_component_returns is not UNSET:
            field_dict["kitComponentReturns"] = kit_component_returns
        if serials is not UNSET:
            field_dict["serials"] = serials
        if tracking_type is not UNSET:
            field_dict["trackingType"] = tracking_type
        if lots is not UNSET:
            field_dict["lots"] = lots

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kit_component_return_line import KitComponentReturnLine # noqa: PLC0415
        from ..models.return_lot_entry import ReturnLotEntry # noqa: PLC0415
        from ..models.return_serial_entry import ReturnSerialEntry # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _order_item_id = d.pop("orderItemId", UNSET)
        order_item_id: UUID | Unset
        if isinstance(_order_item_id,  Unset):
            order_item_id = UNSET
        else:
            order_item_id = UUID(_order_item_id)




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


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_code = _parse_unit_code(d.pop("unitCode", UNSET))


        quantity = d.pop("quantity", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        restock = d.pop("restock", UNSET)

        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_rate = _parse_discount_rate(d.pop("discountRate", UNSET))


        discount_amount = d.pop("discountAmount", UNSET)

        tax_rate = d.pop("taxRate", UNSET)

        tax_amount = d.pop("taxAmount", UNSET)

        def _parse_product_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_type = _parse_product_type(d.pop("productType", UNSET))


        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))


        def _parse_sku_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku_code = _parse_sku_code(d.pop("skuCode", UNSET))


        def _parse_loss_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        loss_value = _parse_loss_value(d.pop("lossValue", UNSET))


        def _parse_receiving_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receiving_branch_id_type_0 = UUID(data)



                return receiving_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receiving_branch_id = _parse_receiving_branch_id(d.pop("receivingBranchId", UNSET))


        def _parse_stock_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stock_branch_id_type_0 = UUID(data)



                return stock_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        stock_branch_id = _parse_stock_branch_id(d.pop("stockBranchId", UNSET))


        def _parse_lot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_id_type_0 = UUID(data)



                return lot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_kit_component_returns(data: object) -> list[KitComponentReturnLine] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                kit_component_returns_type_0 = []
                _kit_component_returns_type_0 = data
                for kit_component_returns_type_0_item_data in (_kit_component_returns_type_0):
                    kit_component_returns_type_0_item = KitComponentReturnLine.from_dict(kit_component_returns_type_0_item_data)



                    kit_component_returns_type_0.append(kit_component_returns_type_0_item)

                return kit_component_returns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KitComponentReturnLine] | None | Unset, data)

        kit_component_returns = _parse_kit_component_returns(d.pop("kitComponentReturns", UNSET))


        def _parse_serials(data: object) -> list[ReturnSerialEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                serials_type_0 = []
                _serials_type_0 = data
                for serials_type_0_item_data in (_serials_type_0):
                    serials_type_0_item = ReturnSerialEntry.from_dict(serials_type_0_item_data)



                    serials_type_0.append(serials_type_0_item)

                return serials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReturnSerialEntry] | None | Unset, data)

        serials = _parse_serials(d.pop("serials", UNSET))


        def _parse_tracking_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tracking_type = _parse_tracking_type(d.pop("trackingType", UNSET))


        def _parse_lots(data: object) -> list[ReturnLotEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lots_type_0 = []
                _lots_type_0 = data
                for lots_type_0_item_data in (_lots_type_0):
                    lots_type_0_item = ReturnLotEntry.from_dict(lots_type_0_item_data)



                    lots_type_0.append(lots_type_0_item)

                return lots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReturnLotEntry] | None | Unset, data)

        lots = _parse_lots(d.pop("lots", UNSET))


        order_return_item_dto = cls(
            id=id,
            order_item_id=order_item_id,
            product_id=product_id,
            variant_id=variant_id,
            product_name=product_name,
            unit_code=unit_code,
            quantity=quantity,
            unit_price=unit_price,
            subtotal=subtotal,
            condition=condition,
            reason=reason,
            restock=restock,
            discount_type=discount_type,
            discount_rate=discount_rate,
            discount_amount=discount_amount,
            tax_rate=tax_rate,
            tax_amount=tax_amount,
            product_type=product_type,
            sku=sku,
            sku_code=sku_code,
            loss_value=loss_value,
            receiving_branch_id=receiving_branch_id,
            stock_branch_id=stock_branch_id,
            lot_id=lot_id,
            kit_component_returns=kit_component_returns,
            serials=serials,
            tracking_type=tracking_type,
            lots=lots,
        )

        return order_return_item_dto

