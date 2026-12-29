from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FormsReportKpiDto")



@_attrs_define
class FormsReportKpiDto:
    

    total_views_all_time: int | Unset = UNSET
    """ Tổng lượt xem từ trước đến nay """
    submits_in_range: int | Unset = UNSET
    """ Lượt gửi trong kỳ """
    cvr_all_time: float | Unset = UNSET
    """ Tỷ lệ gửi từ trước đến nay, % """
    matched_crm_in_range: int | Unset = UNSET
    """ Số lượt vào được CRM trong kỳ """
    views_in_range: int | Unset = UNSET
    """ Lượt xem trong kỳ """
    embed_submits_in_range: int | Unset = UNSET
    """ Số lượt gửi từ biểu mẫu nhúng trong kỳ """
    cvr: float | None | Unset = UNSET
    """ Tỷ lệ gửi trên lượt xem, % """





    def to_dict(self) -> dict[str, Any]:
        total_views_all_time = self.total_views_all_time

        submits_in_range = self.submits_in_range

        cvr_all_time = self.cvr_all_time

        matched_crm_in_range = self.matched_crm_in_range

        views_in_range = self.views_in_range

        embed_submits_in_range = self.embed_submits_in_range

        cvr: float | None | Unset
        if isinstance(self.cvr, Unset):
            cvr = UNSET
        else:
            cvr = self.cvr


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_views_all_time is not UNSET:
            field_dict["totalViewsAllTime"] = total_views_all_time
        if submits_in_range is not UNSET:
            field_dict["submitsInRange"] = submits_in_range
        if cvr_all_time is not UNSET:
            field_dict["cvrAllTime"] = cvr_all_time
        if matched_crm_in_range is not UNSET:
            field_dict["matchedCrmInRange"] = matched_crm_in_range
        if views_in_range is not UNSET:
            field_dict["viewsInRange"] = views_in_range
        if embed_submits_in_range is not UNSET:
            field_dict["embedSubmitsInRange"] = embed_submits_in_range
        if cvr is not UNSET:
            field_dict["cvr"] = cvr

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_views_all_time = d.pop("totalViewsAllTime", UNSET)

        submits_in_range = d.pop("submitsInRange", UNSET)

        cvr_all_time = d.pop("cvrAllTime", UNSET)

        matched_crm_in_range = d.pop("matchedCrmInRange", UNSET)

        views_in_range = d.pop("viewsInRange", UNSET)

        embed_submits_in_range = d.pop("embedSubmitsInRange", UNSET)

        def _parse_cvr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cvr = _parse_cvr(d.pop("cvr", UNSET))


        forms_report_kpi_dto = cls(
            total_views_all_time=total_views_all_time,
            submits_in_range=submits_in_range,
            cvr_all_time=cvr_all_time,
            matched_crm_in_range=matched_crm_in_range,
            views_in_range=views_in_range,
            embed_submits_in_range=embed_submits_in_range,
            cvr=cvr,
        )

        return forms_report_kpi_dto

