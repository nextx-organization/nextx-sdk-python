from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CampaignReportBatchDto")



@_attrs_define
class CampaignReportBatchDto:
    

    import_batch_id: None | Unset | UUID = UNSET
    """ Id lượt nhập tệp """
    import_batch_name: None | str | Unset = UNSET
    """ Tên lượt nhập tệp """
    dialed: int | Unset = UNSET
    """ Số cuộc đã quay """
    answered: int | Unset = UNSET
    """ Số cuộc đã nghe """
    interested: int | Unset = UNSET
    """ Số khách quan tâm """





    def to_dict(self) -> dict[str, Any]:
        import_batch_id: None | str | Unset
        if isinstance(self.import_batch_id, Unset):
            import_batch_id = UNSET
        elif isinstance(self.import_batch_id, UUID):
            import_batch_id = str(self.import_batch_id)
        else:
            import_batch_id = self.import_batch_id

        import_batch_name: None | str | Unset
        if isinstance(self.import_batch_name, Unset):
            import_batch_name = UNSET
        else:
            import_batch_name = self.import_batch_name

        dialed = self.dialed

        answered = self.answered

        interested = self.interested


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if import_batch_id is not UNSET:
            field_dict["importBatchId"] = import_batch_id
        if import_batch_name is not UNSET:
            field_dict["importBatchName"] = import_batch_name
        if dialed is not UNSET:
            field_dict["dialed"] = dialed
        if answered is not UNSET:
            field_dict["answered"] = answered
        if interested is not UNSET:
            field_dict["interested"] = interested

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_import_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                import_batch_id_type_0 = UUID(data)



                return import_batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        import_batch_id = _parse_import_batch_id(d.pop("importBatchId", UNSET))


        def _parse_import_batch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        import_batch_name = _parse_import_batch_name(d.pop("importBatchName", UNSET))


        dialed = d.pop("dialed", UNSET)

        answered = d.pop("answered", UNSET)

        interested = d.pop("interested", UNSET)

        campaign_report_batch_dto = cls(
            import_batch_id=import_batch_id,
            import_batch_name=import_batch_name,
            dialed=dialed,
            answered=answered,
            interested=interested,
        )

        return campaign_report_batch_dto

