from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContactScorecardBriefDto")



@_attrs_define
class ContactScorecardBriefDto:
    

    scorecard_id: UUID | Unset = UNSET
    """ Id thẻ chấm điểm """
    scorecard_name: None | str | Unset = UNSET
    """ Tên thẻ chấm điểm """
    mode: None | str | Unset = UNSET
    """ Chế độ """
    score: int | Unset = UNSET
    """ Điểm """
    result_label: None | str | Unset = UNSET
    """ Tên kết quả """
    base_tier_name: None | str | Unset = UNSET
    """ Hạng gốc """
    effective_tier: None | str | Unset = UNSET
    """ Hạng đang áp dụng """
    awaiting_verification: bool | Unset = UNSET
    """ Đang chờ xác minh """
    top_reasons: None | str | Unset = UNSET
    """ Các lý do chính """
    flag_labels: list[str] | None | Unset = UNSET
    """ Các cờ cảnh báo """
    hide_offer: bool | Unset = UNSET
    """ Không gửi chào hàng """
    skip_call_list: bool | Unset = UNSET
    """ Không đưa vào danh sách gọi """
    board_order: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        scorecard_id: str | Unset = UNSET
        if not isinstance(self.scorecard_id, Unset):
            scorecard_id = str(self.scorecard_id)

        scorecard_name: None | str | Unset
        if isinstance(self.scorecard_name, Unset):
            scorecard_name = UNSET
        else:
            scorecard_name = self.scorecard_name

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        score = self.score

        result_label: None | str | Unset
        if isinstance(self.result_label, Unset):
            result_label = UNSET
        else:
            result_label = self.result_label

        base_tier_name: None | str | Unset
        if isinstance(self.base_tier_name, Unset):
            base_tier_name = UNSET
        else:
            base_tier_name = self.base_tier_name

        effective_tier: None | str | Unset
        if isinstance(self.effective_tier, Unset):
            effective_tier = UNSET
        else:
            effective_tier = self.effective_tier

        awaiting_verification = self.awaiting_verification

        top_reasons: None | str | Unset
        if isinstance(self.top_reasons, Unset):
            top_reasons = UNSET
        else:
            top_reasons = self.top_reasons

        flag_labels: list[str] | None | Unset
        if isinstance(self.flag_labels, Unset):
            flag_labels = UNSET
        elif isinstance(self.flag_labels, list):
            flag_labels = self.flag_labels


        else:
            flag_labels = self.flag_labels

        hide_offer = self.hide_offer

        skip_call_list = self.skip_call_list

        board_order = self.board_order


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if scorecard_id is not UNSET:
            field_dict["scorecardId"] = scorecard_id
        if scorecard_name is not UNSET:
            field_dict["scorecardName"] = scorecard_name
        if mode is not UNSET:
            field_dict["mode"] = mode
        if score is not UNSET:
            field_dict["score"] = score
        if result_label is not UNSET:
            field_dict["resultLabel"] = result_label
        if base_tier_name is not UNSET:
            field_dict["baseTierName"] = base_tier_name
        if effective_tier is not UNSET:
            field_dict["effectiveTier"] = effective_tier
        if awaiting_verification is not UNSET:
            field_dict["awaitingVerification"] = awaiting_verification
        if top_reasons is not UNSET:
            field_dict["topReasons"] = top_reasons
        if flag_labels is not UNSET:
            field_dict["flagLabels"] = flag_labels
        if hide_offer is not UNSET:
            field_dict["hideOffer"] = hide_offer
        if skip_call_list is not UNSET:
            field_dict["skipCallList"] = skip_call_list
        if board_order is not UNSET:
            field_dict["boardOrder"] = board_order

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _scorecard_id = d.pop("scorecardId", UNSET)
        scorecard_id: UUID | Unset
        if isinstance(_scorecard_id,  Unset):
            scorecard_id = UNSET
        else:
            scorecard_id = UUID(_scorecard_id)




        def _parse_scorecard_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scorecard_name = _parse_scorecard_name(d.pop("scorecardName", UNSET))


        def _parse_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))


        score = d.pop("score", UNSET)

        def _parse_result_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_label = _parse_result_label(d.pop("resultLabel", UNSET))


        def _parse_base_tier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_tier_name = _parse_base_tier_name(d.pop("baseTierName", UNSET))


        def _parse_effective_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effective_tier = _parse_effective_tier(d.pop("effectiveTier", UNSET))


        awaiting_verification = d.pop("awaitingVerification", UNSET)

        def _parse_top_reasons(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        top_reasons = _parse_top_reasons(d.pop("topReasons", UNSET))


        def _parse_flag_labels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                flag_labels_type_0 = cast(list[str], data)

                return flag_labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        flag_labels = _parse_flag_labels(d.pop("flagLabels", UNSET))


        hide_offer = d.pop("hideOffer", UNSET)

        skip_call_list = d.pop("skipCallList", UNSET)

        board_order = d.pop("boardOrder", UNSET)

        contact_scorecard_brief_dto = cls(
            scorecard_id=scorecard_id,
            scorecard_name=scorecard_name,
            mode=mode,
            score=score,
            result_label=result_label,
            base_tier_name=base_tier_name,
            effective_tier=effective_tier,
            awaiting_verification=awaiting_verification,
            top_reasons=top_reasons,
            flag_labels=flag_labels,
            hide_offer=hide_offer,
            skip_call_list=skip_call_list,
            board_order=board_order,
        )

        return contact_scorecard_brief_dto

