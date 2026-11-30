""" Contains all the data models used in inputs/outputs """

from .action_item_dto import ActionItemDto
from .agent_list_result import AgentListResult
from .agent_summary_dto import AgentSummaryDto
from .agents_list_status import AgentsListStatus
from .approval_instance_detail_dto import ApprovalInstanceDetailDto
from .approval_instance_dto import ApprovalInstanceDto
from .approval_task_dto import ApprovalTaskDto
from .approval_timeline_dto import ApprovalTimelineDto
from .attachment_dto import AttachmentDto
from .attendance_device_dto import AttendanceDeviceDto
from .attendance_raw_punch_dto import AttendanceRawPunchDto
from .audience_filter_dto import AudienceFilterDto
from .barcode_product_dto import BarcodeProductDto
from .brand_ref_dto import BrandRefDto
from .call_flow_list_result import CallFlowListResult
from .call_flow_summary_dto import CallFlowSummaryDto
from .call_list_result import CallListResult
from .call_summary_ai_dto import CallSummaryAiDto
from .call_summary_dto import CallSummaryDto
from .call_transcript_dto import CallTranscriptDto
from .calls_list_direction import CallsListDirection
from .calls_list_status import CallsListStatus
from .campaign_list_result import CampaignListResult
from .campaign_summary_dto import CampaignSummaryDto
from .campaigns_list_status import CampaignsListStatus
from .campaigns_list_type import CampaignsListType
from .cancel_open_api_order_request import CancelOpenApiOrderRequest
from .catalog_product_dto import CatalogProductDto
from .catalog_product_paged_dto import CatalogProductPagedDto
from .catalog_product_variant_dto import CatalogProductVariantDto
from .catalog_unit_conversion_dto import CatalogUnitConversionDto
from .category_ref_dto import CategoryRefDto
from .check_in_active_rental_dto import CheckInActiveRentalDto
from .check_in_dto import CheckInDto
from .checkin_log_dto import CheckinLogDto
from .checkin_log_dto_paged_result import CheckinLogDtoPagedResult
from .checkin_log_dto_type import CheckinLogDtoType
from .comment_request import CommentRequest
from .contact_change_dto import ContactChangeDto
from .contact_changes_result import ContactChangesResult
from .contact_channel_origin_dto import ContactChannelOriginDto
from .contact_chat_summary_dto import ContactChatSummaryDto
from .contact_detail_dto import ContactDetailDto
from .contact_detail_dto_custom_fields_type_0 import ContactDetailDtoCustomFieldsType0
from .contact_first_touch_dto import ContactFirstTouchDto
from .contact_summary_dto import ContactSummaryDto
from .contact_summary_dto_custom_fields_type_0 import ContactSummaryDtoCustomFieldsType0
from .contacts_list_column_filters import ContactsListColumnFilters
from .contract_category_dto import ContractCategoryDto
from .contract_relation_dto import ContractRelationDto
from .contract_search_match_dto import ContractSearchMatchDto
from .contract_summary_dto import ContractSummaryDto
from .contract_summary_dto_blocked_reasons_type_0 import ContractSummaryDtoBlockedReasonsType0
from .contracts_contract_summary_dto import ContractsContractSummaryDto
from .contracts_paged_result_of_contract_summary_dto import ContractsPagedResultOfContractSummaryDto
from .conversation_ad_context_dto import ConversationAdContextDto
from .conversation_summary_dto import ConversationSummaryDto
from .conversation_tag_summary_dto import ConversationTagSummaryDto
from .conversations_list_channel_type import ConversationsListChannelType
from .conversations_list_channel_types_item import ConversationsListChannelTypesItem
from .conversations_list_kind import ConversationsListKind
from .conversations_list_sales_stage import ConversationsListSalesStage
from .conversations_list_status import ConversationsListStatus
from .conversations_list_statuses_item import ConversationsListStatusesItem
from .create_contact_request import CreateContactRequest
from .create_contact_request_custom_fields_type_0 import CreateContactRequestCustomFieldsType0
from .create_instance_request import CreateInstanceRequest
from .create_instance_request_free_approvers_type_0 import CreateInstanceRequestFreeApproversType0
from .create_open_api_order_request import CreateOpenApiOrderRequest
from .create_open_api_order_request_custom_fields_type_0 import CreateOpenApiOrderRequestCustomFieldsType0
from .create_open_api_pre_order_request import CreateOpenApiPreOrderRequest
from .create_open_api_pre_order_request_custom_fields_type_0 import CreateOpenApiPreOrderRequestCustomFieldsType0
from .create_record_request import CreateRecordRequest
from .create_task_request import CreateTaskRequest
from .create_task_request_custom_fields_type_0 import CreateTaskRequestCustomFieldsType0
from .crm_tasks_list_column_filters import CrmTasksListColumnFilters
from .cursor_result_of_conversation_summary_dto import CursorResultOfConversationSummaryDto
from .custom_field_option_dto import CustomFieldOptionDto
from .customer_list_dto import CustomerListDto
from .customer_list_dto_custom_fields_type_0 import CustomerListDtoCustomFieldsType0
from .customer_list_result import CustomerListResult
from .customer_list_summary_dto import CustomerListSummaryDto
from .customer_profile_dto import CustomerProfileDto
from .daily_clock_row import DailyClockRow
from .daily_plan_dto import DailyPlanDto
from .daily_plan_dto_paged_result import DailyPlanDtoPagedResult
from .deleted_product_dto import DeletedProductDto
from .delivery_address_dto import DeliveryAddressDto
from .district_dto import DistrictDto
from .email_campaign_dto import EmailCampaignDto
from .email_campaign_dto_merge_tags_type_0 import EmailCampaignDtoMergeTagsType0
from .email_template_list_dto import EmailTemplateListDto
from .employee_device_credential_dto import EmployeeDeviceCredentialDto
from .export_orders_result import ExportOrdersResult
from .failure_reason_dto import FailureReasonDto
from .filter_condition import FilterCondition
from .filter_condition_dto import FilterConditionDto
from .get_payment_transactions_result import GetPaymentTransactionsResult
from .goods_receipt_list_dto import GoodsReceiptListDto
from .goods_receipt_list_result import GoodsReceiptListResult
from .goods_receipt_list_summary_dto import GoodsReceiptListSummaryDto
from .goods_receipts_list_column_filters import GoodsReceiptsListColumnFilters
from .google_integration_dto import GoogleIntegrationDto
from .import_batch_ref_dto import ImportBatchRefDto
from .inventory_item_dto import InventoryItemDto
from .invoice_detail_dto import InvoiceDetailDto
from .invoice_dto import InvoiceDto
from .invoice_dto_invoice_context import InvoiceDtoInvoiceContext
from .invoice_dto_paged_result import InvoiceDtoPagedResult
from .invoice_dto_provider_code import InvoiceDtoProviderCode
from .invoice_dto_status import InvoiceDtoStatus
from .invoice_item_dto import InvoiceItemDto
from .invoice_summary_dto import InvoiceSummaryDto
from .invoices_list_status import InvoicesListStatus
from .ivr_flow_list_result import IvrFlowListResult
from .ivr_flow_summary_dto import IvrFlowSummaryDto
from .kit_availability_dto import KitAvailabilityDto
from .list_records_request import ListRecordsRequest
from .location_ref_dto import LocationRefDto
from .lot_expiry_report_dto import LotExpiryReportDto
from .member_detail_dto import MemberDetailDto
from .member_summary_dto import MemberSummaryDto
from .mention_request import MentionRequest
from .message_button_dto import MessageButtonDto
from .message_dto import MessageDto
from .message_mention_dto import MessageMentionDto
from .message_reaction_dto import MessageReactionDto
from .move_opportunity_stage_request import MoveOpportunityStageRequest
from .open_api_branch_dto import OpenApiBranchDto
from .open_api_converted_order_dto import OpenApiConvertedOrderDto
from .open_api_custom_field_dto import OpenApiCustomFieldDto
from .open_api_customer_source_dto import OpenApiCustomerSourceDto
from .open_api_order_customer_request import OpenApiOrderCustomerRequest
from .open_api_order_item_request import OpenApiOrderItemRequest
from .open_api_order_shipment_dto import OpenApiOrderShipmentDto
from .open_api_order_status_dto import OpenApiOrderStatusDto
from .open_api_shipment_event_dto import OpenApiShipmentEventDto
from .opportunity_change_dto import OpportunityChangeDto
from .opportunity_changes_result import OpportunityChangesResult
from .opportunity_detail_dto import OpportunityDetailDto
from .opportunity_detail_dto_custom_fields_type_0 import OpportunityDetailDtoCustomFieldsType0
from .opportunity_forecast_dto import OpportunityForecastDto
from .opportunity_stats_dto import OpportunityStatsDto
from .opportunity_summary_dto import OpportunitySummaryDto
from .opportunity_tag_dto import OpportunityTagDto
from .order_assignee_dto import OrderAssigneeDto
from .order_change_dto import OrderChangeDto
from .order_changes_result import OrderChangesResult
from .order_detail_dto import OrderDetailDto
from .order_detail_dto_custom_fields_type_0 import OrderDetailDtoCustomFieldsType0
from .order_discount_breakdown_dto import OrderDiscountBreakdownDto
from .order_discount_dto import OrderDiscountDto
from .order_item_component_dto import OrderItemComponentDto
from .order_item_discount_dto import OrderItemDiscountDto
from .order_item_dto import OrderItemDto
from .order_item_return_lot_dto import OrderItemReturnLotDto
from .order_item_tax_dto import OrderItemTaxDto
from .order_item_tracking_dto import OrderItemTrackingDto
from .order_list_customer_info_dto import OrderListCustomerInfoDto
from .order_list_dto import OrderListDto
from .order_list_outlet_info_dto import OrderListOutletInfoDto
from .order_list_result import OrderListResult
from .order_list_summary_dto import OrderListSummaryDto
from .order_payment_entry_dto import OrderPaymentEntryDto
from .order_return_list_dto import OrderReturnListDto
from .order_return_list_result import OrderReturnListResult
from .order_return_list_summary_dto import OrderReturnListSummaryDto
from .order_return_refund_payment_row_dto import OrderReturnRefundPaymentRowDto
from .order_return_summary_dto import OrderReturnSummaryDto
from .order_shipping_plan_dto import OrderShippingPlanDto
from .order_stats_dto import OrderStatsDto
from .order_vat_dto import OrderVatDto
from .order_voucher_dto import OrderVoucherDto
from .orders_list_column_filters import OrdersListColumnFilters
from .outlet_assigned_rep_dto import OutletAssignedRepDto
from .outlet_dto import OutletDto
from .outlet_dto_outlet_status import OutletDtoOutletStatus
from .outlet_dto_paged_result import OutletDtoPagedResult
from .outlet_dto_visit_frequency import OutletDtoVisitFrequency
from .paged_refunds_result import PagedRefundsResult
from .paged_result_of_approval_instance_dto import PagedResultOfApprovalInstanceDto
from .paged_result_of_attendance_raw_punch_dto import PagedResultOfAttendanceRawPunchDto
from .paged_result_of_check_in_dto import PagedResultOfCheckInDto
from .paged_result_of_contact_summary_dto import PagedResultOfContactSummaryDto
from .paged_result_of_contract_summary_dto import PagedResultOfContractSummaryDto
from .paged_result_of_daily_clock_row import PagedResultOfDailyClockRow
from .paged_result_of_deleted_product_dto import PagedResultOfDeletedProductDto
from .paged_result_of_email_campaign_dto import PagedResultOfEmailCampaignDto
from .paged_result_of_email_template_list_dto import PagedResultOfEmailTemplateListDto
from .paged_result_of_inventory_item_dto import PagedResultOfInventoryItemDto
from .paged_result_of_lot_expiry_report_dto import PagedResultOfLotExpiryReportDto
from .paged_result_of_member_summary_dto import PagedResultOfMemberSummaryDto
from .paged_result_of_opportunity_summary_dto import PagedResultOfOpportunitySummaryDto
from .paged_result_of_quotation_summary_dto import PagedResultOfQuotationSummaryDto
from .paged_result_of_record_dto import PagedResultOfRecordDto
from .paged_result_of_task_dto import PagedResultOfTaskDto
from .paged_result_of_task_summary_dto import PagedResultOfTaskSummaryDto
from .paged_result_of_ticket_summary_dto import PagedResultOfTicketSummaryDto
from .paged_result_of_unknown_lot_report_dto import PagedResultOfUnknownLotReportDto
from .paged_result_of_workspace_activity_dto import PagedResultOfWorkspaceActivityDto
from .paged_subscriptions_result import PagedSubscriptionsResult
from .partner_agent_dto import PartnerAgentDto
from .partner_agent_ref_request import PartnerAgentRefRequest
from .partner_agent_status_dto import PartnerAgentStatusDto
from .partner_call_dto import PartnerCallDto
from .partner_originate_request import PartnerOriginateRequest
from .partner_originate_request_metadata_type_0 import PartnerOriginateRequestMetadataType0
from .partner_recording_link_dto import PartnerRecordingLinkDto
from .partner_set_agent_status_request import PartnerSetAgentStatusRequest
from .partner_transfer_request import PartnerTransferRequest
from .payment_intent_dto import PaymentIntentDto
from .payment_overview_dto import PaymentOverviewDto
from .payment_refund_dto import PaymentRefundDto
from .payment_row_dto import PaymentRowDto
from .payment_subscription_dto import PaymentSubscriptionDto
from .payment_transaction_detail_dto import PaymentTransactionDetailDto
from .payment_transaction_dto import PaymentTransactionDto
from .phone_number_dto import PhoneNumberDto
from .phone_number_list_result import PhoneNumberListResult
from .phone_numbers_list_direction import PhoneNumbersListDirection
from .pipeline_stage_distribution_dto import PipelineStageDistributionDto
from .pre_order_child_order_dto import PreOrderChildOrderDto
from .problem_details import ProblemDetails
from .product_branch_stock_detail_dto import ProductBranchStockDetailDto
from .product_branch_stock_dto import ProductBranchStockDto
from .product_detail_dto import ProductDetailDto
from .product_detail_dto_custom_fields_type_0 import ProductDetailDtoCustomFieldsType0
from .product_detail_dto_kit_price_mode import ProductDetailDtoKitPriceMode
from .product_list_dto import ProductListDto
from .product_list_dto_custom_fields_type_0 import ProductListDtoCustomFieldsType0
from .product_list_result import ProductListResult
from .product_list_summary_dto import ProductListSummaryDto
from .product_stats_dto import ProductStatsDto
from .product_unit_conversion_dto import ProductUnitConversionDto
from .products_export_get_attr import ProductsExportGetAttr
from .products_list_attr import ProductsListAttr
from .provider_breakdown_dto import ProviderBreakdownDto
from .provider_config_dto import ProviderConfigDto
from .provider_config_dto_config_public_type_0 import ProviderConfigDtoConfigPublicType0
from .provider_config_dto_invoice_context import ProviderConfigDtoInvoiceContext
from .provider_config_dto_provider_code import ProviderConfigDtoProviderCode
from .province_dto import ProvinceDto
from .queue_list_result import QueueListResult
from .queue_summary_dto import QueueSummaryDto
from .quotation_summary_dto import QuotationSummaryDto
from .record_cell_conflict_dto import RecordCellConflictDto
from .record_color_rule import RecordColorRule
from .record_dto import RecordDto
from .record_filter import RecordFilter
from .record_open_api_order_payment_request import RecordOpenApiOrderPaymentRequest
from .record_sort import RecordSort
from .record_update_result import RecordUpdateResult
from .reference_type_breakdown_dto import ReferenceTypeBreakdownDto
from .report_by_channel_dto import ReportByChannelDto
from .report_by_day_dto import ReportByDayDto
from .report_export_status_dto import ReportExportStatusDto
from .report_kpi_dto import ReportKpiDto
from .report_overview_dto import ReportOverviewDto
from .report_period_dto import ReportPeriodDto
from .route_dto import RouteDto
from .route_dto_paged_result import RouteDtoPagedResult
from .route_summary import RouteSummary
from .sales_order_dto import SalesOrderDto
from .sales_order_paged_dto import SalesOrderPagedDto
from .sales_order_payment_dto import SalesOrderPaymentDto
from .sales_order_totals_dto import SalesOrderTotalsDto
from .sales_orders_list_column_filters import SalesOrdersListColumnFilters
from .send_message_request import SendMessageRequest
from .send_message_request_type import SendMessageRequestType
from .sender_profile_dto import SenderProfileDto
from .sender_profile_summary_dto import SenderProfileSummaryDto
from .series_dto import SeriesDto
from .series_dto_form_kind import SeriesDtoFormKind
from .series_dto_invoice_type import SeriesDtoInvoiceType
from .series_dto_kind import SeriesDtoKind
from .series_dto_provider_code import SeriesDtoProviderCode
from .series_list_provider_code import SeriesListProviderCode
from .source_breakdown_dto import SourceBreakdownDto
from .stock_forecast_dto import StockForecastDto
from .stock_movement_list_dto import StockMovementListDto
from .stock_movement_list_result import StockMovementListResult
from .stock_movement_list_summary_dto import StockMovementListSummaryDto
from .subscription_summary_dto import SubscriptionSummaryDto
from .supplier_info_ref_dto import SupplierInfoRefDto
from .supplier_list_info_dto import SupplierListInfoDto
from .tag_dto import TagDto
from .task_detail_dto import TaskDetailDto
from .task_dto import TaskDto
from .task_dto_crm_custom_fields_type_0 import TaskDtoCrmCustomFieldsType0
from .task_dto_custom_fields_type_0 import TaskDtoCustomFieldsType0
from .task_link_dto import TaskLinkDto
from .task_summary_dto import TaskSummaryDto
from .task_summary_dto_custom_fields_type_0 import TaskSummaryDtoCustomFieldsType0
from .ticket_summary_dto import TicketSummaryDto
from .ticket_summary_dto_custom_fields_type_0 import TicketSummaryDtoCustomFieldsType0
from .tickets_list_column_filters import TicketsListColumnFilters
from .timeline_event_row import TimelineEventRow
from .transcript_segment_dto import TranscriptSegmentDto
from .unit_ref_dto import UnitRefDto
from .unknown_lot_report_dto import UnknownLotReportDto
from .update_record_request import UpdateRecordRequest
from .user_ref_dto import UserRefDto
from .workspace_activity_dto import WorkspaceActivityDto

__all__ = (
    "ActionItemDto",
    "AgentListResult",
    "AgentsListStatus",
    "AgentSummaryDto",
    "ApprovalInstanceDetailDto",
    "ApprovalInstanceDto",
    "ApprovalTaskDto",
    "ApprovalTimelineDto",
    "AttachmentDto",
    "AttendanceDeviceDto",
    "AttendanceRawPunchDto",
    "AudienceFilterDto",
    "BarcodeProductDto",
    "BrandRefDto",
    "CallFlowListResult",
    "CallFlowSummaryDto",
    "CallListResult",
    "CallsListDirection",
    "CallsListStatus",
    "CallSummaryAiDto",
    "CallSummaryDto",
    "CallTranscriptDto",
    "CampaignListResult",
    "CampaignsListStatus",
    "CampaignsListType",
    "CampaignSummaryDto",
    "CancelOpenApiOrderRequest",
    "CatalogProductDto",
    "CatalogProductPagedDto",
    "CatalogProductVariantDto",
    "CatalogUnitConversionDto",
    "CategoryRefDto",
    "CheckInActiveRentalDto",
    "CheckInDto",
    "CheckinLogDto",
    "CheckinLogDtoPagedResult",
    "CheckinLogDtoType",
    "CommentRequest",
    "ContactChangeDto",
    "ContactChangesResult",
    "ContactChannelOriginDto",
    "ContactChatSummaryDto",
    "ContactDetailDto",
    "ContactDetailDtoCustomFieldsType0",
    "ContactFirstTouchDto",
    "ContactsListColumnFilters",
    "ContactSummaryDto",
    "ContactSummaryDtoCustomFieldsType0",
    "ContractCategoryDto",
    "ContractRelationDto",
    "ContractsContractSummaryDto",
    "ContractSearchMatchDto",
    "ContractsPagedResultOfContractSummaryDto",
    "ContractSummaryDto",
    "ContractSummaryDtoBlockedReasonsType0",
    "ConversationAdContextDto",
    "ConversationsListChannelType",
    "ConversationsListChannelTypesItem",
    "ConversationsListKind",
    "ConversationsListSalesStage",
    "ConversationsListStatus",
    "ConversationsListStatusesItem",
    "ConversationSummaryDto",
    "ConversationTagSummaryDto",
    "CreateContactRequest",
    "CreateContactRequestCustomFieldsType0",
    "CreateInstanceRequest",
    "CreateInstanceRequestFreeApproversType0",
    "CreateOpenApiOrderRequest",
    "CreateOpenApiOrderRequestCustomFieldsType0",
    "CreateOpenApiPreOrderRequest",
    "CreateOpenApiPreOrderRequestCustomFieldsType0",
    "CreateRecordRequest",
    "CreateTaskRequest",
    "CreateTaskRequestCustomFieldsType0",
    "CrmTasksListColumnFilters",
    "CursorResultOfConversationSummaryDto",
    "CustomerListDto",
    "CustomerListDtoCustomFieldsType0",
    "CustomerListResult",
    "CustomerListSummaryDto",
    "CustomerProfileDto",
    "CustomFieldOptionDto",
    "DailyClockRow",
    "DailyPlanDto",
    "DailyPlanDtoPagedResult",
    "DeletedProductDto",
    "DeliveryAddressDto",
    "DistrictDto",
    "EmailCampaignDto",
    "EmailCampaignDtoMergeTagsType0",
    "EmailTemplateListDto",
    "EmployeeDeviceCredentialDto",
    "ExportOrdersResult",
    "FailureReasonDto",
    "FilterCondition",
    "FilterConditionDto",
    "GetPaymentTransactionsResult",
    "GoodsReceiptListDto",
    "GoodsReceiptListResult",
    "GoodsReceiptListSummaryDto",
    "GoodsReceiptsListColumnFilters",
    "GoogleIntegrationDto",
    "ImportBatchRefDto",
    "InventoryItemDto",
    "InvoiceDetailDto",
    "InvoiceDto",
    "InvoiceDtoInvoiceContext",
    "InvoiceDtoPagedResult",
    "InvoiceDtoProviderCode",
    "InvoiceDtoStatus",
    "InvoiceItemDto",
    "InvoicesListStatus",
    "InvoiceSummaryDto",
    "IvrFlowListResult",
    "IvrFlowSummaryDto",
    "KitAvailabilityDto",
    "ListRecordsRequest",
    "LocationRefDto",
    "LotExpiryReportDto",
    "MemberDetailDto",
    "MemberSummaryDto",
    "MentionRequest",
    "MessageButtonDto",
    "MessageDto",
    "MessageMentionDto",
    "MessageReactionDto",
    "MoveOpportunityStageRequest",
    "OpenApiBranchDto",
    "OpenApiConvertedOrderDto",
    "OpenApiCustomerSourceDto",
    "OpenApiCustomFieldDto",
    "OpenApiOrderCustomerRequest",
    "OpenApiOrderItemRequest",
    "OpenApiOrderShipmentDto",
    "OpenApiOrderStatusDto",
    "OpenApiShipmentEventDto",
    "OpportunityChangeDto",
    "OpportunityChangesResult",
    "OpportunityDetailDto",
    "OpportunityDetailDtoCustomFieldsType0",
    "OpportunityForecastDto",
    "OpportunityStatsDto",
    "OpportunitySummaryDto",
    "OpportunityTagDto",
    "OrderAssigneeDto",
    "OrderChangeDto",
    "OrderChangesResult",
    "OrderDetailDto",
    "OrderDetailDtoCustomFieldsType0",
    "OrderDiscountBreakdownDto",
    "OrderDiscountDto",
    "OrderItemComponentDto",
    "OrderItemDiscountDto",
    "OrderItemDto",
    "OrderItemReturnLotDto",
    "OrderItemTaxDto",
    "OrderItemTrackingDto",
    "OrderListCustomerInfoDto",
    "OrderListDto",
    "OrderListOutletInfoDto",
    "OrderListResult",
    "OrderListSummaryDto",
    "OrderPaymentEntryDto",
    "OrderReturnListDto",
    "OrderReturnListResult",
    "OrderReturnListSummaryDto",
    "OrderReturnRefundPaymentRowDto",
    "OrderReturnSummaryDto",
    "OrderShippingPlanDto",
    "OrdersListColumnFilters",
    "OrderStatsDto",
    "OrderVatDto",
    "OrderVoucherDto",
    "OutletAssignedRepDto",
    "OutletDto",
    "OutletDtoOutletStatus",
    "OutletDtoPagedResult",
    "OutletDtoVisitFrequency",
    "PagedRefundsResult",
    "PagedResultOfApprovalInstanceDto",
    "PagedResultOfAttendanceRawPunchDto",
    "PagedResultOfCheckInDto",
    "PagedResultOfContactSummaryDto",
    "PagedResultOfContractSummaryDto",
    "PagedResultOfDailyClockRow",
    "PagedResultOfDeletedProductDto",
    "PagedResultOfEmailCampaignDto",
    "PagedResultOfEmailTemplateListDto",
    "PagedResultOfInventoryItemDto",
    "PagedResultOfLotExpiryReportDto",
    "PagedResultOfMemberSummaryDto",
    "PagedResultOfOpportunitySummaryDto",
    "PagedResultOfQuotationSummaryDto",
    "PagedResultOfRecordDto",
    "PagedResultOfTaskDto",
    "PagedResultOfTaskSummaryDto",
    "PagedResultOfTicketSummaryDto",
    "PagedResultOfUnknownLotReportDto",
    "PagedResultOfWorkspaceActivityDto",
    "PagedSubscriptionsResult",
    "PartnerAgentDto",
    "PartnerAgentRefRequest",
    "PartnerAgentStatusDto",
    "PartnerCallDto",
    "PartnerOriginateRequest",
    "PartnerOriginateRequestMetadataType0",
    "PartnerRecordingLinkDto",
    "PartnerSetAgentStatusRequest",
    "PartnerTransferRequest",
    "PaymentIntentDto",
    "PaymentOverviewDto",
    "PaymentRefundDto",
    "PaymentRowDto",
    "PaymentSubscriptionDto",
    "PaymentTransactionDetailDto",
    "PaymentTransactionDto",
    "PhoneNumberDto",
    "PhoneNumberListResult",
    "PhoneNumbersListDirection",
    "PipelineStageDistributionDto",
    "PreOrderChildOrderDto",
    "ProblemDetails",
    "ProductBranchStockDetailDto",
    "ProductBranchStockDto",
    "ProductDetailDto",
    "ProductDetailDtoCustomFieldsType0",
    "ProductDetailDtoKitPriceMode",
    "ProductListDto",
    "ProductListDtoCustomFieldsType0",
    "ProductListResult",
    "ProductListSummaryDto",
    "ProductsExportGetAttr",
    "ProductsListAttr",
    "ProductStatsDto",
    "ProductUnitConversionDto",
    "ProviderBreakdownDto",
    "ProviderConfigDto",
    "ProviderConfigDtoConfigPublicType0",
    "ProviderConfigDtoInvoiceContext",
    "ProviderConfigDtoProviderCode",
    "ProvinceDto",
    "QueueListResult",
    "QueueSummaryDto",
    "QuotationSummaryDto",
    "RecordCellConflictDto",
    "RecordColorRule",
    "RecordDto",
    "RecordFilter",
    "RecordOpenApiOrderPaymentRequest",
    "RecordSort",
    "RecordUpdateResult",
    "ReferenceTypeBreakdownDto",
    "ReportByChannelDto",
    "ReportByDayDto",
    "ReportExportStatusDto",
    "ReportKpiDto",
    "ReportOverviewDto",
    "ReportPeriodDto",
    "RouteDto",
    "RouteDtoPagedResult",
    "RouteSummary",
    "SalesOrderDto",
    "SalesOrderPagedDto",
    "SalesOrderPaymentDto",
    "SalesOrdersListColumnFilters",
    "SalesOrderTotalsDto",
    "SenderProfileDto",
    "SenderProfileSummaryDto",
    "SendMessageRequest",
    "SendMessageRequestType",
    "SeriesDto",
    "SeriesDtoFormKind",
    "SeriesDtoInvoiceType",
    "SeriesDtoKind",
    "SeriesDtoProviderCode",
    "SeriesListProviderCode",
    "SourceBreakdownDto",
    "StockForecastDto",
    "StockMovementListDto",
    "StockMovementListResult",
    "StockMovementListSummaryDto",
    "SubscriptionSummaryDto",
    "SupplierInfoRefDto",
    "SupplierListInfoDto",
    "TagDto",
    "TaskDetailDto",
    "TaskDto",
    "TaskDtoCrmCustomFieldsType0",
    "TaskDtoCustomFieldsType0",
    "TaskLinkDto",
    "TaskSummaryDto",
    "TaskSummaryDtoCustomFieldsType0",
    "TicketsListColumnFilters",
    "TicketSummaryDto",
    "TicketSummaryDtoCustomFieldsType0",
    "TimelineEventRow",
    "TranscriptSegmentDto",
    "UnitRefDto",
    "UnknownLotReportDto",
    "UpdateRecordRequest",
    "UserRefDto",
    "WorkspaceActivityDto",
)
