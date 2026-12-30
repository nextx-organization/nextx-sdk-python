from typing import Literal

ContractDocumentSignatureDtoPartySide = Literal['A', 'B', 'UNKNOWN', 'WITNESS']

CONTRACT_DOCUMENT_SIGNATURE_DTO_PARTY_SIDE_VALUES: set[ContractDocumentSignatureDtoPartySide] = { 'A', 'B', 'UNKNOWN', 'WITNESS',  }

def check_contract_document_signature_dto_party_side(value: str) -> ContractDocumentSignatureDtoPartySide:
    if value in CONTRACT_DOCUMENT_SIGNATURE_DTO_PARTY_SIDE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_DOCUMENT_SIGNATURE_DTO_PARTY_SIDE_VALUES!r}")
