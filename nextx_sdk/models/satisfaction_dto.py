from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.satisfaction_response_dto import SatisfactionResponseDto
  from ..models.satisfaction_summary_dto import SatisfactionSummaryDto
  from ..models.satisfaction_week_dto import SatisfactionWeekDto
  from ..models.score_bucket_dto import ScoreBucketDto





T = TypeVar("T", bound="SatisfactionDto")



@_attrs_define
class SatisfactionDto:
    

    summary: SatisfactionSummaryDto | Unset = UNSET
    distribution: list[ScoreBucketDto] | None | Unset = UNSET
    """ Số câu trả lời theo từng mức điểm """
    weeks: list[SatisfactionWeekDto] | None | Unset = UNSET
    """ Số liệu theo tuần """
    latest: list[SatisfactionResponseDto] | None | Unset = UNSET
    """ Các câu trả lời gần nhất """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.satisfaction_response_dto import SatisfactionResponseDto # noqa: PLC0415
        from ..models.satisfaction_summary_dto import SatisfactionSummaryDto # noqa: PLC0415
        from ..models.satisfaction_week_dto import SatisfactionWeekDto # noqa: PLC0415
        from ..models.score_bucket_dto import ScoreBucketDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        distribution: list[dict[str, Any]] | None | Unset
        if isinstance(self.distribution, Unset):
            distribution = UNSET
        elif isinstance(self.distribution, list):
            distribution = []
            for distribution_type_0_item_data in self.distribution:
                distribution_type_0_item = distribution_type_0_item_data.to_dict()
                distribution.append(distribution_type_0_item)


        else:
            distribution = self.distribution

        weeks: list[dict[str, Any]] | None | Unset
        if isinstance(self.weeks, Unset):
            weeks = UNSET
        elif isinstance(self.weeks, list):
            weeks = []
            for weeks_type_0_item_data in self.weeks:
                weeks_type_0_item = weeks_type_0_item_data.to_dict()
                weeks.append(weeks_type_0_item)


        else:
            weeks = self.weeks

        latest: list[dict[str, Any]] | None | Unset
        if isinstance(self.latest, Unset):
            latest = UNSET
        elif isinstance(self.latest, list):
            latest = []
            for latest_type_0_item_data in self.latest:
                latest_type_0_item = latest_type_0_item_data.to_dict()
                latest.append(latest_type_0_item)


        else:
            latest = self.latest

        metric_version: None | str | Unset
        if isinstance(self.metric_version, Unset):
            metric_version = UNSET
        else:
            metric_version = self.metric_version


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if summary is not UNSET:
            field_dict["summary"] = summary
        if distribution is not UNSET:
            field_dict["distribution"] = distribution
        if weeks is not UNSET:
            field_dict["weeks"] = weeks
        if latest is not UNSET:
            field_dict["latest"] = latest
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.satisfaction_response_dto import SatisfactionResponseDto # noqa: PLC0415
        from ..models.satisfaction_summary_dto import SatisfactionSummaryDto # noqa: PLC0415
        from ..models.satisfaction_week_dto import SatisfactionWeekDto # noqa: PLC0415
        from ..models.score_bucket_dto import ScoreBucketDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: SatisfactionSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = SatisfactionSummaryDto.from_dict(_summary)




        def _parse_distribution(data: object) -> list[ScoreBucketDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                distribution_type_0 = []
                _distribution_type_0 = data
                for distribution_type_0_item_data in (_distribution_type_0):
                    distribution_type_0_item = ScoreBucketDto.from_dict(distribution_type_0_item_data)



                    distribution_type_0.append(distribution_type_0_item)

                return distribution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScoreBucketDto] | None | Unset, data)

        distribution = _parse_distribution(d.pop("distribution", UNSET))


        def _parse_weeks(data: object) -> list[SatisfactionWeekDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weeks_type_0 = []
                _weeks_type_0 = data
                for weeks_type_0_item_data in (_weeks_type_0):
                    weeks_type_0_item = SatisfactionWeekDto.from_dict(weeks_type_0_item_data)



                    weeks_type_0.append(weeks_type_0_item)

                return weeks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SatisfactionWeekDto] | None | Unset, data)

        weeks = _parse_weeks(d.pop("weeks", UNSET))


        def _parse_latest(data: object) -> list[SatisfactionResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                latest_type_0 = []
                _latest_type_0 = data
                for latest_type_0_item_data in (_latest_type_0):
                    latest_type_0_item = SatisfactionResponseDto.from_dict(latest_type_0_item_data)



                    latest_type_0.append(latest_type_0_item)

                return latest_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SatisfactionResponseDto] | None | Unset, data)

        latest = _parse_latest(d.pop("latest", UNSET))


        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        satisfaction_dto = cls(
            summary=summary,
            distribution=distribution,
            weeks=weeks,
            latest=latest,
            metric_version=metric_version,
        )

        return satisfaction_dto

