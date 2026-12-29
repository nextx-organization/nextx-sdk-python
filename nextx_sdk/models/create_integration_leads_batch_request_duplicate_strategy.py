from typing import Literal

CreateIntegrationLeadsBatchRequestDuplicateStrategy = Literal['skip', 'update']

CREATE_INTEGRATION_LEADS_BATCH_REQUEST_DUPLICATE_STRATEGY_VALUES: set[CreateIntegrationLeadsBatchRequestDuplicateStrategy] = { 'skip', 'update',  }

def check_create_integration_leads_batch_request_duplicate_strategy(value: str) -> CreateIntegrationLeadsBatchRequestDuplicateStrategy:
    if value in CREATE_INTEGRATION_LEADS_BATCH_REQUEST_DUPLICATE_STRATEGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_INTEGRATION_LEADS_BATCH_REQUEST_DUPLICATE_STRATEGY_VALUES!r}")
