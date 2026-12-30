from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReviewsSummaryDto")



@_attrs_define
class ReviewsSummaryDto:
    

    avg_rating: float | None | Unset = UNSET
    """ Điểm đánh giá trung bình, 1 đến 5 """
    rating_counts: list[int] | None | Unset = UNSET
    """ Số đánh giá theo từng mức, lần lượt từ 1 sao đến 5 sao """
    total_reviews: int | Unset = UNSET
    """ Tổng số đánh giá """
    open_complaints: int | Unset = UNSET
    """ Số khiếu nại chưa trả lời """





    def to_dict(self) -> dict[str, Any]:
        avg_rating: float | None | Unset
        if isinstance(self.avg_rating, Unset):
            avg_rating = UNSET
        else:
            avg_rating = self.avg_rating

        rating_counts: list[int] | None | Unset
        if isinstance(self.rating_counts, Unset):
            rating_counts = UNSET
        elif isinstance(self.rating_counts, list):
            rating_counts = self.rating_counts


        else:
            rating_counts = self.rating_counts

        total_reviews = self.total_reviews

        open_complaints = self.open_complaints


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if avg_rating is not UNSET:
            field_dict["avgRating"] = avg_rating
        if rating_counts is not UNSET:
            field_dict["ratingCounts"] = rating_counts
        if total_reviews is not UNSET:
            field_dict["totalReviews"] = total_reviews
        if open_complaints is not UNSET:
            field_dict["openComplaints"] = open_complaints

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_avg_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_rating = _parse_avg_rating(d.pop("avgRating", UNSET))


        def _parse_rating_counts(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rating_counts_type_0 = cast(list[int], data)

                return rating_counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        rating_counts = _parse_rating_counts(d.pop("ratingCounts", UNSET))


        total_reviews = d.pop("totalReviews", UNSET)

        open_complaints = d.pop("openComplaints", UNSET)

        reviews_summary_dto = cls(
            avg_rating=avg_rating,
            rating_counts=rating_counts,
            total_reviews=total_reviews,
            open_complaints=open_complaints,
        )

        return reviews_summary_dto

