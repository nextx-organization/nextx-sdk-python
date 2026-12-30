from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.recognition_row_dto import RecognitionRowDto





T = TypeVar("T", bound="RecognitionReportDto")



@_attrs_define
class RecognitionReportDto:
    

    items: list[RecognitionRowDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    total: int | Unset = UNSET
    """ Tổng số gói """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    price: float | Unset = UNSET
    """ Giá, VND """
    paid: float | Unset = UNSET
    """ Đã trả, VND """
    recognized: float | Unset = UNSET
    """ Doanh thu đã ghi nhận, VND """
    unserved: float | Unset = UNSET
    """ Đã thu nhưng chưa làm, VND """
    mismatched: int | Unset = UNSET
    """ Số gói lệch số buổi """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recognition_row_dto import RecognitionRowDto # noqa: PLC0415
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

        total = self.total

        page = self.page

        page_size = self.page_size

        price = self.price

        paid = self.paid

        recognized = self.recognized

        unserved = self.unserved

        mismatched = self.mismatched


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if total is not UNSET:
            field_dict["total"] = total
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if price is not UNSET:
            field_dict["price"] = price
        if paid is not UNSET:
            field_dict["paid"] = paid
        if recognized is not UNSET:
            field_dict["recognized"] = recognized
        if unserved is not UNSET:
            field_dict["unserved"] = unserved
        if mismatched is not UNSET:
            field_dict["mismatched"] = mismatched

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recognition_row_dto import RecognitionRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[RecognitionRowDto] | None | Unset:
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
                    items_type_0_item = RecognitionRowDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecognitionRowDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total = d.pop("total", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        price = d.pop("price", UNSET)

        paid = d.pop("paid", UNSET)

        recognized = d.pop("recognized", UNSET)

        unserved = d.pop("unserved", UNSET)

        mismatched = d.pop("mismatched", UNSET)

        recognition_report_dto = cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            price=price,
            paid=paid,
            recognized=recognized,
            unserved=unserved,
            mismatched=mismatched,
        )

        return recognition_report_dto

