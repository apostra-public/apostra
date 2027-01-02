# Generated. Do not edit.
from typing import cast
from . import models
from .transport import AsyncTransport, ResponseDetails, SyncTransport

class Apostra(SyncTransport):
    def confirm_payment_authority(self, input: models.ConfirmPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.ConfirmPaymentAuthorityResult:
        "Issue the hosted card-capture link for the token an approved request_payment_authority returned. Give the link to the cardholder; cards stay off MCP."
        return cast("models.ConfirmPaymentAuthorityResult", self._request("confirm_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def confirm_payment_authority_with_response(self, input: models.ConfirmPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.ConfirmPaymentAuthorityResult]:
        "Issue the hosted card-capture link for the token an approved request_payment_authority returned. Give the link to the cardholder; cards stay off MCP. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.ConfirmPaymentAuthorityResult], self._request_with_response("confirm_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def decline_proposals(self, input: models.DeclineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.DeclineProposalsResult:
        "Decline proposals and tell eligible sellers. Returns each local decision and seller answer. Give an AdCP reason and optional detail; never name a competitor or disclose confidential terms. Use unrecognized_terms when signed terms cannot be fully interpreted. Does not close the opportunity."
        return cast("models.DeclineProposalsResult", self._request("decline_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def decline_proposals_with_response(self, input: models.DeclineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.DeclineProposalsResult]:
        "Decline proposals and tell eligible sellers. Returns each local decision and seller answer. Give an AdCP reason and optional detail; never name a competitor or disclose confidential terms. Use unrecognized_terms when signed terms cannot be fully interpreted. Does not close the opportunity. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.DeclineProposalsResult], self._request_with_response("decline_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def download_v3_public_document_revision(self, input: models.DownloadV3PublicDocumentRevisionInput, *, account_id: str | None = None, timeout: float | None = None) -> bytes:
        "Download a public immutable document revision"
        return cast("bytes", self._request("downloadV3PublicDocumentRevision", input, account_id=account_id, timeout=timeout))

    def download_v3_public_document_revision_with_response(self, input: models.DownloadV3PublicDocumentRevisionInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[bytes]:
        "Download a public immutable document revision Returns the data together with response headers and request ID."
        return cast(ResponseDetails[bytes], self._request_with_response("downloadV3PublicDocumentRevision", input, account_id=account_id, timeout=timeout))

    def generate_variants(self, input: models.GenerateVariantsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.GenerateVariantsResult:
        "Generate variants from a saved brief; use Creative Sessions for voice/audio, radio spots, and voiceovers. Send kind, scope, and variantAction; reuse actionKey only on retries. creativeId with instruction starts from a Library creative."
        return cast("models.GenerateVariantsResult", self._request("generate_variants", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def generate_variants_with_response(self, input: models.GenerateVariantsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.GenerateVariantsResult]:
        "Generate variants from a saved brief; use Creative Sessions for voice/audio, radio spots, and voiceovers. Send kind, scope, and variantAction; reuse actionKey only on retries. creativeId with instruction starts from a Library creative. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GenerateVariantsResult], self._request_with_response("generate_variants", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def get(self, input: models.GetInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetResult:
        "Read one object by kind and id, or an account singleton without id. Never guess ids. Campaign reads return targetingOverlay to verify before proposals. include adds detail only for kinds that serve it."
        return cast("models.GetResult", self._request("get", input, account_id=account_id, timeout=timeout))

    def get_with_response(self, input: models.GetInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetResult]:
        "Read one object by kind and id, or an account singleton without id. Never guess ids. Campaign reads return targetingOverlay to verify before proposals. include adds detail only for kinds that serve it. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetResult], self._request_with_response("get", input, account_id=account_id, timeout=timeout))

    def get_v3_public_document_revision_sections(self, input: models.GetV3PublicDocumentRevisionSectionsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetV3PublicDocumentRevisionSectionsResult:
        "Read a bounded public immutable document revision"
        return cast("models.GetV3PublicDocumentRevisionSectionsResult", self._request("getV3PublicDocumentRevisionSections", input, account_id=account_id, timeout=timeout))

    def get_v3_public_document_revision_sections_with_response(self, input: models.GetV3PublicDocumentRevisionSectionsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetV3PublicDocumentRevisionSectionsResult]:
        "Read a bounded public immutable document revision Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetV3PublicDocumentRevisionSectionsResult], self._request_with_response("getV3PublicDocumentRevisionSections", input, account_id=account_id, timeout=timeout))

    def get_v3_public_mutation_receipt(self, input: models.GetV3PublicMutationReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetV3PublicMutationReceiptResult:
        "Read the state of a V3 HTTP write receipt"
        return cast("models.GetV3PublicMutationReceiptResult", self._request("getV3PublicMutationReceipt", input, account_id=account_id, timeout=timeout))

    def get_v3_public_mutation_receipt_with_response(self, input: models.GetV3PublicMutationReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetV3PublicMutationReceiptResult]:
        "Read the state of a V3 HTTP write receipt Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetV3PublicMutationReceiptResult], self._request_with_response("getV3PublicMutationReceipt", input, account_id=account_id, timeout=timeout))

    def get_delivery(self, input: models.GetDeliveryInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetDeliveryResult:
        "Query seller delivery, stored or live buyer campaign delivery, or margin facts. live_ad_delivery: one campaign per ad per day. campaign_creative_delivery: stored per-creative daily rows and first delivery date. campaign_delivery: stored rows, totals, paging. Measurement excluded."
        return cast("models.GetDeliveryResult", self._request("get_delivery", input, account_id=account_id, timeout=timeout))

    def get_delivery_with_response(self, input: models.GetDeliveryInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetDeliveryResult]:
        "Query seller delivery, stored or live buyer campaign delivery, or margin facts. live_ad_delivery: one campaign per ad per day. campaign_creative_delivery: stored per-creative daily rows and first delivery date. campaign_delivery: stored rows, totals, paging. Measurement excluded. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetDeliveryResult], self._request_with_response("get_delivery", input, account_id=account_id, timeout=timeout))

    def get_rfp_performance(self, input: models.GetRfpPerformanceInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetRfpPerformanceResult:
        "Query grouped Seller RFP quality, efficiency, and commercial metrics with metric-specific availability and immutable pages. Defaults to live terminal turns; synthetic purposes are opt-in and excluded from commercial metrics. Use get for individual RFPs or turns."
        return cast("models.GetRfpPerformanceResult", self._request("get_rfp_performance", input, account_id=account_id, timeout=timeout))

    def get_rfp_performance_with_response(self, input: models.GetRfpPerformanceInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetRfpPerformanceResult]:
        "Query grouped Seller RFP quality, efficiency, and commercial metrics with metric-specific availability and immutable pages. Defaults to live terminal turns; synthetic purposes are opt-in and excluded from commercial metrics. Use get for individual RFPs or turns. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetRfpPerformanceResult], self._request_with_response("get_rfp_performance", input, account_id=account_id, timeout=timeout))

    def get_seller_reporting_receipts(self, input: models.GetSellerReportingReceiptsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetSellerReportingReceiptsResult:
        "Show a seller what reporting we received for one buyer media buy, whether each receipt was accepted, and the current computed daily totals. Opens the Media Buy Timeline Glance."
        return cast("models.GetSellerReportingReceiptsResult", self._request("get_seller_reporting_receipts", input, account_id=account_id, timeout=timeout))

    def get_seller_reporting_receipts_with_response(self, input: models.GetSellerReportingReceiptsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetSellerReportingReceiptsResult]:
        "Show a seller what reporting we received for one buyer media buy, whether each receipt was accepted, and the current computed daily totals. Opens the Media Buy Timeline Glance. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetSellerReportingReceiptsResult], self._request_with_response("get_seller_reporting_receipts", input, account_id=account_id, timeout=timeout))

    def get_status(self, input: models.GetStatusInput = {}, *, account_id: str | None = None, timeout: float | None = None) -> models.GetStatusResult:
        "Current account, state, blockers, exact fixes, accounts to pick from. For seller demand, tells if readiness stops requests before source calls; read before diagnosing source health, empty responses, or demand. An Agents account adds each agent's stage, blocker, next call."
        return cast("models.GetStatusResult", self._request("get_status", input, account_id=account_id, timeout=timeout))

    def get_status_with_response(self, input: models.GetStatusInput = {}, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetStatusResult]:
        "Current account, state, blockers, exact fixes, accounts to pick from. For seller demand, tells if readiness stops requests before source calls; read before diagnosing source health, empty responses, or demand. An Agents account adds each agent's stage, blocker, next call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetStatusResult], self._request_with_response("get_status", input, account_id=account_id, timeout=timeout))

    def log_event(self, input: models.LogEventInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.LogEventResult:
        "Send up to 10,000 AdCP conversion events (log_event) to an event source the advertiser registered with save_event_source. Events must also pass the v2 rules: no raw email or phone in user_match, each event_type + event_id once per call. One invalid event refuses the whole call."
        return cast("models.LogEventResult", self._request("log_event", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def log_event_with_response(self, input: models.LogEventInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.LogEventResult]:
        "Send up to 10,000 AdCP conversion events (log_event) to an event source the advertiser registered with save_event_source. Events must also pass the v2 rules: no raw email or phone in user_match, each event_type + event_id once per call. One invalid event refuses the whole call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.LogEventResult], self._request_with_response("log_event", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def open_advertisers_page(self, input: models.OpenAdvertisersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAdvertisersPageResult:
        "Open the Advertisers Page: every advertiser with campaign and draft counts and one next action each. Use it for \"show my advertisers\" or \"where do I start\". intent: \"add\" sets one up, prefilled with what was said; advertiserId opens one advertiser's page. For text use search(kind: \"advertiser\")."
        return cast("models.OpenAdvertisersPageResult", self._request("open_advertisers_page", input, account_id=account_id, timeout=timeout))

    def open_advertisers_page_with_response(self, input: models.OpenAdvertisersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAdvertisersPageResult]:
        "Open the Advertisers Page: every advertiser with campaign and draft counts and one next action each. Use it for \"show my advertisers\" or \"where do I start\". intent: \"add\" sets one up, prefilled with what was said; advertiserId opens one advertiser's page. For text use search(kind: \"advertiser\"). Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAdvertisersPageResult], self._request_with_response("open_advertisers_page", input, account_id=account_id, timeout=timeout))

    def open_agent_activity_page(self, input: models.OpenAgentActivityPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentActivityPageResult:
        "Open one agent’s Activity Page: the calls Apostra made to it, grouped into certification runs, with what was sent, what it returned and the error. Read-only."
        return cast("models.OpenAgentActivityPageResult", self._request("open_agent_activity_page", input, account_id=account_id, timeout=timeout))

    def open_agent_activity_page_with_response(self, input: models.OpenAgentActivityPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentActivityPageResult]:
        "Open one agent’s Activity Page: the calls Apostra made to it, grouped into certification runs, with what was sent, what it returned and the error. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentActivityPageResult], self._request_with_response("open_agent_activity_page", input, account_id=account_id, timeout=timeout))

    def open_agent_page(self, input: models.OpenAgentPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentPageResult:
        "Open one agent owned by this Agents account."
        return cast("models.OpenAgentPageResult", self._request("open_agent_page", input, account_id=account_id, timeout=timeout))

    def open_agent_page_with_response(self, input: models.OpenAgentPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentPageResult]:
        "Open one agent owned by this Agents account. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentPageResult], self._request_with_response("open_agent_page", input, account_id=account_id, timeout=timeout))

    def open_agent_sources_page(self, input: models.OpenAgentSourcesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentSourcesPageResult:
        "Open one agent’s Inventory sources Page: the inventory sources it powers and the health of each. Read-only."
        return cast("models.OpenAgentSourcesPageResult", self._request("open_agent_sources_page", input, account_id=account_id, timeout=timeout))

    def open_agent_sources_page_with_response(self, input: models.OpenAgentSourcesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentSourcesPageResult]:
        "Open one agent’s Inventory sources Page: the inventory sources it powers and the health of each. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentSourcesPageResult], self._request_with_response("open_agent_sources_page", input, account_id=account_id, timeout=timeout))

    def open_agent_test_and_certify_page(self, input: models.OpenAgentTestAndCertifyPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentTestAndCertifyPageResult:
        "Open one agent’s Test & certify Page: its certification runs, newest first, with who started each, when it started and ended, how long it took, and what each use case found. Read-only."
        return cast("models.OpenAgentTestAndCertifyPageResult", self._request("open_agent_test_and_certify_page", input, account_id=account_id, timeout=timeout))

    def open_agent_test_and_certify_page_with_response(self, input: models.OpenAgentTestAndCertifyPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentTestAndCertifyPageResult]:
        "Open one agent’s Test & certify Page: its certification runs, newest first, with who started each, when it started and ended, how long it took, and what each use case found. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentTestAndCertifyPageResult], self._request_with_response("open_agent_test_and_certify_page", input, account_id=account_id, timeout=timeout))

    def open_agent_webhooks_page(self, input: models.OpenAgentWebhooksPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentWebhooksPageResult:
        "Open one agent’s Webhooks Page: its recent inbound webhook outcomes, each refusal with its reason. Read-only."
        return cast("models.OpenAgentWebhooksPageResult", self._request("open_agent_webhooks_page", input, account_id=account_id, timeout=timeout))

    def open_agent_webhooks_page_with_response(self, input: models.OpenAgentWebhooksPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentWebhooksPageResult]:
        "Open one agent’s Webhooks Page: its recent inbound webhook outcomes, each refusal with its reason. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentWebhooksPageResult], self._request_with_response("open_agent_webhooks_page", input, account_id=account_id, timeout=timeout))

    def open_agents_page(self, input: models.OpenAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentsPageResult:
        "Open My agents for this Agents account: every agent, its status and what to do next."
        return cast("models.OpenAgentsPageResult", self._request("open_agents_page", input, account_id=account_id, timeout=timeout))

    def open_agents_page_with_response(self, input: models.OpenAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentsPageResult]:
        "Open My agents for this Agents account: every agent, its status and what to do next. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentsPageResult], self._request_with_response("open_agents_page", input, account_id=account_id, timeout=timeout))

    def open_approvals(self, input: models.OpenApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenApprovalsResult:
        "Open the Approvals Page for reviews, assignments, routing, evidence, decisions, and forward recovery. Focus by exact media-buy identity or reviewRef; creativeId works only for one loaded version."
        return cast("models.OpenApprovalsResult", self._request("open_approvals", input, account_id=account_id, timeout=timeout))

    def open_approvals_with_response(self, input: models.OpenApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenApprovalsResult]:
        "Open the Approvals Page for reviews, assignments, routing, evidence, decisions, and forward recovery. Focus by exact media-buy identity or reviewRef; creativeId works only for one loaded version. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenApprovalsResult], self._request_with_response("open_approvals", input, account_id=account_id, timeout=timeout))

    def open_brand_studio(self, input: models.OpenBrandStudioInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBrandStudioResult:
        "Open Brand Studio for an advertiser, or with brand for your own organization's brand: profile, Library sources, proof it is yours, where it's live and how it's doing. Set up or review a brand, or show a voice you propose (proposal). To answer one question, read get with kind: \"brand\" instead."
        return cast("models.OpenBrandStudioResult", self._request("open_brand_studio", input, account_id=account_id, timeout=timeout))

    def open_brand_studio_with_response(self, input: models.OpenBrandStudioInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBrandStudioResult]:
        "Open Brand Studio for an advertiser, or with brand for your own organization's brand: profile, Library sources, proof it is yours, where it's live and how it's doing. Set up or review a brand, or show a voice you propose (proposal). To answer one question, read get with kind: \"brand\" instead. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBrandStudioResult], self._request_with_response("open_brand_studio", input, account_id=account_id, timeout=timeout))

    def open_buyer_agents_page(self, input: models.OpenBuyerAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBuyerAgentsPageResult:
        "Open the Buyer agents Page: the agents a person claimed into this account, each with its client, claim date and active or revoked state, and Revoke for an administrator. The Page loads itself, so do not repeat the list. search(kind: \"buyer_agent\") reads the same list; save_buyer_agent revokes."
        return cast("models.OpenBuyerAgentsPageResult", self._request("open_buyer_agents_page", input, account_id=account_id, timeout=timeout))

    def open_buyer_agents_page_with_response(self, input: models.OpenBuyerAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBuyerAgentsPageResult]:
        "Open the Buyer agents Page: the agents a person claimed into this account, each with its client, claim date and active or revoked state, and Revoke for an administrator. The Page loads itself, so do not repeat the list. search(kind: \"buyer_agent\") reads the same list; save_buyer_agent revokes. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBuyerAgentsPageResult], self._request_with_response("open_buyer_agents_page", input, account_id=account_id, timeout=timeout))

    def open_buyer_rfp_page(self, input: models.OpenBuyerRfpPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBuyerRfpPageResult:
        "Open an RFP as a page. Open it after opening, closing or reading an RFP for a person. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenBuyerRfpPageResult", self._request("open_buyer_rfp_page", input, account_id=account_id, timeout=timeout))

    def open_buyer_rfp_page_with_response(self, input: models.OpenBuyerRfpPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBuyerRfpPageResult]:
        "Open an RFP as a page. Open it after opening, closing or reading an RFP for a person. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBuyerRfpPageResult], self._request_with_response("open_buyer_rfp_page", input, account_id=account_id, timeout=timeout))

    def open_campaign_receipt(self, input: models.OpenCampaignReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCampaignReceiptResult:
        "Open Review & go live for one draft campaign: budget, flight, staged media buys and their budget split, why each buy is not live yet, and the readiness blockers. Use when a buyer asks if a draft is ready to launch. Refuses non-draft campaigns; launching stays a separate confirmed save_campaign."
        return cast("models.OpenCampaignReceiptResult", self._request("open_campaign_receipt", input, account_id=account_id, timeout=timeout))

    def open_campaign_receipt_with_response(self, input: models.OpenCampaignReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCampaignReceiptResult]:
        "Open Review & go live for one draft campaign: budget, flight, staged media buys and their budget split, why each buy is not live yet, and the readiness blockers. Use when a buyer asks if a draft is ready to launch. Refuses non-draft campaigns; launching stays a separate confirmed save_campaign. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCampaignReceiptResult], self._request_with_response("open_campaign_receipt", input, account_id=account_id, timeout=timeout))

    def open_campaigns_page(self, input: models.OpenCampaignsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCampaignsPageResult:
        "Open the Campaigns Page: campaigns with status, flight, and budget; open one for its media buys and creatives. The Page self-fetches; do not list campaigns in prose. To set up an advertiser, use open_advertisers_page intent: \"add\" instead. A draft's go-live review is open_campaign_receipt."
        return cast("models.OpenCampaignsPageResult", self._request("open_campaigns_page", input, account_id=account_id, timeout=timeout))

    def open_campaigns_page_with_response(self, input: models.OpenCampaignsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCampaignsPageResult]:
        "Open the Campaigns Page: campaigns with status, flight, and budget; open one for its media buys and creatives. The Page self-fetches; do not list campaigns in prose. To set up an advertiser, use open_advertisers_page intent: \"add\" instead. A draft's go-live review is open_campaign_receipt. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCampaignsPageResult], self._request_with_response("open_campaigns_page", input, account_id=account_id, timeout=timeout))

    def open_canvas_page(self, input: models.OpenCanvasPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCanvasPageResult:
        "Open a Mission's canvas. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenCanvasPageResult", self._request("open_canvas_page", input, account_id=account_id, timeout=timeout))

    def open_canvas_page_with_response(self, input: models.OpenCanvasPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCanvasPageResult]:
        "Open a Mission's canvas. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCanvasPageResult], self._request_with_response("open_canvas_page", input, account_id=account_id, timeout=timeout))

    def open_catalog_file_picker(self, input: models.OpenCatalogFilePickerInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCatalogFilePickerResult:
        "Open the catalog file picker: the buyer picks one file in a connected Drive or SharePoint folder and saves it as a catalog's source. They pick in the Task, so do not ask for connection or file ids. catalogId replaces that catalog's source; omit it for a new catalog."
        return cast("models.OpenCatalogFilePickerResult", self._request("open_catalog_file_picker", input, account_id=account_id, timeout=timeout))

    def open_catalog_file_picker_with_response(self, input: models.OpenCatalogFilePickerInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCatalogFilePickerResult]:
        "Open the catalog file picker: the buyer picks one file in a connected Drive or SharePoint folder and saves it as a catalog's source. They pick in the Task, so do not ask for connection or file ids. catalogId replaces that catalog's source; omit it for a new catalog. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCatalogFilePickerResult], self._request_with_response("open_catalog_file_picker", input, account_id=account_id, timeout=timeout))

    def open_catalogs_page(self, input: models.OpenCatalogsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCatalogsPageResult:
        "Open the Catalogs page for one advertiser: its catalogs with their health, to connect, sync and review. The page loads itself, so do not repeat the list. catalogId opens that catalog. To make a catalog from a connected Drive or SharePoint file, use open_catalog_file_picker."
        return cast("models.OpenCatalogsPageResult", self._request("open_catalogs_page", input, account_id=account_id, timeout=timeout))

    def open_catalogs_page_with_response(self, input: models.OpenCatalogsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCatalogsPageResult]:
        "Open the Catalogs page for one advertiser: its catalogs with their health, to connect, sync and review. The page loads itself, so do not repeat the list. catalogId opens that catalog. To make a catalog from a connected Drive or SharePoint file, use open_catalog_file_picker. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCatalogsPageResult], self._request_with_response("open_catalogs_page", input, account_id=account_id, timeout=timeout))

    def open_creative_engines_page(self, input: models.OpenCreativeEnginesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCreativeEnginesPageResult:
        "Open the buyer Creative Engines Page. Optionally focus an engine, connection, or its secure setup control; the buyer starts setup in the Page, and this does not authorize a provider or start generation."
        return cast("models.OpenCreativeEnginesPageResult", self._request("open_creative_engines_page", input, account_id=account_id, timeout=timeout))

    def open_creative_engines_page_with_response(self, input: models.OpenCreativeEnginesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCreativeEnginesPageResult]:
        "Open the buyer Creative Engines Page. Optionally focus an engine, connection, or its secure setup control; the buyer starts setup in the Page, and this does not authorize a provider or start generation. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCreativeEnginesPageResult], self._request_with_response("open_creative_engines_page", input, account_id=account_id, timeout=timeout))

    def open_creative_library(self, input: models.OpenCreativeLibraryInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.OpenCreativeLibraryResult:
        "Open Creative Library. Use search for a plain object answer. The composer lens opens a draft by sessionId, or a creative collection by collectionId; with neither, it returns the choice for the person. save_creative_collection creates one. The composer does not need a Creative Engine."
        return cast("models.OpenCreativeLibraryResult", self._request("open_creative_library", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def open_creative_library_with_response(self, input: models.OpenCreativeLibraryInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.OpenCreativeLibraryResult]:
        "Open Creative Library. Use search for a plain object answer. The composer lens opens a draft by sessionId, or a creative collection by collectionId; with neither, it returns the choice for the person. save_creative_collection creates one. The composer does not need a Creative Engine. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCreativeLibraryResult], self._request_with_response("open_creative_library", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def open_developer_home(self, input: models.OpenDeveloperHomeInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenDeveloperHomeResult:
        "Open My agents for this Agents account. Replaced by open_agents_page, which opens the same page."
        return cast("models.OpenDeveloperHomeResult", self._request("open_developer_home", input, account_id=account_id, timeout=timeout))

    def open_developer_home_with_response(self, input: models.OpenDeveloperHomeInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenDeveloperHomeResult]:
        "Open My agents for this Agents account. Replaced by open_agents_page, which opens the same page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenDeveloperHomeResult], self._request_with_response("open_developer_home", input, account_id=account_id, timeout=timeout))

    def open_domains_page(self, input: models.OpenDomainsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenDomainsPageResult:
        "Open the organization’s Domains Page: the domains it claims, how each was proved, the accounts that use it and whether it is locked. An administrator claims, changes and proves the domain on the Page. Opening it changes nothing."
        return cast("models.OpenDomainsPageResult", self._request("open_domains_page", input, account_id=account_id, timeout=timeout))

    def open_domains_page_with_response(self, input: models.OpenDomainsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenDomainsPageResult]:
        "Open the organization’s Domains Page: the domains it claims, how each was proved, the accounts that use it and whether it is locked. An administrator claims, changes and proves the domain on the Page. Opening it changes nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenDomainsPageResult], self._request_with_response("open_domains_page", input, account_id=account_id, timeout=timeout))

    def open_media_buys_page(self, input: models.OpenMediaBuysPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMediaBuysPageResult:
        "Open the Seller Media Buys Page. Optionally focus one account relationship or seller account mapping (not both) and its buys or creatives; the Page self-fetches."
        return cast("models.OpenMediaBuysPageResult", self._request("open_media_buys_page", input, account_id=account_id, timeout=timeout))

    def open_media_buys_page_with_response(self, input: models.OpenMediaBuysPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMediaBuysPageResult]:
        "Open the Seller Media Buys Page. Optionally focus one account relationship or seller account mapping (not both) and its buys or creatives; the Page self-fetches. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMediaBuysPageResult], self._request_with_response("open_media_buys_page", input, account_id=account_id, timeout=timeout))

    def open_media_partners_page(self, input: models.OpenMediaPartnersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMediaPartnersPageResult:
        "Open the buyer Media Partners Page. Optionally scope to an advertiser or seller; connectionAction \"connect\" opens that media partner at connection setup without mutating until the user confirms."
        return cast("models.OpenMediaPartnersPageResult", self._request("open_media_partners_page", input, account_id=account_id, timeout=timeout))

    def open_media_partners_page_with_response(self, input: models.OpenMediaPartnersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMediaPartnersPageResult]:
        "Open the buyer Media Partners Page. Optionally scope to an advertiser or seller; connectionAction \"connect\" opens that media partner at connection setup without mutating until the user confirms. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMediaPartnersPageResult], self._request_with_response("open_media_partners_page", input, account_id=account_id, timeout=timeout))

    def open_mission_page(self, input: models.OpenMissionPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMissionPageResult:
        "Open a Mission as a page. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenMissionPageResult", self._request("open_mission_page", input, account_id=account_id, timeout=timeout))

    def open_mission_page_with_response(self, input: models.OpenMissionPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMissionPageResult]:
        "Open a Mission as a page. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMissionPageResult], self._request_with_response("open_mission_page", input, account_id=account_id, timeout=timeout))

    def open_page(self, input: models.OpenPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPageResult:
        "Open a compatibility Page. Owners create or attach the Agent in source_diagnostics. External hosts may return text. Credentials and authority changes remain human ceremonies."
        return cast("models.OpenPageResult", self._request("open_page", input, account_id=account_id, timeout=timeout))

    def open_page_with_response(self, input: models.OpenPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPageResult]:
        "Open a compatibility Page. Owners create or attach the Agent in source_diagnostics. External hosts may return text. Credentials and authority changes remain human ceremonies. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPageResult], self._request_with_response("open_page", input, account_id=account_id, timeout=timeout))

    def open_pending_approvals(self, input: models.OpenPendingApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPendingApprovalsResult:
        "Open the pending approvals Page: the requests waiting on this account for an administrator to approve or reject on our site, each linked to its approval page. The Page loads itself, so do not repeat the list. It approves nothing; search(kind: \"approval\") reads the same list."
        return cast("models.OpenPendingApprovalsResult", self._request("open_pending_approvals", input, account_id=account_id, timeout=timeout))

    def open_pending_approvals_with_response(self, input: models.OpenPendingApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPendingApprovalsResult]:
        "Open the pending approvals Page: the requests waiting on this account for an administrator to approve or reject on our site, each linked to its approval page. The Page loads itself, so do not repeat the list. It approves nothing; search(kind: \"approval\") reads the same list. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPendingApprovalsResult], self._request_with_response("open_pending_approvals", input, account_id=account_id, timeout=timeout))

    def open_plan_and_billing(self, input: models.OpenPlanAndBillingInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPlanAndBillingResult:
        "Open the organization's Plan & Billing Page: plan, Terms, payment terms, payment method, payer and payout details, invoices, and requests waiting for an administrator. Use it when the person wants to see or change any of these. To answer one question, read `get` with `kind: \"billing\"` instead."
        return cast("models.OpenPlanAndBillingResult", self._request("open_plan_and_billing", input, account_id=account_id, timeout=timeout))

    def open_plan_and_billing_with_response(self, input: models.OpenPlanAndBillingInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPlanAndBillingResult]:
        "Open the organization's Plan & Billing Page: plan, Terms, payment terms, payment method, payer and payout details, invoices, and requests waiting for an administrator. Use it when the person wants to see or change any of these. To answer one question, read `get` with `kind: \"billing\"` instead. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPlanAndBillingResult], self._request_with_response("open_plan_and_billing", input, account_id=account_id, timeout=timeout))

    def open_project_page(self, input: models.OpenProjectPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenProjectPageResult:
        "Deprecated: open_project_page is the former name of open_mission_page and runs the same operation. Use open_mission_page."
        return cast("models.OpenProjectPageResult", self._request("open_project_page", input, account_id=account_id, timeout=timeout))

    def open_project_page_with_response(self, input: models.OpenProjectPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenProjectPageResult]:
        "Deprecated: open_project_page is the former name of open_mission_page and runs the same operation. Use open_mission_page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenProjectPageResult], self._request_with_response("open_project_page", input, account_id=account_id, timeout=timeout))

    def open_proposal_pass(self, input: models.OpenProposalPassInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenProposalPassResult:
        "Open Proposal Pass on one exact immutable RFP turn. Supply the matching rfpId and turnId from save_rfp or get; the Page loads the private response itself."
        return cast("models.OpenProposalPassResult", self._request("open_proposal_pass", input, account_id=account_id, timeout=timeout))

    def open_proposal_pass_with_response(self, input: models.OpenProposalPassInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenProposalPassResult]:
        "Open Proposal Pass on one exact immutable RFP turn. Supply the matching rfpId and turnId from save_rfp or get; the Page loads the private response itself. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenProposalPassResult], self._request_with_response("open_proposal_pass", input, account_id=account_id, timeout=timeout))

    def open_seller_dashboard(self, input: models.OpenSellerDashboardInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenSellerDashboardResult:
        "Open the Seller Dashboard Page: seller analytics, or the synthetic evaluation view of practice runs while this is an active demo Seller Account. The Page self-fetches."
        return cast("models.OpenSellerDashboardResult", self._request("open_seller_dashboard", input, account_id=account_id, timeout=timeout))

    def open_seller_dashboard_with_response(self, input: models.OpenSellerDashboardInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenSellerDashboardResult]:
        "Open the Seller Dashboard Page: seller analytics, or the synthetic evaluation view of practice runs while this is an active demo Seller Account. The Page self-fetches. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenSellerDashboardResult], self._request_with_response("open_seller_dashboard", input, account_id=account_id, timeout=timeout))

    def open_settings(self, input: models.OpenSettingsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenSettingsResult:
        "Open one of the account’s settings. get_status lists which this account can open. Opening changes nothing."
        return cast("models.OpenSettingsResult", self._request("open_settings", input, account_id=account_id, timeout=timeout))

    def open_settings_with_response(self, input: models.OpenSettingsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenSettingsResult]:
        "Open one of the account’s settings. get_status lists which this account can open. Opening changes nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenSettingsResult], self._request_with_response("open_settings", input, account_id=account_id, timeout=timeout))

    def open_variant_gallery(self, input: models.OpenVariantGalleryInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenVariantGalleryResult:
        "Show a saved Creative Session’s variants (find via search/get kind creative_session). Not for generating new variants."
        return cast("models.OpenVariantGalleryResult", self._request("open_variant_gallery", input, account_id=account_id, timeout=timeout))

    def open_variant_gallery_with_response(self, input: models.OpenVariantGalleryInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenVariantGalleryResult]:
        "Show a saved Creative Session’s variants (find via search/get kind creative_session). Not for generating new variants. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenVariantGalleryResult], self._request_with_response("open_variant_gallery", input, account_id=account_id, timeout=timeout))

    def refine_proposals(self, input: models.RefineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RefineProposalsResult:
        "Record a refinement, revise a proposal, or finalize. A revise asks the seller for a fresh draft from its current catalogue (the old proposal and ask are hints; the old offer may be gone) and needs an idempotencyKey. Only finalize guarantees terms."
        return cast("models.RefineProposalsResult", self._request("refine_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def refine_proposals_with_response(self, input: models.RefineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RefineProposalsResult]:
        "Record a refinement, revise a proposal, or finalize. A revise asks the seller for a fresh draft from its current catalogue (the old proposal and ask are hints; the old offer may be gone) and needs an idempotencyKey. Only finalize guarantees terms. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RefineProposalsResult], self._request_with_response("refine_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def refresh_inventory_source_health(self, input: models.RefreshInventorySourceHealthInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RefreshInventorySourceHealthResult:
        "Rechecks a managed ad-server connection or an external agent with no-spend get_products and catalog refresh. Returns checks, open findings, evidence and readiness; changes no source configuration, creates no media buy. scope picks another probe."
        return cast("models.RefreshInventorySourceHealthResult", self._request("refresh_inventory_source_health", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def refresh_inventory_source_health_with_response(self, input: models.RefreshInventorySourceHealthInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RefreshInventorySourceHealthResult]:
        "Rechecks a managed ad-server connection or an external agent with no-spend get_products and catalog refresh. Returns checks, open findings, evidence and readiness; changes no source configuration, creates no media buy. scope picks another probe. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RefreshInventorySourceHealthResult], self._request_with_response("refresh_inventory_source_health", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_buyer_child_account(self, input: models.RequestBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestBuyerChildAccountResult:
        "Request a Buyer child under the selected Organization. Nothing is created until an Organization administrator approves it on our site; the result is approval_required with a link to show the person. Repeat with the same idempotencyKey and name for the outcome."
        return cast("models.RequestBuyerChildAccountResult", self._request("request_buyer_child_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_buyer_child_account_with_response(self, input: models.RequestBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestBuyerChildAccountResult]:
        "Request a Buyer child under the selected Organization. Nothing is created until an Organization administrator approves it on our site; the result is approval_required with a link to show the person. Repeat with the same idempotencyKey and name for the outcome. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestBuyerChildAccountResult], self._request_with_response("request_buyer_child_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_payment_authority(self, input: models.RequestPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestPaymentAuthorityResult:
        "Ask a billing administrator to approve a card setup; returns approval_required. Repeat with the same idempotencyKey: once approved, it returns a confirmation token for confirm_payment_authority."
        return cast("models.RequestPaymentAuthorityResult", self._request("request_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_payment_authority_with_response(self, input: models.RequestPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestPaymentAuthorityResult]:
        "Ask a billing administrator to approve a card setup; returns approval_required. Repeat with the same idempotencyKey: once approved, it returns a confirmation token for confirm_payment_authority. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestPaymentAuthorityResult], self._request_with_response("request_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_proposals(self, input: models.RequestProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestProposalsResult:
        "Request quotes/products. With a MediaBuy cap, only quotes confirming the exact cap are usable. sellerAccountIds fail closed; campaign-only lists use eligible subset. Broadcast needs confirmBroadcast:true."
        return cast("models.RequestProposalsResult", self._request("request_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_proposals_with_response(self, input: models.RequestProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestProposalsResult]:
        "Request quotes/products. With a MediaBuy cap, only quotes confirming the exact cap are usable. sellerAccountIds fail closed; campaign-only lists use eligible subset. Broadcast needs confirmBroadcast:true. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestProposalsResult], self._request_with_response("request_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_seller_reporting_update(self, input: models.RequestSellerReportingUpdateInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestSellerReportingUpdateResult:
        "Requests a scheduler-run reporting refresh or a bounded replay for one seller media buy. It never polls a provider directly."
        return cast("models.RequestSellerReportingUpdateResult", self._request("request_seller_reporting_update", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def request_seller_reporting_update_with_response(self, input: models.RequestSellerReportingUpdateInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestSellerReportingUpdateResult]:
        "Requests a scheduler-run reporting refresh or a bounded replay for one seller media buy. It never polls a provider directly. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestSellerReportingUpdateResult], self._request_with_response("request_seller_reporting_update", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def review_buyer_child_account(self, input: models.ReviewBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None) -> models.ReviewBuyerChildAccountResult:
        "Review a Buyer child under the selected Organization: name, role, capacity, plan coverage, operator, inherited access and other effects. Read-only; nothing is created. Show the review to the person, then call request_buyer_child_account."
        return cast("models.ReviewBuyerChildAccountResult", self._request("review_buyer_child_account", input, account_id=account_id, timeout=timeout))

    def review_buyer_child_account_with_response(self, input: models.ReviewBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.ReviewBuyerChildAccountResult]:
        "Review a Buyer child under the selected Organization: name, role, capacity, plan coverage, operator, inherited access and other effects. Read-only; nothing is created. Show the review to the person, then call request_buyer_child_account. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.ReviewBuyerChildAccountResult], self._request_with_response("review_buyer_child_account", input, account_id=account_id, timeout=timeout))

    def save_account(self, input: models.SaveAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAccountResult:
        "Create a child Account (omit id), rename, archive or restore it (isArchived): recorded for website approval by an Organization administrator; repeat the idempotencyKey for the outcome. dryRun previews. settings.company, autonomyPaused, pacingBands and mediaPartnerLimit save at once."
        return cast("models.SaveAccountResult", self._request("save_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_account_with_response(self, input: models.SaveAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAccountResult]:
        "Create a child Account (omit id), rename, archive or restore it (isArchived): recorded for website approval by an Organization administrator; repeat the idempotencyKey for the outcome. dryRun previews. settings.company, autonomyPaused, pacingBands and mediaPartnerLimit save at once. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAccountResult], self._request_with_response("save_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser(self, input: models.SaveAdvertiserInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserResult:
        "Save advertiser/mappings. privateNotes: owning Buyer only. Create needs brandCountries+channels ([]=all); needs_input=ask; never recreate for currency. identityContract:confirmed-v1; preview resolveBrand; read advertiser.brandRef. Unknown brand: ask website, brandName; register unverified AAO entry."
        return cast("models.SaveAdvertiserResult", self._request("save_advertiser", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_with_response(self, input: models.SaveAdvertiserInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserResult]:
        "Save advertiser/mappings. privateNotes: owning Buyer only. Create needs brandCountries+channels ([]=all); needs_input=ask; never recreate for currency. identityContract:confirmed-v1; preview resolveBrand; read advertiser.brandRef. Unknown brand: ask website, brandName; register unverified AAO entry. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserResult], self._request_with_response("save_advertiser", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_access(self, input: models.SaveAdvertiserAccessInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserAccessResult:
        "Ask to change an advertiser's client access. Needs approval. Ids: get advertiser_access."
        return cast("models.SaveAdvertiserAccessResult", self._request("save_advertiser_access", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_access_with_response(self, input: models.SaveAdvertiserAccessInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserAccessResult]:
        "Ask to change an advertiser's client access. Needs approval. Ids: get advertiser_access. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserAccessResult], self._request_with_response("save_advertiser_access", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_grant(self, input: models.SaveAdvertiserGrantInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserGrantResult:
        "Invite another Organization to exact advertisers, accept/reject an invitation, or revoke a grant. Limited beta: eligible Organization, entitlement, server-side exposure, and direct human-admin authority are required."
        return cast("models.SaveAdvertiserGrantResult", self._request("save_advertiser_grant", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_grant_with_response(self, input: models.SaveAdvertiserGrantInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserGrantResult]:
        "Invite another Organization to exact advertisers, accept/reject an invitation, or revoke a grant. Limited beta: eligible Organization, entitlement, server-side exposure, and direct human-admin authority are required. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserGrantResult], self._request_with_response("save_advertiser_grant", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_instructions(self, input: models.SaveAdvertiserInstructionsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserInstructionsResult:
        "Seller-only CRM notes for an exact brand × operator pair. Buyers use save_advertiser.privateNotes; see /v3/manage-ads#private-advertiser-notes. Effective discounts, routing, access and trust are read-only."
        return cast("models.SaveAdvertiserInstructionsResult", self._request("save_advertiser_instructions", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_advertiser_instructions_with_response(self, input: models.SaveAdvertiserInstructionsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserInstructionsResult]:
        "Seller-only CRM notes for an exact brand × operator pair. Buyers use save_advertiser.privateNotes; see /v3/manage-ads#private-advertiser-notes. Effective discounts, routing, access and trust are read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserInstructionsResult], self._request_with_response("save_advertiser_instructions", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_agent(self, input: models.SaveAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAgentResult:
        "Register a Sales, Creative, Proposal or buyer Agent, or update an owned Agent: rename, certification buys, archive. To connect from a URL, send agentUrl with dryRun: true, show what was read, then send without dryRun (an owned agentId is never previewed). A connected agent is unverified as theirs."
        return cast("models.SaveAgentResult", self._request("save_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_agent_with_response(self, input: models.SaveAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAgentResult]:
        "Register a Sales, Creative, Proposal or buyer Agent, or update an owned Agent: rename, certification buys, archive. To connect from a URL, send agentUrl with dryRun: true, show what was read, then send without dryRun (an owned agentId is never previewed). A connected agent is unverified as theirs. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAgentResult], self._request_with_response("save_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_agent_record(self, input: models.SaveAgentRecordInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAgentRecordResult:
        "Correct, forget or restore a memory the account’s own agent keeps (search or get with kind agent_record reads them): recordId and expectedRevision with text, content or materialIds, or isArchived. Only that agent saves new memories, except a memory file (recordType file)."
        return cast("models.SaveAgentRecordResult", self._request("save_agent_record", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_agent_record_with_response(self, input: models.SaveAgentRecordInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAgentRecordResult]:
        "Correct, forget or restore a memory the account’s own agent keeps (search or get with kind agent_record reads them): recordId and expectedRevision with text, content or materialIds, or isArchived. Only that agent saves new memories, except a memory file (recordType file). Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAgentRecordResult], self._request_with_response("save_agent_record", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_ask(self, input: models.SaveAskInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAskResult:
        "File or update a typed ask in the Apostra Support workflow; returns askId. kind create files a new ask; kind update sends only id and requester. Supply is buyer inventory. Call immediately with type support when a person explicitly asks for a human; do not diagnose or ask yes/no first."
        return cast("models.SaveAskResult", self._request("save_ask", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_ask_with_response(self, input: models.SaveAskInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAskResult]:
        "File or update a typed ask in the Apostra Support workflow; returns askId. kind create files a new ask; kind update sends only id and requester. Supply is buyer inventory. Call immediately with type support when a person explicitly asks for a human; do not diagnose or ask yes/no first. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAskResult], self._request_with_response("save_ask", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_audience(self, input: models.SaveAudienceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAudienceResult:
        "Sync first-party CRM audiences for a buyer advertiser. Each audiences[] item may add, remove, or delete members. Returns an operationId; use get(kind: audience, advertiserId: \"...\") to read match status after it settles."
        return cast("models.SaveAudienceResult", self._request("save_audience", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_audience_with_response(self, input: models.SaveAudienceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAudienceResult]:
        "Sync first-party CRM audiences for a buyer advertiser. Each audiences[] item may add, remove, or delete members. Returns an operationId; use get(kind: audience, advertiserId: \"...\") to read match status after it settles. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAudienceResult], self._request_with_response("save_audience", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_billing(self, input: models.SaveBillingInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBillingResult:
        "Accept Terms, set seller payment terms, accept a plan, answer its offer, change renewal or payer details, manage media billing, remove a card, pay by invoice, or pay a failed payment now. Plan, payment terms, renewal and payment changes need administrator approval on our site. Cards stay off MCP."
        return cast("models.SaveBillingResult", self._request("save_billing", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_billing_with_response(self, input: models.SaveBillingInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBillingResult]:
        "Accept Terms, set seller payment terms, accept a plan, answer its offer, change renewal or payer details, manage media billing, remove a card, pay by invoice, or pay a failed payment now. Plan, payment terms, renewal and payment changes need administrator approval on our site. Cards stay off MCP. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBillingResult], self._request_with_response("save_billing", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_brand(self, input: models.SaveBrandInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBrandResult:
        "Change a brand's own record, one change per call. authority: host the brand's AdCP brand.json and agent, check its domain, or (not the owner) host a brand.json naming your organization as operator. profile: your organization's brand record. chatAgent: your preview of the brand's chat agent."
        return cast("models.SaveBrandResult", self._request("save_brand", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_brand_with_response(self, input: models.SaveBrandInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBrandResult]:
        "Change a brand's own record, one change per call. authority: host the brand's AdCP brand.json and agent, check its domain, or (not the owner) host a brand.json naming your organization as operator. profile: your organization's brand record. chatAgent: your preview of the brand's chat agent. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBrandResult], self._request_with_response("save_brand", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_brand_source(self, input: models.SaveBrandSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBrandSourceResult:
        "Add or change one brand Library source. A person confirms its permitted uses before it is read."
        return cast("models.SaveBrandSourceResult", self._request("save_brand_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_brand_source_with_response(self, input: models.SaveBrandSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBrandSourceResult]:
        "Add or change one brand Library source. A person confirms its permitted uses before it is read. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBrandSourceResult], self._request_with_response("save_brand_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_business_rules(self, input: models.SaveBusinessRulesInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBusinessRulesResult:
        "Write seller AI Business Rules. Policy writes need an account admin; use policies. Approval auto, longer account terms under auto, or no Creative Policy under creative auto, needs acknowledgeNoHumanReview."
        return cast("models.SaveBusinessRulesResult", self._request("save_business_rules", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_business_rules_with_response(self, input: models.SaveBusinessRulesInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBusinessRulesResult]:
        "Write seller AI Business Rules. Policy writes need an account admin; use policies. Approval auto, longer account terms under auto, or no Creative Policy under creative auto, needs acknowledgeNoHumanReview. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBusinessRulesResult], self._request_with_response("save_business_rules", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_agent(self, input: models.SaveBuyerAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerAgentResult:
        "Deprecated for your own buyer agents; use save_agent in your Agents account. Create a buyer agent, or with id make one change: name, advertiser access, lifecycle state, or credential handoff."
        return cast("models.SaveBuyerAgentResult", self._request("save_buyer_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_agent_with_response(self, input: models.SaveBuyerAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerAgentResult]:
        "Deprecated for your own buyer agents; use save_agent in your Agents account. Create a buyer agent, or with id make one change: name, advertiser access, lifecycle state, or credential handoff. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerAgentResult], self._request_with_response("save_buyer_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_operator(self, input: models.SaveBuyerOperatorInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerOperatorResult:
        "Save buyer commercial identity. Read get_status; use identityContract:confirmed-v1 for preview and confirmation. Guide: /v3/identity-setup."
        return cast("models.SaveBuyerOperatorResult", self._request("save_buyer_operator", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_operator_with_response(self, input: models.SaveBuyerOperatorInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerOperatorResult]:
        "Save buyer commercial identity. Read get_status; use identityContract:confirmed-v1 for preview and confirmation. Guide: /v3/identity-setup. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerOperatorResult], self._request_with_response("save_buyer_operator", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_rfp(self, input: models.SaveBuyerRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerRfpResult:
        "Create a draft RFP (the buyer’s ask: flight, budget range for proposals, channels, geo, targeting, all optional), change a draft by rfpId, or copy one with duplicateFromRfpId. Each new RFP gets its own plan. status open asks eligible sellers: on a draft, or on a create to save and send in one call."
        return cast("models.SaveBuyerRfpResult", self._request("save_buyer_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_buyer_rfp_with_response(self, input: models.SaveBuyerRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerRfpResult]:
        "Create a draft RFP (the buyer’s ask: flight, budget range for proposals, channels, geo, targeting, all optional), change a draft by rfpId, or copy one with duplicateFromRfpId. Each new RFP gets its own plan. status open asks eligible sellers: on a draft, or on a create to save and send in one call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerRfpResult], self._request_with_response("save_buyer_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_campaign(self, input: models.SaveCampaignInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCampaignResult:
        "Create: advertiserId/name; flight/budget optional. Receipts and launch previews show local/UTC times in the applicable IANA timezone. desiredPhase: active previews; confirmLaunch: true launches. Cancellation is irreversible: desiredPhase: canceled cancels the campaign and every live media buy."
        return cast("models.SaveCampaignResult", self._request("save_campaign", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_campaign_with_response(self, input: models.SaveCampaignInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCampaignResult]:
        "Create: advertiserId/name; flight/budget optional. Receipts and launch previews show local/UTC times in the applicable IANA timezone. desiredPhase: active previews; confirmLaunch: true launches. Cancellation is irreversible: desiredPhase: canceled cancels the campaign and every live media buy. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCampaignResult], self._request_with_response("save_campaign", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_catalog(self, input: models.SaveCatalogInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCatalogResult:
        "Create or replace a catalog: type and exactly one of url, non-empty items, or file (in a connected Drive or SharePoint folder) are required. If missing, ask the buyer before calling. Saves reread a url or file. To archive, send isArchived: true with identity only; type and sources are not needed."
        return cast("models.SaveCatalogResult", self._request("save_catalog", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_catalog_with_response(self, input: models.SaveCatalogInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCatalogResult]:
        "Create or replace a catalog: type and exactly one of url, non-empty items, or file (in a connected Drive or SharePoint folder) are required. If missing, ask the buyer before calling. Saves reread a url or file. To archive, send isArchived: true with identity only; type and sources are not needed. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCatalogResult], self._request_with_response("save_catalog", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_collection_list(self, input: models.SaveCollectionListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCollectionListResult:
        "Create, update, archive, or restore an advertiser's content include or exclude list (genres, content ratings). Search/get read saved lists."
        return cast("models.SaveCollectionListResult", self._request("save_collection_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_collection_list_with_response(self, input: models.SaveCollectionListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCollectionListResult]:
        "Create, update, archive, or restore an advertiser's content include or exclude list (genres, content ratings). Search/get read saved lists. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCollectionListResult], self._request_with_response("save_collection_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_comment(self, input: models.SaveCommentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCommentResult:
        "Post a comment on a Mission plan step, when the person asks to. Anyone who can read the Mission can comment; get with include comments reads them. The Prime does not answer comments yet."
        return cast("models.SaveCommentResult", self._request("save_comment", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_comment_with_response(self, input: models.SaveCommentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCommentResult]:
        "Post a comment on a Mission plan step, when the person asks to. Anyone who can read the Mission can comment; get with include comments reads them. The Prime does not answer comments yet. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCommentResult], self._request_with_response("save_comment", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_connection(self, input: models.SaveConnectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveConnectionResult:
        "Manage seller or creative-engine authorization, accounts and advertiser mappings. Seller-only: reporting, selection, billing, policy, activation. sellerAccountIds (up to 100) changes several at once; accountRequestsQueued counts requests that will send, none sent yet."
        return cast("models.SaveConnectionResult", self._request("save_connection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_connection_with_response(self, input: models.SaveConnectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveConnectionResult]:
        "Manage seller or creative-engine authorization, accounts and advertiser mappings. Seller-only: reporting, selection, billing, policy, activation. sellerAccountIds (up to 100) changes several at once; accountRequestsQueued counts requests that will send, none sent yet. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveConnectionResult], self._request_with_response("save_connection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_coverage(self, input: models.SaveCoverageInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCoverageResult:
        "Declare publisher domains and claimed properties. `domains` replaces the set; `add`, `remove`, `declareProperties`, `removeProperties`, `refresh` act on named items. Admin-only `inventoryMappings` save with their property edits, all or none; domain edits and `refresh` apply separately."
        return cast("models.SaveCoverageResult", self._request("save_coverage", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_coverage_with_response(self, input: models.SaveCoverageInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCoverageResult]:
        "Declare publisher domains and claimed properties. `domains` replaces the set; `add`, `remove`, `declareProperties`, `removeProperties`, `refresh` act on named items. Admin-only `inventoryMappings` save with their property edits, all or none; domain edits and `refresh` apply separately. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCoverageResult], self._request_with_response("save_coverage", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative(self, input: models.SaveCreativeInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeResult:
        "Save content you supply: advertiserId/campaignId, name, message, assets (landing_page_url, social, sourceAssetRef/sourceAssets). New media like radio spots: save_creative_session. One format selector: formatKind+formatParams or creativeFormatId+formatOptionRef. libraryRole: Campaign management only."
        return cast("models.SaveCreativeResult", self._request("save_creative", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_with_response(self, input: models.SaveCreativeInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeResult]:
        "Save content you supply: advertiserId/campaignId, name, message, assets (landing_page_url, social, sourceAssetRef/sourceAssets). New media like radio spots: save_creative_session. One format selector: formatKind+formatParams or creativeFormatId+formatOptionRef. libraryRole: Campaign management only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeResult], self._request_with_response("save_creative", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_asset(self, input: models.SaveCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeAssetResult:
        "Record the rights a person states for Library assets as AdCP rights entries, and what each asset is (kind). One statement can cover a declared set (assetIds); anyone pictured is their own asset. A save replaces an asset’s rights and only proposes them; confirm: true asks a person to confirm them."
        return cast("models.SaveCreativeAssetResult", self._request("save_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_asset_with_response(self, input: models.SaveCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeAssetResult]:
        "Record the rights a person states for Library assets as AdCP rights entries, and what each asset is (kind). One statement can cover a declared set (assetIds); anyone pictured is their own asset. A save replaces an asset’s rights and only proposes them; confirm: true asks a person to confirm them. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeAssetResult], self._request_with_response("save_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_collection(self, input: models.SaveCreativeCollectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeCollectionResult:
        "Manage collections. Create with one owner and name: campaignId or advertiserId. Only advertiser mutations of an existing collection need expectedUpdatedAt; campaign writes and creates do not. isArchived archives or restores advertiser collections."
        return cast("models.SaveCreativeCollectionResult", self._request("save_creative_collection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_collection_with_response(self, input: models.SaveCreativeCollectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeCollectionResult]:
        "Manage collections. Create with one owner and name: campaignId or advertiserId. Only advertiser mutations of an existing collection need expectedUpdatedAt; campaign writes and creates do not. isArchived archives or restores advertiser collections. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeCollectionResult], self._request_with_response("save_creative_collection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_session(self, input: models.SaveCreativeSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeSessionResult:
        "Save a Creative Session for image, video, or voice/audio (including radio spots) from a brief: its draft, composer slots (updateDraft), selected output, approval, or finalisation. It never generates; generate_variants does. Library: destination library, or a composer draft with finalizeToLibrary."
        return cast("models.SaveCreativeSessionResult", self._request("save_creative_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_creative_session_with_response(self, input: models.SaveCreativeSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeSessionResult]:
        "Save a Creative Session for image, video, or voice/audio (including radio spots) from a brief: its draft, composer slots (updateDraft), selected output, approval, or finalisation. It never generates; generate_variants does. Library: destination library, or a composer draft with finalizeToLibrary. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeSessionResult], self._request_with_response("save_creative_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_dimension(self, input: models.SaveDimensionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveDimensionResult:
        "Create a dimension, or update an existing dimension by its id. Tags is built in and open. Labels belong only to objects in appliesTo."
        return cast("models.SaveDimensionResult", self._request("save_dimension", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_dimension_with_response(self, input: models.SaveDimensionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveDimensionResult]:
        "Create a dimension, or update an existing dimension by its id. Tags is built in and open. Labels belong only to objects in appliesTo. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveDimensionResult], self._request_with_response("save_dimension", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_directed_campaign_subscription(self, input: models.SaveDirectedCampaignSubscriptionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveDirectedCampaignSubscriptionResult:
        "Import native campaigns from Spotify Ads Manager or other platforms, including future-start campaigns, as read-only mirrors. Confirm ongoing sync first. No provider changes. /v3/import-existing-campaigns."
        return cast("models.SaveDirectedCampaignSubscriptionResult", self._request("save_directed_campaign_subscription", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_directed_campaign_subscription_with_response(self, input: models.SaveDirectedCampaignSubscriptionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveDirectedCampaignSubscriptionResult]:
        "Import native campaigns from Spotify Ads Manager or other platforms, including future-start campaigns, as read-only mirrors. Confirm ongoing sync first. No provider changes. /v3/import-existing-campaigns. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveDirectedCampaignSubscriptionResult], self._request_with_response("save_directed_campaign_subscription", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_event_source(self, input: models.SaveEventSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveEventSourceResult:
        "Create, change, archive, or restore up to 50 advertiser conversion event sources (pixels, server feeds). Each entry is keyed by eventSourceId and succeeds or fails alone. Setup is not proof events flow: check health with get, then use eventSourceId in an optimization goal."
        return cast("models.SaveEventSourceResult", self._request("save_event_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_event_source_with_response(self, input: models.SaveEventSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveEventSourceResult]:
        "Create, change, archive, or restore up to 50 advertiser conversion event sources (pixels, server feeds). Each entry is keyed by eventSourceId and succeeds or fails alone. Setup is not proof events flow: check health with get, then use eventSourceId in an optimization goal. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveEventSourceResult], self._request_with_response("save_event_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_integration(self, input: models.SaveIntegrationInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveIntegrationResult:
        "Set which advertisers an account tool server acts for and what each of its tools may do, or remove it. Narrowing applies at once; widening waits for an administrator to approve it on our site. Adding a server, or changing its address or key, is only on our page."
        return cast("models.SaveIntegrationResult", self._request("save_integration", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_integration_with_response(self, input: models.SaveIntegrationInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveIntegrationResult]:
        "Set which advertisers an account tool server acts for and what each of its tools may do, or remove it. Narrowing applies at once; widening waits for an administrator to approve it on our site. Adding a server, or changing its address or key, is only on our page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveIntegrationResult], self._request_with_response("save_integration", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_inventory_source(self, input: models.SaveInventorySourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveInventorySourceResult:
        "Create or update a seller's inventory source (`id` changes, none adds). Add a sales agent with only `agentId`, never its address, or an ad server with only `adServer`; each opens a form. `id` with `agentId` binds an owned agent; `name` with `feedSource` creates a modular source. No credentials."
        return cast("models.SaveInventorySourceResult", self._request("save_inventory_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_inventory_source_with_response(self, input: models.SaveInventorySourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveInventorySourceResult]:
        "Create or update a seller's inventory source (`id` changes, none adds). Add a sales agent with only `agentId`, never its address, or an ad server with only `adServer`; each opens a form. `id` with `agentId` binds an owned agent; `name` with `feedSource` creates a modular source. No credentials. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveInventorySourceResult], self._request_with_response("save_inventory_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_lesson(self, input: models.SaveLessonInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveLessonResult:
        "Manage seller lessons in a seller account; send the accountId of that account. propose requires lesson; approve and retire require lessonId; preview requires lessonId and brief. Preserve seller words from a private Session note and ask if kind or scope is unclear."
        return cast("models.SaveLessonResult", self._request("save_lesson", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_lesson_with_response(self, input: models.SaveLessonInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveLessonResult]:
        "Manage seller lessons in a seller account; send the accountId of that account. propose requires lesson; approve and retire require lessonId; preview requires lessonId and brief. Preserve seller words from a private Session note and ask if kind or scope is unclear. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveLessonResult], self._request_with_response("save_lesson", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_library_request(self, input: models.SaveLibraryRequestInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveLibraryRequestResult:
        "Open a Library request or close it with Material."
        return cast("models.SaveLibraryRequestResult", self._request("save_library_request", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_library_request_with_response(self, input: models.SaveLibraryRequestInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveLibraryRequestResult]:
        "Open a Library request or close it with Material. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveLibraryRequestResult], self._request_with_response("save_library_request", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_material(self, input: models.SaveMaterialInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMaterialResult:
        "Save Library docs. Discard is permanent: ask the user to confirm and wait for a separate yes before calling. For many, confirm once and call per Draft. Seller: preview, delete, undo or include imported documents. Delete purges it after 30 days. https://docs.apostra.com/v3/delete-from-apostra"
        return cast("models.SaveMaterialResult", self._request("save_material", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_material_with_response(self, input: models.SaveMaterialInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMaterialResult]:
        "Save Library docs. Discard is permanent: ask the user to confirm and wait for a separate yes before calling. For many, confirm once and call per Draft. Seller: preview, delete, undo or include imported documents. Delete purges it after 30 days. https://docs.apostra.com/v3/delete-from-apostra Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMaterialResult], self._request_with_response("save_material", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_media_buy(self, input: models.SaveMediaBuyInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMediaBuyResult:
        "Create DRAFT buy; no spend until confirmed. seller_optimized=declared shared budget; fixed=per-package; ask if unclear. Shared: omit product budgets. Pause/resume: mediaBuyId + isPaused. Proposal: flight + total budget; omit products. channelGroupId: required if grouped; invalid ungrouped/updates."
        return cast("models.SaveMediaBuyResult", self._request("save_media_buy", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_media_buy_with_response(self, input: models.SaveMediaBuyInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMediaBuyResult]:
        "Create DRAFT buy; no spend until confirmed. seller_optimized=declared shared budget; fixed=per-package; ask if unclear. Shared: omit product budgets. Pause/resume: mediaBuyId + isPaused. Proposal: flight + total budget; omit products. channelGroupId: required if grouped; invalid ungrouped/updates. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMediaBuyResult], self._request_with_response("save_media_buy", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_media_kit(self, input: models.SaveMediaKitInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMediaKitResult:
        "Deprecated compatibility tool (\"listing\" is the modern term). It writes only the legacy businessProfile and does not update the canonical buyer-visible listing. New clients must read with `get({ kind: \"seller\", include: [\"listing\"] })` and write with `save_seller`."
        return cast("models.SaveMediaKitResult", self._request("save_media_kit", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_media_kit_with_response(self, input: models.SaveMediaKitInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMediaKitResult]:
        "Deprecated compatibility tool (\"listing\" is the modern term). It writes only the legacy businessProfile and does not update the canonical buyer-visible listing. New clients must read with `get({ kind: \"seller\", include: [\"listing\"] })` and write with `save_seller`. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMediaKitResult], self._request_with_response("save_media_kit", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_mission(self, input: models.SaveMissionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMissionResult:
        "Create a campaign management account Mission (omit id), sending any bounds and planSteps in that one call; or with id one change: details, attach/detach, parentMissionId, bounds, autonomyPaused (stop), isArchived, follow, canvas, canvasDraft. Wider bounds return approval_required."
        return cast("models.SaveMissionResult", self._request("save_mission", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_mission_with_response(self, input: models.SaveMissionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMissionResult]:
        "Create a campaign management account Mission (omit id), sending any bounds and planSteps in that one call; or with id one change: details, attach/detach, parentMissionId, bounds, autonomyPaused (stop), isArchived, follow, canvas, canvasDraft. Wider bounds return approval_required. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMissionResult], self._request_with_response("save_mission", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_notification_config(self, input: models.SaveNotificationConfigInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveNotificationConfigResult:
        "Turn a notice on or off for yourself (notificationPreference), or create or update a notification subscription. Omit subscriptionId to create; managed subscriptions permit only mutable fields. Use save_integration for credentials when needed. removePushDeviceId removes one of your own push devices."
        return cast("models.SaveNotificationConfigResult", self._request("save_notification_config", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_notification_config_with_response(self, input: models.SaveNotificationConfigInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveNotificationConfigResult]:
        "Turn a notice on or off for yourself (notificationPreference), or create or update a notification subscription. Omit subscriptionId to create; managed subscriptions permit only mutable fields. Use save_integration for credentials when needed. removePushDeviceId removes one of your own push devices. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveNotificationConfigResult], self._request_with_response("save_notification_config", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_playbook(self, input: models.SavePlaybookInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePlaybookResult:
        "Write selling guidance. `active` turns Playbook prose and its optional seller note into proposed Lessons; the active Playbook is unchanged. `pricing` replaces facts. `discounts` sets or removes brand/operator rules. `limits` sets what your proposal agent may offer. Halves never roll back each other."
        return cast("models.SavePlaybookResult", self._request("save_playbook", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_playbook_with_response(self, input: models.SavePlaybookInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePlaybookResult]:
        "Write selling guidance. `active` turns Playbook prose and its optional seller note into proposed Lessons; the active Playbook is unchanged. `pricing` replaces facts. `discounts` sets or removes brand/operator rules. `limits` sets what your proposal agent may offer. Halves never roll back each other. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePlaybookResult], self._request_with_response("save_playbook", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_prime_function(self, input: models.SavePrimeFunctionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePrimeFunctionResult:
        "Propose, pause or resume a Prime function: a workspace .py file revision that runs on a schedule, an event or a webhook, read-only. The account’s own agent proposes, in a turn a person started; Apostra reviews the code (findings on get), then an administrator approves it on our site."
        return cast("models.SavePrimeFunctionResult", self._request("save_prime_function", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_prime_function_with_response(self, input: models.SavePrimeFunctionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePrimeFunctionResult]:
        "Propose, pause or resume a Prime function: a workspace .py file revision that runs on a schedule, an event or a webhook, read-only. The account’s own agent proposes, in a turn a person started; Apostra reviews the code (findings on get), then an administrator approves it on our site. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePrimeFunctionResult], self._request_with_response("save_prime_function", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_project(self, input: models.SaveProjectInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveProjectResult:
        "Deprecated: save_project is the former name of save_mission and runs the same operation. Use save_mission."
        return cast("models.SaveProjectResult", self._request("save_project", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_project_with_response(self, input: models.SaveProjectInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveProjectResult]:
        "Deprecated: save_project is the former name of save_mission and runs the same operation. Use save_mission. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveProjectResult], self._request_with_response("save_project", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_property_list(self, input: models.SavePropertyListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePropertyListResult:
        "Create, update, archive, restore, or AAO-check an advertiser property list. Check uses identifiers without saving. Search/get read saved lists."
        return cast("models.SavePropertyListResult", self._request("save_property_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_property_list_with_response(self, input: models.SavePropertyListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePropertyListResult]:
        "Create, update, archive, restore, or AAO-check an advertiser property list. Check uses identifiers without saving. Search/get read saved lists. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePropertyListResult], self._request_with_response("save_property_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_rfp(self, input: models.SaveRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveRfpResult:
        "Save an RFP: create it from an origin, revise it with a new request, endorse or unendorse its response, or attach an imported response. A turn’s feedback, release, proposal files and outcome use save_rfp_turn."
        return cast("models.SaveRfpResult", self._request("save_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_rfp_with_response(self, input: models.SaveRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveRfpResult]:
        "Save an RFP: create it from an origin, revise it with a new request, endorse or unendorse its response, or attach an imported response. A turn’s feedback, release, proposal files and outcome use save_rfp_turn. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveRfpResult], self._request_with_response("save_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_rfp_turn(self, input: models.SaveRfpTurnInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveRfpTurnResult:
        "Change one RFP turn: release it, request or cancel a proposal file, append feedback, record its outcome, or decline or retry an unanswered request. One of these per call; revise, endorse and attach a response with save_rfp."
        return cast("models.SaveRfpTurnResult", self._request("save_rfp_turn", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_rfp_turn_with_response(self, input: models.SaveRfpTurnInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveRfpTurnResult]:
        "Change one RFP turn: release it, request or cancel a proposal file, append feedback, record its outcome, or decline or retry an unanswered request. One of these per call; revise, endorse and attach a response with save_rfp. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveRfpTurnResult], self._request_with_response("save_rfp_turn", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_seller(self, input: models.SaveSellerInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSellerResult:
        "Save Seller identity, capabilities, buyer-visible listing (mediaKit is a deprecated alias), one Distribution change, an admission, the intake hold, demo, or use-case stances. Send useCases in its own save_seller call. Apostra eligibility and Market Maker entitlements are read-only here."
        return cast("models.SaveSellerResult", self._request("save_seller", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_seller_with_response(self, input: models.SaveSellerInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSellerResult]:
        "Save Seller identity, capabilities, buyer-visible listing (mediaKit is a deprecated alias), one Distribution change, an admission, the intake hold, demo, or use-case stances. Send useCases in its own save_seller call. Apostra eligibility and Market Maker entitlements are read-only here. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSellerResult], self._request_with_response("save_seller", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_session(self, input: models.SaveSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSessionResult:
        "Buyer Session: change participants, or steer a run as the signed-in person: run (runId, message or stop), clientRequestId. Staff: report your own harness run to a Mission (report, clientRequestId). Seller Session: private note (action record_note, note, clientRequestId). Never messages a customer."
        return cast("models.SaveSessionResult", self._request("save_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_session_with_response(self, input: models.SaveSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSessionResult]:
        "Buyer Session: change participants, or steer a run as the signed-in person: run (runId, message or stop), clientRequestId. Staff: report your own harness run to a Mission (report, clientRequestId). Seller Session: private note (action record_note, note, clientRequestId). Never messages a customer. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSessionResult], self._request_with_response("save_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_signal(self, input: models.SaveSignalInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSignalResult:
        "Create, replace, or archive a signal. draft.kind is managed (with sourceId) or catalog (without); managed writes need a complete draft; read before updates. dryRun checks a new managed draft and saves nothing."
        return cast("models.SaveSignalResult", self._request("save_signal", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_signal_with_response(self, input: models.SaveSignalInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSignalResult]:
        "Create, replace, or archive a signal. draft.kind is managed (with sourceId) or catalog (without); managed writes need a complete draft; read before updates. dryRun checks a new managed draft and saves nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSignalResult], self._request_with_response("save_signal", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_wholesale_product(self, input: models.SaveWholesaleProductInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWholesaleProductResult:
        "Create, change, or delete a product buyers can buy. Create: omit `id`; send an AdCP `product` and `execution`. Change: pass `id` and only the fields to change. `active` = buyable, `archived` = off the market and reversible, `delete` is not."
        return cast("models.SaveWholesaleProductResult", self._request("save_wholesale_product", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_wholesale_product_with_response(self, input: models.SaveWholesaleProductInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWholesaleProductResult]:
        "Create, change, or delete a product buyers can buy. Create: omit `id`; send an AdCP `product` and `execution`. Change: pass `id` and only the fields to change. `active` = buyable, `archived` = off the market and reversible, `delete` is not. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWholesaleProductResult], self._request_with_response("save_wholesale_product", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_work_item(self, input: models.SaveWorkItemInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWorkItemResult:
        "Decide a creative or media-buy approval, overrule a spend conflict, complete a follow-up, resolve a failed GAM order, or ask to reassign a review (an administrator approves on our site). Buyer: kind plan_step saves a Mission plan. Repeats preserve evidence."
        return cast("models.SaveWorkItemResult", self._request("save_work_item", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_work_item_with_response(self, input: models.SaveWorkItemInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWorkItemResult]:
        "Decide a creative or media-buy approval, overrule a spend conflict, complete a follow-up, resolve a failed GAM order, or ask to reassign a review (an administrator approves on our site). Buyer: kind plan_step saves a Mission plan. Repeats preserve evidence. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWorkItemResult], self._request_with_response("save_work_item", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_workspace_file(self, input: models.SaveWorkspaceFileInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWorkspaceFileResult:
        "Restore, archive or unarchive a file the account’s agent keeps in a workspace (search or get with kind workspace_file reads them): id and expectedRevision with restoreRevision, or with isArchived. It never takes content."
        return cast("models.SaveWorkspaceFileResult", self._request("save_workspace_file", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def save_workspace_file_with_response(self, input: models.SaveWorkspaceFileInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWorkspaceFileResult]:
        "Restore, archive or unarchive a file the account’s agent keeps in a workspace (search or get with kind workspace_file reads them): id and expectedRevision with restoreRevision, or with isArchived. It never takes content. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWorkspaceFileResult], self._request_with_response("save_workspace_file", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def search(self, input: models.SearchInput, *, account_id: str | None = None, timeout: float | None = None) -> models.SearchResult:
        "Find objects in this account, or answer questions from the docs. Pass kind to list one object type, query to match text, or both. Before a multi-step task, search kind skill for a workflow. Reread a docs hit with its document (and revision, for agreements) before you cite it."
        return cast("models.SearchResult", self._request("search", input, account_id=account_id, timeout=timeout))

    def search_with_response(self, input: models.SearchInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.SearchResult]:
        "Find objects in this account, or answer questions from the docs. Pass kind to list one object type, query to match text, or both. Before a multi-step task, search kind skill for a workflow. Reread a docs hit with its document (and revision, for agreements) before you cite it. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SearchResult], self._request_with_response("search", input, account_id=account_id, timeout=timeout))

    def start_certification_run(self, input: models.StartCertificationRunInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.StartCertificationRunResult:
        "Starts a live certification run now for an agent you own or a source of yours bound to it. It places small test buys through the source, once an hour per source. A refusal names the time the next run is allowed, or why Apostra could not read the agent."
        return cast("models.StartCertificationRunResult", self._request("start_certification_run", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def start_certification_run_with_response(self, input: models.StartCertificationRunInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.StartCertificationRunResult]:
        "Starts a live certification run now for an agent you own or a source of yours bound to it. It places small test buys through the source, once an hour per source. A refusal names the time the next run is allowed, or why Apostra could not read the agent. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.StartCertificationRunResult], self._request_with_response("start_certification_run", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def test_creative_macros(self, input: models.TestCreativeMacrosInput, *, account_id: str | None = None, timeout: float | None = None) -> models.TestCreativeMacrosResult:
        "Dry-runs one tracker URL through exact raw input, canonical AdCP compilation, recipient translation, and deterministic synthetic substitution. Use it before preview or trafficking; unresolved required macros fail closed."
        return cast("models.TestCreativeMacrosResult", self._request("test_creative_macros", input, account_id=account_id, timeout=timeout))

    def test_creative_macros_with_response(self, input: models.TestCreativeMacrosInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.TestCreativeMacrosResult]:
        "Dry-runs one tracker URL through exact raw input, canonical AdCP compilation, recipient translation, and deterministic synthetic substitution. Use it before preview or trafficking; unresolved required macros fail closed. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.TestCreativeMacrosResult], self._request_with_response("test_creative_macros", input, account_id=account_id, timeout=timeout))

    def upload_creative_asset(self, input: models.UploadCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.UploadCreativeAssetResult:
        "Open the embedded upload Task for an advertiser; returns accepted MIME types and byte limits by type. No Task? An MCP agent can call prepare_creative_asset_upload, PUT the bytes, then call finalize_creative_asset_upload. fallback_url is the web page for a person."
        return cast("models.UploadCreativeAssetResult", self._request("upload_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    def upload_creative_asset_with_response(self, input: models.UploadCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.UploadCreativeAssetResult]:
        "Open the embedded upload Task for an advertiser; returns accepted MIME types and byte limits by type. No Task? An MCP agent can call prepare_creative_asset_upload, PUT the bytes, then call finalize_creative_asset_upload. fallback_url is the web page for a person. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.UploadCreativeAssetResult], self._request_with_response("upload_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

class AsyncApostra(AsyncTransport):
    async def confirm_payment_authority(self, input: models.ConfirmPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.ConfirmPaymentAuthorityResult:
        "Issue the hosted card-capture link for the token an approved request_payment_authority returned. Give the link to the cardholder; cards stay off MCP."
        return cast("models.ConfirmPaymentAuthorityResult", await self._request("confirm_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def confirm_payment_authority_with_response(self, input: models.ConfirmPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.ConfirmPaymentAuthorityResult]:
        "Issue the hosted card-capture link for the token an approved request_payment_authority returned. Give the link to the cardholder; cards stay off MCP. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.ConfirmPaymentAuthorityResult], await self._request_with_response("confirm_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def decline_proposals(self, input: models.DeclineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.DeclineProposalsResult:
        "Decline proposals and tell eligible sellers. Returns each local decision and seller answer. Give an AdCP reason and optional detail; never name a competitor or disclose confidential terms. Use unrecognized_terms when signed terms cannot be fully interpreted. Does not close the opportunity."
        return cast("models.DeclineProposalsResult", await self._request("decline_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def decline_proposals_with_response(self, input: models.DeclineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.DeclineProposalsResult]:
        "Decline proposals and tell eligible sellers. Returns each local decision and seller answer. Give an AdCP reason and optional detail; never name a competitor or disclose confidential terms. Use unrecognized_terms when signed terms cannot be fully interpreted. Does not close the opportunity. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.DeclineProposalsResult], await self._request_with_response("decline_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def download_v3_public_document_revision(self, input: models.DownloadV3PublicDocumentRevisionInput, *, account_id: str | None = None, timeout: float | None = None) -> bytes:
        "Download a public immutable document revision"
        return cast("bytes", await self._request("downloadV3PublicDocumentRevision", input, account_id=account_id, timeout=timeout))

    async def download_v3_public_document_revision_with_response(self, input: models.DownloadV3PublicDocumentRevisionInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[bytes]:
        "Download a public immutable document revision Returns the data together with response headers and request ID."
        return cast(ResponseDetails[bytes], await self._request_with_response("downloadV3PublicDocumentRevision", input, account_id=account_id, timeout=timeout))

    async def generate_variants(self, input: models.GenerateVariantsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.GenerateVariantsResult:
        "Generate variants from a saved brief; use Creative Sessions for voice/audio, radio spots, and voiceovers. Send kind, scope, and variantAction; reuse actionKey only on retries. creativeId with instruction starts from a Library creative."
        return cast("models.GenerateVariantsResult", await self._request("generate_variants", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def generate_variants_with_response(self, input: models.GenerateVariantsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.GenerateVariantsResult]:
        "Generate variants from a saved brief; use Creative Sessions for voice/audio, radio spots, and voiceovers. Send kind, scope, and variantAction; reuse actionKey only on retries. creativeId with instruction starts from a Library creative. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GenerateVariantsResult], await self._request_with_response("generate_variants", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def get(self, input: models.GetInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetResult:
        "Read one object by kind and id, or an account singleton without id. Never guess ids. Campaign reads return targetingOverlay to verify before proposals. include adds detail only for kinds that serve it."
        return cast("models.GetResult", await self._request("get", input, account_id=account_id, timeout=timeout))

    async def get_with_response(self, input: models.GetInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetResult]:
        "Read one object by kind and id, or an account singleton without id. Never guess ids. Campaign reads return targetingOverlay to verify before proposals. include adds detail only for kinds that serve it. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetResult], await self._request_with_response("get", input, account_id=account_id, timeout=timeout))

    async def get_v3_public_document_revision_sections(self, input: models.GetV3PublicDocumentRevisionSectionsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetV3PublicDocumentRevisionSectionsResult:
        "Read a bounded public immutable document revision"
        return cast("models.GetV3PublicDocumentRevisionSectionsResult", await self._request("getV3PublicDocumentRevisionSections", input, account_id=account_id, timeout=timeout))

    async def get_v3_public_document_revision_sections_with_response(self, input: models.GetV3PublicDocumentRevisionSectionsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetV3PublicDocumentRevisionSectionsResult]:
        "Read a bounded public immutable document revision Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetV3PublicDocumentRevisionSectionsResult], await self._request_with_response("getV3PublicDocumentRevisionSections", input, account_id=account_id, timeout=timeout))

    async def get_v3_public_mutation_receipt(self, input: models.GetV3PublicMutationReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetV3PublicMutationReceiptResult:
        "Read the state of a V3 HTTP write receipt"
        return cast("models.GetV3PublicMutationReceiptResult", await self._request("getV3PublicMutationReceipt", input, account_id=account_id, timeout=timeout))

    async def get_v3_public_mutation_receipt_with_response(self, input: models.GetV3PublicMutationReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetV3PublicMutationReceiptResult]:
        "Read the state of a V3 HTTP write receipt Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetV3PublicMutationReceiptResult], await self._request_with_response("getV3PublicMutationReceipt", input, account_id=account_id, timeout=timeout))

    async def get_delivery(self, input: models.GetDeliveryInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetDeliveryResult:
        "Query seller delivery, stored or live buyer campaign delivery, or margin facts. live_ad_delivery: one campaign per ad per day. campaign_creative_delivery: stored per-creative daily rows and first delivery date. campaign_delivery: stored rows, totals, paging. Measurement excluded."
        return cast("models.GetDeliveryResult", await self._request("get_delivery", input, account_id=account_id, timeout=timeout))

    async def get_delivery_with_response(self, input: models.GetDeliveryInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetDeliveryResult]:
        "Query seller delivery, stored or live buyer campaign delivery, or margin facts. live_ad_delivery: one campaign per ad per day. campaign_creative_delivery: stored per-creative daily rows and first delivery date. campaign_delivery: stored rows, totals, paging. Measurement excluded. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetDeliveryResult], await self._request_with_response("get_delivery", input, account_id=account_id, timeout=timeout))

    async def get_rfp_performance(self, input: models.GetRfpPerformanceInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetRfpPerformanceResult:
        "Query grouped Seller RFP quality, efficiency, and commercial metrics with metric-specific availability and immutable pages. Defaults to live terminal turns; synthetic purposes are opt-in and excluded from commercial metrics. Use get for individual RFPs or turns."
        return cast("models.GetRfpPerformanceResult", await self._request("get_rfp_performance", input, account_id=account_id, timeout=timeout))

    async def get_rfp_performance_with_response(self, input: models.GetRfpPerformanceInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetRfpPerformanceResult]:
        "Query grouped Seller RFP quality, efficiency, and commercial metrics with metric-specific availability and immutable pages. Defaults to live terminal turns; synthetic purposes are opt-in and excluded from commercial metrics. Use get for individual RFPs or turns. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetRfpPerformanceResult], await self._request_with_response("get_rfp_performance", input, account_id=account_id, timeout=timeout))

    async def get_seller_reporting_receipts(self, input: models.GetSellerReportingReceiptsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.GetSellerReportingReceiptsResult:
        "Show a seller what reporting we received for one buyer media buy, whether each receipt was accepted, and the current computed daily totals. Opens the Media Buy Timeline Glance."
        return cast("models.GetSellerReportingReceiptsResult", await self._request("get_seller_reporting_receipts", input, account_id=account_id, timeout=timeout))

    async def get_seller_reporting_receipts_with_response(self, input: models.GetSellerReportingReceiptsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetSellerReportingReceiptsResult]:
        "Show a seller what reporting we received for one buyer media buy, whether each receipt was accepted, and the current computed daily totals. Opens the Media Buy Timeline Glance. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetSellerReportingReceiptsResult], await self._request_with_response("get_seller_reporting_receipts", input, account_id=account_id, timeout=timeout))

    async def get_status(self, input: models.GetStatusInput = {}, *, account_id: str | None = None, timeout: float | None = None) -> models.GetStatusResult:
        "Current account, state, blockers, exact fixes, accounts to pick from. For seller demand, tells if readiness stops requests before source calls; read before diagnosing source health, empty responses, or demand. An Agents account adds each agent's stage, blocker, next call."
        return cast("models.GetStatusResult", await self._request("get_status", input, account_id=account_id, timeout=timeout))

    async def get_status_with_response(self, input: models.GetStatusInput = {}, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.GetStatusResult]:
        "Current account, state, blockers, exact fixes, accounts to pick from. For seller demand, tells if readiness stops requests before source calls; read before diagnosing source health, empty responses, or demand. An Agents account adds each agent's stage, blocker, next call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.GetStatusResult], await self._request_with_response("get_status", input, account_id=account_id, timeout=timeout))

    async def log_event(self, input: models.LogEventInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.LogEventResult:
        "Send up to 10,000 AdCP conversion events (log_event) to an event source the advertiser registered with save_event_source. Events must also pass the v2 rules: no raw email or phone in user_match, each event_type + event_id once per call. One invalid event refuses the whole call."
        return cast("models.LogEventResult", await self._request("log_event", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def log_event_with_response(self, input: models.LogEventInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.LogEventResult]:
        "Send up to 10,000 AdCP conversion events (log_event) to an event source the advertiser registered with save_event_source. Events must also pass the v2 rules: no raw email or phone in user_match, each event_type + event_id once per call. One invalid event refuses the whole call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.LogEventResult], await self._request_with_response("log_event", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def open_advertisers_page(self, input: models.OpenAdvertisersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAdvertisersPageResult:
        "Open the Advertisers Page: every advertiser with campaign and draft counts and one next action each. Use it for \"show my advertisers\" or \"where do I start\". intent: \"add\" sets one up, prefilled with what was said; advertiserId opens one advertiser's page. For text use search(kind: \"advertiser\")."
        return cast("models.OpenAdvertisersPageResult", await self._request("open_advertisers_page", input, account_id=account_id, timeout=timeout))

    async def open_advertisers_page_with_response(self, input: models.OpenAdvertisersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAdvertisersPageResult]:
        "Open the Advertisers Page: every advertiser with campaign and draft counts and one next action each. Use it for \"show my advertisers\" or \"where do I start\". intent: \"add\" sets one up, prefilled with what was said; advertiserId opens one advertiser's page. For text use search(kind: \"advertiser\"). Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAdvertisersPageResult], await self._request_with_response("open_advertisers_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_activity_page(self, input: models.OpenAgentActivityPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentActivityPageResult:
        "Open one agent’s Activity Page: the calls Apostra made to it, grouped into certification runs, with what was sent, what it returned and the error. Read-only."
        return cast("models.OpenAgentActivityPageResult", await self._request("open_agent_activity_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_activity_page_with_response(self, input: models.OpenAgentActivityPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentActivityPageResult]:
        "Open one agent’s Activity Page: the calls Apostra made to it, grouped into certification runs, with what was sent, what it returned and the error. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentActivityPageResult], await self._request_with_response("open_agent_activity_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_page(self, input: models.OpenAgentPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentPageResult:
        "Open one agent owned by this Agents account."
        return cast("models.OpenAgentPageResult", await self._request("open_agent_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_page_with_response(self, input: models.OpenAgentPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentPageResult]:
        "Open one agent owned by this Agents account. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentPageResult], await self._request_with_response("open_agent_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_sources_page(self, input: models.OpenAgentSourcesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentSourcesPageResult:
        "Open one agent’s Inventory sources Page: the inventory sources it powers and the health of each. Read-only."
        return cast("models.OpenAgentSourcesPageResult", await self._request("open_agent_sources_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_sources_page_with_response(self, input: models.OpenAgentSourcesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentSourcesPageResult]:
        "Open one agent’s Inventory sources Page: the inventory sources it powers and the health of each. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentSourcesPageResult], await self._request_with_response("open_agent_sources_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_test_and_certify_page(self, input: models.OpenAgentTestAndCertifyPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentTestAndCertifyPageResult:
        "Open one agent’s Test & certify Page: its certification runs, newest first, with who started each, when it started and ended, how long it took, and what each use case found. Read-only."
        return cast("models.OpenAgentTestAndCertifyPageResult", await self._request("open_agent_test_and_certify_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_test_and_certify_page_with_response(self, input: models.OpenAgentTestAndCertifyPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentTestAndCertifyPageResult]:
        "Open one agent’s Test & certify Page: its certification runs, newest first, with who started each, when it started and ended, how long it took, and what each use case found. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentTestAndCertifyPageResult], await self._request_with_response("open_agent_test_and_certify_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_webhooks_page(self, input: models.OpenAgentWebhooksPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentWebhooksPageResult:
        "Open one agent’s Webhooks Page: its recent inbound webhook outcomes, each refusal with its reason. Read-only."
        return cast("models.OpenAgentWebhooksPageResult", await self._request("open_agent_webhooks_page", input, account_id=account_id, timeout=timeout))

    async def open_agent_webhooks_page_with_response(self, input: models.OpenAgentWebhooksPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentWebhooksPageResult]:
        "Open one agent’s Webhooks Page: its recent inbound webhook outcomes, each refusal with its reason. Read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentWebhooksPageResult], await self._request_with_response("open_agent_webhooks_page", input, account_id=account_id, timeout=timeout))

    async def open_agents_page(self, input: models.OpenAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenAgentsPageResult:
        "Open My agents for this Agents account: every agent, its status and what to do next."
        return cast("models.OpenAgentsPageResult", await self._request("open_agents_page", input, account_id=account_id, timeout=timeout))

    async def open_agents_page_with_response(self, input: models.OpenAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenAgentsPageResult]:
        "Open My agents for this Agents account: every agent, its status and what to do next. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenAgentsPageResult], await self._request_with_response("open_agents_page", input, account_id=account_id, timeout=timeout))

    async def open_approvals(self, input: models.OpenApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenApprovalsResult:
        "Open the Approvals Page for reviews, assignments, routing, evidence, decisions, and forward recovery. Focus by exact media-buy identity or reviewRef; creativeId works only for one loaded version."
        return cast("models.OpenApprovalsResult", await self._request("open_approvals", input, account_id=account_id, timeout=timeout))

    async def open_approvals_with_response(self, input: models.OpenApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenApprovalsResult]:
        "Open the Approvals Page for reviews, assignments, routing, evidence, decisions, and forward recovery. Focus by exact media-buy identity or reviewRef; creativeId works only for one loaded version. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenApprovalsResult], await self._request_with_response("open_approvals", input, account_id=account_id, timeout=timeout))

    async def open_brand_studio(self, input: models.OpenBrandStudioInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBrandStudioResult:
        "Open Brand Studio for an advertiser, or with brand for your own organization's brand: profile, Library sources, proof it is yours, where it's live and how it's doing. Set up or review a brand, or show a voice you propose (proposal). To answer one question, read get with kind: \"brand\" instead."
        return cast("models.OpenBrandStudioResult", await self._request("open_brand_studio", input, account_id=account_id, timeout=timeout))

    async def open_brand_studio_with_response(self, input: models.OpenBrandStudioInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBrandStudioResult]:
        "Open Brand Studio for an advertiser, or with brand for your own organization's brand: profile, Library sources, proof it is yours, where it's live and how it's doing. Set up or review a brand, or show a voice you propose (proposal). To answer one question, read get with kind: \"brand\" instead. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBrandStudioResult], await self._request_with_response("open_brand_studio", input, account_id=account_id, timeout=timeout))

    async def open_buyer_agents_page(self, input: models.OpenBuyerAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBuyerAgentsPageResult:
        "Open the Buyer agents Page: the agents a person claimed into this account, each with its client, claim date and active or revoked state, and Revoke for an administrator. The Page loads itself, so do not repeat the list. search(kind: \"buyer_agent\") reads the same list; save_buyer_agent revokes."
        return cast("models.OpenBuyerAgentsPageResult", await self._request("open_buyer_agents_page", input, account_id=account_id, timeout=timeout))

    async def open_buyer_agents_page_with_response(self, input: models.OpenBuyerAgentsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBuyerAgentsPageResult]:
        "Open the Buyer agents Page: the agents a person claimed into this account, each with its client, claim date and active or revoked state, and Revoke for an administrator. The Page loads itself, so do not repeat the list. search(kind: \"buyer_agent\") reads the same list; save_buyer_agent revokes. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBuyerAgentsPageResult], await self._request_with_response("open_buyer_agents_page", input, account_id=account_id, timeout=timeout))

    async def open_buyer_rfp_page(self, input: models.OpenBuyerRfpPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenBuyerRfpPageResult:
        "Open an RFP as a page. Open it after opening, closing or reading an RFP for a person. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenBuyerRfpPageResult", await self._request("open_buyer_rfp_page", input, account_id=account_id, timeout=timeout))

    async def open_buyer_rfp_page_with_response(self, input: models.OpenBuyerRfpPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenBuyerRfpPageResult]:
        "Open an RFP as a page. Open it after opening, closing or reading an RFP for a person. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenBuyerRfpPageResult], await self._request_with_response("open_buyer_rfp_page", input, account_id=account_id, timeout=timeout))

    async def open_campaign_receipt(self, input: models.OpenCampaignReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCampaignReceiptResult:
        "Open Review & go live for one draft campaign: budget, flight, staged media buys and their budget split, why each buy is not live yet, and the readiness blockers. Use when a buyer asks if a draft is ready to launch. Refuses non-draft campaigns; launching stays a separate confirmed save_campaign."
        return cast("models.OpenCampaignReceiptResult", await self._request("open_campaign_receipt", input, account_id=account_id, timeout=timeout))

    async def open_campaign_receipt_with_response(self, input: models.OpenCampaignReceiptInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCampaignReceiptResult]:
        "Open Review & go live for one draft campaign: budget, flight, staged media buys and their budget split, why each buy is not live yet, and the readiness blockers. Use when a buyer asks if a draft is ready to launch. Refuses non-draft campaigns; launching stays a separate confirmed save_campaign. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCampaignReceiptResult], await self._request_with_response("open_campaign_receipt", input, account_id=account_id, timeout=timeout))

    async def open_campaigns_page(self, input: models.OpenCampaignsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCampaignsPageResult:
        "Open the Campaigns Page: campaigns with status, flight, and budget; open one for its media buys and creatives. The Page self-fetches; do not list campaigns in prose. To set up an advertiser, use open_advertisers_page intent: \"add\" instead. A draft's go-live review is open_campaign_receipt."
        return cast("models.OpenCampaignsPageResult", await self._request("open_campaigns_page", input, account_id=account_id, timeout=timeout))

    async def open_campaigns_page_with_response(self, input: models.OpenCampaignsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCampaignsPageResult]:
        "Open the Campaigns Page: campaigns with status, flight, and budget; open one for its media buys and creatives. The Page self-fetches; do not list campaigns in prose. To set up an advertiser, use open_advertisers_page intent: \"add\" instead. A draft's go-live review is open_campaign_receipt. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCampaignsPageResult], await self._request_with_response("open_campaigns_page", input, account_id=account_id, timeout=timeout))

    async def open_canvas_page(self, input: models.OpenCanvasPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCanvasPageResult:
        "Open a Mission's canvas. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenCanvasPageResult", await self._request("open_canvas_page", input, account_id=account_id, timeout=timeout))

    async def open_canvas_page_with_response(self, input: models.OpenCanvasPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCanvasPageResult]:
        "Open a Mission's canvas. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCanvasPageResult], await self._request_with_response("open_canvas_page", input, account_id=account_id, timeout=timeout))

    async def open_catalog_file_picker(self, input: models.OpenCatalogFilePickerInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCatalogFilePickerResult:
        "Open the catalog file picker: the buyer picks one file in a connected Drive or SharePoint folder and saves it as a catalog's source. They pick in the Task, so do not ask for connection or file ids. catalogId replaces that catalog's source; omit it for a new catalog."
        return cast("models.OpenCatalogFilePickerResult", await self._request("open_catalog_file_picker", input, account_id=account_id, timeout=timeout))

    async def open_catalog_file_picker_with_response(self, input: models.OpenCatalogFilePickerInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCatalogFilePickerResult]:
        "Open the catalog file picker: the buyer picks one file in a connected Drive or SharePoint folder and saves it as a catalog's source. They pick in the Task, so do not ask for connection or file ids. catalogId replaces that catalog's source; omit it for a new catalog. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCatalogFilePickerResult], await self._request_with_response("open_catalog_file_picker", input, account_id=account_id, timeout=timeout))

    async def open_catalogs_page(self, input: models.OpenCatalogsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCatalogsPageResult:
        "Open the Catalogs page for one advertiser: its catalogs with their health, to connect, sync and review. The page loads itself, so do not repeat the list. catalogId opens that catalog. To make a catalog from a connected Drive or SharePoint file, use open_catalog_file_picker."
        return cast("models.OpenCatalogsPageResult", await self._request("open_catalogs_page", input, account_id=account_id, timeout=timeout))

    async def open_catalogs_page_with_response(self, input: models.OpenCatalogsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCatalogsPageResult]:
        "Open the Catalogs page for one advertiser: its catalogs with their health, to connect, sync and review. The page loads itself, so do not repeat the list. catalogId opens that catalog. To make a catalog from a connected Drive or SharePoint file, use open_catalog_file_picker. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCatalogsPageResult], await self._request_with_response("open_catalogs_page", input, account_id=account_id, timeout=timeout))

    async def open_creative_engines_page(self, input: models.OpenCreativeEnginesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenCreativeEnginesPageResult:
        "Open the buyer Creative Engines Page. Optionally focus an engine, connection, or its secure setup control; the buyer starts setup in the Page, and this does not authorize a provider or start generation."
        return cast("models.OpenCreativeEnginesPageResult", await self._request("open_creative_engines_page", input, account_id=account_id, timeout=timeout))

    async def open_creative_engines_page_with_response(self, input: models.OpenCreativeEnginesPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenCreativeEnginesPageResult]:
        "Open the buyer Creative Engines Page. Optionally focus an engine, connection, or its secure setup control; the buyer starts setup in the Page, and this does not authorize a provider or start generation. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCreativeEnginesPageResult], await self._request_with_response("open_creative_engines_page", input, account_id=account_id, timeout=timeout))

    async def open_creative_library(self, input: models.OpenCreativeLibraryInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.OpenCreativeLibraryResult:
        "Open Creative Library. Use search for a plain object answer. The composer lens opens a draft by sessionId, or a creative collection by collectionId; with neither, it returns the choice for the person. save_creative_collection creates one. The composer does not need a Creative Engine."
        return cast("models.OpenCreativeLibraryResult", await self._request("open_creative_library", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def open_creative_library_with_response(self, input: models.OpenCreativeLibraryInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.OpenCreativeLibraryResult]:
        "Open Creative Library. Use search for a plain object answer. The composer lens opens a draft by sessionId, or a creative collection by collectionId; with neither, it returns the choice for the person. save_creative_collection creates one. The composer does not need a Creative Engine. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenCreativeLibraryResult], await self._request_with_response("open_creative_library", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def open_developer_home(self, input: models.OpenDeveloperHomeInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenDeveloperHomeResult:
        "Open My agents for this Agents account. Replaced by open_agents_page, which opens the same page."
        return cast("models.OpenDeveloperHomeResult", await self._request("open_developer_home", input, account_id=account_id, timeout=timeout))

    async def open_developer_home_with_response(self, input: models.OpenDeveloperHomeInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenDeveloperHomeResult]:
        "Open My agents for this Agents account. Replaced by open_agents_page, which opens the same page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenDeveloperHomeResult], await self._request_with_response("open_developer_home", input, account_id=account_id, timeout=timeout))

    async def open_domains_page(self, input: models.OpenDomainsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenDomainsPageResult:
        "Open the organization’s Domains Page: the domains it claims, how each was proved, the accounts that use it and whether it is locked. An administrator claims, changes and proves the domain on the Page. Opening it changes nothing."
        return cast("models.OpenDomainsPageResult", await self._request("open_domains_page", input, account_id=account_id, timeout=timeout))

    async def open_domains_page_with_response(self, input: models.OpenDomainsPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenDomainsPageResult]:
        "Open the organization’s Domains Page: the domains it claims, how each was proved, the accounts that use it and whether it is locked. An administrator claims, changes and proves the domain on the Page. Opening it changes nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenDomainsPageResult], await self._request_with_response("open_domains_page", input, account_id=account_id, timeout=timeout))

    async def open_media_buys_page(self, input: models.OpenMediaBuysPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMediaBuysPageResult:
        "Open the Seller Media Buys Page. Optionally focus one account relationship or seller account mapping (not both) and its buys or creatives; the Page self-fetches."
        return cast("models.OpenMediaBuysPageResult", await self._request("open_media_buys_page", input, account_id=account_id, timeout=timeout))

    async def open_media_buys_page_with_response(self, input: models.OpenMediaBuysPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMediaBuysPageResult]:
        "Open the Seller Media Buys Page. Optionally focus one account relationship or seller account mapping (not both) and its buys or creatives; the Page self-fetches. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMediaBuysPageResult], await self._request_with_response("open_media_buys_page", input, account_id=account_id, timeout=timeout))

    async def open_media_partners_page(self, input: models.OpenMediaPartnersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMediaPartnersPageResult:
        "Open the buyer Media Partners Page. Optionally scope to an advertiser or seller; connectionAction \"connect\" opens that media partner at connection setup without mutating until the user confirms."
        return cast("models.OpenMediaPartnersPageResult", await self._request("open_media_partners_page", input, account_id=account_id, timeout=timeout))

    async def open_media_partners_page_with_response(self, input: models.OpenMediaPartnersPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMediaPartnersPageResult]:
        "Open the buyer Media Partners Page. Optionally scope to an advertiser or seller; connectionAction \"connect\" opens that media partner at connection setup without mutating until the user confirms. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMediaPartnersPageResult], await self._request_with_response("open_media_partners_page", input, account_id=account_id, timeout=timeout))

    async def open_mission_page(self, input: models.OpenMissionPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenMissionPageResult:
        "Open a Mission as a page. The page loads itself, so do not repeat what it shows."
        return cast("models.OpenMissionPageResult", await self._request("open_mission_page", input, account_id=account_id, timeout=timeout))

    async def open_mission_page_with_response(self, input: models.OpenMissionPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenMissionPageResult]:
        "Open a Mission as a page. The page loads itself, so do not repeat what it shows. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenMissionPageResult], await self._request_with_response("open_mission_page", input, account_id=account_id, timeout=timeout))

    async def open_page(self, input: models.OpenPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPageResult:
        "Open a compatibility Page. Owners create or attach the Agent in source_diagnostics. External hosts may return text. Credentials and authority changes remain human ceremonies."
        return cast("models.OpenPageResult", await self._request("open_page", input, account_id=account_id, timeout=timeout))

    async def open_page_with_response(self, input: models.OpenPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPageResult]:
        "Open a compatibility Page. Owners create or attach the Agent in source_diagnostics. External hosts may return text. Credentials and authority changes remain human ceremonies. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPageResult], await self._request_with_response("open_page", input, account_id=account_id, timeout=timeout))

    async def open_pending_approvals(self, input: models.OpenPendingApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPendingApprovalsResult:
        "Open the pending approvals Page: the requests waiting on this account for an administrator to approve or reject on our site, each linked to its approval page. The Page loads itself, so do not repeat the list. It approves nothing; search(kind: \"approval\") reads the same list."
        return cast("models.OpenPendingApprovalsResult", await self._request("open_pending_approvals", input, account_id=account_id, timeout=timeout))

    async def open_pending_approvals_with_response(self, input: models.OpenPendingApprovalsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPendingApprovalsResult]:
        "Open the pending approvals Page: the requests waiting on this account for an administrator to approve or reject on our site, each linked to its approval page. The Page loads itself, so do not repeat the list. It approves nothing; search(kind: \"approval\") reads the same list. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPendingApprovalsResult], await self._request_with_response("open_pending_approvals", input, account_id=account_id, timeout=timeout))

    async def open_plan_and_billing(self, input: models.OpenPlanAndBillingInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenPlanAndBillingResult:
        "Open the organization's Plan & Billing Page: plan, Terms, payment terms, payment method, payer and payout details, invoices, and requests waiting for an administrator. Use it when the person wants to see or change any of these. To answer one question, read `get` with `kind: \"billing\"` instead."
        return cast("models.OpenPlanAndBillingResult", await self._request("open_plan_and_billing", input, account_id=account_id, timeout=timeout))

    async def open_plan_and_billing_with_response(self, input: models.OpenPlanAndBillingInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenPlanAndBillingResult]:
        "Open the organization's Plan & Billing Page: plan, Terms, payment terms, payment method, payer and payout details, invoices, and requests waiting for an administrator. Use it when the person wants to see or change any of these. To answer one question, read `get` with `kind: \"billing\"` instead. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenPlanAndBillingResult], await self._request_with_response("open_plan_and_billing", input, account_id=account_id, timeout=timeout))

    async def open_project_page(self, input: models.OpenProjectPageInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenProjectPageResult:
        "Deprecated: open_project_page is the former name of open_mission_page and runs the same operation. Use open_mission_page."
        return cast("models.OpenProjectPageResult", await self._request("open_project_page", input, account_id=account_id, timeout=timeout))

    async def open_project_page_with_response(self, input: models.OpenProjectPageInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenProjectPageResult]:
        "Deprecated: open_project_page is the former name of open_mission_page and runs the same operation. Use open_mission_page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenProjectPageResult], await self._request_with_response("open_project_page", input, account_id=account_id, timeout=timeout))

    async def open_proposal_pass(self, input: models.OpenProposalPassInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenProposalPassResult:
        "Open Proposal Pass on one exact immutable RFP turn. Supply the matching rfpId and turnId from save_rfp or get; the Page loads the private response itself."
        return cast("models.OpenProposalPassResult", await self._request("open_proposal_pass", input, account_id=account_id, timeout=timeout))

    async def open_proposal_pass_with_response(self, input: models.OpenProposalPassInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenProposalPassResult]:
        "Open Proposal Pass on one exact immutable RFP turn. Supply the matching rfpId and turnId from save_rfp or get; the Page loads the private response itself. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenProposalPassResult], await self._request_with_response("open_proposal_pass", input, account_id=account_id, timeout=timeout))

    async def open_seller_dashboard(self, input: models.OpenSellerDashboardInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenSellerDashboardResult:
        "Open the Seller Dashboard Page: seller analytics, or the synthetic evaluation view of practice runs while this is an active demo Seller Account. The Page self-fetches."
        return cast("models.OpenSellerDashboardResult", await self._request("open_seller_dashboard", input, account_id=account_id, timeout=timeout))

    async def open_seller_dashboard_with_response(self, input: models.OpenSellerDashboardInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenSellerDashboardResult]:
        "Open the Seller Dashboard Page: seller analytics, or the synthetic evaluation view of practice runs while this is an active demo Seller Account. The Page self-fetches. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenSellerDashboardResult], await self._request_with_response("open_seller_dashboard", input, account_id=account_id, timeout=timeout))

    async def open_settings(self, input: models.OpenSettingsInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenSettingsResult:
        "Open one of the account’s settings. get_status lists which this account can open. Opening changes nothing."
        return cast("models.OpenSettingsResult", await self._request("open_settings", input, account_id=account_id, timeout=timeout))

    async def open_settings_with_response(self, input: models.OpenSettingsInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenSettingsResult]:
        "Open one of the account’s settings. get_status lists which this account can open. Opening changes nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenSettingsResult], await self._request_with_response("open_settings", input, account_id=account_id, timeout=timeout))

    async def open_variant_gallery(self, input: models.OpenVariantGalleryInput, *, account_id: str | None = None, timeout: float | None = None) -> models.OpenVariantGalleryResult:
        "Show a saved Creative Session’s variants (find via search/get kind creative_session). Not for generating new variants."
        return cast("models.OpenVariantGalleryResult", await self._request("open_variant_gallery", input, account_id=account_id, timeout=timeout))

    async def open_variant_gallery_with_response(self, input: models.OpenVariantGalleryInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.OpenVariantGalleryResult]:
        "Show a saved Creative Session’s variants (find via search/get kind creative_session). Not for generating new variants. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.OpenVariantGalleryResult], await self._request_with_response("open_variant_gallery", input, account_id=account_id, timeout=timeout))

    async def refine_proposals(self, input: models.RefineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RefineProposalsResult:
        "Record a refinement, revise a proposal, or finalize. A revise asks the seller for a fresh draft from its current catalogue (the old proposal and ask are hints; the old offer may be gone) and needs an idempotencyKey. Only finalize guarantees terms."
        return cast("models.RefineProposalsResult", await self._request("refine_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def refine_proposals_with_response(self, input: models.RefineProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RefineProposalsResult]:
        "Record a refinement, revise a proposal, or finalize. A revise asks the seller for a fresh draft from its current catalogue (the old proposal and ask are hints; the old offer may be gone) and needs an idempotencyKey. Only finalize guarantees terms. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RefineProposalsResult], await self._request_with_response("refine_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def refresh_inventory_source_health(self, input: models.RefreshInventorySourceHealthInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RefreshInventorySourceHealthResult:
        "Rechecks a managed ad-server connection or an external agent with no-spend get_products and catalog refresh. Returns checks, open findings, evidence and readiness; changes no source configuration, creates no media buy. scope picks another probe."
        return cast("models.RefreshInventorySourceHealthResult", await self._request("refresh_inventory_source_health", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def refresh_inventory_source_health_with_response(self, input: models.RefreshInventorySourceHealthInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RefreshInventorySourceHealthResult]:
        "Rechecks a managed ad-server connection or an external agent with no-spend get_products and catalog refresh. Returns checks, open findings, evidence and readiness; changes no source configuration, creates no media buy. scope picks another probe. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RefreshInventorySourceHealthResult], await self._request_with_response("refresh_inventory_source_health", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_buyer_child_account(self, input: models.RequestBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestBuyerChildAccountResult:
        "Request a Buyer child under the selected Organization. Nothing is created until an Organization administrator approves it on our site; the result is approval_required with a link to show the person. Repeat with the same idempotencyKey and name for the outcome."
        return cast("models.RequestBuyerChildAccountResult", await self._request("request_buyer_child_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_buyer_child_account_with_response(self, input: models.RequestBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestBuyerChildAccountResult]:
        "Request a Buyer child under the selected Organization. Nothing is created until an Organization administrator approves it on our site; the result is approval_required with a link to show the person. Repeat with the same idempotencyKey and name for the outcome. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestBuyerChildAccountResult], await self._request_with_response("request_buyer_child_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_payment_authority(self, input: models.RequestPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestPaymentAuthorityResult:
        "Ask a billing administrator to approve a card setup; returns approval_required. Repeat with the same idempotencyKey: once approved, it returns a confirmation token for confirm_payment_authority."
        return cast("models.RequestPaymentAuthorityResult", await self._request("request_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_payment_authority_with_response(self, input: models.RequestPaymentAuthorityInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestPaymentAuthorityResult]:
        "Ask a billing administrator to approve a card setup; returns approval_required. Repeat with the same idempotencyKey: once approved, it returns a confirmation token for confirm_payment_authority. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestPaymentAuthorityResult], await self._request_with_response("request_payment_authority", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_proposals(self, input: models.RequestProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestProposalsResult:
        "Request quotes/products. With a MediaBuy cap, only quotes confirming the exact cap are usable. sellerAccountIds fail closed; campaign-only lists use eligible subset. Broadcast needs confirmBroadcast:true."
        return cast("models.RequestProposalsResult", await self._request("request_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_proposals_with_response(self, input: models.RequestProposalsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestProposalsResult]:
        "Request quotes/products. With a MediaBuy cap, only quotes confirming the exact cap are usable. sellerAccountIds fail closed; campaign-only lists use eligible subset. Broadcast needs confirmBroadcast:true. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestProposalsResult], await self._request_with_response("request_proposals", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_seller_reporting_update(self, input: models.RequestSellerReportingUpdateInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.RequestSellerReportingUpdateResult:
        "Requests a scheduler-run reporting refresh or a bounded replay for one seller media buy. It never polls a provider directly."
        return cast("models.RequestSellerReportingUpdateResult", await self._request("request_seller_reporting_update", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def request_seller_reporting_update_with_response(self, input: models.RequestSellerReportingUpdateInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.RequestSellerReportingUpdateResult]:
        "Requests a scheduler-run reporting refresh or a bounded replay for one seller media buy. It never polls a provider directly. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.RequestSellerReportingUpdateResult], await self._request_with_response("request_seller_reporting_update", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def review_buyer_child_account(self, input: models.ReviewBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None) -> models.ReviewBuyerChildAccountResult:
        "Review a Buyer child under the selected Organization: name, role, capacity, plan coverage, operator, inherited access and other effects. Read-only; nothing is created. Show the review to the person, then call request_buyer_child_account."
        return cast("models.ReviewBuyerChildAccountResult", await self._request("review_buyer_child_account", input, account_id=account_id, timeout=timeout))

    async def review_buyer_child_account_with_response(self, input: models.ReviewBuyerChildAccountInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.ReviewBuyerChildAccountResult]:
        "Review a Buyer child under the selected Organization: name, role, capacity, plan coverage, operator, inherited access and other effects. Read-only; nothing is created. Show the review to the person, then call request_buyer_child_account. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.ReviewBuyerChildAccountResult], await self._request_with_response("review_buyer_child_account", input, account_id=account_id, timeout=timeout))

    async def save_account(self, input: models.SaveAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAccountResult:
        "Create a child Account (omit id), rename, archive or restore it (isArchived): recorded for website approval by an Organization administrator; repeat the idempotencyKey for the outcome. dryRun previews. settings.company, autonomyPaused, pacingBands and mediaPartnerLimit save at once."
        return cast("models.SaveAccountResult", await self._request("save_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_account_with_response(self, input: models.SaveAccountInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAccountResult]:
        "Create a child Account (omit id), rename, archive or restore it (isArchived): recorded for website approval by an Organization administrator; repeat the idempotencyKey for the outcome. dryRun previews. settings.company, autonomyPaused, pacingBands and mediaPartnerLimit save at once. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAccountResult], await self._request_with_response("save_account", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser(self, input: models.SaveAdvertiserInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserResult:
        "Save advertiser/mappings. privateNotes: owning Buyer only. Create needs brandCountries+channels ([]=all); needs_input=ask; never recreate for currency. identityContract:confirmed-v1; preview resolveBrand; read advertiser.brandRef. Unknown brand: ask website, brandName; register unverified AAO entry."
        return cast("models.SaveAdvertiserResult", await self._request("save_advertiser", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_with_response(self, input: models.SaveAdvertiserInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserResult]:
        "Save advertiser/mappings. privateNotes: owning Buyer only. Create needs brandCountries+channels ([]=all); needs_input=ask; never recreate for currency. identityContract:confirmed-v1; preview resolveBrand; read advertiser.brandRef. Unknown brand: ask website, brandName; register unverified AAO entry. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserResult], await self._request_with_response("save_advertiser", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_access(self, input: models.SaveAdvertiserAccessInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserAccessResult:
        "Ask to change an advertiser's client access. Needs approval. Ids: get advertiser_access."
        return cast("models.SaveAdvertiserAccessResult", await self._request("save_advertiser_access", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_access_with_response(self, input: models.SaveAdvertiserAccessInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserAccessResult]:
        "Ask to change an advertiser's client access. Needs approval. Ids: get advertiser_access. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserAccessResult], await self._request_with_response("save_advertiser_access", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_grant(self, input: models.SaveAdvertiserGrantInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserGrantResult:
        "Invite another Organization to exact advertisers, accept/reject an invitation, or revoke a grant. Limited beta: eligible Organization, entitlement, server-side exposure, and direct human-admin authority are required."
        return cast("models.SaveAdvertiserGrantResult", await self._request("save_advertiser_grant", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_grant_with_response(self, input: models.SaveAdvertiserGrantInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserGrantResult]:
        "Invite another Organization to exact advertisers, accept/reject an invitation, or revoke a grant. Limited beta: eligible Organization, entitlement, server-side exposure, and direct human-admin authority are required. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserGrantResult], await self._request_with_response("save_advertiser_grant", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_instructions(self, input: models.SaveAdvertiserInstructionsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAdvertiserInstructionsResult:
        "Seller-only CRM notes for an exact brand × operator pair. Buyers use save_advertiser.privateNotes; see /v3/manage-ads#private-advertiser-notes. Effective discounts, routing, access and trust are read-only."
        return cast("models.SaveAdvertiserInstructionsResult", await self._request("save_advertiser_instructions", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_advertiser_instructions_with_response(self, input: models.SaveAdvertiserInstructionsInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAdvertiserInstructionsResult]:
        "Seller-only CRM notes for an exact brand × operator pair. Buyers use save_advertiser.privateNotes; see /v3/manage-ads#private-advertiser-notes. Effective discounts, routing, access and trust are read-only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAdvertiserInstructionsResult], await self._request_with_response("save_advertiser_instructions", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_agent(self, input: models.SaveAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAgentResult:
        "Register a Sales, Creative, Proposal or buyer Agent, or update an owned Agent: rename, certification buys, archive. To connect from a URL, send agentUrl with dryRun: true, show what was read, then send without dryRun (an owned agentId is never previewed). A connected agent is unverified as theirs."
        return cast("models.SaveAgentResult", await self._request("save_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_agent_with_response(self, input: models.SaveAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAgentResult]:
        "Register a Sales, Creative, Proposal or buyer Agent, or update an owned Agent: rename, certification buys, archive. To connect from a URL, send agentUrl with dryRun: true, show what was read, then send without dryRun (an owned agentId is never previewed). A connected agent is unverified as theirs. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAgentResult], await self._request_with_response("save_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_agent_record(self, input: models.SaveAgentRecordInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAgentRecordResult:
        "Correct, forget or restore a memory the account’s own agent keeps (search or get with kind agent_record reads them): recordId and expectedRevision with text, content or materialIds, or isArchived. Only that agent saves new memories, except a memory file (recordType file)."
        return cast("models.SaveAgentRecordResult", await self._request("save_agent_record", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_agent_record_with_response(self, input: models.SaveAgentRecordInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAgentRecordResult]:
        "Correct, forget or restore a memory the account’s own agent keeps (search or get with kind agent_record reads them): recordId and expectedRevision with text, content or materialIds, or isArchived. Only that agent saves new memories, except a memory file (recordType file). Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAgentRecordResult], await self._request_with_response("save_agent_record", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_ask(self, input: models.SaveAskInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAskResult:
        "File or update a typed ask in the Apostra Support workflow; returns askId. kind create files a new ask; kind update sends only id and requester. Supply is buyer inventory. Call immediately with type support when a person explicitly asks for a human; do not diagnose or ask yes/no first."
        return cast("models.SaveAskResult", await self._request("save_ask", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_ask_with_response(self, input: models.SaveAskInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAskResult]:
        "File or update a typed ask in the Apostra Support workflow; returns askId. kind create files a new ask; kind update sends only id and requester. Supply is buyer inventory. Call immediately with type support when a person explicitly asks for a human; do not diagnose or ask yes/no first. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAskResult], await self._request_with_response("save_ask", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_audience(self, input: models.SaveAudienceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveAudienceResult:
        "Sync first-party CRM audiences for a buyer advertiser. Each audiences[] item may add, remove, or delete members. Returns an operationId; use get(kind: audience, advertiserId: \"...\") to read match status after it settles."
        return cast("models.SaveAudienceResult", await self._request("save_audience", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_audience_with_response(self, input: models.SaveAudienceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveAudienceResult]:
        "Sync first-party CRM audiences for a buyer advertiser. Each audiences[] item may add, remove, or delete members. Returns an operationId; use get(kind: audience, advertiserId: \"...\") to read match status after it settles. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveAudienceResult], await self._request_with_response("save_audience", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_billing(self, input: models.SaveBillingInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBillingResult:
        "Accept Terms, set seller payment terms, accept a plan, answer its offer, change renewal or payer details, manage media billing, remove a card, pay by invoice, or pay a failed payment now. Plan, payment terms, renewal and payment changes need administrator approval on our site. Cards stay off MCP."
        return cast("models.SaveBillingResult", await self._request("save_billing", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_billing_with_response(self, input: models.SaveBillingInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBillingResult]:
        "Accept Terms, set seller payment terms, accept a plan, answer its offer, change renewal or payer details, manage media billing, remove a card, pay by invoice, or pay a failed payment now. Plan, payment terms, renewal and payment changes need administrator approval on our site. Cards stay off MCP. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBillingResult], await self._request_with_response("save_billing", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_brand(self, input: models.SaveBrandInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBrandResult:
        "Change a brand's own record, one change per call. authority: host the brand's AdCP brand.json and agent, check its domain, or (not the owner) host a brand.json naming your organization as operator. profile: your organization's brand record. chatAgent: your preview of the brand's chat agent."
        return cast("models.SaveBrandResult", await self._request("save_brand", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_brand_with_response(self, input: models.SaveBrandInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBrandResult]:
        "Change a brand's own record, one change per call. authority: host the brand's AdCP brand.json and agent, check its domain, or (not the owner) host a brand.json naming your organization as operator. profile: your organization's brand record. chatAgent: your preview of the brand's chat agent. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBrandResult], await self._request_with_response("save_brand", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_brand_source(self, input: models.SaveBrandSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBrandSourceResult:
        "Add or change one brand Library source. A person confirms its permitted uses before it is read."
        return cast("models.SaveBrandSourceResult", await self._request("save_brand_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_brand_source_with_response(self, input: models.SaveBrandSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBrandSourceResult]:
        "Add or change one brand Library source. A person confirms its permitted uses before it is read. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBrandSourceResult], await self._request_with_response("save_brand_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_business_rules(self, input: models.SaveBusinessRulesInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBusinessRulesResult:
        "Write seller AI Business Rules. Policy writes need an account admin; use policies. Approval auto, longer account terms under auto, or no Creative Policy under creative auto, needs acknowledgeNoHumanReview."
        return cast("models.SaveBusinessRulesResult", await self._request("save_business_rules", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_business_rules_with_response(self, input: models.SaveBusinessRulesInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBusinessRulesResult]:
        "Write seller AI Business Rules. Policy writes need an account admin; use policies. Approval auto, longer account terms under auto, or no Creative Policy under creative auto, needs acknowledgeNoHumanReview. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBusinessRulesResult], await self._request_with_response("save_business_rules", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_agent(self, input: models.SaveBuyerAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerAgentResult:
        "Deprecated for your own buyer agents; use save_agent in your Agents account. Create a buyer agent, or with id make one change: name, advertiser access, lifecycle state, or credential handoff."
        return cast("models.SaveBuyerAgentResult", await self._request("save_buyer_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_agent_with_response(self, input: models.SaveBuyerAgentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerAgentResult]:
        "Deprecated for your own buyer agents; use save_agent in your Agents account. Create a buyer agent, or with id make one change: name, advertiser access, lifecycle state, or credential handoff. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerAgentResult], await self._request_with_response("save_buyer_agent", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_operator(self, input: models.SaveBuyerOperatorInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerOperatorResult:
        "Save buyer commercial identity. Read get_status; use identityContract:confirmed-v1 for preview and confirmation. Guide: /v3/identity-setup."
        return cast("models.SaveBuyerOperatorResult", await self._request("save_buyer_operator", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_operator_with_response(self, input: models.SaveBuyerOperatorInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerOperatorResult]:
        "Save buyer commercial identity. Read get_status; use identityContract:confirmed-v1 for preview and confirmation. Guide: /v3/identity-setup. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerOperatorResult], await self._request_with_response("save_buyer_operator", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_rfp(self, input: models.SaveBuyerRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveBuyerRfpResult:
        "Create a draft RFP (the buyer’s ask: flight, budget range for proposals, channels, geo, targeting, all optional), change a draft by rfpId, or copy one with duplicateFromRfpId. Each new RFP gets its own plan. status open asks eligible sellers: on a draft, or on a create to save and send in one call."
        return cast("models.SaveBuyerRfpResult", await self._request("save_buyer_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_buyer_rfp_with_response(self, input: models.SaveBuyerRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveBuyerRfpResult]:
        "Create a draft RFP (the buyer’s ask: flight, budget range for proposals, channels, geo, targeting, all optional), change a draft by rfpId, or copy one with duplicateFromRfpId. Each new RFP gets its own plan. status open asks eligible sellers: on a draft, or on a create to save and send in one call. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveBuyerRfpResult], await self._request_with_response("save_buyer_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_campaign(self, input: models.SaveCampaignInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCampaignResult:
        "Create: advertiserId/name; flight/budget optional. Receipts and launch previews show local/UTC times in the applicable IANA timezone. desiredPhase: active previews; confirmLaunch: true launches. Cancellation is irreversible: desiredPhase: canceled cancels the campaign and every live media buy."
        return cast("models.SaveCampaignResult", await self._request("save_campaign", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_campaign_with_response(self, input: models.SaveCampaignInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCampaignResult]:
        "Create: advertiserId/name; flight/budget optional. Receipts and launch previews show local/UTC times in the applicable IANA timezone. desiredPhase: active previews; confirmLaunch: true launches. Cancellation is irreversible: desiredPhase: canceled cancels the campaign and every live media buy. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCampaignResult], await self._request_with_response("save_campaign", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_catalog(self, input: models.SaveCatalogInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCatalogResult:
        "Create or replace a catalog: type and exactly one of url, non-empty items, or file (in a connected Drive or SharePoint folder) are required. If missing, ask the buyer before calling. Saves reread a url or file. To archive, send isArchived: true with identity only; type and sources are not needed."
        return cast("models.SaveCatalogResult", await self._request("save_catalog", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_catalog_with_response(self, input: models.SaveCatalogInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCatalogResult]:
        "Create or replace a catalog: type and exactly one of url, non-empty items, or file (in a connected Drive or SharePoint folder) are required. If missing, ask the buyer before calling. Saves reread a url or file. To archive, send isArchived: true with identity only; type and sources are not needed. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCatalogResult], await self._request_with_response("save_catalog", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_collection_list(self, input: models.SaveCollectionListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCollectionListResult:
        "Create, update, archive, or restore an advertiser's content include or exclude list (genres, content ratings). Search/get read saved lists."
        return cast("models.SaveCollectionListResult", await self._request("save_collection_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_collection_list_with_response(self, input: models.SaveCollectionListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCollectionListResult]:
        "Create, update, archive, or restore an advertiser's content include or exclude list (genres, content ratings). Search/get read saved lists. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCollectionListResult], await self._request_with_response("save_collection_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_comment(self, input: models.SaveCommentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCommentResult:
        "Post a comment on a Mission plan step, when the person asks to. Anyone who can read the Mission can comment; get with include comments reads them. The Prime does not answer comments yet."
        return cast("models.SaveCommentResult", await self._request("save_comment", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_comment_with_response(self, input: models.SaveCommentInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCommentResult]:
        "Post a comment on a Mission plan step, when the person asks to. Anyone who can read the Mission can comment; get with include comments reads them. The Prime does not answer comments yet. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCommentResult], await self._request_with_response("save_comment", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_connection(self, input: models.SaveConnectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveConnectionResult:
        "Manage seller or creative-engine authorization, accounts and advertiser mappings. Seller-only: reporting, selection, billing, policy, activation. sellerAccountIds (up to 100) changes several at once; accountRequestsQueued counts requests that will send, none sent yet."
        return cast("models.SaveConnectionResult", await self._request("save_connection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_connection_with_response(self, input: models.SaveConnectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveConnectionResult]:
        "Manage seller or creative-engine authorization, accounts and advertiser mappings. Seller-only: reporting, selection, billing, policy, activation. sellerAccountIds (up to 100) changes several at once; accountRequestsQueued counts requests that will send, none sent yet. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveConnectionResult], await self._request_with_response("save_connection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_coverage(self, input: models.SaveCoverageInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCoverageResult:
        "Declare publisher domains and claimed properties. `domains` replaces the set; `add`, `remove`, `declareProperties`, `removeProperties`, `refresh` act on named items. Admin-only `inventoryMappings` save with their property edits, all or none; domain edits and `refresh` apply separately."
        return cast("models.SaveCoverageResult", await self._request("save_coverage", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_coverage_with_response(self, input: models.SaveCoverageInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCoverageResult]:
        "Declare publisher domains and claimed properties. `domains` replaces the set; `add`, `remove`, `declareProperties`, `removeProperties`, `refresh` act on named items. Admin-only `inventoryMappings` save with their property edits, all or none; domain edits and `refresh` apply separately. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCoverageResult], await self._request_with_response("save_coverage", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative(self, input: models.SaveCreativeInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeResult:
        "Save content you supply: advertiserId/campaignId, name, message, assets (landing_page_url, social, sourceAssetRef/sourceAssets). New media like radio spots: save_creative_session. One format selector: formatKind+formatParams or creativeFormatId+formatOptionRef. libraryRole: Campaign management only."
        return cast("models.SaveCreativeResult", await self._request("save_creative", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_with_response(self, input: models.SaveCreativeInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeResult]:
        "Save content you supply: advertiserId/campaignId, name, message, assets (landing_page_url, social, sourceAssetRef/sourceAssets). New media like radio spots: save_creative_session. One format selector: formatKind+formatParams or creativeFormatId+formatOptionRef. libraryRole: Campaign management only. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeResult], await self._request_with_response("save_creative", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_asset(self, input: models.SaveCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeAssetResult:
        "Record the rights a person states for Library assets as AdCP rights entries, and what each asset is (kind). One statement can cover a declared set (assetIds); anyone pictured is their own asset. A save replaces an asset’s rights and only proposes them; confirm: true asks a person to confirm them."
        return cast("models.SaveCreativeAssetResult", await self._request("save_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_asset_with_response(self, input: models.SaveCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeAssetResult]:
        "Record the rights a person states for Library assets as AdCP rights entries, and what each asset is (kind). One statement can cover a declared set (assetIds); anyone pictured is their own asset. A save replaces an asset’s rights and only proposes them; confirm: true asks a person to confirm them. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeAssetResult], await self._request_with_response("save_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_collection(self, input: models.SaveCreativeCollectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeCollectionResult:
        "Manage collections. Create with one owner and name: campaignId or advertiserId. Only advertiser mutations of an existing collection need expectedUpdatedAt; campaign writes and creates do not. isArchived archives or restores advertiser collections."
        return cast("models.SaveCreativeCollectionResult", await self._request("save_creative_collection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_collection_with_response(self, input: models.SaveCreativeCollectionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeCollectionResult]:
        "Manage collections. Create with one owner and name: campaignId or advertiserId. Only advertiser mutations of an existing collection need expectedUpdatedAt; campaign writes and creates do not. isArchived archives or restores advertiser collections. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeCollectionResult], await self._request_with_response("save_creative_collection", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_session(self, input: models.SaveCreativeSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveCreativeSessionResult:
        "Save a Creative Session for image, video, or voice/audio (including radio spots) from a brief: its draft, composer slots (updateDraft), selected output, approval, or finalisation. It never generates; generate_variants does. Library: destination library, or a composer draft with finalizeToLibrary."
        return cast("models.SaveCreativeSessionResult", await self._request("save_creative_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_creative_session_with_response(self, input: models.SaveCreativeSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveCreativeSessionResult]:
        "Save a Creative Session for image, video, or voice/audio (including radio spots) from a brief: its draft, composer slots (updateDraft), selected output, approval, or finalisation. It never generates; generate_variants does. Library: destination library, or a composer draft with finalizeToLibrary. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveCreativeSessionResult], await self._request_with_response("save_creative_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_dimension(self, input: models.SaveDimensionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveDimensionResult:
        "Create a dimension, or update an existing dimension by its id. Tags is built in and open. Labels belong only to objects in appliesTo."
        return cast("models.SaveDimensionResult", await self._request("save_dimension", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_dimension_with_response(self, input: models.SaveDimensionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveDimensionResult]:
        "Create a dimension, or update an existing dimension by its id. Tags is built in and open. Labels belong only to objects in appliesTo. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveDimensionResult], await self._request_with_response("save_dimension", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_directed_campaign_subscription(self, input: models.SaveDirectedCampaignSubscriptionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveDirectedCampaignSubscriptionResult:
        "Import native campaigns from Spotify Ads Manager or other platforms, including future-start campaigns, as read-only mirrors. Confirm ongoing sync first. No provider changes. /v3/import-existing-campaigns."
        return cast("models.SaveDirectedCampaignSubscriptionResult", await self._request("save_directed_campaign_subscription", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_directed_campaign_subscription_with_response(self, input: models.SaveDirectedCampaignSubscriptionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveDirectedCampaignSubscriptionResult]:
        "Import native campaigns from Spotify Ads Manager or other platforms, including future-start campaigns, as read-only mirrors. Confirm ongoing sync first. No provider changes. /v3/import-existing-campaigns. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveDirectedCampaignSubscriptionResult], await self._request_with_response("save_directed_campaign_subscription", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_event_source(self, input: models.SaveEventSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveEventSourceResult:
        "Create, change, archive, or restore up to 50 advertiser conversion event sources (pixels, server feeds). Each entry is keyed by eventSourceId and succeeds or fails alone. Setup is not proof events flow: check health with get, then use eventSourceId in an optimization goal."
        return cast("models.SaveEventSourceResult", await self._request("save_event_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_event_source_with_response(self, input: models.SaveEventSourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveEventSourceResult]:
        "Create, change, archive, or restore up to 50 advertiser conversion event sources (pixels, server feeds). Each entry is keyed by eventSourceId and succeeds or fails alone. Setup is not proof events flow: check health with get, then use eventSourceId in an optimization goal. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveEventSourceResult], await self._request_with_response("save_event_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_integration(self, input: models.SaveIntegrationInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveIntegrationResult:
        "Set which advertisers an account tool server acts for and what each of its tools may do, or remove it. Narrowing applies at once; widening waits for an administrator to approve it on our site. Adding a server, or changing its address or key, is only on our page."
        return cast("models.SaveIntegrationResult", await self._request("save_integration", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_integration_with_response(self, input: models.SaveIntegrationInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveIntegrationResult]:
        "Set which advertisers an account tool server acts for and what each of its tools may do, or remove it. Narrowing applies at once; widening waits for an administrator to approve it on our site. Adding a server, or changing its address or key, is only on our page. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveIntegrationResult], await self._request_with_response("save_integration", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_inventory_source(self, input: models.SaveInventorySourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveInventorySourceResult:
        "Create or update a seller's inventory source (`id` changes, none adds). Add a sales agent with only `agentId`, never its address, or an ad server with only `adServer`; each opens a form. `id` with `agentId` binds an owned agent; `name` with `feedSource` creates a modular source. No credentials."
        return cast("models.SaveInventorySourceResult", await self._request("save_inventory_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_inventory_source_with_response(self, input: models.SaveInventorySourceInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveInventorySourceResult]:
        "Create or update a seller's inventory source (`id` changes, none adds). Add a sales agent with only `agentId`, never its address, or an ad server with only `adServer`; each opens a form. `id` with `agentId` binds an owned agent; `name` with `feedSource` creates a modular source. No credentials. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveInventorySourceResult], await self._request_with_response("save_inventory_source", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_lesson(self, input: models.SaveLessonInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveLessonResult:
        "Manage seller lessons in a seller account; send the accountId of that account. propose requires lesson; approve and retire require lessonId; preview requires lessonId and brief. Preserve seller words from a private Session note and ask if kind or scope is unclear."
        return cast("models.SaveLessonResult", await self._request("save_lesson", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_lesson_with_response(self, input: models.SaveLessonInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveLessonResult]:
        "Manage seller lessons in a seller account; send the accountId of that account. propose requires lesson; approve and retire require lessonId; preview requires lessonId and brief. Preserve seller words from a private Session note and ask if kind or scope is unclear. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveLessonResult], await self._request_with_response("save_lesson", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_library_request(self, input: models.SaveLibraryRequestInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveLibraryRequestResult:
        "Open a Library request or close it with Material."
        return cast("models.SaveLibraryRequestResult", await self._request("save_library_request", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_library_request_with_response(self, input: models.SaveLibraryRequestInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveLibraryRequestResult]:
        "Open a Library request or close it with Material. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveLibraryRequestResult], await self._request_with_response("save_library_request", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_material(self, input: models.SaveMaterialInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMaterialResult:
        "Save Library docs. Discard is permanent: ask the user to confirm and wait for a separate yes before calling. For many, confirm once and call per Draft. Seller: preview, delete, undo or include imported documents. Delete purges it after 30 days. https://docs.apostra.com/v3/delete-from-apostra"
        return cast("models.SaveMaterialResult", await self._request("save_material", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_material_with_response(self, input: models.SaveMaterialInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMaterialResult]:
        "Save Library docs. Discard is permanent: ask the user to confirm and wait for a separate yes before calling. For many, confirm once and call per Draft. Seller: preview, delete, undo or include imported documents. Delete purges it after 30 days. https://docs.apostra.com/v3/delete-from-apostra Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMaterialResult], await self._request_with_response("save_material", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_media_buy(self, input: models.SaveMediaBuyInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMediaBuyResult:
        "Create DRAFT buy; no spend until confirmed. seller_optimized=declared shared budget; fixed=per-package; ask if unclear. Shared: omit product budgets. Pause/resume: mediaBuyId + isPaused. Proposal: flight + total budget; omit products. channelGroupId: required if grouped; invalid ungrouped/updates."
        return cast("models.SaveMediaBuyResult", await self._request("save_media_buy", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_media_buy_with_response(self, input: models.SaveMediaBuyInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMediaBuyResult]:
        "Create DRAFT buy; no spend until confirmed. seller_optimized=declared shared budget; fixed=per-package; ask if unclear. Shared: omit product budgets. Pause/resume: mediaBuyId + isPaused. Proposal: flight + total budget; omit products. channelGroupId: required if grouped; invalid ungrouped/updates. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMediaBuyResult], await self._request_with_response("save_media_buy", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_media_kit(self, input: models.SaveMediaKitInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMediaKitResult:
        "Deprecated compatibility tool (\"listing\" is the modern term). It writes only the legacy businessProfile and does not update the canonical buyer-visible listing. New clients must read with `get({ kind: \"seller\", include: [\"listing\"] })` and write with `save_seller`."
        return cast("models.SaveMediaKitResult", await self._request("save_media_kit", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_media_kit_with_response(self, input: models.SaveMediaKitInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMediaKitResult]:
        "Deprecated compatibility tool (\"listing\" is the modern term). It writes only the legacy businessProfile and does not update the canonical buyer-visible listing. New clients must read with `get({ kind: \"seller\", include: [\"listing\"] })` and write with `save_seller`. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMediaKitResult], await self._request_with_response("save_media_kit", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_mission(self, input: models.SaveMissionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveMissionResult:
        "Create a campaign management account Mission (omit id), sending any bounds and planSteps in that one call; or with id one change: details, attach/detach, parentMissionId, bounds, autonomyPaused (stop), isArchived, follow, canvas, canvasDraft. Wider bounds return approval_required."
        return cast("models.SaveMissionResult", await self._request("save_mission", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_mission_with_response(self, input: models.SaveMissionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveMissionResult]:
        "Create a campaign management account Mission (omit id), sending any bounds and planSteps in that one call; or with id one change: details, attach/detach, parentMissionId, bounds, autonomyPaused (stop), isArchived, follow, canvas, canvasDraft. Wider bounds return approval_required. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveMissionResult], await self._request_with_response("save_mission", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_notification_config(self, input: models.SaveNotificationConfigInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveNotificationConfigResult:
        "Turn a notice on or off for yourself (notificationPreference), or create or update a notification subscription. Omit subscriptionId to create; managed subscriptions permit only mutable fields. Use save_integration for credentials when needed. removePushDeviceId removes one of your own push devices."
        return cast("models.SaveNotificationConfigResult", await self._request("save_notification_config", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_notification_config_with_response(self, input: models.SaveNotificationConfigInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveNotificationConfigResult]:
        "Turn a notice on or off for yourself (notificationPreference), or create or update a notification subscription. Omit subscriptionId to create; managed subscriptions permit only mutable fields. Use save_integration for credentials when needed. removePushDeviceId removes one of your own push devices. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveNotificationConfigResult], await self._request_with_response("save_notification_config", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_playbook(self, input: models.SavePlaybookInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePlaybookResult:
        "Write selling guidance. `active` turns Playbook prose and its optional seller note into proposed Lessons; the active Playbook is unchanged. `pricing` replaces facts. `discounts` sets or removes brand/operator rules. `limits` sets what your proposal agent may offer. Halves never roll back each other."
        return cast("models.SavePlaybookResult", await self._request("save_playbook", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_playbook_with_response(self, input: models.SavePlaybookInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePlaybookResult]:
        "Write selling guidance. `active` turns Playbook prose and its optional seller note into proposed Lessons; the active Playbook is unchanged. `pricing` replaces facts. `discounts` sets or removes brand/operator rules. `limits` sets what your proposal agent may offer. Halves never roll back each other. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePlaybookResult], await self._request_with_response("save_playbook", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_prime_function(self, input: models.SavePrimeFunctionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePrimeFunctionResult:
        "Propose, pause or resume a Prime function: a workspace .py file revision that runs on a schedule, an event or a webhook, read-only. The account’s own agent proposes, in a turn a person started; Apostra reviews the code (findings on get), then an administrator approves it on our site."
        return cast("models.SavePrimeFunctionResult", await self._request("save_prime_function", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_prime_function_with_response(self, input: models.SavePrimeFunctionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePrimeFunctionResult]:
        "Propose, pause or resume a Prime function: a workspace .py file revision that runs on a schedule, an event or a webhook, read-only. The account’s own agent proposes, in a turn a person started; Apostra reviews the code (findings on get), then an administrator approves it on our site. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePrimeFunctionResult], await self._request_with_response("save_prime_function", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_project(self, input: models.SaveProjectInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveProjectResult:
        "Deprecated: save_project is the former name of save_mission and runs the same operation. Use save_mission."
        return cast("models.SaveProjectResult", await self._request("save_project", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_project_with_response(self, input: models.SaveProjectInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveProjectResult]:
        "Deprecated: save_project is the former name of save_mission and runs the same operation. Use save_mission. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveProjectResult], await self._request_with_response("save_project", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_property_list(self, input: models.SavePropertyListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SavePropertyListResult:
        "Create, update, archive, restore, or AAO-check an advertiser property list. Check uses identifiers without saving. Search/get read saved lists."
        return cast("models.SavePropertyListResult", await self._request("save_property_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_property_list_with_response(self, input: models.SavePropertyListInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SavePropertyListResult]:
        "Create, update, archive, restore, or AAO-check an advertiser property list. Check uses identifiers without saving. Search/get read saved lists. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SavePropertyListResult], await self._request_with_response("save_property_list", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_rfp(self, input: models.SaveRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveRfpResult:
        "Save an RFP: create it from an origin, revise it with a new request, endorse or unendorse its response, or attach an imported response. A turn’s feedback, release, proposal files and outcome use save_rfp_turn."
        return cast("models.SaveRfpResult", await self._request("save_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_rfp_with_response(self, input: models.SaveRfpInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveRfpResult]:
        "Save an RFP: create it from an origin, revise it with a new request, endorse or unendorse its response, or attach an imported response. A turn’s feedback, release, proposal files and outcome use save_rfp_turn. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveRfpResult], await self._request_with_response("save_rfp", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_rfp_turn(self, input: models.SaveRfpTurnInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveRfpTurnResult:
        "Change one RFP turn: release it, request or cancel a proposal file, append feedback, record its outcome, or decline or retry an unanswered request. One of these per call; revise, endorse and attach a response with save_rfp."
        return cast("models.SaveRfpTurnResult", await self._request("save_rfp_turn", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_rfp_turn_with_response(self, input: models.SaveRfpTurnInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveRfpTurnResult]:
        "Change one RFP turn: release it, request or cancel a proposal file, append feedback, record its outcome, or decline or retry an unanswered request. One of these per call; revise, endorse and attach a response with save_rfp. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveRfpTurnResult], await self._request_with_response("save_rfp_turn", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_seller(self, input: models.SaveSellerInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSellerResult:
        "Save Seller identity, capabilities, buyer-visible listing (mediaKit is a deprecated alias), one Distribution change, an admission, the intake hold, demo, or use-case stances. Send useCases in its own save_seller call. Apostra eligibility and Market Maker entitlements are read-only here."
        return cast("models.SaveSellerResult", await self._request("save_seller", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_seller_with_response(self, input: models.SaveSellerInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSellerResult]:
        "Save Seller identity, capabilities, buyer-visible listing (mediaKit is a deprecated alias), one Distribution change, an admission, the intake hold, demo, or use-case stances. Send useCases in its own save_seller call. Apostra eligibility and Market Maker entitlements are read-only here. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSellerResult], await self._request_with_response("save_seller", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_session(self, input: models.SaveSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSessionResult:
        "Buyer Session: change participants, or steer a run as the signed-in person: run (runId, message or stop), clientRequestId. Staff: report your own harness run to a Mission (report, clientRequestId). Seller Session: private note (action record_note, note, clientRequestId). Never messages a customer."
        return cast("models.SaveSessionResult", await self._request("save_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_session_with_response(self, input: models.SaveSessionInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSessionResult]:
        "Buyer Session: change participants, or steer a run as the signed-in person: run (runId, message or stop), clientRequestId. Staff: report your own harness run to a Mission (report, clientRequestId). Seller Session: private note (action record_note, note, clientRequestId). Never messages a customer. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSessionResult], await self._request_with_response("save_session", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_signal(self, input: models.SaveSignalInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveSignalResult:
        "Create, replace, or archive a signal. draft.kind is managed (with sourceId) or catalog (without); managed writes need a complete draft; read before updates. dryRun checks a new managed draft and saves nothing."
        return cast("models.SaveSignalResult", await self._request("save_signal", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_signal_with_response(self, input: models.SaveSignalInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveSignalResult]:
        "Create, replace, or archive a signal. draft.kind is managed (with sourceId) or catalog (without); managed writes need a complete draft; read before updates. dryRun checks a new managed draft and saves nothing. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveSignalResult], await self._request_with_response("save_signal", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_wholesale_product(self, input: models.SaveWholesaleProductInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWholesaleProductResult:
        "Create, change, or delete a product buyers can buy. Create: omit `id`; send an AdCP `product` and `execution`. Change: pass `id` and only the fields to change. `active` = buyable, `archived` = off the market and reversible, `delete` is not."
        return cast("models.SaveWholesaleProductResult", await self._request("save_wholesale_product", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_wholesale_product_with_response(self, input: models.SaveWholesaleProductInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWholesaleProductResult]:
        "Create, change, or delete a product buyers can buy. Create: omit `id`; send an AdCP `product` and `execution`. Change: pass `id` and only the fields to change. `active` = buyable, `archived` = off the market and reversible, `delete` is not. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWholesaleProductResult], await self._request_with_response("save_wholesale_product", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_work_item(self, input: models.SaveWorkItemInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWorkItemResult:
        "Decide a creative or media-buy approval, overrule a spend conflict, complete a follow-up, resolve a failed GAM order, or ask to reassign a review (an administrator approves on our site). Buyer: kind plan_step saves a Mission plan. Repeats preserve evidence."
        return cast("models.SaveWorkItemResult", await self._request("save_work_item", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_work_item_with_response(self, input: models.SaveWorkItemInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWorkItemResult]:
        "Decide a creative or media-buy approval, overrule a spend conflict, complete a follow-up, resolve a failed GAM order, or ask to reassign a review (an administrator approves on our site). Buyer: kind plan_step saves a Mission plan. Repeats preserve evidence. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWorkItemResult], await self._request_with_response("save_work_item", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_workspace_file(self, input: models.SaveWorkspaceFileInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.SaveWorkspaceFileResult:
        "Restore, archive or unarchive a file the account’s agent keeps in a workspace (search or get with kind workspace_file reads them): id and expectedRevision with restoreRevision, or with isArchived. It never takes content."
        return cast("models.SaveWorkspaceFileResult", await self._request("save_workspace_file", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def save_workspace_file_with_response(self, input: models.SaveWorkspaceFileInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.SaveWorkspaceFileResult]:
        "Restore, archive or unarchive a file the account’s agent keeps in a workspace (search or get with kind workspace_file reads them): id and expectedRevision with restoreRevision, or with isArchived. It never takes content. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SaveWorkspaceFileResult], await self._request_with_response("save_workspace_file", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def search(self, input: models.SearchInput, *, account_id: str | None = None, timeout: float | None = None) -> models.SearchResult:
        "Find objects in this account, or answer questions from the docs. Pass kind to list one object type, query to match text, or both. Before a multi-step task, search kind skill for a workflow. Reread a docs hit with its document (and revision, for agreements) before you cite it."
        return cast("models.SearchResult", await self._request("search", input, account_id=account_id, timeout=timeout))

    async def search_with_response(self, input: models.SearchInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.SearchResult]:
        "Find objects in this account, or answer questions from the docs. Pass kind to list one object type, query to match text, or both. Before a multi-step task, search kind skill for a workflow. Reread a docs hit with its document (and revision, for agreements) before you cite it. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.SearchResult], await self._request_with_response("search", input, account_id=account_id, timeout=timeout))

    async def start_certification_run(self, input: models.StartCertificationRunInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.StartCertificationRunResult:
        "Starts a live certification run now for an agent you own or a source of yours bound to it. It places small test buys through the source, once an hour per source. A refusal names the time the next run is allowed, or why Apostra could not read the agent."
        return cast("models.StartCertificationRunResult", await self._request("start_certification_run", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def start_certification_run_with_response(self, input: models.StartCertificationRunInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.StartCertificationRunResult]:
        "Starts a live certification run now for an agent you own or a source of yours bound to it. It places small test buys through the source, once an hour per source. A refusal names the time the next run is allowed, or why Apostra could not read the agent. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.StartCertificationRunResult], await self._request_with_response("start_certification_run", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def test_creative_macros(self, input: models.TestCreativeMacrosInput, *, account_id: str | None = None, timeout: float | None = None) -> models.TestCreativeMacrosResult:
        "Dry-runs one tracker URL through exact raw input, canonical AdCP compilation, recipient translation, and deterministic synthetic substitution. Use it before preview or trafficking; unresolved required macros fail closed."
        return cast("models.TestCreativeMacrosResult", await self._request("test_creative_macros", input, account_id=account_id, timeout=timeout))

    async def test_creative_macros_with_response(self, input: models.TestCreativeMacrosInput, *, account_id: str | None = None, timeout: float | None = None) -> ResponseDetails[models.TestCreativeMacrosResult]:
        "Dry-runs one tracker URL through exact raw input, canonical AdCP compilation, recipient translation, and deterministic synthetic substitution. Use it before preview or trafficking; unresolved required macros fail closed. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.TestCreativeMacrosResult], await self._request_with_response("test_creative_macros", input, account_id=account_id, timeout=timeout))

    async def upload_creative_asset(self, input: models.UploadCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> models.UploadCreativeAssetResult:
        "Open the embedded upload Task for an advertiser; returns accepted MIME types and byte limits by type. No Task? An MCP agent can call prepare_creative_asset_upload, PUT the bytes, then call finalize_creative_asset_upload. fallback_url is the web page for a person."
        return cast("models.UploadCreativeAssetResult", await self._request("upload_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))

    async def upload_creative_asset_with_response(self, input: models.UploadCreativeAssetInput, *, account_id: str | None = None, timeout: float | None = None, idempotency_key: str) -> ResponseDetails[models.UploadCreativeAssetResult]:
        "Open the embedded upload Task for an advertiser; returns accepted MIME types and byte limits by type. No Task? An MCP agent can call prepare_creative_asset_upload, PUT the bytes, then call finalize_creative_asset_upload. fallback_url is the web page for a person. Returns the data together with response headers and request ID."
        return cast(ResponseDetails[models.UploadCreativeAssetResult], await self._request_with_response("upload_creative_asset", input, account_id=account_id, timeout=timeout, idempotency_key=idempotency_key))
