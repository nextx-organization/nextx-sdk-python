from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SalesReconciliationSummaryDto")



@_attrs_define
class SalesReconciliationSummaryDto:
    

    synced_count: int | Unset = UNSET
    """ Số phiếu đã chuyển sang Bán hàng """
    failed_count: int | Unset = UNSET
    """ Số vé chuyển sang Bán hàng bị lỗi """
    pending_count: int | Unset = UNSET
    """ Số phiếu đang chờ chuyển """
    none_count: int | Unset = UNSET
    """ Số phiếu không cần chuyển """
    total_synced_product_revenue: int | Unset = UNSET
    """ Doanh thu sản phẩm đã chuyển sang Bán hàng, VND """





    def to_dict(self) -> dict[str, Any]:
        synced_count = self.synced_count

        failed_count = self.failed_count

        pending_count = self.pending_count

        none_count = self.none_count

        total_synced_product_revenue = self.total_synced_product_revenue


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if synced_count is not UNSET:
            field_dict["syncedCount"] = synced_count
        if failed_count is not UNSET:
            field_dict["failedCount"] = failed_count
        if pending_count is not UNSET:
            field_dict["pendingCount"] = pending_count
        if none_count is not UNSET:
            field_dict["noneCount"] = none_count
        if total_synced_product_revenue is not UNSET:
            field_dict["totalSyncedProductRevenue"] = total_synced_product_revenue

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        synced_count = d.pop("syncedCount", UNSET)

        failed_count = d.pop("failedCount", UNSET)

        pending_count = d.pop("pendingCount", UNSET)

        none_count = d.pop("noneCount", UNSET)

        total_synced_product_revenue = d.pop("totalSyncedProductRevenue", UNSET)

        sales_reconciliation_summary_dto = cls(
            synced_count=synced_count,
            failed_count=failed_count,
            pending_count=pending_count,
            none_count=none_count,
            total_synced_product_revenue=total_synced_product_revenue,
        )

        return sales_reconciliation_summary_dto

