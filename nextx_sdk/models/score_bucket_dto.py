from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ScoreBucketDto")



@_attrs_define
class ScoreBucketDto:
    

    score: int | Unset = UNSET
    """ Điểm """
    count: int | Unset = UNSET
    """ Số lượng """





    def to_dict(self) -> dict[str, Any]:
        score = self.score

        count = self.count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if score is not UNSET:
            field_dict["score"] = score
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        score = d.pop("score", UNSET)

        count = d.pop("count", UNSET)

        score_bucket_dto = cls(
            score=score,
            count=count,
        )

        return score_bucket_dto

