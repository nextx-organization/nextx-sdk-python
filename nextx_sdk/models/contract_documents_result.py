from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.contract_document_dto import ContractDocumentDto





T = TypeVar("T", bound="ContractDocumentsResult")



@_attrs_define
class ContractDocumentsResult:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    signature_matrix_available: bool | Unset = UNSET
    """ Có bảng chữ ký theo từng tệp """
    documents: list[ContractDocumentDto] | None | Unset = UNSET
    """ Các tệp """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_document_dto import ContractDocumentDto # noqa: PLC0415
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        signature_matrix_available = self.signature_matrix_available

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
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if signature_matrix_available is not UNSET:
            field_dict["signatureMatrixAvailable"] = signature_matrix_available
        if documents is not UNSET:
            field_dict["documents"] = documents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_document_dto import ContractDocumentDto # noqa: PLC0415
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        signature_matrix_available = d.pop("signatureMatrixAvailable", UNSET)

        def _parse_documents(data: object) -> list[ContractDocumentDto] | None | Unset:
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
                    documents_type_0_item = ContractDocumentDto.from_dict(documents_type_0_item_data)



                    documents_type_0.append(documents_type_0_item)

                return documents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractDocumentDto] | None | Unset, data)

        documents = _parse_documents(d.pop("documents", UNSET))


        contract_documents_result = cls(
            contract_id=contract_id,
            signature_matrix_available=signature_matrix_available,
            documents=documents,
        )

        return contract_documents_result

