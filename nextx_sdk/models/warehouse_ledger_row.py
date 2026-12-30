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






T = TypeVar("T", bound="WarehouseLedgerRow")



@_attrs_define
class WarehouseLedgerRow:
    

    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    usage: None | str | Unset = UNSET
    """ Mục đích: `sale` để bán, `consumable` dùng khi làm dịch vụ, `both` cả hai """
    price: float | None | Unset = UNSET
    """ Giá, VND """
    opening: float | Unset = UNSET
    """ Số lượng tồn đầu kỳ """
    received: float | Unset = UNSET
    """ Số lượng nhập """
    sold: float | Unset = UNSET
    """ Số lượng bán """
    moved: float | Unset = UNSET
    """ Số lượng chuyển sang kho hoặc chi nhánh khác """
    issued: float | Unset = UNSET
    """ Số lượng theo phiếu xuất kho """
    other_out: float | Unset = UNSET
    """ Số lượng xuất khác """
    closing: float | Unset = UNSET
    """ Số lượng tồn cuối kỳ """
    on_hand: float | Unset = UNSET
    """ Tồn thực tế """
    level: None | str | Unset = UNSET
    """ Mức tồn: `ok` đủ, `low` sắp hết, `out` hết hàng """
    lot_number: None | str | Unset = UNSET
    """ Số lô """
    lot_expiry: datetime.date | None | Unset = UNSET
    """ Hạn dùng của lô gần hết hạn nhất """





    def to_dict(self) -> dict[str, Any]:
        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        usage: None | str | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        else:
            usage = self.usage

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        opening = self.opening

        received = self.received

        sold = self.sold

        moved = self.moved

        issued = self.issued

        other_out = self.other_out

        closing = self.closing

        on_hand = self.on_hand

        level: None | str | Unset
        if isinstance(self.level, Unset):
            level = UNSET
        else:
            level = self.level

        lot_number: None | str | Unset
        if isinstance(self.lot_number, Unset):
            lot_number = UNSET
        else:
            lot_number = self.lot_number

        lot_expiry: None | str | Unset
        if isinstance(self.lot_expiry, Unset):
            lot_expiry = UNSET
        elif isinstance(self.lot_expiry, datetime.date):
            lot_expiry = self.lot_expiry.isoformat()
        else:
            lot_expiry = self.lot_expiry


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if usage is not UNSET:
            field_dict["usage"] = usage
        if price is not UNSET:
            field_dict["price"] = price
        if opening is not UNSET:
            field_dict["opening"] = opening
        if received is not UNSET:
            field_dict["received"] = received
        if sold is not UNSET:
            field_dict["sold"] = sold
        if moved is not UNSET:
            field_dict["moved"] = moved
        if issued is not UNSET:
            field_dict["issued"] = issued
        if other_out is not UNSET:
            field_dict["otherOut"] = other_out
        if closing is not UNSET:
            field_dict["closing"] = closing
        if on_hand is not UNSET:
            field_dict["onHand"] = on_hand
        if level is not UNSET:
            field_dict["level"] = level
        if lot_number is not UNSET:
            field_dict["lotNumber"] = lot_number
        if lot_expiry is not UNSET:
            field_dict["lotExpiry"] = lot_expiry

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_usage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))


        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        opening = d.pop("opening", UNSET)

        received = d.pop("received", UNSET)

        sold = d.pop("sold", UNSET)

        moved = d.pop("moved", UNSET)

        issued = d.pop("issued", UNSET)

        other_out = d.pop("otherOut", UNSET)

        closing = d.pop("closing", UNSET)

        on_hand = d.pop("onHand", UNSET)

        def _parse_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level = _parse_level(d.pop("level", UNSET))


        def _parse_lot_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_number = _parse_lot_number(d.pop("lotNumber", UNSET))


        def _parse_lot_expiry(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_expiry_type_0 = datetime.date.fromisoformat(data)



                return lot_expiry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        lot_expiry = _parse_lot_expiry(d.pop("lotExpiry", UNSET))


        warehouse_ledger_row = cls(
            product_id=product_id,
            code=code,
            name=name,
            unit_name=unit_name,
            usage=usage,
            price=price,
            opening=opening,
            received=received,
            sold=sold,
            moved=moved,
            issued=issued,
            other_out=other_out,
            closing=closing,
            on_hand=on_hand,
            level=level,
            lot_number=lot_number,
            lot_expiry=lot_expiry,
        )

        return warehouse_ledger_row

