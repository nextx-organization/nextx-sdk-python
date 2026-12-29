from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.create_opportunity_request_custom_fields_type_0 import CreateOpportunityRequestCustomFieldsType0





T = TypeVar("T", bound="CreateOpportunityRequest")



@_attrs_define
class CreateOpportunityRequest:
    

    name: None | str
    """ Tên """
    pipeline_stage_id: UUID
    """ Id bước trong quy trình """
    expected_close_date: datetime.date
    """ Ngày dự kiến chốt """
    assignee_id: UUID
    """ Id người được giao """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    lead_id: None | Unset | UUID = UNSET
    """ Id lead """
    estimated_value: float | None | Unset = UNSET
    """ Giá trị dự kiến, VND """
    probability: int | None | Unset = UNSET
    """ Khả năng thành công, % """
    description: None | str | Unset = UNSET
    """ Mô tả """
    custom_fields: CreateOpportunityRequestCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    pipeline_id: None | Unset | UUID = UNSET
    """ Id quy trình bán hàng """
    campaign_id: None | Unset | UUID = UNSET
    """ Id chiến dịch """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_opportunity_request_custom_fields_type_0 import CreateOpportunityRequestCustomFieldsType0 # noqa: PLC0415
        name: None | str
        name = self.name

        pipeline_stage_id = str(self.pipeline_stage_id)

        expected_close_date = self.expected_close_date.isoformat()

        assignee_id = str(self.assignee_id)

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        lead_id: None | str | Unset
        if isinstance(self.lead_id, Unset):
            lead_id = UNSET
        elif isinstance(self.lead_id, UUID):
            lead_id = str(self.lead_id)
        else:
            lead_id = self.lead_id

        estimated_value: float | None | Unset
        if isinstance(self.estimated_value, Unset):
            estimated_value = UNSET
        else:
            estimated_value = self.estimated_value

        probability: int | None | Unset
        if isinstance(self.probability, Unset):
            probability = UNSET
        else:
            probability = self.probability

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, CreateOpportunityRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        pipeline_id: None | str | Unset
        if isinstance(self.pipeline_id, Unset):
            pipeline_id = UNSET
        elif isinstance(self.pipeline_id, UUID):
            pipeline_id = str(self.pipeline_id)
        else:
            pipeline_id = self.pipeline_id

        campaign_id: None | str | Unset
        if isinstance(self.campaign_id, Unset):
            campaign_id = UNSET
        elif isinstance(self.campaign_id, UUID):
            campaign_id = str(self.campaign_id)
        else:
            campaign_id = self.campaign_id

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "pipelineStageId": pipeline_stage_id,
            "expectedCloseDate": expected_close_date,
            "assigneeId": assignee_id,
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if lead_id is not UNSET:
            field_dict["leadId"] = lead_id
        if estimated_value is not UNSET:
            field_dict["estimatedValue"] = estimated_value
        if probability is not UNSET:
            field_dict["probability"] = probability
        if description is not UNSET:
            field_dict["description"] = description
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if pipeline_id is not UNSET:
            field_dict["pipelineId"] = pipeline_id
        if campaign_id is not UNSET:
            field_dict["campaignId"] = campaign_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if product_name is not UNSET:
            field_dict["productName"] = product_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_opportunity_request_custom_fields_type_0 import CreateOpportunityRequestCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        pipeline_stage_id = UUID(d.pop("pipelineStageId"))




        expected_close_date = datetime.date.fromisoformat(d.pop("expectedCloseDate"))




        assignee_id = UUID(d.pop("assigneeId"))




        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        def _parse_lead_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lead_id_type_0 = UUID(data)



                return lead_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lead_id = _parse_lead_id(d.pop("leadId", UNSET))


        def _parse_estimated_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_value = _parse_estimated_value(d.pop("estimatedValue", UNSET))


        def _parse_probability(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        probability = _parse_probability(d.pop("probability", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_custom_fields(data: object) -> CreateOpportunityRequestCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = CreateOpportunityRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateOpportunityRequestCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_pipeline_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pipeline_id_type_0 = UUID(data)



                return pipeline_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pipeline_id = _parse_pipeline_id(d.pop("pipelineId", UNSET))


        def _parse_campaign_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                campaign_id_type_0 = UUID(data)



                return campaign_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        campaign_id = _parse_campaign_id(d.pop("campaignId", UNSET))


        def _parse_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_id_type_0 = UUID(data)



                return product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        create_opportunity_request = cls(
            name=name,
            pipeline_stage_id=pipeline_stage_id,
            expected_close_date=expected_close_date,
            assignee_id=assignee_id,
            contact_id=contact_id,
            lead_id=lead_id,
            estimated_value=estimated_value,
            probability=probability,
            description=description,
            custom_fields=custom_fields,
            pipeline_id=pipeline_id,
            campaign_id=campaign_id,
            product_id=product_id,
            product_name=product_name,
        )

        return create_opportunity_request

