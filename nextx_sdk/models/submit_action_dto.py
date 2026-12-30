from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SubmitActionDto")



@_attrs_define
class SubmitActionDto:
    

    type_: None | str
    """ Loại """
    redirect_url: None | str | Unset = UNSET
    """ Trang chuyển tới sau khi gửi """
    success_message: None | str | Unset = UNSET
    """ Lời cảm ơn sau khi gửi """
    webhook_url: None | str | Unset = UNSET
    """ Địa chỉ webhook """
    workflow_id: None | Unset | UUID = UNSET
    """ Id luồng tự động """





    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        redirect_url: None | str | Unset
        if isinstance(self.redirect_url, Unset):
            redirect_url = UNSET
        else:
            redirect_url = self.redirect_url

        success_message: None | str | Unset
        if isinstance(self.success_message, Unset):
            success_message = UNSET
        else:
            success_message = self.success_message

        webhook_url: None | str | Unset
        if isinstance(self.webhook_url, Unset):
            webhook_url = UNSET
        else:
            webhook_url = self.webhook_url

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        elif isinstance(self.workflow_id, UUID):
            workflow_id = str(self.workflow_id)
        else:
            workflow_id = self.workflow_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "type": type_,
        })
        if redirect_url is not UNSET:
            field_dict["redirectUrl"] = redirect_url
        if success_message is not UNSET:
            field_dict["successMessage"] = success_message
        if webhook_url is not UNSET:
            field_dict["webhookUrl"] = webhook_url
        if workflow_id is not UNSET:
            field_dict["workflowId"] = workflow_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        def _parse_redirect_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        redirect_url = _parse_redirect_url(d.pop("redirectUrl", UNSET))


        def _parse_success_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        success_message = _parse_success_message(d.pop("successMessage", UNSET))


        def _parse_webhook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_url = _parse_webhook_url(d.pop("webhookUrl", UNSET))


        def _parse_workflow_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workflow_id_type_0 = UUID(data)



                return workflow_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        workflow_id = _parse_workflow_id(d.pop("workflowId", UNSET))


        submit_action_dto = cls(
            type_=type_,
            redirect_url=redirect_url,
            success_message=success_message,
            webhook_url=webhook_url,
            workflow_id=workflow_id,
        )

        return submit_action_dto

