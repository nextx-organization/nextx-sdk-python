from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.attached_contract_document import AttachedContractDocument





T = TypeVar("T", bound="AttachContractDocumentsResult")



@_attrs_define
class AttachContractDocumentsResult:
    

    documents: list[AttachedContractDocument] | None | Unset = UNSET
    """ Các tệp """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attached_contract_document import AttachedContractDocument # noqa: PLC0415
        documents: list[dict[str, Any]] | None | Unset
        if isinstance(self.documents, Unset):
            documents = UNSET
        elif isinstance(self.documents, list):
            documents = []
            for documents_type_0_item_data in self.documents:
                documents_type_0_item = documents_type_0_item_data.to_dict()
                documents.append(documents_type_0_item)


        else:
            documents = self.documents


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if documents is not UNSET:
            field_dict["documents"] = documents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attached_contract_document import AttachedContractDocument # noqa: PLC0415
        d = dict(src_dict)
        def _parse_documents(data: object) -> list[AttachedContractDocument] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                documents_type_0 = []
                _documents_type_0 = data
                for documents_type_0_item_data in (_documents_type_0):
                    documents_type_0_item = AttachedContractDocument.from_dict(documents_type_0_item_data)



                    documents_type_0.append(documents_type_0_item)

                return documents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttachedContractDocument] | None | Unset, data)

        documents = _parse_documents(d.pop("documents", UNSET))


        attach_contract_documents_result = cls(
            documents=documents,
        )

        return attach_contract_documents_result

