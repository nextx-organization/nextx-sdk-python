from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_integration_leads_batch_request_duplicate_strategy import check_create_integration_leads_batch_request_duplicate_strategy
from ..models.create_integration_leads_batch_request_duplicate_strategy import CreateIntegrationLeadsBatchRequestDuplicateStrategy
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_integration_lead_request import CreateIntegrationLeadRequest





T = TypeVar("T", bound="CreateIntegrationLeadsBatchRequest")



@_attrs_define
class CreateIntegrationLeadsBatchRequest:
    

    leads: list[CreateIntegrationLeadRequest] | None
    """ Số lead """
    duplicate_strategy: CreateIntegrationLeadsBatchRequestDuplicateStrategy | Unset = UNSET
    """ Khi trùng số: `skip` bỏ qua (mặc định), `update` cập nhật """





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_integration_lead_request import CreateIntegrationLeadRequest # noqa: PLC0415
        leads: list[dict[str, Any]] | None
        if isinstance(self.leads, list):
            leads = []
            for leads_type_0_item_data in self.leads:
                leads_type_0_item = leads_type_0_item_data.to_dict()
                leads.append(leads_type_0_item)


        else:
            leads = self.leads

        duplicate_strategy: str | Unset = UNSET
        if not isinstance(self.duplicate_strategy, Unset):
            duplicate_strategy = self.duplicate_strategy



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "leads": leads,
        })
        if duplicate_strategy is not UNSET:
            field_dict["duplicateStrategy"] = duplicate_strategy

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_integration_lead_request import CreateIntegrationLeadRequest # noqa: PLC0415
        d = dict(src_dict)
        def _parse_leads(data: object) -> list[CreateIntegrationLeadRequest] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                leads_type_0 = []
                _leads_type_0 = data
                for leads_type_0_item_data in (_leads_type_0):
                    leads_type_0_item = CreateIntegrationLeadRequest.from_dict(leads_type_0_item_data)



                    leads_type_0.append(leads_type_0_item)

                return leads_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CreateIntegrationLeadRequest] | None, data)

        leads = _parse_leads(d.pop("leads"))


        _duplicate_strategy = d.pop("duplicateStrategy", UNSET)
        duplicate_strategy: CreateIntegrationLeadsBatchRequestDuplicateStrategy | Unset
        if isinstance(_duplicate_strategy,  Unset):
            duplicate_strategy = UNSET
        else:
            duplicate_strategy = check_create_integration_leads_batch_request_duplicate_strategy(_duplicate_strategy)




        create_integration_leads_batch_request = cls(
            leads=leads,
            duplicate_strategy=duplicate_strategy,
        )

        return create_integration_leads_batch_request

