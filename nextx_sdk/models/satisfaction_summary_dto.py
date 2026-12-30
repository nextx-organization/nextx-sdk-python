from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SatisfactionSummaryDto")



@_attrs_define
class SatisfactionSummaryDto:
    

    csat: float | None | Unset = UNSET
    """ Tỷ lệ câu trả lời hài lòng (từ 4 điểm), % """
    nps: float | None | Unset = UNSET
    """ Điểm sẵn lòng giới thiệu, từ -100 đến 100 """
    responses: int | Unset = UNSET
    """ Số câu trả lời """
    response_rate: float | None | Unset = UNSET
    """ Tỷ lệ trả lời, % """
    avg_score: float | Unset = UNSET
    """ Điểm trung bình """





    def to_dict(self) -> dict[str, Any]:
        csat: float | None | Unset
        if isinstance(self.csat, Unset):
            csat = UNSET
        else:
            csat = self.csat

        nps: float | None | Unset
        if isinstance(self.nps, Unset):
            nps = UNSET
        else:
            nps = self.nps

        responses = self.responses

        response_rate: float | None | Unset
        if isinstance(self.response_rate, Unset):
            response_rate = UNSET
        else:
            response_rate = self.response_rate

        avg_score = self.avg_score


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if csat is not UNSET:
            field_dict["csat"] = csat
        if nps is not UNSET:
            field_dict["nps"] = nps
        if responses is not UNSET:
            field_dict["responses"] = responses
        if response_rate is not UNSET:
            field_dict["responseRate"] = response_rate
        if avg_score is not UNSET:
            field_dict["avgScore"] = avg_score

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_csat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        csat = _parse_csat(d.pop("csat", UNSET))


        def _parse_nps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nps = _parse_nps(d.pop("nps", UNSET))


        responses = d.pop("responses", UNSET)

        def _parse_response_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        response_rate = _parse_response_rate(d.pop("responseRate", UNSET))


        avg_score = d.pop("avgScore", UNSET)

        satisfaction_summary_dto = cls(
            csat=csat,
            nps=nps,
            responses=responses,
            response_rate=response_rate,
            avg_score=avg_score,
        )

        return satisfaction_summary_dto

