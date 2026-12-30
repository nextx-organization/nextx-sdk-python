from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.web_form_stats_day_dto import WebFormStatsDayDto





T = TypeVar("T", bound="WebFormStatsDto")



@_attrs_define
class WebFormStatsDto:
    

    from_: None | str | Unset = UNSET
    """ Từ ngày """
    to: None | str | Unset = UNSET
    """ Đến ngày """
    total_forms: int | Unset = UNSET
    """ Tổng số biểu mẫu """
    published_forms: int | Unset = UNSET
    """ Số biểu mẫu đang dùng """
    views: int | Unset = UNSET
    """ Số lượt xem """
    submissions: int | Unset = UNSET
    """ Số lượt gửi """
    embed_submissions: int | Unset = UNSET
    """ Số lượt gửi từ biểu mẫu nhúng """
    crm_synced: int | Unset = UNSET
    """ Số đã vào CRM """
    crm_failed: int | Unset = UNSET
    """ Số chưa vào được CRM """
    cvr: float | None | Unset = UNSET
    """ Tỷ lệ gửi trên lượt xem, % """
    series: list[WebFormStatsDayDto] | None | Unset = UNSET
    """ Ký hiệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_form_stats_day_dto import WebFormStatsDayDto # noqa: PLC0415
        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        else:
            from_ = self.from_

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        else:
            to = self.to

        total_forms = self.total_forms

        published_forms = self.published_forms

        views = self.views

        submissions = self.submissions

        embed_submissions = self.embed_submissions

        crm_synced = self.crm_synced

        crm_failed = self.crm_failed

        cvr: float | None | Unset
        if isinstance(self.cvr, Unset):
            cvr = UNSET
        else:
            cvr = self.cvr

        series: list[dict[str, Any]] | None | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        elif isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)


        else:
            series = self.series


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if total_forms is not UNSET:
            field_dict["totalForms"] = total_forms
        if published_forms is not UNSET:
            field_dict["publishedForms"] = published_forms
        if views is not UNSET:
            field_dict["views"] = views
        if submissions is not UNSET:
            field_dict["submissions"] = submissions
        if embed_submissions is not UNSET:
            field_dict["embedSubmissions"] = embed_submissions
        if crm_synced is not UNSET:
            field_dict["crmSynced"] = crm_synced
        if crm_failed is not UNSET:
            field_dict["crmFailed"] = crm_failed
        if cvr is not UNSET:
            field_dict["cvr"] = cvr
        if series is not UNSET:
            field_dict["series"] = series

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_form_stats_day_dto import WebFormStatsDayDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_from_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))


        def _parse_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to = _parse_to(d.pop("to", UNSET))


        total_forms = d.pop("totalForms", UNSET)

        published_forms = d.pop("publishedForms", UNSET)

        views = d.pop("views", UNSET)

        submissions = d.pop("submissions", UNSET)

        embed_submissions = d.pop("embedSubmissions", UNSET)

        crm_synced = d.pop("crmSynced", UNSET)

        crm_failed = d.pop("crmFailed", UNSET)

        def _parse_cvr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cvr = _parse_cvr(d.pop("cvr", UNSET))


        def _parse_series(data: object) -> list[WebFormStatsDayDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in (_series_type_0):
                    series_type_0_item = WebFormStatsDayDto.from_dict(series_type_0_item_data)



                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WebFormStatsDayDto] | None | Unset, data)

        series = _parse_series(d.pop("series", UNSET))


        web_form_stats_dto = cls(
            from_=from_,
            to=to,
            total_forms=total_forms,
            published_forms=published_forms,
            views=views,
            submissions=submissions,
            embed_submissions=embed_submissions,
            crm_synced=crm_synced,
            crm_failed=crm_failed,
            cvr=cvr,
            series=series,
        )

        return web_form_stats_dto

