from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.supplier_ledger_document_dto import SupplierLedgerDocumentDto
  from ..models.supplier_ledger_summary_dto import SupplierLedgerSummaryDto





T = TypeVar("T", bound="SupplierLedgerDocumentListResult")



@_attrs_define
class SupplierLedgerDocumentListResult:
    

    items: list[SupplierLedgerDocumentDto] | None | Unset = UNSET
    """ Các dòng hàng """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total_pages: int | Unset = UNSET
    """ Tổng số trang """
    has_next_page: bool | Unset = UNSET
    """ Còn trang sau """
    has_previous_page: bool | Unset = UNSET
    """ Có trang trước """
    summary: SupplierLedgerSummaryDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.supplier_ledger_document_dto import SupplierLedgerDocumentDto # noqa: PLC0415
        from ..models.supplier_ledger_summary_dto import SupplierLedgerSummaryDto # noqa: PLC0415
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

        total_count = self.total_count

        page = self.page

        page_size = self.page_size

        total_pages = self.total_pages

        has_next_page = self.has_next_page

        has_previous_page = self.has_previous_page

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages
        if has_next_page is not UNSET:
            field_dict["hasNextPage"] = has_next_page
        if has_previous_page is not UNSET:
            field_dict["hasPreviousPage"] = has_previous_page
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_ledger_document_dto import SupplierLedgerDocumentDto # noqa: PLC0415
        from ..models.supplier_ledger_summary_dto import SupplierLedgerSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[SupplierLedgerDocumentDto] | None | Unset:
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
                    items_type_0_item = SupplierLedgerDocumentDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SupplierLedgerDocumentDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total_count = d.pop("totalCount", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_pages = d.pop("totalPages", UNSET)

        has_next_page = d.pop("hasNextPage", UNSET)

        has_previous_page = d.pop("hasPreviousPage", UNSET)

        _summary = d.pop("summary", UNSET)
        summary: SupplierLedgerSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = SupplierLedgerSummaryDto.from_dict(_summary)




        supplier_ledger_document_list_result = cls(
            items=items,
            total_count=total_count,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
            has_next_page=has_next_page,
            has_previous_page=has_previous_page,
            summary=summary,
        )

        return supplier_ledger_document_list_result

