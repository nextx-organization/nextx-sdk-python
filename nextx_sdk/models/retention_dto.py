from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cold_bucket_dto import ColdBucketDto
  from ..models.cold_customer_dto import ColdCustomerDto
  from ..models.retention_cohort_dto import RetentionCohortDto
  from ..models.retention_summary_dto import RetentionSummaryDto





T = TypeVar("T", bound="RetentionDto")



@_attrs_define
class RetentionDto:
    

    summary: RetentionSummaryDto | Unset = UNSET
    cohorts: list[RetentionCohortDto] | None | Unset = UNSET
    cold_buckets: list[ColdBucketDto] | None | Unset = UNSET
    cold_customers: list[ColdCustomerDto] | None | Unset = UNSET
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.cold_bucket_dto import ColdBucketDto # noqa: PLC0415
        from ..models.cold_customer_dto import ColdCustomerDto # noqa: PLC0415
        from ..models.retention_cohort_dto import RetentionCohortDto # noqa: PLC0415
        from ..models.retention_summary_dto import RetentionSummaryDto # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        cohorts: list[dict[str, Any]] | None | Unset
        if isinstance(self.cohorts, Unset):
            cohorts = UNSET
        elif isinstance(self.cohorts, list):
            cohorts = []
            for cohorts_type_0_item_data in self.cohorts:
                cohorts_type_0_item = cohorts_type_0_item_data.to_dict()
                cohorts.append(cohorts_type_0_item)


        else:
            cohorts = self.cohorts

        cold_buckets: list[dict[str, Any]] | None | Unset
        if isinstance(self.cold_buckets, Unset):
            cold_buckets = UNSET
        elif isinstance(self.cold_buckets, list):
            cold_buckets = []
            for cold_buckets_type_0_item_data in self.cold_buckets:
                cold_buckets_type_0_item = cold_buckets_type_0_item_data.to_dict()
                cold_buckets.append(cold_buckets_type_0_item)


        else:
            cold_buckets = self.cold_buckets

        cold_customers: list[dict[str, Any]] | None | Unset
        if isinstance(self.cold_customers, Unset):
            cold_customers = UNSET
        elif isinstance(self.cold_customers, list):
            cold_customers = []
            for cold_customers_type_0_item_data in self.cold_customers:
                cold_customers_type_0_item = cold_customers_type_0_item_data.to_dict()
                cold_customers.append(cold_customers_type_0_item)


        else:
            cold_customers = self.cold_customers

        scope_restricted = self.scope_restricted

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
        if cohorts is not UNSET:
            field_dict["cohorts"] = cohorts
        if cold_buckets is not UNSET:
            field_dict["coldBuckets"] = cold_buckets
        if cold_customers is not UNSET:
            field_dict["coldCustomers"] = cold_customers
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cold_bucket_dto import ColdBucketDto # noqa: PLC0415
        from ..models.cold_customer_dto import ColdCustomerDto # noqa: PLC0415
        from ..models.retention_cohort_dto import RetentionCohortDto # noqa: PLC0415
        from ..models.retention_summary_dto import RetentionSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: RetentionSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = RetentionSummaryDto.from_dict(_summary)




        def _parse_cohorts(data: object) -> list[RetentionCohortDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cohorts_type_0 = []
                _cohorts_type_0 = data
                for cohorts_type_0_item_data in (_cohorts_type_0):
                    cohorts_type_0_item = RetentionCohortDto.from_dict(cohorts_type_0_item_data)



                    cohorts_type_0.append(cohorts_type_0_item)

                return cohorts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RetentionCohortDto] | None | Unset, data)

        cohorts = _parse_cohorts(d.pop("cohorts", UNSET))


        def _parse_cold_buckets(data: object) -> list[ColdBucketDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cold_buckets_type_0 = []
                _cold_buckets_type_0 = data
                for cold_buckets_type_0_item_data in (_cold_buckets_type_0):
                    cold_buckets_type_0_item = ColdBucketDto.from_dict(cold_buckets_type_0_item_data)



                    cold_buckets_type_0.append(cold_buckets_type_0_item)

                return cold_buckets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ColdBucketDto] | None | Unset, data)

        cold_buckets = _parse_cold_buckets(d.pop("coldBuckets", UNSET))


        def _parse_cold_customers(data: object) -> list[ColdCustomerDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cold_customers_type_0 = []
                _cold_customers_type_0 = data
                for cold_customers_type_0_item_data in (_cold_customers_type_0):
                    cold_customers_type_0_item = ColdCustomerDto.from_dict(cold_customers_type_0_item_data)



                    cold_customers_type_0.append(cold_customers_type_0_item)

                return cold_customers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ColdCustomerDto] | None | Unset, data)

        cold_customers = _parse_cold_customers(d.pop("coldCustomers", UNSET))


        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        retention_dto = cls(
            summary=summary,
            cohorts=cohorts,
            cold_buckets=cold_buckets,
            cold_customers=cold_customers,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return retention_dto

