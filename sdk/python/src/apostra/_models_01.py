# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, Required, TypeAlias, TypedDict

class ConfirmPaymentAuthorityInput(TypedDict):
    confirmationToken: str
    '\n    Token returned by request_payment_authority once an administrator approved the setup.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class ConfirmPaymentAuthoritySuccessCaptureLinkIssuedResult(TypedDict):
    method: Literal["capture_link"]
    '\n    How the payment authority is captured. `capture_link` (the only value today): a hosted link for the org\'s human cardholder to open. Future methods (e.g. an agent-held payment token) will be additive values — switch on this field rather than assuming it.\n    '
    url: NotRequired[str]
    '\n    The capture link. Hand this to your organization\'s cardholder — opening it does not require an Apostra session; the link itself is the authorization. Only present when the link is freshly issued, not on status polls.\n    '
    status: Literal["pending", "opened", "verified", "expired"]
    '\n    `pending`: issued, not yet opened. `opened`: the hosted page exchanged the token at least once. `verified`: the card-rail webhook confirmed a payment method for this link. `expired`: the TTL elapsed before verification — terminal, never re-armed.\n    '
    expiresAt: str

class ConfirmPaymentAuthorityResult(TypedDict):
    action: Literal["human_action_required"]
    paymentAuthority: ConfirmPaymentAuthoritySuccessCaptureLinkIssuedResult

class DeclineProposalsInput(TypedDict):
    proposalIds: list[str]
    '\n    Public proposal IDs to decline. At most 25 per call.\n    '
    reason: Literal["price", "inventory_fit", "audience_fit", "creative_unsupported", "measurement_unsupported", "policy", "timing", "budget_changed", "selected_alternative", "unrecognized_terms", "other"]
    '\n    AdCP reason. Use unrecognized_terms when the buyer cannot interpret every part of the signed commercial terms.\n    '
    detail: NotRequired[str]
    '\n    Short, non-identifying explanation, required when reason is other. Do not name a competitor or disclose confidential terms.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class DeclineProposalsResultOutcomesItemSeller(TypedDict):
    status: Literal["declined", "unable", "not_told", "unconfirmed"]
    reason: NotRequired[str]

class DeclineProposalsResultOutcomesItem(TypedDict):
    proposalId: str
    result: Literal["updated", "skipped", "not-found"]
    seller: DeclineProposalsResultOutcomesItemSeller

class DeclineProposalsResult(TypedDict):
    outcomes: list[DeclineProposalsResultOutcomesItem]
    updated: int
    disposition: Literal["declined"]

class DownloadV3PublicDocumentRevisionErrorErrorDetailsCoverageItem(TypedDict):
    source: str
    outcome: Literal["unavailable"]
    reasonCode: str
    retryable: bool

class DownloadV3PublicDocumentRevisionErrorErrorDetails(TypedDict):
    retryable: bool
    correlationId: str
    coverage: list[DownloadV3PublicDocumentRevisionErrorErrorDetailsCoverageItem]

class DownloadV3PublicDocumentRevisionErrorError(TypedDict):
    code: Literal["DOCUMENT_REFERENCE_INVALID", "DOCUMENT_NOT_FOUND", "DOCUMENT_CURSOR_STALE", "DOCUMENT_DEPENDENCY_UNAVAILABLE", "DOCUMENT_INTERNAL_ERROR"]
    message: str
    details: DownloadV3PublicDocumentRevisionErrorErrorDetails

class DownloadV3PublicDocumentRevisionErrorWithDataError(TypedDict):
    data: None
    error: DownloadV3PublicDocumentRevisionErrorError

class DownloadV3PublicDocumentRevisionInput(TypedDict):
    documentId: str
    revisionId: str
    accountId: NotRequired[str]

DownloadV3PublicDocumentRevisionResult: TypeAlias = str

EvidenceUrl: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputAdvertiserId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputScope: TypeAlias = Literal["advertiser"]

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSlotIds: TypeAlias = list[str]

GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputVariantAction: TypeAlias = Literal["copy"]

class GenerateVariantsRequestGenerateVariantsAdvertiserCopyInput(TypedDict):
    kind: Literal["advertiser_copy"]
    scope: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputVariantAction
    advertiserId: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputAdvertiserId
    sessionId: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSessionGeneration
    slotIds: NotRequired[GenerateVariantsRequestGenerateVariantsAdvertiserCopyInputSlotIds]
    '\n    Composer copy slots to explicitly regenerate. Omit to fill only empty copy slots.\n    '
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputAdvertiserId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputScope: TypeAlias = Literal["advertiser"]

GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputVariantAction: TypeAlias = Literal["generate"]

class GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInput(TypedDict):
    kind: Literal["advertiser_creative_variant"]
    scope: GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputVariantAction
    advertiserId: GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputAdvertiserId
    actionKey: GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInputActionKey
    creativeId: str
    '\n    Library creative to make a variant of.\n    '
    instruction: str
    '\n    What to change, such as "a holiday theme, same layout".\n    '
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputAdvertiserId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputFeedback: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputParentVariantId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputScope: TypeAlias = Literal["advertiser"]

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputVariantAction: TypeAlias = Literal["feedback"]

class GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInput(TypedDict):
    kind: Literal["advertiser_feedback"]
    scope: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputVariantAction
    advertiserId: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputAdvertiserId
    sessionId: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputSessionGeneration
    parentVariantId: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputParentVariantId
    feedback: GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInputFeedback
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputAdvertiserId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputScope: TypeAlias = Literal["advertiser"]

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputVariantAction: TypeAlias = Literal["generate"]

class GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInput(TypedDict):
    kind: Literal["advertiser_generate"]
    scope: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputVariantAction
    advertiserId: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputAdvertiserId
    sessionId: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInputSessionGeneration
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsCampaignCopyInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignCopyInputCampaignId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignCopyInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsCampaignCopyInputScope: TypeAlias = Literal["campaign"]

GenerateVariantsRequestGenerateVariantsCampaignCopyInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignCopyInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignCopyInputSlotIds: TypeAlias = list[str]

GenerateVariantsRequestGenerateVariantsCampaignCopyInputVariantAction: TypeAlias = Literal["copy"]

class GenerateVariantsRequestGenerateVariantsCampaignCopyInput(TypedDict):
    kind: Literal["campaign_copy"]
    scope: GenerateVariantsRequestGenerateVariantsCampaignCopyInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsCampaignCopyInputVariantAction
    campaignId: GenerateVariantsRequestGenerateVariantsCampaignCopyInputCampaignId
    sessionId: GenerateVariantsRequestGenerateVariantsCampaignCopyInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsCampaignCopyInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsCampaignCopyInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsCampaignCopyInputSessionGeneration
    slotIds: NotRequired[GenerateVariantsRequestGenerateVariantsCampaignCopyInputSlotIds]
    '\n    Composer copy slots to explicitly regenerate. Omit to fill only empty copy slots.\n    '
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputCampaignId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputFeedback: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputParentVariantId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputScope: TypeAlias = Literal["campaign"]

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputVariantAction: TypeAlias = Literal["feedback"]

class GenerateVariantsRequestGenerateVariantsCampaignFeedbackInput(TypedDict):
    kind: Literal["campaign_feedback"]
    scope: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputVariantAction
    campaignId: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputCampaignId
    sessionId: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputSessionGeneration
    parentVariantId: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputParentVariantId
    feedback: GenerateVariantsRequestGenerateVariantsCampaignFeedbackInputFeedback
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputActionKey: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputCampaignId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputExpectedRevision: TypeAlias = int

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputScope: TypeAlias = Literal["campaign"]

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputSessionGeneration: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputSessionId: TypeAlias = str

GenerateVariantsRequestGenerateVariantsCampaignGenerateInputVariantAction: TypeAlias = Literal["generate"]

class GenerateVariantsRequestGenerateVariantsCampaignGenerateInput(TypedDict):
    kind: Literal["campaign_generate"]
    scope: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputScope
    variantAction: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputVariantAction
    campaignId: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputCampaignId
    sessionId: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputSessionId
    actionKey: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputActionKey
    expectedRevision: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputExpectedRevision
    sessionGeneration: GenerateVariantsRequestGenerateVariantsCampaignGenerateInputSessionGeneration
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]

GenerateVariantsInput: TypeAlias = "GenerateVariantsRequestGenerateVariantsCampaignGenerateInput | GenerateVariantsRequestGenerateVariantsAdvertiserGenerateInput | GenerateVariantsRequestGenerateVariantsAdvertiserCreativeVariantInput | GenerateVariantsRequestGenerateVariantsCampaignFeedbackInput | GenerateVariantsRequestGenerateVariantsAdvertiserFeedbackInput | GenerateVariantsRequestGenerateVariantsCampaignCopyInput | GenerateVariantsRequestGenerateVariantsAdvertiserCopyInput"

class GenerateVariantsResultCollectionValue(TypedDict):
    id: str
    name: str

class GenerateVariantsResultCompletedVariantsItemAsset(TypedDict):
    url: str
    width: NotRequired[float]
    height: NotRequired[float]
    mimeType: str

class GenerateVariantsResultCompletedVariantsItemPreview(TypedDict):
    type: str
    url: str

class GenerateVariantsResultCompletedVariantsItem(TypedDict):
    variantId: str
    asset: GenerateVariantsResultCompletedVariantsItemAsset
    preview: GenerateVariantsResultCompletedVariantsItemPreview

class GenerateVariantsResultLeavesItem(TypedDict):
    leafId: str
    status: Literal["pending", "dispatching", "submitted", "completed", "uncertain", "not_dispatched"]
    taskId: NotRequired[str]
    variantIds: NotRequired[list[str]]
    failureReason: NotRequired[Literal["creative_pre_provider_invalid_format", "creative_pre_provider_invalid_request", "creative_engine_reconnect_required", "creative_compliance_unsatisfied", "creative_generation_batch_stopped", "generated_audio_too_short", "generated_audio_undecodable", "provider_error"] | str]

class GenerateVariantsResultPollScopeAdvertiserArguments(TypedDict):
    kind: Literal["creative_session"]
    id: str
    advertiserId: str
    '\n    Advertiser library scope.\n    '

class GenerateVariantsResultPollScopeAdvertiser(TypedDict):
    scope: Literal["advertiser"]
    tool: Literal["get"]
    arguments: GenerateVariantsResultPollScopeAdvertiserArguments

class GenerateVariantsResultPollScopeCampaignArguments(TypedDict):
    kind: Literal["creative_session"]
    id: str
    sourceId: str

class GenerateVariantsResultPollScopeCampaign(TypedDict):
    scope: Literal["campaign"]
    tool: Literal["get"]
    arguments: GenerateVariantsResultPollScopeCampaignArguments

class GenerateVariantsResultTerminal(TypedDict):
    notDispatched: int
    uncertain: int
    replacementActionRequired: Literal[True]
    chargeMayHaveOccurred: NotRequired[Literal[True]]

GenerateVariantsSuccessGalleryAdvertiserId: TypeAlias = str

GenerateVariantsSuccessGalleryApprovedOutputHash: TypeAlias = str

GenerateVariantsSuccessGalleryApprovedSessionRevision: TypeAlias = int

GenerateVariantsSuccessGalleryApprovedVariantId: TypeAlias = str

GenerateVariantsSuccessGalleryFinalCreativeId: TypeAlias = str

GenerateVariantsSuccessGalleryFinalDestination: TypeAlias = Literal["campaign", "library"]

GenerateVariantsSuccessGalleryFocusImageId: TypeAlias = str

GenerateVariantsSuccessGalleryGenerationPending: TypeAlias = bool

GenerateVariantsSuccessGalleryImagesItemUseThisAdArgumentsAdvertiserId: TypeAlias = str

class GenerateVariantsSuccessGalleryImagesItemUseThisAdArguments(TypedDict):
    campaignId: NotRequired[str]
    advertiserId: NotRequired[GenerateVariantsSuccessGalleryImagesItemUseThisAdArgumentsAdvertiserId]
    sessionId: str
    approvedVariantId: str
    expectedRevision: int

class GenerateVariantsSuccessGalleryImagesItemUseThisAd(TypedDict):
    tool: Literal["save_creative_session"]
    arguments: GenerateVariantsSuccessGalleryImagesItemUseThisAdArguments

class GenerateVariantsSuccessGalleryImagesItem(TypedDict):
    id: str
    state: Literal["queued", "making", "done", "failed"]
    label: str
    variantId: NotRequired[str]
    imageUrl: NotRequired[str]
    failureMessage: NotRequired[str]
    retryable: NotRequired[bool]
    useThisAd: NotRequired[GenerateVariantsSuccessGalleryImagesItemUseThisAd]

GenerateVariantsSuccessGalleryImages: TypeAlias = "list[GenerateVariantsSuccessGalleryImagesItem]"

GenerateVariantsSuccessGalleryLibraryAdvertiserId: TypeAlias = str

GenerateVariantsSuccessGalleryRevision: TypeAlias = int

GenerateVariantsSuccessGallerySelectedVariantId: TypeAlias = str

GenerateVariantsSuccessGallerySessionGeneration: TypeAlias = str

GenerateVariantsSuccessGallerySessionId: TypeAlias = str

class GenerateVariantsSuccessGalleryTerminal(TypedDict):
    notDispatched: int
    uncertain: int
    replacementActionRequired: Literal[True]
    chargeMayHaveOccurred: NotRequired[Literal[True]]

class GenerateVariantsSuccessGalleryVariantsItemBriefMatch(TypedDict):
    status: Literal["pass", "warn", "fail"]
    detail: str

class GenerateVariantsSuccessGalleryVariantsItemHeldBack(TypedDict):
    reason: Literal["person_resembles_named_person", "product_text_changed", "unrequested_text", "check_unavailable", "check_could_not_run"]
    detail: str

class GenerateVariantsSuccessGalleryVariantsItemLockedProduct(TypedDict):
    state: Literal["placed", "not_placed"]
    detail: NotRequired[str]

class GenerateVariantsSuccessGalleryVariantsItemPreview(TypedDict):
    type: str
    url: str
    width: NotRequired[float]
    height: NotRequired[float]

class GenerateVariantsSuccessGalleryVariantsItem(TypedDict):
    id: str
    name: str
    direction: NotRequired[str]
    status: NotRequired[str]
    preview: GenerateVariantsSuccessGalleryVariantsItemPreview
    briefMatch: NotRequired[GenerateVariantsSuccessGalleryVariantsItemBriefMatch]
    lockedProduct: NotRequired[GenerateVariantsSuccessGalleryVariantsItemLockedProduct]
    heldBack: NotRequired[GenerateVariantsSuccessGalleryVariantsItemHeldBack]

GenerateVariantsSuccessGalleryVariants: TypeAlias = "list[GenerateVariantsSuccessGalleryVariantsItem]"

class GenerateVariantsResultGalleryKindAdvertiser(TypedDict):
    sessionId: GenerateVariantsSuccessGallerySessionId
    revision: GenerateVariantsSuccessGalleryRevision
    sessionGeneration: NotRequired[GenerateVariantsSuccessGallerySessionGeneration]
    variants: GenerateVariantsSuccessGalleryVariants
    selectedVariantId: NotRequired[GenerateVariantsSuccessGallerySelectedVariantId]
    approvedVariantId: NotRequired[GenerateVariantsSuccessGalleryApprovedVariantId]
    approvedSessionRevision: NotRequired[GenerateVariantsSuccessGalleryApprovedSessionRevision]
    approvedOutputHash: NotRequired[GenerateVariantsSuccessGalleryApprovedOutputHash]
    finalCreativeId: NotRequired[GenerateVariantsSuccessGalleryFinalCreativeId]
    finalDestination: NotRequired[GenerateVariantsSuccessGalleryFinalDestination]
    generationPending: GenerateVariantsSuccessGalleryGenerationPending
    images: NotRequired[GenerateVariantsSuccessGalleryImages]
    focusImageId: NotRequired[GenerateVariantsSuccessGalleryFocusImageId]
    terminal: NotRequired[GenerateVariantsSuccessGalleryTerminal]
    kind: Literal["advertiser"]
    advertiserId: GenerateVariantsSuccessGalleryAdvertiserId

class GenerateVariantsResultGalleryKindCampaign(TypedDict):
    sessionId: GenerateVariantsSuccessGallerySessionId
    revision: GenerateVariantsSuccessGalleryRevision
    sessionGeneration: NotRequired[GenerateVariantsSuccessGallerySessionGeneration]
    variants: GenerateVariantsSuccessGalleryVariants
    selectedVariantId: NotRequired[GenerateVariantsSuccessGallerySelectedVariantId]
    approvedVariantId: NotRequired[GenerateVariantsSuccessGalleryApprovedVariantId]
    approvedSessionRevision: NotRequired[GenerateVariantsSuccessGalleryApprovedSessionRevision]
    approvedOutputHash: NotRequired[GenerateVariantsSuccessGalleryApprovedOutputHash]
    finalCreativeId: NotRequired[GenerateVariantsSuccessGalleryFinalCreativeId]
    finalDestination: NotRequired[GenerateVariantsSuccessGalleryFinalDestination]
    generationPending: GenerateVariantsSuccessGalleryGenerationPending
    images: NotRequired[GenerateVariantsSuccessGalleryImages]
    focusImageId: NotRequired[GenerateVariantsSuccessGalleryFocusImageId]
    terminal: NotRequired[GenerateVariantsSuccessGalleryTerminal]
    kind: Literal["campaign"]
    campaignId: str
    libraryAdvertiserId: NotRequired[GenerateVariantsSuccessGalleryLibraryAdvertiserId]

class GetDeliveryInputAssessGatesItem(TypedDict):
    spend_multiple: float
    '\n    Spend, as a multiple of the target.\n    '
    max_cpa_multiple: float
    '\n    Max CPA multiple, or off.\n    '

class GetDeliveryInputAssessTargetCpa(TypedDict):
    amount: float
    '\n    Target cost per acquisition.\n    '
    currency: str
    '\n    ISO-4217.\n    '

class GetDeliveryInputAssessUnderspend(TypedDict):
    max_daily_spend_multiple: float
    '\n    Daily spend, as a multiple of the target, under which a day is under the bar.\n    '
    min_days: int
    '\n    Days under the bar that make an underspender.\n    '

class GetDeliveryInputAssessWinner(TypedDict):
    max_cpa_multiple: float
    '\n    Max CPA multiple.\n    '
    min_results: int
    '\n    Results needed in the window.\n    '

class GetDeliveryInputAssess(TypedDict):
    target_cpa: NotRequired[GetDeliveryInputAssessTargetCpa]
    '\n    Else the campaign’s CPA goal.\n    '
    window_days: int
    '\n    Last this many days of the range.\n    '
    gates: list[GetDeliveryInputAssessGatesItem]
    '\n    In increasing spend_multiple order.\n    '
    winner: GetDeliveryInputAssessWinner
    '\n    Bar for winner.\n    '
    underspend: GetDeliveryInputAssessUnderspend
    '\n    Bar for underspender.\n    '

GetDeliveryInputCross = TypedDict(
    "GetDeliveryInputCross",
    {
        "theme": Required["str"],
        "with": Required["Literal[\"format\"]"],
    },
    total=False,
)

class GetDeliveryInputFilters(TypedDict):
    inventorySourceId: NotRequired[str]
    '\n    Filter to one seller inventory source.\n    '
    advertiserId: NotRequired[str]
    '\n    Delivery: filter to one advertiser.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign delivery: filter to one campaign.\n    '
    channelGroupId: NotRequired[str]
    '\n    Campaign delivery: filter to one channel group.\n    '
    missionId: NotRequired[str]
    '\n    Campaign delivery or creative delivery: filter to the campaigns and media buys attached to one Mission (get kind \'mission\').\n    '
    buyerAccountId: NotRequired[int]
    '\n    Margin: filter to one campaign management account id.\n    '
    mediaBuyId: NotRequired[str]
    '\n    Filter to one media buy.\n    '
    packageId: NotRequired[str]
    '\n    Filter to one buyer-facing package.\n    '
    productId: NotRequired[str]
    '\n    Filter to one product.\n    '
    creativeId: NotRequired[str]
    '\n    campaign_creative_delivery: filter to one creative.\n    '
    minSpend: NotRequired[float]
    '\n    With rollup: leave out rows that spent less. No floor by default; a cpm ranking gets a server-chosen one, echoed in the answer.\n    '
    relaunch: NotRequired[Literal[True]]
    '\n    With rollup creative ranked on roas, cost_per_acquisition, ctr or cost_per_click: only the ads the server marks as worth relaunching (ads at rest: no spend for 30 days); the rest are counted in rollup.not_relaunch.\n    '
    projectId: NotRequired[str]
    '\n    Deprecated: use missionId.\n    '

class GetDeliveryInputOverTime(TypedDict):
    theme: Literal["format", "people", "labels", "video_length", "shape", "call_to_action", "main_colour", "text_amount"]
    '\n    The one theme to answer.\n    '
    granularity: Literal["day", "week"]
    '\n    day, or week (Monday first). At most 110 periods.\n    '

class GetDeliveryInputRange(TypedDict):
    startDate: NotRequired[str]
    '\n    Inclusive delivery date, YYYY-MM-DD.\n    '
    endDate: NotRequired[str]
    '\n    Inclusive delivery date, YYYY-MM-DD.\n    '
    lifetime: NotRequired[Literal[True]]
    '\n    Campaign delivery only: provider-supported or stored history, no dates.\n    '

class GetDeliveryInputReportingDimensionsDemographicAgeRangesItem(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
    include_unknown: bool

class GetDeliveryInputReportingDimensionsSpot(TypedDict):
    limit: NotRequired[int]

class GetDeliveryInputSort(TypedDict):
    sort_by: Literal["spend", "impressions", "clicks", "ctr", "conversions", "conversion_value", "views", "completed_views", "cpm", "cost_per_click", "cost_per_acquisition", "roas", "hook_rate"]
    '\n    AdCP metric to rank rows by, or hook_rate (the share of impressions that reached the platform’s hook window): a hook_rate ranking is refused when the rows span more than one window.\n    '
    sort_direction: NotRequired[Literal["asc", "desc"]]
    '\n    desc (default) is largest first.\n    '

GetDeliveryRequestReportingDimensionsAudienceSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsAudienceSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsAudience(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsAudienceSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsAudienceSortDirection]
    cursor: NotRequired[str]

GetDeliveryRequestReportingDimensionsCatalogItemSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsCatalogItemSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsCatalogItem(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsCatalogItemSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsCatalogItemSortDirection]

GetDeliveryRequestReportingDimensionsCollectionPropertySortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsCollectionPropertySortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsCollectionProperty(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsCollectionPropertySortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsCollectionPropertySortDirection]

GetDeliveryRequestReportingDimensionsCollectionSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsCollectionSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsCollection(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsCollectionSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsCollectionSortDirection]

GetDeliveryRequestReportingDimensionsCreativeSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsCreativeSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsCreative(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsCreativeSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsCreativeSortDirection]

GetDeliveryRequestReportingDimensionsDemographicSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsDemographicSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsDemographic(TypedDict):
    age_ranges: NotRequired[list[GetDeliveryInputReportingDimensionsDemographicAgeRangesItem]]
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsDemographicSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsDemographicSortDirection]

GetDeliveryRequestReportingDimensionsDevicePlatformSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsDevicePlatformSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsDevicePlatform(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsDevicePlatformSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsDevicePlatformSortDirection]
    cursor: NotRequired[str]

GetDeliveryRequestReportingDimensionsDeviceTypeSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsDeviceTypeSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsDeviceType(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsDeviceTypeSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsDeviceTypeSortDirection]
    cursor: NotRequired[str]

GetDeliveryRequestReportingDimensionsFormatSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsFormatSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsFormat(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsFormatSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsFormatSortDirection]

GetDeliveryRequestReportingDimensionsGeoSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsGeoSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsGeo(TypedDict):
    geo_level: Literal["country", "region", "metro", "postal_area"]
    system: NotRequired[Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"] | Literal["postal_code", "zip", "zip_plus_four", "outward", "full", "fsa", "plz", "code_postal", "postcode", "cep", "pin", "custom", "us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"] | Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]]
    country: NotRequired[str]
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsGeoSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsGeoSortDirection]

GetDeliveryRequestReportingDimensionsInstallmentPropertySortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsInstallmentPropertySortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsInstallmentProperty(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsInstallmentPropertySortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsInstallmentPropertySortDirection]

GetDeliveryRequestReportingDimensionsInstallmentSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsInstallmentSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsInstallment(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsInstallmentSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsInstallmentSortDirection]

GetDeliveryRequestReportingDimensionsKeywordSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsKeywordSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsKeyword(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsKeywordSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsKeywordSortDirection]

GetDeliveryRequestReportingDimensionsPlacementPropertySortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsPlacementPropertySortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsPlacementProperty(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsPlacementPropertySortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsPlacementPropertySortDirection]

GetDeliveryRequestReportingDimensionsPlacementSortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsPlacementSortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryInputReportingDimensionsPlacement(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsPlacementSortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsPlacementSortDirection]
    cursor: NotRequired[str]

GetDeliveryRequestReportingDimensionsPropertySortBy: TypeAlias = Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "grps", "reach", "frequency", "engagements", "follows", "saves", "profile_visits", "engagement_rate", "cost_per_click", "commissionable_value", "plays", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "quartile_25", "quartile_50", "quartile_75", "quartile_100"]

GetDeliveryRequestReportingDimensionsPropertySortDirection: TypeAlias = Literal["asc", "desc"]

class GetDeliveryRequestReportingDimensionsProperty(TypedDict):
    limit: NotRequired[int]
    sort_by: NotRequired[GetDeliveryRequestReportingDimensionsPropertySortBy]
    sort_direction: NotRequired[GetDeliveryRequestReportingDimensionsPropertySortDirection]

class GetDeliveryInputReportingDimensions(TypedDict):
    catalog_item: NotRequired[GetDeliveryInputReportingDimensionsCatalogItem]
    creative: NotRequired[GetDeliveryInputReportingDimensionsCreative]
    keyword: NotRequired[GetDeliveryInputReportingDimensionsKeyword]
    geo: NotRequired[GetDeliveryInputReportingDimensionsGeo]
    device_type: NotRequired[GetDeliveryInputReportingDimensionsDeviceType]
    device_platform: NotRequired[GetDeliveryInputReportingDimensionsDevicePlatform]
    format: NotRequired[GetDeliveryInputReportingDimensionsFormat]
    audience: NotRequired[GetDeliveryInputReportingDimensionsAudience]
    demographic: NotRequired[GetDeliveryInputReportingDimensionsDemographic]
    spot: NotRequired[GetDeliveryInputReportingDimensionsSpot]
    placement: NotRequired[GetDeliveryInputReportingDimensionsPlacement]
    property: NotRequired[GetDeliveryRequestReportingDimensionsProperty]
    collection: NotRequired[GetDeliveryRequestReportingDimensionsCollection]
    installment: NotRequired[GetDeliveryRequestReportingDimensionsInstallment]
    collection_property: NotRequired[GetDeliveryRequestReportingDimensionsCollectionProperty]
    installment_property: NotRequired[GetDeliveryRequestReportingDimensionsInstallmentProperty]
    placement_property: NotRequired[GetDeliveryRequestReportingDimensionsPlacementProperty]

class GetDeliveryInput(TypedDict):
    metrics: NotRequired[list[Literal["impressions", "spend", "clicks", "views", "completed_views", "quartile_100", "conversions", "leads", "conversion_value", "viewable_impressions", "measurable_impressions", "cpm", "cost_per_click", "ctr", "completion_rate", "viewable_rate", "cost_per_acquisition", "roas", "grps", "reach", "frequency", "sellBooked", "sellRealized", "buyBooked", "buyRealized", "spreadBooked", "spreadRealized", "marginBookedPct", "marginRealizedPct", "bookedComplete", "realizedComplete"]]]
    '\n    Metrics; omit for report defaults.\n    '
    dimensions: NotRequired[list[Literal["date", "advertiser", "campaign", "channel_group", "channel", "buyer", "media_buy", "package", "inventory_source", "deal_terms_version", "statement_line", "seller", "sales_agent", "property", "creative", "audience"] | str]]
    '\n    Group-by dimensions; campaign delivery also accepts labels.<dimension_key>, and property (tracker impressions per site or app, with date). Omit for leaf grain.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    Server-issued self-serve buyer child scope from the Campaigns Page launch.\n    '
    report: NotRequired[Literal["delivery", "campaign_delivery", "live_campaign_delivery", "margin", "live_ad_delivery", "campaign_creative_delivery"]]
    '\n    Select seller delivery, stored campaign delivery, live provider campaign delivery, margin, live per-ad delivery for one campaign, or stored per-creative delivery by day with each creative\'s first delivery date. The two live reports take filters.campaignId only: send no metrics or dimensions.\n    '
    range: NotRequired[GetDeliveryInputRange]
    '\n    Dates (max 90 days) or lifetime for delivery. Margin: one closed calendar month, a publisher statement.\n    '
    filters: NotRequired[GetDeliveryInputFilters]
    '\n    Optional report filters; invalid combinations are rejected.\n    '
    compare: NotRequired[Literal["previous_period"]]
    '\n    Bounded range; campaign_delivery or a creative rollup: also return the change on the previous equal period, as comparison.\n    '
    currency: NotRequired[str]
    '\n    campaign_delivery only: ISO-4217 currency to convert money into at each day\'s rate.\n    '
    limit: NotRequired[int]
    '\n    Maximum rows in this page (1-100).\n    '
    cursor: NotRequired[str]
    '\n    Opaque nextCursor from the same query and limit.\n    '
    rollup: NotRequired[Literal["creative", "creative_name", "package", "tag", "mission", "seller", "format"]]
    '\n    campaign_creative_delivery: one ranked row per creative, exact ad name, package (ad set), Mission, seller or creative format, across all buys (answer.rollup).\n    '
    assess: NotRequired[GetDeliveryInputAssess]
    '\n    With rollup package: your thresholds (no defaults). Rows get assessment with a server-decided status.\n    '
    over_time: NotRequired[GetDeliveryInputOverTime]
    '\n    With rollup tag: answer one theme, each value’s creatives and spend by period (by_period).\n    '
    cross: NotRequired[GetDeliveryInputCross]
    '\n    With rollup tag: cross one ready grouping with format. Each value is one cell, a grouping value in a format such as "worn / video", compared with every other creative in scope. A grouping that is not ready is refused with its reason.\n    '
    sort: NotRequired[GetDeliveryInputSort]
    '\n    With rollup: rank by an AdCP metric; default spend, desc. roas, cost_per_acquisition, ctr and cost_per_click rank on an evidence-weighted figure; each row carries its range, chance of beating the goal and a label (answer.rollup.ranking).\n    '
    reporting_dimensions: NotRequired[GetDeliveryInputReportingDimensions]
    '\n    live_campaign_delivery: AdCP\'s reporting_dimensions, forwarded to the platform unchanged; each package returns its breakdowns. An unsupported dimension or value is refused, never widened.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItemNextActionArguments(TypedDict):
    kind: Literal["connection"]
    id: str

class GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItemNextAction(TypedDict):
    tool: Literal["get"]
    arguments: GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItemNextActionArguments

class GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItem(TypedDict):
    campaignId: str
    campaignName: str
    management: Literal["managed", "tracked"]
    reason: Literal["no_creative_rows", "history_pending"]
    '\n    no_creative_rows: the campaign has a flight that overlaps the range, and nothing stored for the range carries a creative list; it may simply not have delivered. A campaign whose every buy ended before the range starts is not listed. history_pending: the ad account history backfill is still reading and has not reached the start of the range.\n    '
    nextAction: NotRequired[GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItemNextAction]

class GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnread(TypedDict):
    count: float
    truncated: bool
    campaigns: list[GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnreadCampaignsItem]

class GetDeliveryResultReportCampaignCreativeDeliveryPage(TypedDict):
    limit: float
    returned: float
    truncated: bool
    nextCursor: NotRequired[str]

class GetDeliveryResultReportCampaignCreativeDeliveryQueryFilters(TypedDict):
    advertiserId: NotRequired[str]
    campaignId: NotRequired[str]
    mediaBuyId: NotRequired[str]
    packageId: NotRequired[str]
    creativeId: NotRequired[str]
    missionId: NotRequired[str]
    minSpend: NotRequired[float]
    relaunch: NotRequired[Literal[True]]
    projectId: NotRequired[str]
    '\n    Deprecated: use missionId.\n    '

class GetDeliveryResultReportCampaignCreativeDeliveryQueryRange(TypedDict):
    startDate: str
    endDate: str

class GetDeliveryResultReportCampaignCreativeDeliveryQuery(TypedDict):
    range: GetDeliveryResultReportCampaignCreativeDeliveryQueryRange
    filters: GetDeliveryResultReportCampaignCreativeDeliveryQueryFilters

class GetDeliveryResultReportCampaignCreativeDeliverySemantics(TypedDict):
    sourceOperation: Literal["stored_creative_delivery_days"]
    genericFallback: Literal[False]
    measurement: Literal["excluded"]
    aggregation: str
    missingValues: str
    freshness: str
    finality: str
    billingEligibility: str

class GetDeliveryResultReportCampaignDeliveryRowsItemAdjustmentsItemAccountingPeriod(TypedDict):
    start: str
    end: str

class GetDeliveryResultReportCampaignPropertyDeliveryPeriod(TypedDict):
    startDate: str
    endDate: str

class GetDeliveryResultReportLiveAdDeliveryPage(TypedDict):
    limit: float
    returned: float
    total: float
    truncated: bool
    consistency: Literal["live_per_call"]
    nextCursor: NotRequired[str]

class GetDeliveryResultReportLiveAdDeliveryQueryFilters(TypedDict):
    campaignId: str

class GetDeliveryResultReportLiveAdDeliveryQueryRange(TypedDict):
    startDate: str
    endDate: str

class GetDeliveryResultReportLiveAdDeliveryQuery(TypedDict):
    range: GetDeliveryResultReportLiveAdDeliveryQueryRange
    filters: GetDeliveryResultReportLiveAdDeliveryQueryFilters

class GetDeliveryResultReportLiveAdDeliveryReportingPeriod(TypedDict):
    start: str
    end: str
    timezone: str

class GetDeliveryResultReportLiveAdDeliverySemantics(TypedDict):
    sourceOperation: Literal["meta_ad_insights", "tiktok_ad_report", "spotify_ad_report"]
    genericFallback: Literal[False]
    measurement: Literal["excluded"]
    missingValues: str
    freshness: str
    finality: str
    billingEligibility: str

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryReportingPeriod(TypedDict):
    start: str
    end: str
    timezone: NotRequired[str]

class GetDeliveryResultReportLiveCampaignDeliveryQueryFilters(TypedDict):
    campaignId: str

class GetDeliveryResultReportLiveCampaignDeliveryQueryRange(TypedDict):
    startDate: NotRequired[str]
    endDate: NotRequired[str]
    lifetime: NotRequired[Literal[True]]

class GetDeliveryResultReportLiveCampaignDeliverySemantics(TypedDict):
    sourceOperation: Literal["get_campaign_delivery"]
    genericFallback: Literal[False]
    measurement: Literal["excluded"]
    missingValues: str
    freshness: str
    finality: str
    billingEligibility: str

class GetDeliverySuccessAdDailyDeliveryByEventTypeItem(TypedDict):
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    event_source_id: NotRequired[str]
    count: float
    value: NotRequired[float]

GetDeliverySuccessAdDailyDeliveryByEventType: TypeAlias = "list[GetDeliverySuccessAdDailyDeliveryByEventTypeItem]"

GetDeliverySuccessAdDailyDeliveryClicks: TypeAlias = float

GetDeliverySuccessAdDailyDeliveryConversions: TypeAlias = float

GetDeliverySuccessAdDailyDeliveryCtr: TypeAlias = float

GetDeliverySuccessAdDailyDeliveryImpressions: TypeAlias = float

class GetDeliverySuccessAdDailyDeliveryReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessAdDailyDeliveryReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessAdDailyDeliveryReachWindowPeriod]

GetDeliverySuccessAdDailyDeliverySpend: TypeAlias = float

class GetDeliverySuccessAdDailyDelivery(TypedDict):
    impressions: NotRequired[GetDeliverySuccessAdDailyDeliveryImpressions]
    spend: NotRequired[GetDeliverySuccessAdDailyDeliverySpend]
    clicks: NotRequired[GetDeliverySuccessAdDailyDeliveryClicks]
    ctr: NotRequired[GetDeliverySuccessAdDailyDeliveryCtr]
    reach: NotRequired[float]
    reach_unit: NotRequired[Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]]
    reach_window: NotRequired[GetDeliverySuccessAdDailyDeliveryReachWindow]
    frequency: NotRequired[float]
    conversions: NotRequired[GetDeliverySuccessAdDailyDeliveryConversions]
    by_event_type: NotRequired[GetDeliverySuccessAdDailyDeliveryByEventType]
    date: str

class GetDeliverySuccessAdDeliveryMetricsByEventTypeItem(TypedDict):
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    event_source_id: NotRequired[str]
    count: float
    value: NotRequired[float]

class GetDeliverySuccessAdDeliveryMetricsReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessAdDeliveryMetricsReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessAdDeliveryMetricsReachWindowPeriod]

class GetDeliverySuccessAdDeliveryMetrics(TypedDict):
    creative_id: str
    '\n    Apostra creative id, or an id Apostra assigns to a creative made in the ad platform\'s own tools; see creative_in_library.\n    '
    impressions: NotRequired[float]
    spend: NotRequired[float]
    clicks: NotRequired[float]
    ctr: NotRequired[float]
    reach: NotRequired[float]
    reach_unit: NotRequired[Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]]
    reach_window: NotRequired[GetDeliverySuccessAdDeliveryMetricsReachWindow]
    frequency: NotRequired[float]
    conversions: NotRequired[float]
    by_event_type: NotRequired[list[GetDeliverySuccessAdDeliveryMetricsByEventTypeItem]]
    creative_in_library: bool
    '\n    false when Apostra assigned creative_id; get does not read those.\n    '
    platform_ad_id: str
    platform_ad_name: str | None
    platform_creative_id: str | None
    creative_session_id: str | None
    creative_session_variant_id: str | None
    daily_breakdown: list[GetDeliverySuccessAdDailyDelivery]

class GetDeliverySuccessAdPackageDeliveryByEventTypeItem(TypedDict):
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    event_source_id: NotRequired[str]
    count: float
    value: NotRequired[float]

GetDeliverySuccessAdPackageDeliveryByEventType: TypeAlias = "list[GetDeliverySuccessAdPackageDeliveryByEventTypeItem]"

GetDeliverySuccessAdPackageDeliveryClicks: TypeAlias = float

GetDeliverySuccessAdPackageDeliveryConversions: TypeAlias = float

GetDeliverySuccessAdPackageDeliveryCtr: TypeAlias = float

GetDeliverySuccessAdPackageDeliveryImpressions: TypeAlias = float

GetDeliverySuccessAdPackageDeliverySpend: TypeAlias = float

class GetDeliverySuccessAdPackageDelivery(TypedDict):
    impressions: NotRequired[GetDeliverySuccessAdPackageDeliveryImpressions]
    spend: NotRequired[GetDeliverySuccessAdPackageDeliverySpend]
    clicks: NotRequired[GetDeliverySuccessAdPackageDeliveryClicks]
    ctr: NotRequired[GetDeliverySuccessAdPackageDeliveryCtr]
    conversions: NotRequired[GetDeliverySuccessAdPackageDeliveryConversions]
    by_event_type: NotRequired[GetDeliverySuccessAdPackageDeliveryByEventType]
    package_id: str
    pricing_model: Literal["cpm"]
    rate: float
    currency: str
    by_creative: list[GetDeliverySuccessAdDeliveryMetrics]
    by_creative_truncated: bool

class GetDeliveryResultReportLiveAdDelivery(TypedDict):
    report: Literal["live_ad_delivery"]
    query: GetDeliveryResultReportLiveAdDeliveryQuery
    campaignId: str
    currency: str
    reporting_period: GetDeliveryResultReportLiveAdDeliveryReportingPeriod
    by_package: list[GetDeliverySuccessAdPackageDelivery]
    page: GetDeliveryResultReportLiveAdDeliveryPage
    authority: Literal["live_provider"]
    semantics: GetDeliveryResultReportLiveAdDeliverySemantics

GetDeliverySuccessCampaignCreativeDeliveryClicks: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryCompletedViews: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryConversionValue: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryConversions: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryCostPerAcquisition: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryCostPerClick: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryCpm: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryCtr: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliveryImpressions: TypeAlias = float

class GetDeliverySuccessCampaignCreativeDeliveryPlatformAdsItem(TypedDict):
    platform_ad_id: str
    platform_ad_name: str | None

class GetDeliverySuccessCampaignCreativeDeliveryQuartileDataValue(TypedDict):
    q1_views: NotRequired[float]
    q2_views: NotRequired[float]
    q3_views: NotRequired[float]
    q4_views: NotRequired[float]

GetDeliverySuccessCampaignCreativeDeliveryQuartileData: TypeAlias = "GetDeliverySuccessCampaignCreativeDeliveryQuartileDataValue | None"

GetDeliverySuccessCampaignCreativeDeliveryRoas: TypeAlias = float

GetDeliverySuccessCampaignCreativeDeliverySpend: TypeAlias = float

class GetDeliverySuccessCampaignCreativeDeliveryTimeBasedViewsItem(TypedDict):
    threshold_seconds: float
    basis: Literal["play_time", "in_view"]
    views: float
    standard: NotRequired[Literal["mrc", "groupm"]]

GetDeliverySuccessCampaignCreativeDeliveryTimeBasedViews: TypeAlias = "list[GetDeliverySuccessCampaignCreativeDeliveryTimeBasedViewsItem]"

GetDeliverySuccessCampaignCreativeDeliveryViews: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupComparisonRange(TypedDict):
    startDate: str
    endDate: str

class GetDeliverySuccessCampaignCreativeRollupComparison(TypedDict):
    range: GetDeliverySuccessCampaignCreativeRollupComparisonRange

class GetDeliverySuccessCampaignCreativeRollupMinSpendItem(TypedDict):
    currency: str | None
    amount: float
    source: Literal["request", "default"]

class GetDeliverySuccessCampaignCreativeRollupNextStepsItem(TypedDict):
    row_key: str
    action_id: Literal["make_variants", "pause", "scale"]

class GetDeliverySuccessCampaignCreativeRollupObjectiveValue(TypedDict):
    metric: Literal["spend", "impressions", "clicks", "ctr", "conversions", "conversion_value", "views", "completed_views", "cpm", "cost_per_click", "cost_per_acquisition", "roas", "hook_rate"]
    target: float | None
    source: Literal["campaign", "mission"]

class GetDeliverySuccessCampaignCreativeRollupRankingPoolsItemGoal(TypedDict):
    source: Literal["campaign_goal", "account_average"]
    value: float

class GetDeliverySuccessCampaignCreativeRollupRankingPoolsItemPrior(TypedDict):
    strength_events: float
    mean: float
    fit: Literal["fitted", "bounded_min", "bounded_max", "default"]

class GetDeliverySuccessCampaignCreativeRollupRankingPoolsItem(TypedDict):
    currency: str | None
    prior: GetDeliverySuccessCampaignCreativeRollupRankingPoolsItemPrior
    goal: GetDeliverySuccessCampaignCreativeRollupRankingPoolsItemGoal

class GetDeliverySuccessCampaignCreativeRollupRanking(TypedDict):
    method: Literal["empirical_bayes"]
    event: Literal["purchases", "clicks"]
    interval_level: float
    verdict_cutoff: float
    pools: list[GetDeliverySuccessCampaignCreativeRollupRankingPoolsItem]

class GetDeliverySuccessCampaignCreativeRollupRowAssessmentTargetCpa(TypedDict):
    amount: float
    currency: str
    source: Literal["request", "campaign_goal"]
    '\n    assess.target_cpa, or the one campaign’s cost per acquisition goal.\n    '

class GetDeliverySuccessCampaignCreativeRollupRowAssessment(TypedDict):
    target_cpa: GetDeliverySuccessCampaignCreativeRollupRowAssessmentTargetCpa
    spend_multiple: float
    '\n    The ad set’s spend over the target CPA.\n    '
    cpa_multiple: NotRequired[float]
    '\n    The ad set’s cost per acquisition over the target. Absent with no results.\n    '
    results_in_window: float
    '\n    Conversions in the assess.window_days window ending on the range’s last day.\n    '
    days_under_spend_bar: float
    '\n    Days in the window with a stored row under the assess.underspend spend bar. A day with no row does not count.\n    '
    status: Literal["winner", "keep_running", "off", "too_early", "underspender"]
    '\n    Decided by the server from assess, first match wins: underspender, too_early, off, winner, keep_running. The rules are in the creative delivery docs.\n    '
    sibling_winner_key: NotRequired[str]
    '\n    underspender only: the key of the winning sibling that spent the most.\n    '

class GetDeliverySuccessCampaignCreativeRollupRowBudget(TypedDict):
    amount: float
    '\n    The budget amount, in major units of `currency`.\n    '
    currency: str
    period: Literal["daily", "lifetime"]
    '\n    Whether the provider budget is spent per day or over the whole flight.\n    '
    level: Literal["campaign", "ad_set"]
    '\n    Where the provider holds the budget: on the campaign, shared by all its packages, or on this ad set.\n    '

GetDeliverySuccessCampaignCreativeRollupRowClicks: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowComparisonValue(TypedDict):
    previous: float | None
    current: float | None
    change: float | None
    changePercent: float | None

GetDeliverySuccessCampaignCreativeRollupRowCompletedViews: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupRowConversionValue: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupRowConversions: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowCopy(TypedDict):
    headline: str | None
    primary_text: str | None
    cta: str | None

GetDeliverySuccessCampaignCreativeRollupRowCostPerAcquisition: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupRowCostPerClick: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupRowCpm: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupRowCtr: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowEvidence(TypedDict):
    event: Literal["purchases", "clicks"]
    count: float

GetDeliverySuccessCampaignCreativeRollupRowImpressions: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowPlacementsItem(TypedDict):
    publisher_domain: NotRequired[str]
    placement_id: str

class GetDeliverySuccessCampaignCreativeRollupRowQuartileDataValue(TypedDict):
    q1_views: NotRequired[float]
    q2_views: NotRequired[float]
    q3_views: NotRequired[float]
    q4_views: NotRequired[float]

GetDeliverySuccessCampaignCreativeRollupRowQuartileData: TypeAlias = "GetDeliverySuccessCampaignCreativeRollupRowQuartileDataValue | None"

class GetDeliverySuccessCampaignCreativeRollupRowRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCampaignCreativeRollupRowRelaunch(TypedDict):
    reason: Literal["good_results_low_spend", "underspent_beside_winner"]
    '\n    good_results_low_spend: enough events, a chance of at least 0.5 of beating the goal, and spend at or below the mean ad spend of the ads the read covers. underspent_beside_winner: in a package it ran in, another ad that likely beats the goal spent at least 10 times as much, and this ad’s total spend is at or below the median ad spend. The first that applies.\n    '
    last_delivery_date: str
    '\n    The last day the ad reported spend, in any media buy of the advertiser and over all stored history (YYYY-MM-DD).\n    '
    winner_key: NotRequired[str]
    '\n    underspent_beside_winner only: the key of the sibling row that beats the goal.\n    '

GetDeliverySuccessCampaignCreativeRollupRowRoas: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowShare(TypedDict):
    spend: float | None
    impressions: float | None

GetDeliverySuccessCampaignCreativeRollupRowSpend: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupRowTimeBasedViewsItem(TypedDict):
    threshold_seconds: float
    basis: Literal["play_time", "in_view"]
    views: float
    standard: NotRequired[Literal["mrc", "groupm"]]

GetDeliverySuccessCampaignCreativeRollupRowTimeBasedViews: TypeAlias = "list[GetDeliverySuccessCampaignCreativeRollupRowTimeBasedViewsItem]"

class GetDeliverySuccessCampaignCreativeRollupRowTrendValue(TypedDict):
    metric: Literal["spend", "impressions", "clicks", "ctr", "conversions", "conversion_value", "views", "completed_views", "cpm", "cost_per_click", "cost_per_acquisition", "roas", "hook_rate"]
    verdict: Literal["improving", "slipping", "steady"]

GetDeliverySuccessCampaignCreativeRollupRowViews: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalClicks: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalCompletedViews: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalConversionValue: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalConversions: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalCostPerAcquisition: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalCostPerClick: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalCpm: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalCtr: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalImpressions: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalRoas: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalSpend: TypeAlias = float

GetDeliverySuccessCampaignCreativeRollupTotalViews: TypeAlias = float

class GetDeliverySuccessCampaignCreativeRollupTotal(TypedDict):
    impressions: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalImpressions]
    spend: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalSpend]
    clicks: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalClicks]
    ctr: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalCtr]
    conversions: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalConversions]
    conversion_value: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalConversionValue]
    views: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalViews]
    completed_views: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalCompletedViews]
    cpm: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalCpm]
    cost_per_click: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalCostPerClick]
    cost_per_acquisition: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalCostPerAcquisition]
    roas: NotRequired[GetDeliverySuccessCampaignCreativeRollupTotalRoas]
    currency: str | None
    creative_count: float

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArgumentsFilters(TypedDict):
    campaignId: str

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArgumentsRange(TypedDict):
    startDate: str
    endDate: str

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArguments(TypedDict):
    report: Literal["live_campaign_delivery"]
    range: GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArgumentsRange
    filters: GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArgumentsFilters

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextAction(TypedDict):
    tool: Literal["get_delivery"]
    arguments: GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextActionArguments

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItem(TypedDict):
    campaignId: str
    campaignName: str
    nextAction: GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItemNextAction

class GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRows(TypedDict):
    count: int
    '\n    In-flight campaigns with no stored delivery row for the range. Absence is not zero delivery.\n    '
    truncated: bool
    '\n    True when `campaigns` lists fewer than `count`.\n    '
    campaigns: list[GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRowsCampaignsItem]

class GetDeliverySuccessCampaignDeliveryCoverage(TypedDict):
    inFlightCampaigns: int
    '\n    Campaigns in scope with a current media buy that was booked or running during the range.\n    '
    withoutStoredRows: GetDeliverySuccessCampaignDeliveryCoverageWithoutStoredRows

GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaName: TypeAlias = str

GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaUnit: TypeAlias = str

GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaValue: TypeAlias = str

GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaValueType: TypeAlias = Literal["decimal"]

class GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDelta(TypedDict):
    name: GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaName
    value: GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaValue
    value_type: GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaValueType
    unit: NotRequired[GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDeltaUnit]

GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaName: TypeAlias = str

GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaUnit: TypeAlias = str

GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaValue: TypeAlias = str

GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaValueType: TypeAlias = Literal["integer"]

class GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDelta(TypedDict):
    name: GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaName
    value: GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaValue
    value_type: GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaValueType
    unit: NotRequired[GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDeltaUnit]

class GetDeliveryResultReportCampaignDeliveryRowsItemAdjustmentsItem(TypedDict):
    reporting_adjustment_id: str
    adjusts_reporting_revision_id: str
    reason_code: Literal["invalid_traffic", "late_attribution", "source_correction", "mapping_correction", "commercial_adjustment", "other"]
    reason_detail: NotRequired[str]
    accounting_period: GetDeliveryResultReportCampaignDeliveryRowsItemAdjustmentsItemAccountingPeriod
    control_total_deltas: list[GetDeliverySuccessCampaignDeliveryIntegerAdjustmentDelta | GetDeliverySuccessCampaignDeliveryDecimalAdjustmentDelta]
    canonical_adjustment_sha256: NotRequired[str]
    correction_observed_at: str
    created_at: str

class GetDeliverySuccessCreativeDailyDeliveryByEventTypeItem(TypedDict):
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    event_source_id: NotRequired[str]
    count: float
    value: NotRequired[float]

class GetDeliverySuccessCreativeDailyDeliveryQuartileDataValue(TypedDict):
    q1_views: NotRequired[float]
    q2_views: NotRequired[float]
    q3_views: NotRequired[float]
    q4_views: NotRequired[float]

class GetDeliverySuccessCreativeDailyDeliveryReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessCreativeDailyDeliveryReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessCreativeDailyDeliveryReachWindowPeriod]

class GetDeliverySuccessCreativeDailyDeliveryTimeBasedViewsItem(TypedDict):
    threshold_seconds: float
    basis: Literal["play_time", "in_view"]
    views: float
    standard: NotRequired[Literal["mrc", "groupm"]]

class GetDeliverySuccessCreativeHistoryCoverageFailure(TypedDict):
    reason: str
    message: str

class GetDeliverySuccessCreativeHistoryCoverage(TypedDict):
    connectionId: str
    accountId: str
    '\n    The connection account, accounts[].id on the connection read.\n    '
    advertiserId: str
    state: Literal["queued", "running", "waiting", "complete", "failed"]
    requestedFrom: str
    coveredFrom: str | None
    coveredThrough: str | None
    campaignsRead: float
    campaignsTotal: float | None
    retryAt: NotRequired[str]
    failure: NotRequired[GetDeliverySuccessCreativeHistoryCoverageFailure]

class GetDeliveryResultReportCampaignCreativeDeliveryCoverage(TypedDict):
    mediaBuysInScope: float
    fromDate: NotRequired[str]
    throughDate: NotRequired[str]
    unread: GetDeliveryResultReportCampaignCreativeDeliveryCoverageUnread
    history: NotRequired[list[GetDeliverySuccessCreativeHistoryCoverage]]
    '\n    Each connected ad account in scope whose daily ad history is backfilled: what was asked for and the run of days covered so far. Absent when no account has one.\n    '

class GetDeliverySuccessCreativeHookRate(TypedDict):
    threshold_seconds: float
    '\n    The seconds of continuous play the early views counted, the platform\'s hook window.\n    '
    basis: Literal["play_time", "in_view"]
    '\n    AdCP\'s view-threshold-basis: whether the clock ran on playback time or in-view time. Rates on different windows or bases are not comparable.\n    '
    views: float
    '\n    Views that met the window, summed over the days that reported them.\n    '
    impressions: float
    '\n    Impressions of those same days, the rate’s denominator.\n    '
    rate: float
    '\n    views divided by impressions.\n    '

class GetDeliverySuccessCreativeDailyDelivery(TypedDict):
    impressions: NotRequired[float]
    spend: NotRequired[float]
    clicks: NotRequired[float]
    ctr: NotRequired[float]
    conversions: NotRequired[float]
    conversion_value: NotRequired[float]
    views: NotRequired[float]
    completed_views: NotRequired[float]
    reach: NotRequired[float]
    reach_unit: NotRequired[Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]]
    reach_window: NotRequired[GetDeliverySuccessCreativeDailyDeliveryReachWindow]
    frequency: NotRequired[float]
    by_event_type: NotRequired[list[GetDeliverySuccessCreativeDailyDeliveryByEventTypeItem]]
    quartile_data: NotRequired[GetDeliverySuccessCreativeDailyDeliveryQuartileDataValue | None]
    time_based_views: NotRequired[list[GetDeliverySuccessCreativeDailyDeliveryTimeBasedViewsItem]]
    date: str
    hook_rate: NotRequired[GetDeliverySuccessCreativeHookRate]

class GetDeliverySuccessCampaignCreativeDelivery(TypedDict):
    creative_id: str
    creative_name: NotRequired[str]
    impressions: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryImpressions]
    spend: NotRequired[GetDeliverySuccessCampaignCreativeDeliverySpend]
    clicks: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryClicks]
    ctr: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryCtr]
    conversions: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryConversions]
    conversion_value: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryConversionValue]
    views: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryViews]
    completed_views: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryCompletedViews]
    cpm: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryCpm]
    cost_per_click: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryCostPerClick]
    cost_per_acquisition: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryCostPerAcquisition]
    roas: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryRoas]
    quartile_data: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryQuartileData]
    time_based_views: NotRequired[GetDeliverySuccessCampaignCreativeDeliveryTimeBasedViews]
    hook_rate: NotRequired[GetDeliverySuccessCreativeHookRate]
    creative_in_library: NotRequired[bool]
    '\n    true for a creative in the advertiser\'s Library, false when Apostra or the seller assigned the id to a creative made in the platform\'s own tools. Absent when the seller did not say.\n    '
    platform_ads: NotRequired[list[GetDeliverySuccessCampaignCreativeDeliveryPlatformAdsItem]]
    first_delivery_date: NotRequired[str]
    '\n    The first day the creative delivered in any of the advertiser campaigns, over all stored history and not only the range.\n    '
    first_delivery_exact: NotRequired[bool]
    '\n    true only when history rules out earlier delivery; false means it first delivered on or before first_delivery_date.\n    '
    daily_breakdown: list[GetDeliverySuccessCreativeDailyDelivery]
    daily_breakdown_truncated: NotRequired[Literal[True]]
    daily_breakdown_truncated_before: NotRequired[str]

class GetDeliverySuccessCampaignCreativePackage(TypedDict):
    package_id: str
    currency: str | None
    by_creative: list[GetDeliverySuccessCampaignCreativeDelivery]
    by_creative_truncated: bool
    '\n    true when the seller cut this package creative list on a day in the range.\n    '

class GetDeliverySuccessCampaignCreativeMediaBuy(TypedDict):
    media_buy_id: str
    campaignId: str
    campaignName: str
    management: Literal["managed", "tracked"]
    by_package: list[GetDeliverySuccessCampaignCreativePackage]

class GetDeliverySuccessCreativeTagRollupCurrenciesItemAccountAverage(TypedDict):
    roas: NotRequired[float]
    cost_per_acquisition: NotRequired[float]
    ctr: NotRequired[float]
    cost_per_click: NotRequired[float]

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemComparisonsItemRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemComparisonsItem(TypedDict):
    first: str
    second: str
    '\n    The opposite value, or rest: the theme’s other values, or every other creative in scope for a label or a crossed cell.\n    '
    metric: Literal["roas", "cost_per_acquisition", "ctr", "cost_per_click"]
    ratio: float
    '\n    first’s figure over second’s.\n    '
    range: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemComparisonsItemRange
    p_first_better: float
    '\n    The share of resamples in which first’s figure was the better one.\n    '
    better: Literal["higher", "lower"]
    '\n    Which direction is better for this metric.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemByPeriodItem(TypedDict):
    period_start: str
    '\n    YYYY-MM-DD: the day, or the Monday of the week, cut by the range.\n    '
    creatives: float
    '\n    Creatives of this value with stored spend above zero in the period.\n    '
    spend: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerAcquisitionRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerAcquisition(TypedDict):
    value: float
    '\n    The metric over all creatives of this value together.\n    '
    range: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerAcquisitionRange
    '\n    The central 80% over resamples of distinct pictures.\n    '
    events: float
    '\n    Purchases or clicks behind it.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerClickRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerClick(TypedDict):
    value: float
    '\n    The metric over all creatives of this value together.\n    '
    range: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerClickRange
    '\n    The central 80% over resamples of distinct pictures.\n    '
    events: float
    '\n    Purchases or clicks behind it.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCtrRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCtr(TypedDict):
    value: float
    '\n    The metric over all creatives of this value together.\n    '
    range: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCtrRange
    '\n    The central 80% over resamples of distinct pictures.\n    '
    events: float
    '\n    Purchases or clicks behind it.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresRoasRange(TypedDict):
    low: float
    high: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresRoas(TypedDict):
    value: float
    '\n    The metric over all creatives of this value together.\n    '
    range: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresRoasRange
    '\n    The central 80% over resamples of distinct pictures.\n    '
    events: float
    '\n    Purchases or clicks behind it.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFigures(TypedDict):
    roas: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresRoas]
    cost_per_acquisition: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerAcquisition]
    ctr: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCtr]
    cost_per_click: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFiguresCostPerClick]

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemThin(TypedDict):
    reason: Literal["too_few_creatives"]
    min_creatives: float

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemTopCreative(TypedDict):
    creative_id: str
    creative_name: str | None
    '\n    The name the creative’s ads carry in the report, the file name on the platform; null when none has one.\n    '
    headline: NotRequired[str]
    '\n    The creative’s stored headline, as a ranked row’s copy.headline shows it. Absent when it has none.\n    '
    display_name: NotRequired[str]
    '\n    The name to show for the example ad: its headline, otherwise creative_name with the platform’s date, hash, file extension and size left off.\n    '

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItem(TypedDict):
    value: str
    creatives: float
    top_creative: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemTopCreative]
    '\n    The creative in this group that spent the most: name it as the group’s example ad, by display_name with creative_name in brackets, never one you pick yourself.\n    '
    clusters: float
    '\n    Distinct pictures: creatives that share a picture count once.\n    '
    spend: float
    by_period: NotRequired[list[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemByPeriodItem]]
    '\n    With over_time: this value’s creatives and spend in each period it delivered in, oldest first. A period with none has no entry. Chart these as sent.\n    '
    figures: GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemFigures
    '\n    Empty for a thin value; a figure with too few events is absent.\n    '
    thin: NotRequired[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItemThin]

class GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItem(TypedDict):
    theme: str
    '\n    format, people, labels, video_length, shape, call_to_action, main_colour or text_amount; or, for the one advertiser in scope, the feature_id of a grouping of its own that is ready. A grouping’s values are its own categories (yes and no for a binary one), each compared with the rest of the grouping. With cross, each value is a grouping value in a format, compared with every other creative in scope, with or without an answer or a format.\n    '
    creatives_in_theme: float
    left_out_review_band: float
    '\n    Creatives left out of this theme as not sure of.\n    '
    values: list[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemValuesItem]
    values_not_shown: NotRequired[float]
    '\n    labels, call_to_action, an advertiser grouping and a crossed grouping: values left out because over 12 are in use. The 12 on the most creatives are shown.\n    '
    comparisons: list[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItemComparisonsItem]

class GetDeliverySuccessCreativeTagRollupCurrenciesItem(TypedDict):
    currency: str | None
    creatives: float
    creatives_tagged: float
    account_average: GetDeliverySuccessCreativeTagRollupCurrenciesItemAccountAverage
    '\n    All creatives in scope, for context only.\n    '
    themes: list[GetDeliverySuccessCreativeTagRollupCurrenciesItemThemesItem]

class GetDeliverySuccessCreativeTagRollupScopeCampaignsItem(TypedDict):
    campaign_id: str
    campaign_name: str

class GetDeliverySuccessCreativeTagRollupScope(TypedDict):
    advertiser_ids: list[str]
    campaign_count: float
    campaigns: list[GetDeliverySuccessCreativeTagRollupScopeCampaignsItem]
    campaigns_truncated: bool

class GetDeliverySuccessCreativeTagRollup(TypedDict):
    method: Literal["creative_resampling"]
    seed: float
    resamples: float
    range_level: float
    min_creatives: float
    min_events: float
    max_creatives: float
    caption: str
    scope: GetDeliverySuccessCreativeTagRollupScope
    currencies: list[GetDeliverySuccessCreativeTagRollupCurrenciesItem]

GetDeliverySuccessCurrencyConversionsOmitted: TypeAlias = int

class GetDeliverySuccessDeliveryAudienceDimension(TypedDict):
    id: str
    name: str | None
    source: Literal["platform", "third_party", "unknown"]

class GetDeliverySuccessDeliveryCurrencyConversion(TypedDict):
    mediaBuyId: str
    fromCurrency: str
    '\n    The currency the spend was in before conversion. Equals toCurrency when rateSource is settlement.\n    '
    toCurrency: str
    '\n    The advertiser\'s currency.\n    '
    rate: float
    '\n    toCurrency per one fromCurrency.\n    '
    rateDate: str | None
    '\n    UTC date of the rate; null when rateSource is settlement.\n    '
    rateSource: Literal["booked", "snapshot", "settlement"]
    '\n    booked: locked when the buy was booked. snapshot: the daily rate store. settlement: the seller labelled a currency it is not paid in; the spend is taken in the one it is paid in, at rate 1.\n    '

GetDeliverySuccessCurrencyConversions: TypeAlias = "list[GetDeliverySuccessDeliveryCurrencyConversion]"

class GetDeliverySuccessDeliveryGoalProgressProjectionRange(TypedDict):
    lower: float
    upper: float
    halfWidth: float

class GetDeliverySuccessDeliveryPropertyRowDimensionsMediaBuy(TypedDict):
    id: str

class GetDeliverySuccessDeliveryPropertyRowDimensionsPackageValue(TypedDict):
    id: str

class GetDeliverySuccessDeliveryPropertyRowDimensionsProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class GetDeliverySuccessDeliveryPropertyRowDimensions(TypedDict):
    date: str
    mediaBuy: NotRequired[GetDeliverySuccessDeliveryPropertyRowDimensionsMediaBuy]
    package: NotRequired[GetDeliverySuccessDeliveryPropertyRowDimensionsPackageValue | None]
    '\n    Null when the tracker recorded no package we can map.\n    '
    property: GetDeliverySuccessDeliveryPropertyRowDimensionsProperty
    '\n    The site or app as an AdCP property identifier. Tracker rows use subdomain, domain or bundle_id, with the value as recorded, lowercased.\n    '

class GetDeliverySuccessDeliveryPropertyRowFeaturesValue(TypedDict):
    value: bool | float | str
    '\n    The score: a number, a string or a boolean.\n    '
    unit: NotRequired[str]
    '\n    Unit of a numeric value.\n    '
    confidence: NotRequired[float]
    '\n    Confidence in the value, from 0 to 1.\n    '
    measured_at: NotRequired[str]
    '\n    When the value was measured.\n    '
    expires_at: NotRequired[str]
    '\n    When the value stops counting.\n    '
    methodology_version: NotRequired[str]
    '\n    Version of the method that produced the value.\n    '

class GetDeliverySuccessDeliveryPropertyRowMetricsImpressions(TypedDict):
    value: int
    status: Literal["available"]

class GetDeliverySuccessDeliveryPropertyRowMetrics(TypedDict):
    impressions: GetDeliverySuccessDeliveryPropertyRowMetricsImpressions

class GetDeliverySuccessDeliveryPropertyScoreMatchIdentifier(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class GetDeliverySuccessDeliveryPropertyScoreMatch(TypedDict):
    basis: Literal["exact_host", "registrable_domain"]
    '\n    registrable_domain: www.site.nl uses the score saved for site.nl.\n    '
    identifier: GetDeliverySuccessDeliveryPropertyScoreMatchIdentifier

class GetDeliverySuccessDeliveryPropertyRow(TypedDict):
    dimensions: GetDeliverySuccessDeliveryPropertyRowDimensions
    metrics: GetDeliverySuccessDeliveryPropertyRowMetrics
    propertySource: Literal["tracker"]
    '\n    Counted by our impression tracker: estimated, not billable.\n    '
    billable: Literal[False]
    estimated: Literal[True]
    features: dict[str, GetDeliverySuccessDeliveryPropertyRowFeaturesValue]
    '\n    The account\'s scores in force at the end of this UTC day, by feature id; empty when none apply.\n    '
    scoreMatches: dict[str, GetDeliverySuccessDeliveryPropertyScoreMatch]
    '\n    Where each score in features is saved, by feature id.\n    '

class GetDeliverySuccessDeliveryPropertySellerSellerValue(TypedDict):
    id: str
    name: str | None

class GetDeliverySuccessDeliveryPropertySeller(TypedDict):
    seller: GetDeliverySuccessDeliveryPropertySellerSellerValue | None
    '\n    Null for buys booked across several sellers or none.\n    '
    trackerImpressions: int
    impressionsWithProperty: int
    '\n    Of trackerImpressions, those with a site, an app or both.\n    '
    fillShare: float
    '\n    impressionsWithProperty / trackerImpressions. Low means rows show where the ad ran only in part.\n    '
    sellerReportAvailable: bool
    '\n    Whether a per-property seller report was read; always false today.\n    '

class GetDeliverySuccessDeliveryPropertyReport(TypedDict):
    propertySource: Literal["tracker"]
    mediaBuysRead: int
    sellers: list[GetDeliverySuccessDeliveryPropertySeller]
    '\n    One entry per seller with tracker impressions in scope, over the whole range.\n    '

class GetDeliverySuccessDeliveryRevisionCanonicalContentDigest(TypedDict):
    algorithm: Literal["sha256"]
    value: str
    canonicalization_id: str
    canonicalization_uri: str
    canonicalization_sha256: str

GetDeliverySuccessDeliveryRevisionCoverageCoveredPackageIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageFullyCoveredMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageLimitationsItemMediaBuyId: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageLimitationsItemPackageIdsItem: TypeAlias = str

class GetDeliverySuccessDeliveryRevisionCoverageLimitationsItem(TypedDict):
    reason: Literal["offering_unsupported", "account_entitlement_unavailable", "credential_scope_insufficient", "provider_limitation", "capability_unknown"]
    media_buy_id: GetDeliverySuccessDeliveryRevisionCoverageLimitationsItemMediaBuyId
    package_ids: NotRequired[list[GetDeliverySuccessDeliveryRevisionCoverageLimitationsItemPackageIdsItem]]

GetDeliverySuccessDeliveryRevisionCoverageMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoveragePackageIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoveragePartiallyCoveredMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageUnknownMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageUnknownPackageIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageUnsupportedMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionCoverageUnsupportedPackageIdsItem: TypeAlias = str

class GetDeliverySuccessDeliveryRevisionCoverage(TypedDict):
    status: Literal["full", "partial", "none", "unknown"]
    evaluated_at: str
    media_buy_ids: list[GetDeliverySuccessDeliveryRevisionCoverageMediaBuyIdsItem]
    fully_covered_media_buy_ids: list[GetDeliverySuccessDeliveryRevisionCoverageFullyCoveredMediaBuyIdsItem]
    partially_covered_media_buy_ids: list[GetDeliverySuccessDeliveryRevisionCoveragePartiallyCoveredMediaBuyIdsItem]
    unsupported_media_buy_ids: list[GetDeliverySuccessDeliveryRevisionCoverageUnsupportedMediaBuyIdsItem]
    unknown_media_buy_ids: list[GetDeliverySuccessDeliveryRevisionCoverageUnknownMediaBuyIdsItem]
    package_ids: list[GetDeliverySuccessDeliveryRevisionCoveragePackageIdsItem]
    covered_package_ids: list[GetDeliverySuccessDeliveryRevisionCoverageCoveredPackageIdsItem]
    unsupported_package_ids: list[GetDeliverySuccessDeliveryRevisionCoverageUnsupportedPackageIdsItem]
    unknown_package_ids: list[GetDeliverySuccessDeliveryRevisionCoverageUnknownPackageIdsItem]
    limitations: list[GetDeliverySuccessDeliveryRevisionCoverageLimitationsItem]

GetDeliverySuccessDeliveryRevisionDataThrough: TypeAlias = str | None

GetDeliverySuccessDeliveryRevisionDecimalTotalName: TypeAlias = str

GetDeliverySuccessDeliveryRevisionDecimalTotalUnit: TypeAlias = str

GetDeliverySuccessDeliveryRevisionDecimalTotalValue: TypeAlias = str

GetDeliverySuccessDeliveryRevisionDecimalTotalValueType: TypeAlias = Literal["decimal"]

class GetDeliverySuccessDeliveryRevisionDecimalTotal(TypedDict):
    name: GetDeliverySuccessDeliveryRevisionDecimalTotalName
    value: GetDeliverySuccessDeliveryRevisionDecimalTotalValue
    value_type: GetDeliverySuccessDeliveryRevisionDecimalTotalValueType
    unit: NotRequired[GetDeliverySuccessDeliveryRevisionDecimalTotalUnit]

GetDeliverySuccessDeliveryRevisionControlTotalsItemValueTypeDecimal: TypeAlias = GetDeliverySuccessDeliveryRevisionDecimalTotal

GetDeliverySuccessDeliveryRevisionFinality: TypeAlias = Literal["snapshot", "official"]

GetDeliverySuccessDeliveryRevisionFinalizedAt: TypeAlias = str

GetDeliverySuccessDeliveryRevisionIntegerTotalName: TypeAlias = str

GetDeliverySuccessDeliveryRevisionIntegerTotalUnit: TypeAlias = str

GetDeliverySuccessDeliveryRevisionIntegerTotalValue: TypeAlias = str

GetDeliverySuccessDeliveryRevisionIntegerTotalValueType: TypeAlias = Literal["integer"]

class GetDeliverySuccessDeliveryRevisionIntegerTotal(TypedDict):
    name: GetDeliverySuccessDeliveryRevisionIntegerTotalName
    value: GetDeliverySuccessDeliveryRevisionIntegerTotalValue
    value_type: GetDeliverySuccessDeliveryRevisionIntegerTotalValueType
    unit: NotRequired[GetDeliverySuccessDeliveryRevisionIntegerTotalUnit]

GetDeliverySuccessDeliveryRevisionControlTotalsItemValueTypeInteger: TypeAlias = GetDeliverySuccessDeliveryRevisionIntegerTotal

GetDeliverySuccessDeliveryRevisionMediaBuyIdsItem: TypeAlias = str

GetDeliverySuccessDeliveryRevisionObservedAt: TypeAlias = str

class GetDeliverySuccessDeliveryRevisionPeriod(TypedDict):
    start: str
    end: str
    source_timezone: str

GetDeliverySuccessDeliveryRevisionReportingRevisionId: TypeAlias = str

class GetDeliverySuccessDeliveryRevision(TypedDict):
    reporting_revision_id: GetDeliverySuccessDeliveryRevisionReportingRevisionId
    revision_content_sha256: str
    report_definition_id: str
    report_definition_uri: str
    report_definition_sha256: str
    reporting_profile: str
    schema_version: str
    schema_uri: str
    schema_sha256: str
    schema_dialect: Literal["https://json-schema.org/draft/2020-12/schema"]
    schema_ref_policy: Literal["local_fragment_only"]
    account_id: str
    media_buy_ids: list[GetDeliverySuccessDeliveryRevisionMediaBuyIdsItem]
    coverage: GetDeliverySuccessDeliveryRevisionCoverage
    period: GetDeliverySuccessDeliveryRevisionPeriod
    finality: GetDeliverySuccessDeliveryRevisionFinality
    finality_basis: NotRequired[Literal["source_final", "contractual_cutoff", "stabilized"]]
    finality_policy_id: NotRequired[str]
    finalized_at: NotRequired[GetDeliverySuccessDeliveryRevisionFinalizedAt]
    observed_at: GetDeliverySuccessDeliveryRevisionObservedAt
    data_through: GetDeliverySuccessDeliveryRevisionDataThrough
    data_through_precision: Literal["exact", "lower_bound", "unknown"]
    supersedes_reporting_revision_id: NotRequired[str]
    row_count: int
    control_totals: list[GetDeliverySuccessDeliveryRevisionIntegerTotal | GetDeliverySuccessDeliveryRevisionDecimalTotal]
    canonical_content_digest: NotRequired[GetDeliverySuccessDeliveryRevisionCanonicalContentDigest]
    created_at: str
    received_at: str

GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemMetricId: TypeAlias = str

class GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemQualifierAttributionWindow(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemQualifier(TypedDict):
    viewability_standard: NotRequired[Literal["mrc", "groupm"]]
    completion_source: NotRequired[Literal["seller_attested", "vendor_attested"]]
    attribution_methodology: NotRequired[Literal["deterministic_purchase", "probabilistic", "panel_based", "modeled"]]
    attribution_window: NotRequired[GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemQualifierAttributionWindow]
    lift_dimension: NotRequired[Literal["awareness", "consideration", "favorability", "purchase_intent", "ad_recall"]]

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeStandard(TypedDict):
    scope: Literal["standard"]
    metric_id: Literal["impressions", "spend", "clicks", "ctr", "views", "completed_views", "completion_rate", "conversions", "conversion_value", "commissionable_value", "roas", "cost_per_acquisition", "new_to_brand_rate", "leads", "reach", "frequency", "grps", "engagements", "engagement_rate", "follows", "saves", "profile_visits", "viewability", "viewable_rate", "viewable_impressions", "measurable_impressions", "viewed_seconds", "viewed_seconds_percentiles", "viewed_seconds_histogram", "quartile_data", "quartile_25", "quartile_50", "quartile_75", "quartile_100", "time_based_views", "dooh_metrics", "ooh_metrics", "print_metrics", "publication", "cost_per_click", "cost_per_completed_view", "cpm", "downloads", "units_sold", "new_to_brand_units", "plays", "incremental_sales_lift", "brand_lift", "foot_traffic", "conversion_lift", "brand_search_lift"]
    qualifier: NotRequired[GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemQualifier]
    value: float
    measurable_impressions: NotRequired[float]
    viewable_impressions: NotRequired[float]
    impressions: NotRequired[float]
    completed_views: NotRequired[float]
    spend: NotRequired[float]
    conversions: NotRequired[float]
    conversion_value: NotRequired[float]
    clicks: NotRequired[float]

GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemVendorBrandId: TypeAlias = str

GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemVendorDomain: TypeAlias = str

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeVendorVendor(TypedDict):
    domain: GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemVendorDomain
    brand_id: NotRequired[GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemVendorBrandId]

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeVendor(TypedDict):
    scope: Literal["vendor"]
    vendor: GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeVendorVendor
    metric_id: GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemMetricId
    qualifier: NotRequired[GetDeliverySuccessDeliverySummaryAggregatedTotalsMetricAggregatesItemQualifier]
    value: float
    measurable_impressions: NotRequired[float]

GetDeliverySuccessDeliverySummaryAggregatedTotalsReachUnit: TypeAlias = Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotals(TypedDict):
    impressions: float
    spend: float
    clicks: NotRequired[float]
    completed_views: NotRequired[float]
    views: NotRequired[float]
    conversions: NotRequired[float]
    conversion_value: NotRequired[float]
    commissionable_value: NotRequired[float]
    roas: NotRequired[float]
    new_to_brand_rate: NotRequired[float]
    cost_per_acquisition: NotRequired[float]
    completion_rate: NotRequired[float | None]
    reach: NotRequired[float]
    reach_aggregation: NotRequired[Literal["deduplicated", "sum_of_constituent_reach"]]
    reach_unit: NotRequired[GetDeliverySuccessDeliverySummaryAggregatedTotalsReachUnit]
    frequency: NotRequired[float]
    media_buy_count: int
    metric_aggregates: NotRequired[list[GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeStandard | GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotalsMetricAggregatesItemScopeVendor]]
    metric_aggregates_truncated: NotRequired[bool]
    metric_aggregates_total_count: NotRequired[int]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemBrandLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemBrandSearchLift: TypeAlias = float

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByAudiencePagination(TypedDict):
    has_more: bool
    cursor: NotRequired[str]
    total_count: NotRequired[int]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByDevicePlatformPagination(TypedDict):
    has_more: bool
    cursor: NotRequired[str]
    total_count: NotRequired[int]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByDeviceTypePagination(TypedDict):
    has_more: bool
    cursor: NotRequired[str]
    total_count: NotRequired[int]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByPlacementPagination(TypedDict):
    has_more: bool
    cursor: NotRequired[str]
    total_count: NotRequired[int]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemClicks: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCommissionableValue: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCompletedViews: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCompletionRate: TypeAlias = float | None

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversionLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversionValue: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversions: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerAcquisition: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerClick: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerCompletedView: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCpm: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCtr: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemDownloads: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemEngagementRate: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemEngagements: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFollows: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFootTraffic: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFrequency: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemGrps: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemImpressions: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemIncrementalSalesLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemLeads: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemMeasurementSource: TypeAlias = str

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemNewToBrandRate: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemNewToBrandUnits: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemPlays: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemPricingModel: TypeAlias = Literal["cpm", "vcpm", "cpc", "cpcv", "cpv", "cpp", "cpa", "revenue_share", "flat_rate", "time"]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemProfileVisits: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReach: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachUnit: TypeAlias = Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachWindowPeriod]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemRoas: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemSaves: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemSpend: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemUnitsSold: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemViews: TypeAlias = float

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItemByPackageItem(TypedDict):
    impressions: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemImpressions]
    spend: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemSpend]
    clicks: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemClicks]
    ctr: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCtr]
    views: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemViews]
    completed_views: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCompletedViews]
    completion_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCompletionRate]
    conversions: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversions]
    conversion_value: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversionValue]
    commissionable_value: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCommissionableValue]
    roas: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemRoas]
    cost_per_acquisition: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerAcquisition]
    new_to_brand_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemNewToBrandRate]
    reach: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReach]
    frequency: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFrequency]
    grps: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemGrps]
    leads: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemLeads]
    incremental_sales_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemIncrementalSalesLift]
    brand_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemBrandLift]
    foot_traffic: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFootTraffic]
    conversion_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemConversionLift]
    brand_search_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemBrandSearchLift]
    plays: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemPlays]
    engagements: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemEngagements]
    follows: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemFollows]
    saves: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemSaves]
    profile_visits: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemProfileVisits]
    engagement_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemEngagementRate]
    cost_per_click: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerClick]
    cost_per_completed_view: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCostPerCompletedView]
    cpm: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemCpm]
    downloads: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemDownloads]
    units_sold: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemUnitsSold]
    new_to_brand_units: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemNewToBrandUnits]
    measurement_source: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemMeasurementSource]
    reach_unit: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachUnit]
    reach_window: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemReachWindow]
    by_catalog_item_truncated: NotRequired[bool]
    by_format_truncated: NotRequired[bool]
    by_creative_truncated: NotRequired[bool]
    by_keyword_truncated: NotRequired[bool]
    by_geo_truncated: NotRequired[bool]
    by_device_type_truncated: NotRequired[bool]
    by_device_type_pagination: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByDeviceTypePagination]
    by_device_platform_truncated: NotRequired[bool]
    by_device_platform_pagination: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByDevicePlatformPagination]
    by_audience_truncated: NotRequired[bool]
    by_audience_pagination: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByAudiencePagination]
    by_demographic_truncated: NotRequired[bool]
    by_demographic_suppressed: NotRequired[bool]
    by_placement_truncated: NotRequired[bool]
    by_placement_pagination: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemByPlacementPagination]
    by_property_truncated: NotRequired[bool]
    by_property_suppressed: NotRequired[bool]
    by_collection_truncated: NotRequired[bool]
    by_installment_truncated: NotRequired[bool]
    by_collection_property_truncated: NotRequired[bool]
    by_collection_property_suppressed: NotRequired[bool]
    by_installment_property_truncated: NotRequired[bool]
    by_installment_property_suppressed: NotRequired[bool]
    by_placement_property_truncated: NotRequired[bool]
    by_placement_property_suppressed: NotRequired[bool]
    by_spot_truncated: NotRequired[bool]
    package_id: str
    pacing_index: NotRequired[float]
    pricing_model: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemByPackageItemPricingModel]
    rate: NotRequired[float]
    currency: NotRequired[str]
    delivery_status: NotRequired[Literal["delivering", "not_delivering", "completed", "budget_exhausted", "flight_ended", "goal_met"]]
    paused: NotRequired[bool]
    is_final: NotRequired[bool]
    finalized_at: NotRequired[str]
    measurement_window: NotRequired[str]
    supersedes_window: NotRequired[str]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemPricingModel: TypeAlias = Literal["cpm", "vcpm", "cpc", "cpcv", "cpv", "cpp", "cpa", "revenue_share", "flat_rate", "time"]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsBrandLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsBrandSearchLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsClicks: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCommissionableValue: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCompletedViews: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCompletionRate: TypeAlias = float | None

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversionLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversionValue: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversions: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerAcquisition: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerClick: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerCompletedView: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCpm: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCtr: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsDownloads: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsEngagementRate: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsEngagements: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFollows: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFootTraffic: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFrequency: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsGrps: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsImpressions: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsIncrementalSalesLift: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsLeads: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsMeasurementSource: TypeAlias = str

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsNewToBrandRate: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsNewToBrandUnits: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsPlays: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsProfileVisits: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReach: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachUnit: TypeAlias = Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachWindowPeriod]

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsRoas: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsSaves: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsSpend: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsUnitsSold: TypeAlias = float

GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsViews: TypeAlias = float

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItemTotals(TypedDict):
    impressions: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsImpressions]
    spend: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsSpend]
    clicks: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsClicks]
    ctr: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCtr]
    views: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsViews]
    completed_views: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCompletedViews]
    completion_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCompletionRate]
    conversions: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversions]
    conversion_value: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversionValue]
    commissionable_value: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCommissionableValue]
    roas: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsRoas]
    cost_per_acquisition: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerAcquisition]
    new_to_brand_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsNewToBrandRate]
    reach: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReach]
    frequency: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFrequency]
    grps: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsGrps]
    leads: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsLeads]
    incremental_sales_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsIncrementalSalesLift]
    brand_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsBrandLift]
    foot_traffic: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFootTraffic]
    conversion_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsConversionLift]
    brand_search_lift: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsBrandSearchLift]
    plays: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsPlays]
    engagements: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsEngagements]
    follows: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsFollows]
    saves: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsSaves]
    profile_visits: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsProfileVisits]
    engagement_rate: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsEngagementRate]
    cost_per_click: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerClick]
    cost_per_completed_view: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCostPerCompletedView]
    cpm: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsCpm]
    downloads: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsDownloads]
    units_sold: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsUnitsSold]
    new_to_brand_units: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsNewToBrandUnits]
    measurement_source: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsMeasurementSource]
    reach_unit: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachUnit]
    reach_window: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemTotalsReachWindow]
    effective_rate: NotRequired[float]

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItem(TypedDict):
    media_buy_id: str
    currency: NotRequired[str]
    status: Literal["pending_creatives", "pending_start", "pending", "active", "paused", "completed", "rejected", "canceled", "failed", "reporting_delayed"]
    expected_availability: NotRequired[str]
    is_adjusted: NotRequired[bool]
    is_final: NotRequired[bool]
    finalized_at: NotRequired[str]
    pricing_model: NotRequired[GetDeliverySuccessDeliverySummaryMediaBuyDeliveriesItemPricingModel]
    pacing_index: NotRequired[float]
    totals: GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItemTotals
    by_package: list[GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItemByPackageItem]
    by_package_truncated: NotRequired[bool]
    by_package_total_count: NotRequired[int]

class GetDeliverySuccessDeliverySummaryPagination(TypedDict):
    has_more: bool
    cursor: NotRequired[str]
    total_count: NotRequired[int]

GetDeliverySuccessDeliverySummaryReportingRevisionDataThrough: TypeAlias = str | None

GetDeliverySuccessDeliverySummaryReportingRevisionFinality: TypeAlias = Literal["snapshot", "official"]

GetDeliverySuccessDeliverySummaryReportingRevisionFinalizedAt: TypeAlias = str

GetDeliverySuccessDeliverySummaryReportingRevisionObservedAt: TypeAlias = str

GetDeliverySuccessDeliverySummaryReportingRevisionReportingRevisionId: TypeAlias = str

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryReportingRevision(TypedDict):
    reporting_revision_id: GetDeliverySuccessDeliverySummaryReportingRevisionReportingRevisionId
    finality: GetDeliverySuccessDeliverySummaryReportingRevisionFinality
    data_through: GetDeliverySuccessDeliverySummaryReportingRevisionDataThrough
    observed_at: GetDeliverySuccessDeliverySummaryReportingRevisionObservedAt
    finalized_at: NotRequired[GetDeliverySuccessDeliverySummaryReportingRevisionFinalizedAt]

class GetDeliveryResultReportLiveCampaignDeliveryDeliverySummary(TypedDict):
    status: Literal["submitted", "working", "input-required", "completed", "canceled", "failed", "rejected", "auth-required", "unknown"]
    task_id: NotRequired[str]
    reporting_period: GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryReportingPeriod
    currency: NotRequired[str]
    partial_data: NotRequired[bool]
    unavailable_count: NotRequired[int]
    sequence_number: NotRequired[int]
    next_expected_at: NotRequired[str]
    pagination: NotRequired[GetDeliverySuccessDeliverySummaryPagination]
    sandbox: NotRequired[bool]
    reporting_revision: NotRequired[GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryReportingRevision]
    aggregated_totals: NotRequired[GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryAggregatedTotals]
    media_buy_deliveries: list[GetDeliveryResultReportLiveCampaignDeliveryDeliverySummaryMediaBuyDeliveriesItem]
    media_buy_deliveries_truncated: NotRequired[bool]
    media_buy_deliveries_total_count: NotRequired[int]

class GetDeliverySuccessDeliveryUnconvertedDay(TypedDict):
    currency: str
    date: str

class GetDeliverySuccessDeliveryConversion(TypedDict):
    currency: str
    rateBasis: Literal["daily"]
    rateSource: Literal["snapshot"]
    '\n    The daily rate store, crossed through USD.\n    '
    carriedForwardDays: int
    '\n    Most days any rate was carried forward, at most 7.\n    '
    unconverted: list[GetDeliverySuccessDeliveryUnconvertedDay]
    '\n    Each source currency and day with no rate, by currency then date. A row with such a day keeps its native currency and values.\n    '
    unconvertedOmitted: NotRequired[int]

class GetDeliverySuccessGetDeliveryComparisonChangesValue(TypedDict):
    previous: float | None
    current: float | None
    change: float | None
    changePercent: float | None

class GetDeliverySuccessGetDeliveryComparisonRange(TypedDict):
    startDate: str
    endDate: str

GetDeliverySuccessGetDeliveryComparisonTotalsBillingEligibility: TypeAlias = Literal["not_evaluated"]

GetDeliverySuccessGetDeliveryComparisonTotalsCurrency: TypeAlias = str | None

GetDeliverySuccessGetDeliveryComparisonTotalsDataThrough: TypeAlias = str | None

GetDeliverySuccessGetDeliveryComparisonTotalsDenomination: TypeAlias = Literal["net", "gross_buyer"]

GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusAvailable = TypedDict(
    "GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusAvailable",
    {
        "status": Required["Literal[\"available\"]"],
        "class": Required["Literal[\"SNAPSHOT\", \"OFFICIAL\"]"],
        "revision": Required["GetDeliverySuccessDeliveryRevision"],
    },
    total=False,
)

GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusNotApplicable = TypedDict(
    "GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusNotApplicable",
    {
        "status": Required["Literal[\"not_applicable\"]"],
        "class": Required["None"],
        "revision": Required["None"],
        "reason": Required["Literal[\"cumulative_margin_ledger\", \"closed_period_statement\"]"],
    },
    total=False,
)

GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusUnavailable = TypedDict(
    "GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusUnavailable",
    {
        "status": Required["Literal[\"unavailable\"]"],
        "class": Required["Literal[\"SNAPSHOT\", \"OFFICIAL\"] | None"],
        "supportedClasses": Required["list[Literal[\"SNAPSHOT\", \"OFFICIAL\"]]"],
        "revision": Required["None"],
        "reason": Required["Literal[\"revision_evidence_unavailable\", \"revision_evidence_mixed\", \"revision_unreadable\"]"],
    },
    total=False,
)

class GetDeliverySuccessGetDeliveryComparisonTotalsMetricsValueBasis(TypedDict):
    measurement_window: NotRequired[str]
    is_final: NotRequired[bool]

GetDeliverySuccessGetDeliveryComparisonTotalsRowsIncluded: TypeAlias = int

class GetDeliverySuccessGetDeliveryGoalConstraintValue(TypedDict):
    kind: Literal["spend", "impressions", "grps"]
    amount: float

class GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetCostPerVariant(TypedDict):
    kind: Literal["cost_per"]
    value: float

class GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetMaximizeValueVariant(TypedDict):
    kind: Literal["maximize_value"]

class GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetPerAdSpendVariant(TypedDict):
    kind: Literal["per_ad_spend"]
    value: float

GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTarget: TypeAlias = "GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetCostPerVariant | GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetPerAdSpendVariant | GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTargetMaximizeValueVariant"

class GetDeliverySuccessGetDeliveryGoalProgressMetricOptimizationTargetCostPerVariant(TypedDict):
    kind: Literal["cost_per"]
    value: float

class GetDeliverySuccessGetDeliveryGoalProgressMetricOptimizationTargetThresholdRateVariant(TypedDict):
    kind: Literal["threshold_rate"]
    value: float

GetDeliverySuccessGetDeliveryGoalProgressMetricOptimizationTarget: TypeAlias = "GetDeliverySuccessGetDeliveryGoalProgressMetricOptimizationTargetCostPerVariant | GetDeliverySuccessGetDeliveryGoalProgressMetricOptimizationTargetThresholdRateVariant"

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowModel: TypeAlias = Literal["last_touch", "first_touch", "linear", "time_decay", "data_driven"]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClickInterval: TypeAlias = int

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClickUnit: TypeAlias = Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClick(TypedDict):
    interval: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClickInterval
    unit: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClickUnit

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostViewInterval: TypeAlias = int

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostViewUnit: TypeAlias = Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostView(TypedDict):
    interval: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostViewInterval
    unit: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostViewUnit

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindow(TypedDict):
    post_click: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostClick]
    post_view: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowPostView]
    model: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindowModel]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalKindEventEventSourcesItem(TypedDict):
    event_source_id: str
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    custom_event_name: NotRequired[str]
    value_field: NotRequired[str]
    value_factor: NotRequired[float]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalKindEvent(TypedDict):
    kind: Literal["event"]
    event_sources: list[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalKindEventEventSourcesItem]
    target: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressEventOptimizationTarget]
    attribution_window: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalAttributionWindow]
    priority: NotRequired[int]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandId: TypeAlias = str

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorCountries: TypeAlias = list[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorDataSubjectContestation(TypedDict):
    pass

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalMetricVendorIndustries: TypeAlias = list[str]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalReachUnit: TypeAlias = Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalStandard: TypeAlias = Literal["mrc", "groupm"]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindowInterval: TypeAlias = int

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindowUnit: TypeAlias = Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindow(TypedDict):
    interval: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindowInterval
    unit: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindowUnit

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequency(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
    window: GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalTargetFrequencyWindow

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandId: TypeAlias = str

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorCountries: TypeAlias = list[str]

class GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorDataSubjectContestation(TypedDict):
    pass

GetDeliverySuccessGetDeliveryGoalProgressOptimizationGoalVendorMetricVendorIndustries: TypeAlias = list[str]

class GetDeliverySuccessGetDeliveryGoalProgressVendorMetricOptimizationTargetCostPerVariant(TypedDict):
    kind: Literal["cost_per"]
    value: float

class GetDeliverySuccessGetDeliveryGoalProgressVendorMetricOptimizationTargetThresholdRateVariant(TypedDict):
    kind: Literal["threshold_rate"]
    value: float

GetDeliverySuccessGetDeliveryGoalProgressVendorMetricOptimizationTarget: TypeAlias = "GetDeliverySuccessGetDeliveryGoalProgressVendorMetricOptimizationTargetCostPerVariant | GetDeliverySuccessGetDeliveryGoalProgressVendorMetricOptimizationTargetThresholdRateVariant"

GetDeliverySuccessGetDeliveryGoalVerdict: TypeAlias = Literal["on_pace", "complete", "under_delivery", "early_exhaustion"]

GetDeliverySuccessGetDeliveryGoalDeliveryProjectionProjectedEndState: TypeAlias = GetDeliverySuccessGetDeliveryGoalVerdict

GetDeliverySuccessGetDeliveryGoalSellerDeliveryProjectionProjectedEndState: TypeAlias = GetDeliverySuccessGetDeliveryGoalVerdict

class GetDeliverySuccessGoalProgressActualTrendItem(TypedDict):
    date: str
    value: float
    units: float
    denominatorUnits: float | None

class GetDeliverySuccessGoalProgressActual(TypedDict):
    kind: Literal["cost_per", "threshold_rate", "volume"]
    value: float
    unit: Literal["impressions", "clicks", "views", "completedViews", "conversions", "leads", "viewableImpressions", "engagements", "follows", "saves", "profileVisits", "vendorMetric"]
    units: float
    perUnits: Literal[1, 1000]
    currency: str | None
    trend: NotRequired[list[GetDeliverySuccessGoalProgressActualTrendItem]]

class GetDeliverySuccessGoalProgressCostPerTarget(TypedDict):
    kind: Literal["cost_per"]
    value: float

class GetDeliverySuccessGoalProgressFreshness(TypedDict):
    dataThrough: str | None
    reportingPeriodEnd: str | None
    nextExpectedAt: str | None
    notificationType: str | None
    sequenceNumber: float | None
    awaitingLaterReport: bool
    missingMetrics: list[str]

class GetDeliverySuccessGoalProgressMaximiseValueTarget(TypedDict):
    kind: Literal["maximize_value"]

class GetDeliverySuccessGoalProgressReturnTarget(TypedDict):
    kind: Literal["per_ad_spend"]
    value: float

class GetDeliverySuccessGoalProgressSellerAttestedBasis(TypedDict):
    kind: Literal["seller_attested"]

class GetDeliverySuccessGoalProgressThresholdRateTarget(TypedDict):
    kind: Literal["threshold_rate"]
    value: float

GetDeliverySuccessGoalProgressTarget: TypeAlias = "GetDeliverySuccessGoalProgressCostPerTarget | GetDeliverySuccessGoalProgressThresholdRateTarget | GetDeliverySuccessGoalProgressReturnTarget | GetDeliverySuccessGoalProgressMaximiseValueTarget"

class GetDeliverySuccessGoalProgressVendor(TypedDict):
    domain: str
    brandId: NotRequired[str]

class GetDeliverySuccessMediaBuyDeliveryFreshnessNotAttributed(TypedDict):
    reason: Literal["seller_media_buy_id_shared"]

class GetDeliverySuccessMediaBuyDeliveryFreshnessSellerValue(TypedDict):
    id: str
    name: str | None

class GetDeliverySuccessMediaBuyDeliveryFreshness(TypedDict):
    mediaBuyId: str
    campaignId: str | None
    seller: GetDeliverySuccessMediaBuyDeliveryFreshnessSellerValue | None
    '\n    The seller every product of the buy is bought from; null when its products name none or more than one.\n    '
    lastDayHeld: str | None
    '\n    Last UTC day (YYYY-MM-DD) Apostra holds any delivery row for, a reported zero included. Null when none.\n    '
    dueThrough: str
    '\n    The last UTC day whose delivery is due now, by the reporting schedule the buy\'s products declare: a period is due its declared delay after it ends. With no declared schedule, a day is due two days after it starts.\n    '
    overdueDays: int
    '\n    Due days inside the flight after lastDayHeld, up to dueThrough, with no delivery row.\n    '
    stale: bool
    '\n    True when overdueDays is 1 or more: the seller delivery Apostra holds is behind. Missing data, not zero delivery. Never true for a buy with notAttributed.\n    '
    partial: bool
    '\n    True when lastDayHeld has delivery for only some packages booked for the buy. This is independent of stale.\n    '
    missingPackageIds: list[str]
    '\n    Packages booked for the buy that are absent from lastDayHeld. Empty when partial is false.\n    '
    notAttributed: NotRequired[GetDeliverySuccessMediaBuyDeliveryFreshnessNotAttributed]
    '\n    Present only when the buy is left out of the delivery rows because another of the account\'s media buys has the same seller media buy id, so Apostra cannot say which of them the seller\'s delivery belongs to. Its delivery is unknown, not zero and not late: lastDayHeld is null, overdueDays is 0 and stale is false. Tell Apostra support, who fix the duplicate.\n    '

class GetDeliverySuccessDeliveryFreshness(TypedDict):
    staleMediaBuys: int
    '\n    Stale media buys in scope, listed or not.\n    '
    mediaBuys: list[GetDeliverySuccessMediaBuyDeliveryFreshness]
    '\n    Each booked media buy in scope whose flight overlaps the period, at most 50: stale buys first, most overdue first, then buys with notAttributed, then by mediaBuyId.\n    '
    mediaBuysOmitted: NotRequired[int]
    '\n    Media buys in scope left out of mediaBuys by its cap. Absent when none.\n    '

GetDeliverySuccessMetricDatumReachUnit: TypeAlias = Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]

class GetDeliverySuccessMetricDatumReachWindowPeriod(TypedDict):
    interval: int
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]

class GetDeliverySuccessMetricDatumReachWindow(TypedDict):
    kind: Literal["cumulative", "period", "rolling"]
    period: NotRequired[GetDeliverySuccessMetricDatumReachWindowPeriod]

class GetDeliverySuccessGetDeliveryComparisonTotalsMetricsValue(TypedDict):
    value: float | bool | None
    status: Literal["available", "unavailable"]
    reason: NotRequired[Literal["projected_zero", "missing", "currency_unavailable", "incomplete", "revision_unreadable", "finality_mixed", "fx_rate_unavailable", "not_additive"]]
    basis: NotRequired[GetDeliverySuccessGetDeliveryComparisonTotalsMetricsValueBasis]
    '\n    grps only: the AdCP measurement_window the points belong to and is_final. A field is absent when it is not known for every day behind the value. Points that are not final can still change, for example when C7 ratings replace C3.\n    '
    reach_unit: NotRequired[GetDeliverySuccessMetricDatumReachUnit]
    '\n    reach and frequency only: AdCP reach_unit, what the seller counted. Absent when the seller named none.\n    '
    reach_window: NotRequired[GetDeliverySuccessMetricDatumReachWindow]
    '\n    reach and frequency only: AdCP reach_window, the period the value covers. Absent when the seller declared none, which leaves the window unspecified.\n    '

GetDeliverySuccessGetDeliveryComparisonTotalsMetrics: TypeAlias = "dict[str, GetDeliverySuccessGetDeliveryComparisonTotalsMetricsValue]"

class GetDeliverySuccessGetDeliveryComparisonTotals(TypedDict):
    rowsIncluded: GetDeliverySuccessGetDeliveryComparisonTotalsRowsIncluded
    currency: GetDeliverySuccessGetDeliveryComparisonTotalsCurrency
    metrics: GetDeliverySuccessGetDeliveryComparisonTotalsMetrics
    denomination: GetDeliverySuccessGetDeliveryComparisonTotalsDenomination
    dataThrough: GetDeliverySuccessGetDeliveryComparisonTotalsDataThrough
    finality: GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusAvailable | GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusUnavailable | GetDeliverySuccessGetDeliveryComparisonTotalsFinalityStatusNotApplicable
    billingEligibility: GetDeliverySuccessGetDeliveryComparisonTotalsBillingEligibility

class GetDeliverySuccessGetDeliveryComparison(TypedDict):
    range: GetDeliverySuccessGetDeliveryComparisonRange
    totals: GetDeliverySuccessGetDeliveryComparisonTotals
    changes: dict[str, GetDeliverySuccessGetDeliveryComparisonChangesValue]

class GetDeliverySuccessMetricLabel(TypedDict):
    name: str
    '\n    The metric\'s id written as words, for example `Brand safety rate`. AdCP\'s measurement catalog carries no display name.\n    '
    unit: NotRequired[str]
    '\n    The unit the vendor\'s catalog declares for the metric, for example `percent` or `score`. Absent when the catalog does not say.\n    '
    description: NotRequired[str]
    '\n    What the vendor\'s catalog says the metric measures. Absent when the catalog does not say.\n    '

class GetDeliverySuccessPage(TypedDict):
    limit: int
    returned: int
    total: int
    truncated: bool
    consistency: Literal["live_per_call"]
    nextCursor: NotRequired[str]

GetDeliverySuccessPartialDaysOmitted: TypeAlias = int

class GetDeliverySuccessPartialDeliveryDay(TypedDict):
    mediaBuyId: str
    date: str
    missingPackageIds: list[str]
    missingPackageIdsOmitted: NotRequired[int]

GetDeliverySuccessPartialDays: TypeAlias = "list[GetDeliverySuccessPartialDeliveryDay]"

class GetDeliverySuccessPeriod(TypedDict):
    startDate: str
    endDate: str

class GetDeliverySuccessQueryFilters(TypedDict):
    inventorySourceId: NotRequired[str]
    '\n    Filter to one seller inventory source.\n    '
    advertiserId: NotRequired[str]
    '\n    Delivery: filter to one advertiser.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign delivery: filter to one campaign.\n    '
    channelGroupId: NotRequired[str]
    '\n    Campaign delivery: filter to one channel group.\n    '
    missionId: NotRequired[str]
    '\n    Campaign delivery or creative delivery: filter to the campaigns and media buys attached to one Mission (get kind \'mission\').\n    '
    buyerAccountId: NotRequired[int]
    '\n    Margin: filter to one campaign management account id.\n    '
    mediaBuyId: NotRequired[str]
    '\n    Filter to one media buy.\n    '
    packageId: NotRequired[str]
    '\n    Filter to one buyer-facing package.\n    '
    productId: NotRequired[str]
    '\n    Filter to one product.\n    '
    creativeId: NotRequired[str]
    '\n    campaign_creative_delivery: filter to one creative.\n    '
    minSpend: NotRequired[float]
    '\n    With rollup: leave out rows that spent less. No floor by default; a cpm ranking gets a server-chosen one, echoed in the answer.\n    '
    relaunch: NotRequired[Literal[True]]
    '\n    With rollup creative ranked on roas, cost_per_acquisition, ctr or cost_per_click: only the ads the server marks as worth relaunching (ads at rest: no spend for 30 days); the rest are counted in rollup.not_relaunch.\n    '
    projectId: NotRequired[str]
    '\n    Deprecated: use missionId.\n    '

class GetDeliverySuccessQueryRange(TypedDict):
    startDate: NotRequired[str]
    endDate: NotRequired[str]
    lifetime: NotRequired[Literal[True]]

class GetDeliverySuccessQuery(TypedDict):
    metrics: list[Literal["impressions", "spend", "clicks", "views", "completed_views", "quartile_100", "conversions", "leads", "conversion_value", "viewable_impressions", "measurable_impressions", "cpm", "cost_per_click", "ctr", "completion_rate", "viewable_rate", "cost_per_acquisition", "roas", "grps", "reach", "frequency", "sellBooked", "sellRealized", "buyBooked", "buyRealized", "spreadBooked", "spreadRealized", "marginBookedPct", "marginRealizedPct", "bookedComplete", "realizedComplete"]]
    dimensions: list[str]
    range: NotRequired[GetDeliverySuccessQueryRange]
    filters: GetDeliverySuccessQueryFilters

GetDeliverySuccessRowsItemAuthority: TypeAlias = Literal["seller_reported_delivery", "seller_reported_buyer_projection", "seller_spread_ledger", "synthetic_demo"]

GetDeliverySuccessRowsItemBillingEligibility: TypeAlias = Literal["not_evaluated"]

GetDeliverySuccessRowsItemCurrency: TypeAlias = str | None

GetDeliverySuccessRowsItemDataThrough: TypeAlias = str | None

GetDeliverySuccessRowsItemDenomination: TypeAlias = Literal["net", "gross_buyer", "ledger_settlement"]

class GetDeliverySuccessRowsItemDimensionsValueValue(TypedDict):
    id: str | float
    name: NotRequired[str | None]
    status: NotRequired[str]
    management: NotRequired[str]
    productId: NotRequired[str | None]
    productName: NotRequired[str | None]
    sellerPackageId: NotRequired[str | None]
    upstreamMediaBuyId: NotRequired[str]
    upstreamPackageId: NotRequired[str]

GetDeliverySuccessRowsItemDimensions: TypeAlias = "dict[str, str | float | None | list[str] | GetDeliverySuccessDeliveryAudienceDimension | GetDeliverySuccessRowsItemDimensionsValueValue]"

GetDeliverySuccessRowsItemFinality = TypedDict(
    "GetDeliverySuccessRowsItemFinality",
    {
        "status": Required["Literal[\"available\", \"unavailable\", \"not_applicable\"]"],
        "class": Required["Literal[\"SNAPSHOT\", \"OFFICIAL\"] | None"],
        "revision": Required["GetDeliverySuccessDeliveryRevision | None"],
        "reason": NotRequired["Literal[\"revision_evidence_unavailable\", \"revision_evidence_mixed\", \"revision_unreadable\", \"cumulative_margin_ledger\", \"closed_period_statement\"]"],
        "supportedClasses": NotRequired["list[Literal[\"SNAPSHOT\", \"OFFICIAL\"]]"],
    },
    total=False,
)

GetDeliverySuccessRowsItemFreshness: TypeAlias = Literal["unverified", "ledger_as_of", "unavailable"]

class GetDeliverySuccessRowsItemMetricsValueBasis(TypedDict):
    measurement_window: NotRequired[str]
    is_final: NotRequired[bool]

class GetDeliverySuccessRowsItemMetricsValue(TypedDict):
    value: float | bool | None
    status: Literal["available", "unavailable"]
    reason: NotRequired[Literal["projected_zero", "missing", "currency_unavailable", "incomplete", "revision_unreadable", "finality_mixed", "fx_rate_unavailable", "not_additive"]]
    basis: NotRequired[GetDeliverySuccessRowsItemMetricsValueBasis]
    '\n    grps only: the AdCP measurement_window the points belong to and is_final. A field is absent when it is not known for every day behind the value. Points that are not final can still change, for example when C7 ratings replace C3.\n    '
    reach_unit: NotRequired[GetDeliverySuccessMetricDatumReachUnit]
    '\n    reach and frequency only: AdCP reach_unit, what the seller counted. Absent when the seller named none.\n    '
    reach_window: NotRequired[GetDeliverySuccessMetricDatumReachWindow]
    '\n    reach and frequency only: AdCP reach_window, the period the value covers. Absent when the seller declared none, which leaves the window unspecified.\n    '

GetDeliverySuccessRowsItemMetrics: TypeAlias = "dict[str, GetDeliverySuccessRowsItemMetricsValue]"

GetDeliverySuccessRowsItemSettlementStatus: TypeAlias = str

GetDeliverySuccessRowsItemSourceOperation: TypeAlias = Literal["get_seller_reporting_metrics", "get_buyer_reporting_metrics", "get_buyer_creative_delivery_days", "get_seller_margin_reporting"]

class GetDeliverySuccessRowsItemSource(TypedDict):
    operation: GetDeliverySuccessRowsItemSourceOperation
    inventorySourceIds: list[str]
    inventorySourceIdsTotal: int
    inventorySourceIdsTruncated: bool
    revisionEvidence: Literal["available", "unavailable", "not_applicable"]

class GetDeliveryResultReportCampaignDeliveryRowsItem(TypedDict):
    dimensions: GetDeliverySuccessRowsItemDimensions
    metrics: GetDeliverySuccessRowsItemMetrics
    authority: GetDeliverySuccessRowsItemAuthority
    source: GetDeliverySuccessRowsItemSource
    currency: GetDeliverySuccessRowsItemCurrency
    denomination: GetDeliverySuccessRowsItemDenomination
    dataThrough: GetDeliverySuccessRowsItemDataThrough
    freshness: GetDeliverySuccessRowsItemFreshness
    finality: GetDeliverySuccessRowsItemFinality
    billingEligibility: GetDeliverySuccessRowsItemBillingEligibility
    settlementStatus: NotRequired[GetDeliverySuccessRowsItemSettlementStatus]
    adjustments: NotRequired[list[GetDeliveryResultReportCampaignDeliveryRowsItemAdjustmentsItem]]
    '\n    Separate AdCP corrections to this row’s committed Official revision, only when its report root names exactly one media buy. They do not change metrics or totals.\n    '

class GetDeliverySuccessRowsItem(TypedDict):
    dimensions: GetDeliverySuccessRowsItemDimensions
    metrics: GetDeliverySuccessRowsItemMetrics
    authority: GetDeliverySuccessRowsItemAuthority
    source: GetDeliverySuccessRowsItemSource
    currency: GetDeliverySuccessRowsItemCurrency
    denomination: GetDeliverySuccessRowsItemDenomination
    dataThrough: GetDeliverySuccessRowsItemDataThrough
    freshness: GetDeliverySuccessRowsItemFreshness
    finality: GetDeliverySuccessRowsItemFinality
    billingEligibility: GetDeliverySuccessRowsItemBillingEligibility
    settlementStatus: NotRequired[GetDeliverySuccessRowsItemSettlementStatus]

GetDeliverySuccessRows: TypeAlias = "list[GetDeliverySuccessRowsItem]"

GetDeliverySuccessSemanticsBillingEligibility: TypeAlias = str

GetDeliverySuccessSemanticsFinality: TypeAlias = str

GetDeliverySuccessSemanticsFreshness: TypeAlias = str

GetDeliverySuccessSemanticsGenericFallback: TypeAlias = Literal[False]

GetDeliverySuccessSemanticsMeasurement: TypeAlias = Literal["excluded"]

GetDeliverySuccessSemanticsMissingValues: TypeAlias = str

class GetDeliveryResultReportCampaignPropertyDeliverySemantics(TypedDict):
    sourceOperation: Literal["tracker_property_impressions"]
    genericFallback: GetDeliverySuccessSemanticsGenericFallback
    measurement: GetDeliverySuccessSemanticsMeasurement
    missingValues: GetDeliverySuccessSemanticsMissingValues
    freshness: GetDeliverySuccessSemanticsFreshness
    finality: GetDeliverySuccessSemanticsFinality
    billingEligibility: GetDeliverySuccessSemanticsBillingEligibility

class GetDeliveryResultReportCampaignPropertyDelivery(TypedDict):
    report: Literal["campaign_property_delivery"]
    query: GetDeliverySuccessQuery
    period: GetDeliveryResultReportCampaignPropertyDeliveryPeriod
    rows: list[GetDeliverySuccessDeliveryPropertyRow]
    page: GetDeliverySuccessPage
    semantics: GetDeliveryResultReportCampaignPropertyDeliverySemantics
    propertyDelivery: GetDeliverySuccessDeliveryPropertyReport

GetDeliverySuccessSemanticsSourceOperation: TypeAlias = Literal["get_seller_reporting_metrics", "get_buyer_reporting_metrics", "get_buyer_creative_delivery_days", "get_seller_margin_reporting"]

class GetDeliverySuccessSemantics(TypedDict):
    sourceOperation: GetDeliverySuccessSemanticsSourceOperation
    genericFallback: GetDeliverySuccessSemanticsGenericFallback
    measurement: GetDeliverySuccessSemanticsMeasurement
    missingValues: GetDeliverySuccessSemanticsMissingValues
    freshness: GetDeliverySuccessSemanticsFreshness
    finality: GetDeliverySuccessSemanticsFinality
    billingEligibility: GetDeliverySuccessSemanticsBillingEligibility

class GetDeliverySuccessSiteOutcomeVendorMetricValueBreakdown(TypedDict):
    pass

GetDeliverySuccessSiteOutcomeVendorMetricValueMetricId: TypeAlias = str

GetDeliverySuccessSiteOutcomeVendorMetricValueVendorBrandId: TypeAlias = str

GetDeliverySuccessSiteOutcomeVendorMetricValueVendorDomain: TypeAlias = str

class GetDeliverySuccessSiteOutcomeVendorMetricValueVendor(TypedDict):
    domain: GetDeliverySuccessSiteOutcomeVendorMetricValueVendorDomain
    brand_id: NotRequired[GetDeliverySuccessSiteOutcomeVendorMetricValueVendorBrandId]

class GetDeliverySuccessSiteOutcomeVendorMetricValue(TypedDict):
    metric_id: GetDeliverySuccessSiteOutcomeVendorMetricValueMetricId
    value: float
    unit: NotRequired[str]
    breakdown: NotRequired[GetDeliverySuccessSiteOutcomeVendorMetricValueBreakdown]
    vendor: GetDeliverySuccessSiteOutcomeVendorMetricValueVendor

class GetDeliverySuccessSiteOutcomesAdvertiserConnection(TypedDict):
    status: Literal["pending", "active", "unhealthy", "disconnected"]
    healthReason: str | None
    propertyTimezone: str | None

GetDeliverySuccessSiteOutcomesCostFinality: TypeAlias = Literal["provisional", "settled"]

class GetDeliverySuccessSiteOutcomesCost(TypedDict):
    value: float
    currency: str
    finality: GetDeliverySuccessSiteOutcomesCostFinality

GetDeliverySuccessSiteOutcomesMediaBuyFinality: TypeAlias = Literal["provisional", "settled"]

class GetDeliverySuccessSiteOutcomesMediaBuy(TypedDict):
    mediaBuyId: str
    daysRead: int
    daysUnavailable: int
    finality: GetDeliverySuccessSiteOutcomesMediaBuyFinality | None
    reason: Literal["no_days_read", "no_tagged_visits_found"] | None
    '\n    Why the counts are empty. no_tagged_visits_found: the seller reported clicks but Google Analytics saw no tagged visits, so the tags may not be reaching the landing page.\n    '
    vendor_metric_values: list[GetDeliverySuccessSiteOutcomeVendorMetricValue]
    costPerSession: GetDeliverySuccessSiteOutcomesCost | None
    costPerKeyEvent: GetDeliverySuccessSiteOutcomesCost | None

class GetDeliverySuccessSiteOutcomesAdvertiser(TypedDict):
    advertiserId: str
    connection: GetDeliverySuccessSiteOutcomesAdvertiserConnection
    mediaBuys: list[GetDeliverySuccessSiteOutcomesMediaBuy]
    truncated: bool

class GetDeliverySuccessSiteOutcomesSourceVendor(TypedDict):
    domain: str

class GetDeliverySuccessSiteOutcomesSource(TypedDict):
    label: Literal["Site analytics (GA4, same visit, not verified)"]
    vendor: GetDeliverySuccessSiteOutcomesSourceVendor
    billable: Literal[False]

class GetDeliverySuccessSiteOutcomes(TypedDict):
    source: GetDeliverySuccessSiteOutcomesSource
    advertisers: list[GetDeliverySuccessSiteOutcomesAdvertiser]

class GetDeliverySuccessSynthetic(TypedDict):
    scenarioId: Literal["synthetic-rolling-delivery-v1"]
    notice: Literal["Synthetic demo data only. It is unsuitable for commercial decisions."]

GetDeliverySuccessTotalsBillingEligibility: TypeAlias = Literal["not_evaluated"]

GetDeliverySuccessTotalsByFinalityItemBillingEligibility: TypeAlias = Literal["not_evaluated"]

GetDeliverySuccessTotalsByFinalityItemCurrency: TypeAlias = str | None

GetDeliverySuccessTotalsByFinalityItemDataThrough: TypeAlias = str | None

GetDeliverySuccessTotalsByFinalityItemDenomination: TypeAlias = Literal["net", "gross_buyer"]

GetDeliverySuccessTotalsByFinalityItemFinality = TypedDict(
    "GetDeliverySuccessTotalsByFinalityItemFinality",
    {
        "status": Required["Literal[\"available\", \"unavailable\", \"not_applicable\"]"],
        "class": Required["Literal[\"SNAPSHOT\", \"OFFICIAL\"] | None"],
        "revision": Required["GetDeliverySuccessDeliveryRevision | None"],
        "reason": NotRequired["Literal[\"revision_evidence_unavailable\", \"revision_evidence_mixed\", \"revision_unreadable\", \"cumulative_margin_ledger\", \"closed_period_statement\"]"],
        "supportedClasses": NotRequired["list[Literal[\"SNAPSHOT\", \"OFFICIAL\"]]"],
    },
    total=False,
)

class GetDeliverySuccessTotalsByFinalityItemMetricsValueBasis(TypedDict):
    measurement_window: NotRequired[str]
    is_final: NotRequired[bool]

class GetDeliverySuccessTotalsByFinalityItemMetricsValue(TypedDict):
    value: float | bool | None
    status: Literal["available", "unavailable"]
    reason: NotRequired[Literal["projected_zero", "missing", "currency_unavailable", "incomplete", "revision_unreadable", "finality_mixed", "fx_rate_unavailable", "not_additive"]]
    basis: NotRequired[GetDeliverySuccessTotalsByFinalityItemMetricsValueBasis]
    '\n    grps only: the AdCP measurement_window the points belong to and is_final. A field is absent when it is not known for every day behind the value. Points that are not final can still change, for example when C7 ratings replace C3.\n    '
    reach_unit: NotRequired[GetDeliverySuccessMetricDatumReachUnit]
    '\n    reach and frequency only: AdCP reach_unit, what the seller counted. Absent when the seller named none.\n    '
    reach_window: NotRequired[GetDeliverySuccessMetricDatumReachWindow]
    '\n    reach and frequency only: AdCP reach_window, the period the value covers. Absent when the seller declared none, which leaves the window unspecified.\n    '

GetDeliverySuccessTotalsByFinalityItemMetrics: TypeAlias = "dict[str, GetDeliverySuccessTotalsByFinalityItemMetricsValue]"

GetDeliverySuccessTotalsByFinalityItemRowsIncluded: TypeAlias = int

class GetDeliverySuccessTotalsByFinalityItem(TypedDict):
    rowsIncluded: GetDeliverySuccessTotalsByFinalityItemRowsIncluded
    currency: GetDeliverySuccessTotalsByFinalityItemCurrency
    metrics: GetDeliverySuccessTotalsByFinalityItemMetrics
    denomination: GetDeliverySuccessTotalsByFinalityItemDenomination
    dataThrough: GetDeliverySuccessTotalsByFinalityItemDataThrough
    finality: GetDeliverySuccessTotalsByFinalityItemFinality
    billingEligibility: GetDeliverySuccessTotalsByFinalityItemBillingEligibility

GetDeliverySuccessTotalsByFinality: TypeAlias = "list[GetDeliverySuccessTotalsByFinalityItem]"

GetDeliverySuccessTotalsCurrency: TypeAlias = str | None

GetDeliverySuccessTotalsDataThrough: TypeAlias = str | None

GetDeliverySuccessTotalsDenomination: TypeAlias = Literal["net", "gross_buyer"]

GetDeliverySuccessTotalsFinality = TypedDict(
    "GetDeliverySuccessTotalsFinality",
    {
        "status": Required["Literal[\"available\", \"unavailable\", \"not_applicable\"]"],
        "class": Required["Literal[\"SNAPSHOT\", \"OFFICIAL\"] | None"],
        "revision": Required["GetDeliverySuccessDeliveryRevision | None"],
        "reason": NotRequired["Literal[\"revision_evidence_unavailable\", \"revision_evidence_mixed\", \"revision_unreadable\", \"cumulative_margin_ledger\", \"closed_period_statement\"]"],
        "supportedClasses": NotRequired["list[Literal[\"SNAPSHOT\", \"OFFICIAL\"]]"],
    },
    total=False,
)

class GetDeliverySuccessTotalsMetricsValueBasis(TypedDict):
    measurement_window: NotRequired[str]
    is_final: NotRequired[bool]

class GetDeliverySuccessTotalsMetricsValue(TypedDict):
    value: float | bool | None
    status: Literal["available", "unavailable"]
    reason: NotRequired[Literal["projected_zero", "missing", "currency_unavailable", "incomplete", "revision_unreadable", "finality_mixed", "fx_rate_unavailable", "not_additive"]]
    basis: NotRequired[GetDeliverySuccessTotalsMetricsValueBasis]
    '\n    grps only: the AdCP measurement_window the points belong to and is_final. A field is absent when it is not known for every day behind the value. Points that are not final can still change, for example when C7 ratings replace C3.\n    '
    reach_unit: NotRequired[GetDeliverySuccessMetricDatumReachUnit]
    '\n    reach and frequency only: AdCP reach_unit, what the seller counted. Absent when the seller named none.\n    '
    reach_window: NotRequired[GetDeliverySuccessMetricDatumReachWindow]
    '\n    reach and frequency only: AdCP reach_window, the period the value covers. Absent when the seller declared none, which leaves the window unspecified.\n    '

GetDeliverySuccessTotalsMetrics: TypeAlias = "dict[str, GetDeliverySuccessTotalsMetricsValue]"

GetDeliverySuccessTotalsRowsIncluded: TypeAlias = int

class GetDeliverySuccessTotals(TypedDict):
    rowsIncluded: GetDeliverySuccessTotalsRowsIncluded
    currency: GetDeliverySuccessTotalsCurrency
    metrics: GetDeliverySuccessTotalsMetrics
    denomination: GetDeliverySuccessTotalsDenomination
    dataThrough: GetDeliverySuccessTotalsDataThrough
    finality: GetDeliverySuccessTotalsFinality
    billingEligibility: GetDeliverySuccessTotalsBillingEligibility

class GetDeliverySuccessVendorLabel(TypedDict):
    name: str
    '\n    The vendor\'s name from its brand.json, for example `Integral Ad Science`. The vendor\'s domain when the registry has no name for it.\n    '
    kind: NotRequired[Literal["measurement"]]
    '\n    What brand.json says the vendor is: `measurement` when it lists a measurement agent. Absent when it lists none or the registry could not be read.\n    '

class GetDeliverySuccessGoalProgressAdvertiserMeasuredBasis(TypedDict):
    kind: Literal["advertiser_measured"]
    vendor: GetDeliverySuccessGoalProgressVendor
    vendorLabel: NotRequired[GetDeliverySuccessVendorLabel]
    metricId: str
    metricLabel: NotRequired[GetDeliverySuccessMetricLabel]
    impressions: float

class GetDeliverySuccessGoalProgressVendorAttestedBasis(TypedDict):
    kind: Literal["vendor_attested"]
    vendor: GetDeliverySuccessGoalProgressVendor
    vendorLabel: NotRequired[GetDeliverySuccessVendorLabel]
    metricId: str
    metricLabel: NotRequired[GetDeliverySuccessMetricLabel]
    measurableImpressions: float
    coverage: float | None

GetDeliverySuccessGoalProgressBasis: TypeAlias = "GetDeliverySuccessGoalProgressSellerAttestedBasis | GetDeliverySuccessGoalProgressAdvertiserMeasuredBasis | GetDeliverySuccessGoalProgressVendorAttestedBasis"

class GetInputKindAdvertiserAccessConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindAdvertiserAccessDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindAdvertiserAccessItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindAdvertiserAccessItems(TypedDict):
    filter: NotRequired[GetInputKindAdvertiserAccessItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindAdvertiserAccessOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindAdvertiserAccessWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItems(TypedDict):
    filter: NotRequired[GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestContext(TypedDict):
    pass

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPagination(TypedDict):
    max_results: NotRequired[int]
    cursor: NotRequired[str]

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPeriod(TypedDict):
    start: str
    end: str

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipConnectionTarget: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipConnectionTarget

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipDestination: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipDestination

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItems: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItems

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestContext: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestContext

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPagination: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPagination

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPeriod: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipReportingStatusRequestPeriod

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipWindow: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipWindow

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipConnectionTarget: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipConnectionTarget

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItems: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItems

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipItemsFilter

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect

class GetInputKindAgentRecordConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindAgentRecordDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindAgentRecordItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindAgentRecordItems(TypedDict):
    filter: NotRequired[GetInputKindAgentRecordItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindAgentRecordOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindAgentRecordWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindAudienceConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindAudienceDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindAudienceItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindAudienceItems(TypedDict):
    filter: NotRequired[GetInputKindAudienceItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindAudienceOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindAudienceWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindBuyerRfpConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindBuyerRfpDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindBuyerRfpItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindBuyerRfpItems(TypedDict):
    filter: NotRequired[GetInputKindBuyerRfpItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindBuyerRfpOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindBuyerRfpWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCatalogAndEventSourceConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCatalogAndEventSourceDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCatalogAndEventSourceItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCatalogAndEventSourceItems(TypedDict):
    filter: NotRequired[GetInputKindCatalogAndEventSourceItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCatalogAndEventSourceOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCatalogAndEventSourceWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindConnectionConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindConnectionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindConnectionItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindConnectionItems(TypedDict):
    filter: NotRequired[GetInputKindConnectionItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindConnectionOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindConnectionWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdItems(TypedDict):
    filter: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdItems(TypedDict):
    filter: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCreativeEngineConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCreativeEngineDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCreativeEngineItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCreativeEngineItems(TypedDict):
    filter: NotRequired[GetInputKindCreativeEngineItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCreativeEngineOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCreativeEngineWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCreativeFormatConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCreativeFormatDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCreativeFormatItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCreativeFormatItems(TypedDict):
    filter: NotRequired[GetInputKindCreativeFormatItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCreativeFormatOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCreativeFormatWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindCreativeSessionConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindCreativeSessionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindCreativeSessionItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindCreativeSessionItems(TypedDict):
    filter: NotRequired[GetInputKindCreativeSessionItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindCreativeSessionOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindCreativeSessionWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindMaterialConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindMaterialDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindMaterialItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindMaterialItems(TypedDict):
    filter: NotRequired[GetInputKindMaterialItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindMaterialOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindMaterialWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindOfficeConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindOfficeDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindOfficeItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindOfficeItems(TypedDict):
    filter: NotRequired[GetInputKindOfficeItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindOfficeOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindOfficeWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindPrimeFunctionConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindPrimeFunctionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindPrimeFunctionItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindPrimeFunctionItems(TypedDict):
    filter: NotRequired[GetInputKindPrimeFunctionItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindPrimeFunctionOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindPrimeFunctionWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindProposalConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindProposalDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindProposalItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindProposalItems(TypedDict):
    filter: NotRequired[GetInputKindProposalItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindProposalOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindProposalWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindSellerConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindSellerDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindSellerItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindSellerItems(TypedDict):
    filter: NotRequired[GetInputKindSellerItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindSellerOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindSellerWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindSessionConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindSessionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindSessionEventConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindSessionEventDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindSessionEventItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindSessionEventItems(TypedDict):
    filter: NotRequired[GetInputKindSessionEventItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindSessionEventOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindSessionEventWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindSessionItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindSessionItems(TypedDict):
    filter: NotRequired[GetInputKindSessionItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindSessionOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindSessionWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigConnectionTarget: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigConnectionTarget

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItems(TypedDict):
    filter: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItems: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItems

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItemsFilter: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItemsFilter

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsSelect: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsSelect

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdItems(TypedDict):
    filter: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindWholesaleProductWithSourceIdConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

GetInputKindWholesaleProductConnectionTarget: TypeAlias = GetInputKindWholesaleProductWithSourceIdConnectionTarget

class GetInputKindWholesaleProductWithSourceIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindWholesaleProductWithSourceIdItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindWholesaleProductWithSourceIdItems(TypedDict):
    filter: NotRequired[GetInputKindWholesaleProductWithSourceIdItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

GetInputKindWholesaleProductItems: TypeAlias = GetInputKindWholesaleProductWithSourceIdItems

GetInputKindWholesaleProductItemsFilter: TypeAlias = GetInputKindWholesaleProductWithSourceIdItemsFilter

class GetInputKindWholesaleProductWithSourceIdOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

GetInputKindWholesaleProductOptionsSelect: TypeAlias = GetInputKindWholesaleProductWithSourceIdOptionsSelect

class GetInputKindWholesaleProductWithSourceIdWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindWorkItemConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindWorkItemDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindWorkItemItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindWorkItemItems(TypedDict):
    filter: NotRequired[GetInputKindWorkItemItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindWorkItemOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindWorkItemWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetInputKindWorkspaceFileConnectionTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

class GetInputKindWorkspaceFileDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class GetInputKindWorkspaceFileItemsFilter(TypedDict):
    ids: NotRequired[list[str]]
    '\n    Only catalog items with these exact AdCP item keys (e.g. hotel_id), up to 50.\n    '
    gtins: NotRequired[list[str]]
    '\n    Only catalog items with these exact product GTINs, up to 50.\n    '
    tags: NotRequired[list[str]]
    '\n    Only catalog items carrying any of these tags.\n    '
    category: NotRequired[str]
    '\n    Only catalog items in exactly this category.\n    '
    text: NotRequired[str]
    '\n    Only catalog items whose text contains this phrase.\n    '

class GetInputKindWorkspaceFileItems(TypedDict):
    filter: NotRequired[GetInputKindWorkspaceFileItemsFilter]
    '\n    Filters for the catalog items page; every filter given must match.\n    '
    cursor: NotRequired[str]
    '\n    The cursor from the previous catalog items page.\n    '

class GetInputKindWorkspaceFileOptionsSelect(TypedDict):
    blockKinds: NotRequired[list[Literal["heading", "paragraph", "list", "table", "caption", "speaker_notes", "ocr", "accessibility_text", "other"]]]
    '\n    Keep only text blocks of these kinds, such as heading, table, or speaker_notes.\n    '
    unitId: NotRequired[str]
    '\n    Limit text blocks, images, and usage to one page, slide, or sheet by its unit ID.\n    '
    assetKinds: NotRequired[list[Literal["photo", "illustration", "logo", "chart", "diagram", "screenshot", "background", "other"]]]
    '\n    Keep only images of these kinds, such as photo, logo, or chart.\n    '
    reusePolicies: NotRequired[list[Literal["allowed", "requires_approval", "prohibited", "unknown"]]]
    '\n    Keep only images whose reuse rights are any of these, for example allowed or requires_approval.\n    '
    assetStatuses: NotRequired[list[Literal["ready", "degraded", "failed"]]]
    '\n    Keep only images whose extraction finished as ready, degraded, or failed.\n    '

class GetInputKindWorkspaceFileWindow(TypedDict):
    before: NotRequired[int]
    '\n    Events before the hit. Default 10.\n    '
    after: NotRequired[int]
    '\n    Events after the hit. Default 10.\n    '

class GetRequestBookingNewCampaignBudget(TypedDict):
    total: float
    '\n    Money amount, more than zero.\n    '
    currency: str
    '\n    ISO 4217 currency code, such as USD.\n    '

class GetInputKindAdvertiserAccessBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindAgentRecordBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindAudienceBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindBuyerRfpBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCatalogAndEventSourceBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindConnectionBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCreativeEngineBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCreativeFormatBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindCreativeSessionBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindMaterialBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindOfficeBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindPrimeFunctionBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindProposalBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindSellerBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindSessionBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindSessionEventBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindWholesaleProductWithSourceIdBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindWorkItemBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetInputKindWorkspaceFileBookingNewCampaign(TypedDict):
    budget: GetRequestBookingNewCampaignBudget
    '\n    Total the campaign still to be made would hold.\n    '

class GetRequestBookingProposalsItemBudget(TypedDict):
    total: float
    '\n    Money amount, more than zero.\n    '
    currency: str
    '\n    ISO 4217 currency code, such as USD.\n    '

class GetInputKindAdvertiserAccessBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindAdvertiserAccessBooking(TypedDict):
    proposals: list[GetInputKindAdvertiserAccessBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindAdvertiserAccessBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipBooking(TypedDict):
    proposals: list[GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindAgentRecordBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindAgentRecordBooking(TypedDict):
    proposals: list[GetInputKindAgentRecordBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindAgentRecordBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindAudienceBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindAudienceBooking(TypedDict):
    proposals: list[GetInputKindAudienceBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindAudienceBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindBuyerRfpBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindBuyerRfpBooking(TypedDict):
    proposals: list[GetInputKindBuyerRfpBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindBuyerRfpBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCatalogAndEventSourceBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCatalogAndEventSourceBooking(TypedDict):
    proposals: list[GetInputKindCatalogAndEventSourceBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCatalogAndEventSourceBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindConnectionBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindConnectionBooking(TypedDict):
    proposals: list[GetInputKindConnectionBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindConnectionBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBooking(TypedDict):
    proposals: list[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdBooking(TypedDict):
    proposals: list[GetInputKindCreativeAndCreativeCollectionWithSourceIdBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCreativeEngineBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCreativeEngineBooking(TypedDict):
    proposals: list[GetInputKindCreativeEngineBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCreativeEngineBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCreativeFormatBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCreativeFormatBooking(TypedDict):
    proposals: list[GetInputKindCreativeFormatBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCreativeFormatBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindCreativeSessionBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindCreativeSessionBooking(TypedDict):
    proposals: list[GetInputKindCreativeSessionBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindCreativeSessionBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindMaterialBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindMaterialBooking(TypedDict):
    proposals: list[GetInputKindMaterialBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindMaterialBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindOfficeBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindOfficeBooking(TypedDict):
    proposals: list[GetInputKindOfficeBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindOfficeBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindPrimeFunctionBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindPrimeFunctionBooking(TypedDict):
    proposals: list[GetInputKindPrimeFunctionBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindPrimeFunctionBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindProposalBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindProposalBooking(TypedDict):
    proposals: list[GetInputKindProposalBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindProposalBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindSellerBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindSellerBooking(TypedDict):
    proposals: list[GetInputKindSellerBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindSellerBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindSessionBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindSessionBooking(TypedDict):
    proposals: list[GetInputKindSessionBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindSessionBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindSessionEventBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindSessionEventBooking(TypedDict):
    proposals: list[GetInputKindSessionEventBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindSessionEventBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBooking(TypedDict):
    proposals: list[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdBooking(TypedDict):
    proposals: list[GetInputKindWholesaleProductWithAdvertiserIdBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindWholesaleProductWithSourceIdBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindWholesaleProductWithSourceIdBooking(TypedDict):
    proposals: list[GetInputKindWholesaleProductWithSourceIdBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindWholesaleProductWithSourceIdBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindWorkItemBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindWorkItemBooking(TypedDict):
    proposals: list[GetInputKindWorkItemBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindWorkItemBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetInputKindWorkspaceFileBookingProposalsItem(TypedDict):
    proposalId: str
    '\n    Id of a proposal that answers this RFP.\n    '
    budget: NotRequired[GetRequestBookingProposalsItemBudget]
    '\n    The amount to book, as save_media_buy\'s budget. Send one for a proposal that states no amount.\n    '

class GetInputKindWorkspaceFileBooking(TypedDict):
    proposals: list[GetInputKindWorkspaceFileBookingProposalsItem]
    '\n    In the order you will book them.\n    '
    campaignId: NotRequired[str]
    '\n    The campaign these would be booked into.\n    '
    newCampaign: NotRequired[GetInputKindWorkspaceFileBookingNewCampaign]
    '\n    Instead of campaignId: a campaign still to be made.\n    '

class GetRequestOptionsPagesCandidates(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesCompositionReceipts(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesExtractionDiagnostics(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesProductSheet(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesRenditionBlocks(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesUsage(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetRequestOptionsPagesVisualAssets(TypedDict):
    cursor: NotRequired[str | None]
    '\n    nextCursor from the previous page of this same collection and selection; omit for the first page.\n    '
    limit: NotRequired[int]
    '\n    Rows to return in this page. The server caps visual_assets at 50 and usage at 48.\n    '

class GetInputKindAdvertiserAccessOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindAdvertiserAccessOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindAdvertiserAccessOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindAdvertiserAccessOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindAdvertiserAccess(TypedDict):
    kind: Literal["advertiser_access"]
    window: NotRequired[GetInputKindAdvertiserAccessWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindAdvertiserAccessBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindAdvertiserAccessDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindAdvertiserAccessItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindAdvertiserAccessOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindAdvertiserAccessConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptions: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptions

GetInputKindAgentAndBuyerAgentAndProjectAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptions: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptions

GetInputKindAgentAndBuyerAgentAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages: TypeAlias = GetInputKindAgentAndBuyerAgentAndMissionAndSkillAndInventorySourceAndAdvertiserAndAdvertiserGrantAndSignalAndAskAndConversationAndCampaignAndDimensionAndCreativeAssetAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAccountRelationshipOptionsPages

class GetInputKindAgentRecordOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindAgentRecordOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindAgentRecordOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindAgentRecordOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindAgentRecord(TypedDict):
    kind: Literal["agent_record"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindAgentRecordWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindAgentRecordBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindAgentRecordDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindAgentRecordItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindAgentRecordOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindAgentRecordConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindAudienceOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindAudienceOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindAudienceOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindAudienceOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindAudience(TypedDict):
    kind: Literal["audience"]
    window: NotRequired[GetInputKindAudienceWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindAudienceBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindAudienceDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindAudienceItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindAudienceOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindAudienceConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindBuyerRfpOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindBuyerRfpOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindBuyerRfpOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindBuyerRfpOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindBuyerRfp(TypedDict):
    kind: Literal["buyer_rfp"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindBuyerRfpWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindBuyerRfpBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindBuyerRfpDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindBuyerRfpItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindBuyerRfpOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindBuyerRfpConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCatalogAndEventSourceOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCatalogAndEventSourceOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCatalogAndEventSourceOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCatalogAndEventSourceOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCatalogAndEventSource(TypedDict):
    kind: Literal["catalog", "event_source"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCatalogAndEventSourceWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCatalogAndEventSourceBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindCatalogAndEventSourceDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindCatalogAndEventSourceItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCatalogAndEventSourceOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCatalogAndEventSourceConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindConnectionOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindConnectionOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindConnectionOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindConnectionOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindConnection(TypedDict):
    kind: Literal["connection"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindConnectionWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindConnectionBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindConnectionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindConnectionItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindConnectionOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindConnectionConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCreativeAndCreativeCollectionWithAdvertiserId(TypedDict):
    kind: Literal["creative", "creative_collection"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCreativeAndCreativeCollectionWithAdvertiserIdConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceIdOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCreativeAndCreativeCollectionWithSourceId(TypedDict):
    kind: Literal["creative", "creative_collection"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    destination: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCreativeAndCreativeCollectionWithSourceIdConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCreativeEngineOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCreativeEngineOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCreativeEngineOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCreativeEngineOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCreativeEngine(TypedDict):
    kind: Literal["creative_engine"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCreativeEngineWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCreativeEngineBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindCreativeEngineDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindCreativeEngineItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCreativeEngineOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCreativeEngineConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCreativeFormatOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCreativeFormatOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCreativeFormatOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCreativeFormatOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCreativeFormat(TypedDict):
    kind: Literal["creative_format"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCreativeFormatWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCreativeFormatBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindCreativeFormatDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindCreativeFormatItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCreativeFormatOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCreativeFormatConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindCreativeSessionOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindCreativeSessionOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindCreativeSessionOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindCreativeSessionOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindCreativeSession(TypedDict):
    kind: Literal["creative_session"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindCreativeSessionWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindCreativeSessionBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindCreativeSessionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindCreativeSessionItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindCreativeSessionOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindCreativeSessionConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindMaterialOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindMaterialOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindMaterialOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindMaterialOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindMaterial(TypedDict):
    kind: Literal["material"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindMaterialWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindMaterialBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindMaterialDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindMaterialItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindMaterialOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindMaterialConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindOfficeOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindOfficeOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindOfficeOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindOfficeOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindOffice(TypedDict):
    kind: Literal["office"]
    window: NotRequired[GetInputKindOfficeWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindOfficeBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindOfficeDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindOfficeItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindOfficeOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindOfficeConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindPrimeFunctionOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindPrimeFunctionOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindPrimeFunctionOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindPrimeFunctionOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindPrimeFunction(TypedDict):
    kind: Literal["prime_function"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindPrimeFunctionWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindPrimeFunctionBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindPrimeFunctionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindPrimeFunctionItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindPrimeFunctionOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindPrimeFunctionConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindProposalOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindProposalOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindProposalOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindProposalOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindProposal(TypedDict):
    kind: Literal["proposal"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindProposalWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindProposalBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindProposalDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindProposalItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindProposalOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindProposalConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindSellerOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindSellerOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindSellerOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindSellerOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindSeller(TypedDict):
    kind: Literal["seller"]
    id: NotRequired[str]
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindSellerWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindSellerBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindSellerDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "propertyClaims", "collections", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindSellerItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindSellerOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindSellerConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindSessionEventOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindSessionEventOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindSessionEventOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindSessionEventOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindSessionEvent(TypedDict):
    kind: Literal["session_event"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindSessionEventWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindSessionEventBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindSessionEventDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    items: NotRequired[GetInputKindSessionEventItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindSessionEventOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindSessionEventConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindSessionOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindSessionOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindSessionOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindSessionOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindSession(TypedDict):
    kind: Literal["session"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindSessionWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindSessionBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindSessionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindSessionItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindSessionOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindSessionConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfig(TypedDict):
    kind: Literal["source_options", "listing", "media_kit", "playbook", "business_rules", "coverage", "distribution", "notification_config"]
    id: NotRequired[str]
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfig: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfig

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptions: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptions

GetInputKindListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsPages: TypeAlias = GetInputKindSourceOptionsAndListingAndMediaKitAndPlaybookAndBusinessRulesAndCoverageAndDistributionAndNotificationConfigOptionsPages

class GetInputKindWholesaleProductWithAdvertiserIdOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindWholesaleProductWithAdvertiserIdOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindWholesaleProductWithAdvertiserId(TypedDict):
    kind: Literal["wholesale_product"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindWholesaleProductWithAdvertiserIdConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindWholesaleProductWithSourceIdOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindWholesaleProductWithSourceIdOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindWholesaleProductWithSourceIdOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindWholesaleProductWithSourceIdOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindWholesaleProductWithSourceId(TypedDict):
    kind: Literal["wholesale_product"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindWholesaleProductWithSourceIdWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindWholesaleProductWithSourceIdBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    destination: NotRequired[GetInputKindWholesaleProductWithSourceIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindWholesaleProductWithSourceIdItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindWholesaleProductWithSourceIdOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindWholesaleProductWithSourceIdConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

GetInputKindWholesaleProduct: TypeAlias = GetInputKindWholesaleProductWithSourceId

GetInputKindWholesaleProductOptions: TypeAlias = GetInputKindWholesaleProductWithSourceIdOptions

GetInputKindWholesaleProductOptionsPages: TypeAlias = GetInputKindWholesaleProductWithSourceIdOptionsPages

class GetInputKindWorkItemOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindWorkItemOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindWorkItemOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindWorkItemOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindWorkItem(TypedDict):
    kind: Literal["work_item"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindWorkItemWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindWorkItemBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindWorkItemDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindWorkItemItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindWorkItemOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindWorkItemConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '

class GetInputKindWorkspaceFileOptionsPages(TypedDict):
    candidates: NotRequired[GetRequestOptionsPagesCandidates]
    '\n    Page through the extracted facts proposed for the playbook, rules, products, or seller profile. Default 25 rows; no include needed.\n    '
    rendition_blocks: NotRequired[GetRequestOptionsPagesRenditionBlocks]
    '\n    Page through extracted text blocks in reading order. Needs include rendition_blocks; default 50 rows.\n    '
    visual_assets: NotRequired[GetRequestOptionsPagesVisualAssets]
    '\n    Page through extracted images. Needs include visual_assets; default 25 rows, at most 50.\n    '
    extraction_diagnostics: NotRequired[GetRequestOptionsPagesExtractionDiagnostics]
    '\n    Page through extraction warnings and errors. Needs include extraction_diagnostics; default 50 rows.\n    '
    composition_receipts: NotRequired[GetRequestOptionsPagesCompositionReceipts]
    '\n    Page through records of this material being used in RFP responses. Needs include composition_receipts; default 50 rows.\n    '
    usage: NotRequired[GetRequestOptionsPagesUsage]
    '\n    Page through where this material was used. Needs include usage; at most 48 rows, sent to the app rather than to you.\n    '
    product_sheet: NotRequired[GetRequestOptionsPagesProductSheet]
    '\n    Page through the rows of a product-sheet preview. Needs include product_sheet_preview.\n    '

class GetInputKindWorkspaceFileOptions(TypedDict):
    sourceRevision: NotRequired[int]
    '\n    Read this exact past source revision instead of the current one.\n    '
    renditionRevision: NotRequired[int]
    '\n    Read this rendition of the source revision; omit for the active rendition.\n    '
    pages: NotRequired[GetInputKindWorkspaceFileOptionsPages]
    '\n    Paging for each collection in a material read. A candidates page needs no include; a page for any other collection applies only when you also request its matching include.\n    '
    select: NotRequired[GetInputKindWorkspaceFileOptionsSelect]
    '\n    Narrow the text blocks, images, and usage returned. A selector is ignored for collections it does not apply to.\n    '

class GetInputKindWorkspaceFile(TypedDict):
    kind: Literal["workspace_file"]
    id: str
    '\n    The id from search or an earlier result; never guess one. For skill, an exact id the user gave also works. A brand\'s id is its domain, or domain/brand_id. Omit it for singleton kinds, audience, and a property_list report read by reportId. A work_item also needs workItemKind.\n    '
    window: NotRequired[GetInputKindWorkspaceFileWindow]
    '\n    For kind session_event: how much of the hit’s Session to read around it.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the window. Without it the reader says what the window holds.\n    '
    cursor: NotRequired[str]
    '\n    For kind session_event: a reading’s cursor, to read the events it left out.\n    '
    after: NotRequired[str]
    '\n    For kind session: pageNextAfter or resumeAfter. For buyer_rfp: sellersNextAfter from the previous read. For a plan_step with include comments: commentsNextAfter.\n    '
    booking: NotRequired[GetInputKindWorkspaceFileBooking]
    '\n    For buyer_rfp with include booking: check before save_media_buy. Send budget where none is stated.\n    '
    planLineId: NotRequired[str]
    '\n    Mission only. With include ["lineOptions"], returns only this plan line\'s options. Use it to read the options a text read left out.\n    '
    sellersAsked: NotRequired[bool]
    '\n    For buyer_rfp: true lists only the sellers that were asked, false only the sellers left out of the RFP. Omit it to read every seller. Page with the same value: a cursor is refused under another.\n    '
    through: NotRequired[str]
    '\n    For kind session, with after: the snapshotThrough from the previous read, so new events do not shift the pages.\n    '
    limit: NotRequired[int]
    '\n    For kind session: events per page, default 50. For buyer_rfp: sellers per page, default 25.\n    '
    threadStates: NotRequired[list[Literal["needs_you", "evaluating", "new", "drafted", "fixed", "no_action_needed"]]]
    '\n    For a Mission conversation: keep only thread starts in these states.\n    '
    threadGroups: NotRequired[list[Literal["needs_you", "working", "done"]]]
    '\n    For a Mission conversation: keep only thread starts in these groups (a thread shows its group).\n    '
    openThreads: NotRequired[Literal[True]]
    '\n    For a Mission conversation: keep only open threads.\n    '
    eventKinds: NotRequired[list[Literal["message", "request", "response", "action", "delivery", "note", "approval_decision", "evidence_capture", "amendment", "system", "turn_summary"]]]
    '\n    For kind session: keep only events of these kinds. A `turn_summary` is what Prime did in one turn.\n    '
    runsOf: NotRequired[str]
    '\n    For kind session: the id of a thread-starting event. Returns that thread\'s runs, 50 a page, instead of events; page with after.\n    '
    allRuns: NotRequired[bool]
    '\n    For kind session: true returns every run across the Session\'s threads, 50 a page, instead of events; page with after. Not with runsOf.\n    '
    runId: NotRequired[str]
    '\n    For kind session: a run id from a runs read. Returns that run\'s steps, oldest first, 25 a page, instead of events; page with after.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy in a seller account: the campaign management account id, needed when the media-buy id alone is ambiguous across buyers.\n    '
    memberAccountId: NotRequired[int]
    '\n    Required for kind member: the account the member belongs to, this account or a direct child.\n    '
    accountId: NotRequired[int]
    '\n    The Apostra accountId this call runs in, from get_status. On a member read without memberAccountId: deprecated, read as memberAccountId.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, creative_format, audience, collection_list, and property_list (except a report read). creative and creative_collection take this or a campaign sourceId, not both. Buyer wholesale_product: the one searched with. For seller, the advertiser to price include products for and read partnerStatus for, instead of the account.\n    '
    destination: NotRequired[GetInputKindWorkspaceFileDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    reportId: NotRequired[str]
    '\n    For kind property_list with include report: the report id returned by a save_property_list check. No list id is needed.\n    '
    identifierOffset: NotRequired[int]
    '\n    For kind property_list: where to start the next page of identifiers, from the previous read.\n    '
    identifierCategory: NotRequired[Literal["all", "unresolved", "registered"]]
    '\n    For kind property_list: which identifiers to page through: all (the default), unresolved, or registered.\n    '
    productQueryId: NotRequired[str]
    '\n    For kind seller with include products and advertiserId: the productQueryId from the previous read, to poll products that were still loading.\n    '
    productRevision: NotRequired[int]
    '\n    For kind seller, with productQueryId: the productRevision from the previous read, so only changes since then come back.\n    '
    validationRunId: NotRequired[str]
    '\n    For kind agent with include diagnostics: one validation run id taken from validationRuns.\n    '
    variantId: NotRequired[str]
    '\n    creative_session preview: a variants[].build_variant_id; omit for the saved draft.\n    '
    placement: NotRequired[Literal["facebook_feed", "instagram_feed", "facebook_stories", "instagram_stories", "facebook_reels", "instagram_reels"]]
    '\n    Meta preview placement; the default is facebook_feed. A Creative is offered only the placements its format declares.\n    '
    pageId: NotRequired[str]
    '\n    creative platform_preview: the Meta Page to preview as, as on save_media_buy. For an account with several Pages and a Creative that keeps none.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    Required for kind work_item: which queue holds it. plan_step is a campaign management account\'s plan step. modular_source also needs sourceId; the other queues take no sourceId.\n    '
    include: NotRequired[list[Literal["diagnostics", "adServerConnection", "adServerStatus", "syncHistory", "sandboxAccount", "modularReadiness", "poweredByAgent", "testRuns", "feedTemplate", "connectionContract", "capabilities", "creativeFormats", "publisherProperties", "mappingWorkspace", "mediaBuys", "proposals", "creatives", "recentActivity", "deliverySummary", "sourceIdentity", "tracking", "propertyLists", "sellerScorecard", "pulse", "progress", "testability", "creativeCoverage", "versions", "discounts", "rate_card", "price_paid", "effectiveOverlaySupport", "approvalRouting", "listing", "identity", "chatgpt", "files", "messaging", "readiness", "operating", "entitlements", "teaching", "analytics", "snapshots", "demoEvaluation", "prebid", "commitmentRecord", "scores", "discoveryCard", "booking", "decisionRecord", "briefArtifact", "brief", "products", "evaluation", "certification", "validationRuns", "webhookDeliveries", "liveStatus", "reporting_status", "pendingChange", "operations", "accounts", "brandProfile", "publicDraft", "presence", "surfaceResults", "library", "authority", "profile", "chatAgent", "paidResults", "setup", "inventory", "preview", "platform_preview", "attachTargets", "brandCheck", "creativeFit", "items", "history", "report", "mediaBilling", "usageDetail", "pricing", "contracts", "paymentMethods", "invoiceHistory", "payouts", "payable", "reads", "reasoning", "answer", "revisions", "canvas", "canvas_source", "canvas_versions", "lineOptions", "lifecycle", "capacity", "roster", "comments", "source_access", "rendition_blocks", "visual_assets", "extraction_diagnostics", "composition_receipts", "repeats", "usage", "rate_card_preview", "avails_sheet_preview", "product_sheet_preview", "wholesale_pricing_preview", "seller_account_feed_preview"]]]
    '\n    inventory_source: diagnostics,adServerConnection,adServerStatus,syncHistory,sandboxAccount,modularReadiness,feedTemplate. seller: listing, identity, commitmentRecord, scores, products, snapshots. playbook: versions, discounts. business_rules: versions, approvalRouting. agent: certification, validationRuns, diagnostics. campaign: mediaBuys, creatives, tracking, propertyLists. media_buy: products,creatives,deliverySummary,liveStatus,reporting_status,tracking. proposal: brief, products, versions, mediaBuys. advertiser: tracking, accounts, setup, canvas*. connection: inventory. catalog: items, history. material: source_access, repeats, options.pages keys but candidates. property_list: report\n    '
    items: NotRequired[GetInputKindWorkspaceFileItems]
    '\n    For kind catalog with include items: which items to return and the cursor for the next page.\n    '
    options: NotRequired[GetInputKindWorkspaceFileOptions]
    '\n    For kind material: which revision to read, paging for each collection, and selectors that narrow them.\n    '
    version: NotRequired[int]
    '\n    For kind playbook: read this past version with its content, for example to save it again as current. For business_rules, with businessRulesPolicy.\n    '
    revision: NotRequired[int]
    '\n    For kind workspace_file: the revision to read, not the current one.\n    '
    businessRulesPolicy: NotRequired[Literal["brief_acceptance", "creative_policy"]]
    '\n    For kind business_rules with version: the policy that numbers it.\n    '
    subscriptionsOffset: NotRequired[int]
    '\n    For kind notification_config: where to start the next page of notification and agent event subscriptions, which come newest first.\n    '
    connectionAccountsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of provider accounts found on the connection.\n    '
    connectionMappingsOffset: NotRequired[int]
    '\n    For kind connection: where to start the next page of advertiser-to-account mappings.\n    '
    connectionAccountId: NotRequired[str]
    '\n    Required for kind connection with include inventory: the accounts[].id whose event sources and audiences to list.\n    '
    connectionInventoryOffset: NotRequired[int]
    '\n    For kind connection with include inventory: where to start the next page, 50 per page.\n    '
    connectionInventoryObjectType: NotRequired[Literal["audience", "event_source"]]
    '\n    For kind connection with include inventory: limit the page to seller audiences or event sources.\n    '
    connectionTarget: NotRequired[GetInputKindWorkspaceFileConnectionTarget]
    '\n    For kind connection: the seller or creative engine you expect this connection to reach. The read fails if it reaches another one.\n    '
    feedbackOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of feedback, 20 per page.\n    '
    representationOffset: NotRequired[int]
    '\n    For kind rfp_turn: where to start the next page of representations, 50 per page. Not with representationCursor.\n    '
    representationCursor: NotRequired[str]
    '\n    For kind rfp_turn: the representations cursor from the previous read, which keeps pages stable. Not with representationOffset.\n    '
    audienceOffset: NotRequired[int]
    '\n    For kind audience: where to start the next page of audiences, 50 per page; default 0.\n    '
    proposalProductsCursor: NotRequired[str]
    '\n    For kind proposal with include products: the cursor from the previous products page of the same proposal.\n    '
    canvasSourceCursor: NotRequired[str]
    '\n    For include canvas_source: the nextCursor from the previous page of the same canvas.\n    '
