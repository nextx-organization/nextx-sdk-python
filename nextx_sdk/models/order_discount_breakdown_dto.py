from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderDiscountBreakdownDto")



@_attrs_define
class OrderDiscountBreakdownDto:
    

    line_manual: float | Unset = UNSET
    """ Giảm tay trên dòng, VND """
    line_promo: float | Unset = UNSET
    """ Khuyến mãi trên dòng, VND """
    order_promo: float | Unset = UNSET
    """ Khuyến mãi cả đơn, VND """
    voucher: float | Unset = UNSET
    """ Giảm bằng mã, VND """
    order_manual: float | Unset = UNSET
    """ Giảm tay cả đơn, VND """
    points: float | Unset = UNSET
    """ Số điểm """
    total: float | Unset = UNSET
    """ Tổng cộng """





    def to_dict(self) -> dict[str, Any]:
        line_manual = self.line_manual

        line_promo = self.line_promo

        order_promo = self.order_promo

        voucher = self.voucher

        order_manual = self.order_manual

        points = self.points

        total = self.total


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if line_manual is not UNSET:
            field_dict["lineManual"] = line_manual
        if line_promo is not UNSET:
            field_dict["linePromo"] = line_promo
        if order_promo is not UNSET:
            field_dict["orderPromo"] = order_promo
        if voucher is not UNSET:
            field_dict["voucher"] = voucher
        if order_manual is not UNSET:
            field_dict["orderManual"] = order_manual
        if points is not UNSET:
            field_dict["points"] = points
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        line_manual = d.pop("lineManual", UNSET)

        line_promo = d.pop("linePromo", UNSET)

        order_promo = d.pop("orderPromo", UNSET)

        voucher = d.pop("voucher", UNSET)

        order_manual = d.pop("orderManual", UNSET)

        points = d.pop("points", UNSET)

        total = d.pop("total", UNSET)

        order_discount_breakdown_dto = cls(
            line_manual=line_manual,
            line_promo=line_promo,
            order_promo=order_promo,
            voucher=voucher,
            order_manual=order_manual,
            points=points,
            total=total,
        )

        return order_discount_breakdown_dto

