from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="FormReportItemDto")



@_attrs_define
class FormReportItemDto:
    

    form_id: UUID | Unset = UNSET
    """ Id biểu mẫu """
    name: None | str | Unset = UNSET
    """ Tên """
    form_type: None | str | Unset = UNSET
    """ Loại biểu mẫu """
    views_all_time: int | Unset = UNSET
    """ Tổng lượt xem """
    submits_all_time: int | Unset = UNSET
    """ Tổng lượt gửi """
    submits_in_range: int | Unset = UNSET
    """ Lượt gửi trong kỳ """
    cvr_all_time: float | Unset = UNSET
    """ Tỷ lệ gửi từ trước đến nay, % """
    matched_crm_in_range: int | Unset = UNSET
    """ Số lượt vào được CRM trong kỳ """
    auto_enroll_workflow_id: None | Unset | UUID = UNSET
    """ Id luồng tự động chạy sau khi gửi """
    views_in_range: int | Unset = UNSET
    """ Lượt xem trong kỳ """
    embed_submits_in_range: int | Unset = UNSET
    """ Số lượt gửi từ biểu mẫu nhúng trong kỳ """
    cvr: float | None | Unset = UNSET
    """ Tỷ lệ gửi trên lượt xem, % """





    def to_dict(self) -> dict[str, Any]:
        form_id: str | Unset = UNSET
        if not isinstance(self.form_id, Unset):
            form_id = str(self.form_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        form_type: None | str | Unset
        if isinstance(self.form_type, Unset):
            form_type = UNSET
        else:
            form_type = self.form_type

        views_all_time = self.views_all_time

        submits_all_time = self.submits_all_time

        submits_in_range = self.submits_in_range

        cvr_all_time = self.cvr_all_time

        matched_crm_in_range = self.matched_crm_in_range

        auto_enroll_workflow_id: None | str | Unset
        if isinstance(self.auto_enroll_workflow_id, Unset):
            auto_enroll_workflow_id = UNSET
        elif isinstance(self.auto_enroll_workflow_id, UUID):
            auto_enroll_workflow_id = str(self.auto_enroll_workflow_id)
        else:
            auto_enroll_workflow_id = self.auto_enroll_workflow_id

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
        if form_id is not UNSET:
            field_dict["formId"] = form_id
        if name is not UNSET:
            field_dict["name"] = name
        if form_type is not UNSET:
            field_dict["formType"] = form_type
        if views_all_time is not UNSET:
            field_dict["viewsAllTime"] = views_all_time
        if submits_all_time is not UNSET:
            field_dict["submitsAllTime"] = submits_all_time
        if submits_in_range is not UNSET:
            field_dict["submitsInRange"] = submits_in_range
        if cvr_all_time is not UNSET:
            field_dict["cvrAllTime"] = cvr_all_time
        if matched_crm_in_range is not UNSET:
            field_dict["matchedCrmInRange"] = matched_crm_in_range
        if auto_enroll_workflow_id is not UNSET:
            field_dict["autoEnrollWorkflowId"] = auto_enroll_workflow_id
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
        _form_id = d.pop("formId", UNSET)
        form_id: UUID | Unset
        if isinstance(_form_id,  Unset):
            form_id = UNSET
        else:
            form_id = UUID(_form_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_form_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        form_type = _parse_form_type(d.pop("formType", UNSET))


        views_all_time = d.pop("viewsAllTime", UNSET)

        submits_all_time = d.pop("submitsAllTime", UNSET)

        submits_in_range = d.pop("submitsInRange", UNSET)

        cvr_all_time = d.pop("cvrAllTime", UNSET)

        matched_crm_in_range = d.pop("matchedCrmInRange", UNSET)

        def _parse_auto_enroll_workflow_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auto_enroll_workflow_id_type_0 = UUID(data)



                return auto_enroll_workflow_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        auto_enroll_workflow_id = _parse_auto_enroll_workflow_id(d.pop("autoEnrollWorkflowId", UNSET))


        views_in_range = d.pop("viewsInRange", UNSET)

        embed_submits_in_range = d.pop("embedSubmitsInRange", UNSET)

        def _parse_cvr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cvr = _parse_cvr(d.pop("cvr", UNSET))


        form_report_item_dto = cls(
            form_id=form_id,
            name=name,
            form_type=form_type,
            views_all_time=views_all_time,
            submits_all_time=submits_all_time,
            submits_in_range=submits_in_range,
            cvr_all_time=cvr_all_time,
            matched_crm_in_range=matched_crm_in_range,
            auto_enroll_workflow_id=auto_enroll_workflow_id,
            views_in_range=views_in_range,
            embed_submits_in_range=embed_submits_in_range,
            cvr=cvr,
        )

        return form_report_item_dto

