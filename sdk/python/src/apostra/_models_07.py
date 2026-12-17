# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict
from ._models_03 import (
    JsonValue,
)

class SaveSessionInputReportStepsItem(TypedDict):
    label: str
    '\n    The step.\n    '
    detail: NotRequired[str]
    '\n    What it did.\n    '

SaveSessionRequestClientRequestId: TypeAlias = str

SaveSessionRequestParticipantsItemPrincipalId: TypeAlias = str

class SaveSessionInputParticipantsItem(TypedDict):
    kind: Literal["human", "agent", "assistant"]
    '\n    human (a person on the account), agent (a buyer agent of the account) or assistant (the Apostra Assistant).\n    '
    userId: NotRequired[str | None]
    '\n    The person, for kind human only.\n    '
    principalId: NotRequired[SaveSessionRequestParticipantsItemPrincipalId | None]
    '\n    The buyer agent id the buyer_agent read returns, for kind agent only.\n    '
    role: NotRequired[Literal["lead", "expert", "participant"] | None]
    '\n    lead answers when nobody is addressed (exactly one per Session); expert and participant answer when addressed. Not for kind human; not needed to remove.\n    '
    inSession: bool
    '\n    true adds or changes the role; false removes.\n    '

SaveSessionRequestReportRunId: TypeAlias = str

class SaveSessionInputReport(TypedDict):
    runId: NotRequired[SaveSessionRequestReportRunId]
    '\n    The run, from the first report\'s answer; leave out on the first.\n    '
    harness: NotRequired[Literal["traycer", "claude-code", "codex"]]
    '\n    First report: the tool you work in.\n    '
    repository: NotRequired[str]
    '\n    First report: GitHub owner/name.\n    '
    brief: NotRequired[str]
    '\n    First report: what you set out to do.\n    '
    steps: NotRequired[list[SaveSessionInputReportStepsItem]]
    '\n    Steps since the last report.\n    '
    branch: NotRequired[str]
    '\n    Set once.\n    '
    pullRequestUrl: NotRequired[str]
    '\n    GitHub pull request in the repository; set once.\n    '
    outcome: NotRequired[Literal["done", "failed", "stopped"]]
    '\n    Ends the run.\n    '
    summary: NotRequired[str]
    '\n    One-line result.\n    '
    reportedSpendUsd: NotRequired[float]
    '\n    Total spend so far, as you claim it.\n    '

SaveSessionRequestRunQuestionId: TypeAlias = str

SaveSessionRequestRunRunId: TypeAlias = str

class SaveSessionInputRun(TypedDict):
    runId: SaveSessionRequestRunRunId
    '\n    A run id from a runs read.\n    '
    message: NotRequired[str]
    '\n    Told to the run as its next turn.\n    '
    questionId: NotRequired[SaveSessionRequestRunQuestionId]
    '\n    Answers the run\'s open question; needs message.\n    '
    stop: NotRequired[Literal[True]]
    '\n    Stops the run and the runs it started; sent alone.\n    '

SaveSessionRequestSessionId: TypeAlias = str

SaveSessionRequestThroughEventId: TypeAlias = str

class SaveSessionInput(TypedDict):
    action: NotRequired[Literal["record_note"]]
    '\n    Sent only to persist a private note.\n    '
    sessionId: SaveSessionRequestSessionId
    '\n    Exact accessible Session ID the change applies to.\n    '
    clientRequestId: NotRequired[SaveSessionRequestClientRequestId]
    '\n    Idempotency key for a private note or a run call.\n    '
    note: NotRequired[str]
    '\n    Private authored coaching note; never delivered to a buyer.\n    '
    throughEventId: NotRequired[SaveSessionRequestThroughEventId]
    '\n    Optional exact retained event that the note concerns.\n    '
    participants: NotRequired[list[SaveSessionInputParticipantsItem]]
    '\n    People and agents to add, remove or give a role. A Session always keeps exactly one lead.\n    '
    run: NotRequired[SaveSessionInputRun]
    '\n    Steer a run as the signed-in person. Needs clientRequestId and no other change.\n    '
    report: NotRequired[SaveSessionInputReport]
    '\n    Report your own harness run to a Project. Needs clientRequestId, no other change.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveSessionResultReport(TypedDict):
    runId: str
    status: Literal["running", "done", "failed", "stopped"]
    stepsRecorded: int
    reportedSpendUsd: float

class SaveSessionResultRunCallMessageAndAnswerTo(TypedDict):
    kind: Literal["run"]
    runId: str

class SaveSessionResultRunCallMessageAndAnswer(TypedDict):
    call: Literal["message", "answer"]
    runId: str
    messageId: str
    to: SaveSessionResultRunCallMessageAndAnswerTo
    delivery: Literal["queued"]
    runStatus: Literal["running", "waiting"]
    queuedAhead: int
    questionId: str | None

class SaveSessionResultRunCallStop(TypedDict):
    call: Literal["stop"]
    runId: str
    status: Literal["running", "waiting", "done", "stopped", "failed"]
    stoppedRunIds: list[str]

SaveSessionSuccessParticipantsItemPrincipalId: TypeAlias = str

class SaveSessionResultParticipantsItem(TypedDict):
    kind: Literal["human", "agent", "assistant"]
    userId: str | None
    principalId: SaveSessionSuccessParticipantsItemPrincipalId | None
    role: Literal["lead", "expert", "participant"] | None
    addedAt: str

SaveSessionSuccessReceiptDeliveryRef: TypeAlias = str

SaveSessionSuccessReceiptMessageEventId: TypeAlias = str

class SaveSessionResultReceiptValue(TypedDict):
    state: Literal["recorded", "queued", "sent", "failed"]
    messageEventId: SaveSessionSuccessReceiptMessageEventId
    deliveryRef: SaveSessionSuccessReceiptDeliveryRef | None

class SaveSessionResult(TypedDict):
    sessionId: str
    action: NotRequired[Literal["record_note"]]
    receipt: SaveSessionResultReceiptValue | None
    privateNoteId: str | None
    participants: NotRequired[list[SaveSessionResultParticipantsItem]]
    run: NotRequired[SaveSessionResultRunCallMessageAndAnswer | SaveSessionResultRunCallStop]
    report: NotRequired[SaveSessionResultReport]

class SaveSignalInputEligibleOperatorsItem(TypedDict):
    operator: str
    '\n    Operator domain.\n    '

class SaveSignalInputMaterialCandidate(TypedDict):
    sourceMaterialId: str
    '\n    Source Material id returned by get(material).\n    '
    sourceRevision: int
    '\n    Exact immutable Material source revision reviewed.\n    '
    candidateId: str
    '\n    Stable candidate id returned by get(material).\n    '
    advertiserRef: NotRequired[str]
    '\n    Required exact advertiser scope for advertiser-confidential Material.\n    '

class SaveSignalInputStateArchived(TypedDict):
    state: Literal["archived"]
    '\n    Use archived to delete an existing signal.\n    '
    materialCandidate: NotRequired[SaveSignalInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    sourceId: NotRequired[str]
    '\n    Ad-server source that owns it. Omit to write a seller-catalog signal.\n    '
    id: str
    '\n    Existing signal id; omit to create.\n    '
    confirmArchiveCascade: NotRequired[bool]
    '\n    Required to archive a catalog signal: it also archives targeting profiles using it.\n    '
    dryRun: NotRequired[bool]
    '\n    Managed draft, new signal only: run the save checks and the ad server check, and save nothing.\n    '
    eligibleOperators: NotRequired[list[SaveSignalInputEligibleOperatorsItem] | None]
    '\n    Curators alone allowed to see it. Replaces; [] none; null opens; omit keeps.\n    '
    confirmVisibilityImpact: NotRequired[bool]
    '\n    Required to restrict an open signal.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveSignalRequestManagedSignalDraftRangeValue(TypedDict):
    min: NotRequired[float | str | None]
    '\n    Lower bound.\n    '
    max: NotRequired[float | str | None]
    '\n    Upper bound.\n    '

SaveSignalRequestSignalAccessGrantVisibility: TypeAlias = Literal["PUBLIC", "PROPRIETARY"]

SaveSignalRequestSignalAccessUpdateVisibility: TypeAlias = Literal["PUBLIC", "PROPRIETARY"]

class SaveSignalRequestSignalConfigEntryValueValue(TypedDict):
    pass

class SaveSignalRequestSignalConfigEntry(TypedDict):
    key: str
    '\n    Path to one setting: dotted names, [n] for a list item, ["a.b"] for a name with a dot or bracket, e.g. `groups[0].criteria[0].keyId`.\n    '
    value: str | float | bool | list[str] | None | SaveSignalRequestSignalConfigEntryValueValue
    '\n    A string, number, boolean, list of strings, null, or an empty object.\n    '

SaveSignalRequestCatalogSignalDraftMetadata: TypeAlias = "list[SaveSignalRequestSignalConfigEntry]"

SaveSignalRequestManagedSignalDraftAdapterConfig: TypeAlias = "list[SaveSignalRequestSignalConfigEntry]"

SaveSignalRequestSignalPricingOptionAppliesToOutputFormatIdsItem: TypeAlias = dict[str, object]

class SaveSignalRequestSignalPricingOptionModelCustomMetadata(TypedDict):
    summary_for_operator: NotRequired[str]
    '\n    One line the operator sees for this price.\n    '

SaveSignalRequestSignalPricingOptionPricingOptionId: TypeAlias = str

class SaveSignalRequestSignalPricingOptionModelCpm(TypedDict):
    pricing_option_id: SaveSignalRequestSignalPricingOptionPricingOptionId
    model: Literal["cpm"]
    '\n    Fixed price per thousand impressions.\n    '
    cpm: float
    '\n    Price per thousand impressions.\n    '
    currency: str
    '\n    ISO 4217 currency code.\n    '

class SaveSignalRequestSignalPricingOptionModelCustom(TypedDict):
    pricing_option_id: SaveSignalRequestSignalPricingOptionPricingOptionId
    model: Literal["custom"]
    '\n    Pricing agreed outside the standard models.\n    '
    description: str
    '\n    How the price works.\n    '
    metadata: SaveSignalRequestSignalPricingOptionModelCustomMetadata
    '\n    Operator-facing notes on the price.\n    '
    currency: NotRequired[str]
    '\n    ISO 4217 currency code.\n    '

class SaveSignalRequestSignalPricingOptionModelFlatFee(TypedDict):
    pricing_option_id: SaveSignalRequestSignalPricingOptionPricingOptionId
    model: Literal["flat_fee"]
    '\n    Flat fee per period.\n    '
    amount: float
    '\n    Fee for the period.\n    '
    period: Literal["monthly", "quarterly", "annual", "campaign"]
    '\n    Billing period.\n    '
    currency: str
    '\n    ISO 4217 currency code.\n    '

class SaveSignalRequestSignalPricingOptionModelPerUnit(TypedDict):
    pricing_option_id: SaveSignalRequestSignalPricingOptionPricingOptionId
    model: Literal["per_unit"]
    '\n    Price per unit of something else.\n    '
    unit: str
    '\n    What one unit is.\n    '
    unit_price: float
    '\n    Price of one unit.\n    '
    currency: str
    '\n    ISO 4217 currency code.\n    '

class SaveSignalRequestSignalPricingOptionModelPercentOfMedia(TypedDict):
    pricing_option_id: SaveSignalRequestSignalPricingOptionPricingOptionId
    model: Literal["percent_of_media"]
    '\n    Percentage of media spend.\n    '
    percent: float
    '\n    Percentage of media spend, 0 to 100.\n    '
    max_cpm: NotRequired[float]
    '\n    Cap on the resulting price per thousand impressions.\n    '
    currency: str
    '\n    ISO 4217 currency code.\n    '

SaveSignalRequestSignalPricingOption: TypeAlias = "SaveSignalRequestSignalPricingOptionModelCpm | SaveSignalRequestSignalPricingOptionModelPercentOfMedia | SaveSignalRequestSignalPricingOptionModelFlatFee | SaveSignalRequestSignalPricingOptionModelPerUnit | SaveSignalRequestSignalPricingOptionModelCustom"

class SaveSignalRequestManagedSignalDraft(TypedDict):
    kind: Literal["managed"]
    '\n    A signal on an ad-server source. Send sourceId. A write fully replaces the signal, so send every field you keep.\n    '
    signalId: str
    '\n    Stable id: letters, numbers, _ and -.\n    '
    name: str
    '\n    Display name.\n    '
    valueType: Literal["binary", "categorical", "numeric"]
    '\n    binary, categorical or numeric.\n    '
    adapterConfig: SaveSignalRequestManagedSignalDraftAdapterConfig
    '\n    The ad-server mapping as entries, one per setting: key is its path (`kind`, `groups[0].criteria[0].keyId`), e.g. key `kind`, value `audience_segment`.\n    '
    description: NotRequired[str | None]
    '\n    What the signal is.\n    '
    categories: NotRequired[list[str]]
    '\n    Values when valueType is categorical.\n    '
    range: NotRequired[SaveSignalRequestManagedSignalDraftRangeValue | None]
    '\n    Bounds when valueType is numeric.\n    '
    targetingDimension: NotRequired[str | None]
    '\n    What it narrows: `age` for an age signal, `property` for a property signal, else e.g. `audience`.\n    '
    ageDetermination: NotRequired[Literal["survey_based", "assumptive", "user_provided", "user_verified"]]
    '\n    Required for an age signal.\n    '
    dataProvider: NotRequired[str | None]
    '\n    Who supplies the data.\n    '
    tags: NotRequired[list[str]]
    '\n    Free labels.\n    '
    pricing_options: NotRequired[list[SaveSignalRequestSignalPricingOption]]
    '\n    Price to layer this signal onto a buy.\n    '

class SaveSignalRequestSignalAccessGrant(TypedDict):
    advertiserId: str
    '\n    Apostra advertiser id.\n    '
    visibility: SaveSignalRequestSignalAccessGrantVisibility
    price: NotRequired[SaveSignalRequestSignalPricingOption]
    '\n    Price for this advertiser.\n    '

class SaveSignalRequestSignalAccessUpdate(TypedDict):
    accessId: int
    '\n    Id of the grant to change.\n    '
    visibility: NotRequired[SaveSignalRequestSignalAccessUpdateVisibility]
    price: NotRequired[SaveSignalRequestSignalPricingOption]
    '\n    New price for this advertiser.\n    '

class SaveSignalRequestCatalogSignalDraft(TypedDict):
    kind: Literal["catalog"]
    '\n    A signal in the seller catalog. Omit sourceId. Create needs signalId and keyType; an update changes name, description, countries, isLive or access.\n    '
    signalId: NotRequired[str]
    '\n    Your own stable id; fixed once registered.\n    '
    name: NotRequired[str]
    '\n    Display name; needed to create.\n    '
    description: NotRequired[str]
    '\n    What the signal is.\n    '
    keyType: NotRequired[list[Literal["country", "region", "metro", "topic", "eidr", "gracenote", "isrc", "gtin", "rss_guid", "isbn", "url", "url_hash", "custom", "maid", "rampid", "rampid_derived", "hashed_email", "hashed_phone", "id5", "uid2", "euid", "pairid"]]]
    '\n    What it is keyed on; fixed once registered. All context keys or all identity keys.\n    '
    countries: NotRequired[list[str] | None]
    '\n    ISO country codes it is limited to; null lifts the limit.\n    '
    metadata: NotRequired[SaveSignalRequestCatalogSignalDraftMetadata]
    '\n    Your own notes as entries; fixed once registered.\n    '
    agentId: NotRequired[str]
    '\n    External signals agent that registered it; fixed once registered.\n    '
    isLive: NotRequired[bool]
    '\n    Whether buyers can use it.\n    '
    access: NotRequired[list[SaveSignalRequestSignalAccessGrant]]
    '\n    Grants at create. To change them use addAccess.\n    '
    addAccess: NotRequired[list[SaveSignalRequestSignalAccessGrant]]
    '\n    Grants to add to a registered signal.\n    '
    updateAccess: NotRequired[list[SaveSignalRequestSignalAccessUpdate]]
    '\n    Grants to change on a registered signal.\n    '
    archiveAccess: NotRequired[list[int]]
    '\n    accessId values to archive.\n    '

class SaveSignalInputWithDraft(TypedDict):
    materialCandidate: NotRequired[SaveSignalInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    sourceId: NotRequired[str]
    '\n    Ad-server source that owns it. Omit to write a seller-catalog signal.\n    '
    id: NotRequired[str]
    '\n    Existing signal id; omit to create.\n    '
    draft: SaveSignalRequestManagedSignalDraft | SaveSignalRequestCatalogSignalDraft
    '\n    Signal. `kind` chooses the shape: managed (with sourceId) or catalog (without).\n    '
    state: NotRequired[Literal["active", "archived"]]
    '\n    Use archived to delete an existing signal.\n    '
    confirmArchiveCascade: NotRequired[bool]
    '\n    Required to archive a catalog signal: it also archives targeting profiles using it.\n    '
    dryRun: NotRequired[bool]
    '\n    Managed draft, new signal only: run the save checks and the ad server check, and save nothing.\n    '
    eligibleOperators: NotRequired[list[SaveSignalInputEligibleOperatorsItem] | None]
    '\n    Curators alone allowed to see it. Replaces; [] none; null opens; omit keeps.\n    '
    confirmVisibilityImpact: NotRequired[bool]
    '\n    Required to restrict an open signal.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveSignalInput: TypeAlias = "SaveSignalInputWithDraft | SaveSignalInputStateArchived"

SaveSignalRequestSignalPricingOptionSaveSignalRequestSignalPricingOptionModelCpm: TypeAlias = SaveSignalRequestSignalPricingOptionModelCpm

SaveSignalRequestSignalPricingOptionSaveSignalRequestSignalPricingOptionModelCustom: TypeAlias = SaveSignalRequestSignalPricingOptionModelCustom

SaveSignalRequestSignalPricingOptionSaveSignalRequestSignalPricingOptionModelFlatFee: TypeAlias = SaveSignalRequestSignalPricingOptionModelFlatFee

SaveSignalRequestSignalPricingOptionSaveSignalRequestSignalPricingOptionModelPerUnit: TypeAlias = SaveSignalRequestSignalPricingOptionModelPerUnit

SaveSignalRequestSignalPricingOptionSaveSignalRequestSignalPricingOptionModelPercentOfMedia: TypeAlias = SaveSignalRequestSignalPricingOptionModelPercentOfMedia

SaveSignalSuccessSaveSignalSuccessCreatedObject: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessCreated(TypedDict):
    outcome: Literal["created"]
    action: Literal["created"]
    object: SaveSignalSuccessSaveSignalSuccessCreatedObject

SaveSignalSuccessSaveSignalSuccessDeletedObject: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessDeleted(TypedDict):
    outcome: Literal["deleted"]
    action: Literal["deleted"]
    object: SaveSignalSuccessSaveSignalSuccessDeletedObject

SaveSignalSuccessSaveSignalSuccessUnchangedObject: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessUnchanged(TypedDict):
    outcome: Literal["unchanged"]
    action: Literal["unchanged"]
    object: SaveSignalSuccessSaveSignalSuccessUnchangedObject

SaveSignalSuccessSaveSignalSuccessUpdatedObject: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessUpdated(TypedDict):
    outcome: Literal["updated"]
    action: Literal["updated"]
    object: SaveSignalSuccessSaveSignalSuccessUpdatedObject

SaveSignalSuccessSaveSignalSuccessValidatedWarningsItem: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessValidated(TypedDict):
    outcome: Literal["validated"]
    saved: Literal[False]
    dryRun: Literal[True]
    valid: Literal[True]
    sourceId: str
    signalId: str | None
    warnings: list[SaveSignalSuccessSaveSignalSuccessValidatedWarningsItem]

class SaveSignalSuccessSaveSignalSuccessValidationFailedErrorsItem(TypedDict):
    code: str
    message: str

SaveSignalSuccessSaveSignalSuccessValidationFailedWarningsItem: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSaveSignalSuccessValidationFailed(TypedDict):
    outcome: Literal["validation_failed"]
    saved: Literal[False]
    dryRun: Literal[True]
    valid: Literal[False]
    refused: Literal["validation_failed"]
    sourceId: str
    signalId: str | None
    errors: list[SaveSignalSuccessSaveSignalSuccessValidationFailedErrorsItem]
    warnings: list[SaveSignalSuccessSaveSignalSuccessValidationFailedWarningsItem]

SaveSignalSuccessSellerSaveCandidateReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSellerSaveCandidateReplayed(TypedDict):
    outcome: Literal["candidate_replayed"]
    action: Literal["unchanged"]
    idempotentReplay: Literal[True]
    materialReceipt: SaveSignalSuccessSellerSaveCandidateReplayedMaterialReceipt

SaveSignalSuccessSellerSaveReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveSignalSuccessSellerSaveReplayed(TypedDict):
    outcome: Literal["save_replayed"]
    action: Literal["unchanged"]
    destinationSaveReplayed: Literal[False]
    materialReceipt: SaveSignalSuccessSellerSaveReplayedMaterialReceipt

SaveSignalResult: TypeAlias = "SaveSignalSuccessSaveSignalSuccessCreated | SaveSignalSuccessSaveSignalSuccessUpdated | SaveSignalSuccessSaveSignalSuccessDeleted | SaveSignalSuccessSaveSignalSuccessUnchanged | SaveSignalSuccessSaveSignalSuccessValidated | SaveSignalSuccessSaveSignalSuccessValidationFailed | SaveSignalSuccessSellerSaveCandidateReplayed | SaveSignalSuccessSellerSaveReplayed"

class SaveWholesaleProductInputCollectionsItem(TypedDict):
    publisher_domain: str
    '\n    Publisher domain.\n    '
    collection_ids: NotRequired[list[str]]
    '\n    Show ids from its adagents.json.\n    '

class SaveWholesaleProductInputFixedTargetingValueGeoValue(TypedDict):
    geo_countries: list[str]
    '\n    Restrict delivery to specific countries. ISO 3166-1 alpha-2 codes (e.g., \'US\', \'GB\', \'DE\').\n    '

class SaveWholesaleProductInputFormatOptionsItem(TypedDict):
    format_option_id: NotRequired[str]
    '\n    Publisher catalog id. Required when publisher_domain is set.\n    '
    publisher_domain: NotRequired[str]
    '\n    Lower-case publisher catalog namespace for format_option_id. Omit for a product-local format.\n    '
    format_kind: Literal["image", "html5", "display_tag", "image_carousel", "video_hosted", "video_vast", "audio_hosted", "audio_vast", "audio_daast", "sponsored_placement", "native_in_feed", "responsive_creative", "agent_placement", "seller_rendered_stateful_display", "coordinated_placements", "custom"]
    '\n    Canonical AdCP creative format kind.\n    '
    applies_to_channels: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]]]
    '\n    Subset of the product\'s channels this format applies to. Omit it and the format applies to every channel on the product.\n    '
    canonical_formats_only: NotRequired[bool]
    '\n    AdCP: this format has no v1 projection, so no v1 format_id is derived for it.\n    '
    display_name: NotRequired[str]
    '\n    The seller\'s own name for this format.\n    '
    experimental: NotRequired[bool]
    '\n    AdCP: this declaration may not work as declared. Buyers should preflight it.\n    '
    format_shape: NotRequired[str]
    '\n    AdCP: the recognized shape of a custom format.\n    '
    sample_render_url: NotRequired[str]
    '\n    Public HTTPS page showing a sample render of this format.\n    '
    seller_preference: NotRequired[Literal["preferred", "accepted", "discouraged"]]
    '\n    AdCP\'s soft routing hint within the product\'s accepted formats.\n    '
    technical_requirements_complete: NotRequired[bool]
    '\n    AdCP: the declaration states every technical creative constraint.\n    '
    format_schema: NotRequired[JsonValue]
    '\n    AdCP: URI and digest of a custom format\'s schema.\n    '
    locale_policy: NotRequired[JsonValue]
    '\n    AdCP: the seller\'s creative-locale constraint for this format.\n    '
    macro_resolution_capabilities: NotRequired[JsonValue]
    '\n    AdCP: the macros the ad server fills for this format. The ad server declares them; a read returns them.\n    '
    tracker_execution_contract: NotRequired[JsonValue]
    '\n    AdCP: the trackers this format accepts and initiates.\n    '
    params: dict[str, JsonValue]
    '\n    Canonical constraints, checked against the kind\'s AdCP params. Publisher formats must equal or narrow the catalog declaration.\n    '

class SaveWholesaleProductInputHoldPolicyValue(TypedDict):
    available: bool
    '\n    Whether a hold is offered.\n    '
    min_duration: NotRequired[str]
    '\n    Minimum hold duration.\n    '
    max_duration: NotRequired[str]
    '\n    Maximum initial hold duration.\n    '
    extendable: NotRequired[bool]
    '\n    Whether a hold can be extended.\n    '
    max_total_duration: NotRequired[str]
    '\n    Maximum total hold duration.\n    '
    rankable: NotRequired[bool]
    '\n    Whether holds may be ranked.\n    '

class SaveWholesaleProductInputIncludedAgeSignalDemographicPredicateAge(TypedDict):
    min: int
    '\n    Youngest age reached, 18-120.\n    '
    max: int
    '\n    Oldest age reached, 18-120.\n    '
    include_unknown: bool
    '\n    Also reaches people of unknown age.\n    '

class SaveWholesaleProductInputIncludedAgeSignalDemographicPredicate(TypedDict):
    age: SaveWholesaleProductInputIncludedAgeSignalDemographicPredicateAge
    '\n    Closed range of whole ages, 18-120.\n    '

class SaveWholesaleProductInputIncludedAgeSignalValue(TypedDict):
    demographic_predicate: SaveWholesaleProductInputIncludedAgeSignalDemographicPredicate
    '\n    AdCP demographic_predicate with a closed age range.\n    '
    age_determination_bases: list[Literal["verified", "declared"]]
    '\n    How ages are known: verified or declared. Never inferred.\n    '
    data_provider: str
    '\n    Who supplied the age data.\n    '
    signal_id: NotRequired[str]
    '\n    Defaults to age_<min>_<max>.\n    '
    name: NotRequired[str]
    '\n    Defaults to \'Ages <min>-<max>\'.\n    '

class SaveWholesaleProductInputInstallmentsItemCollectionRef(TypedDict):
    publisher_domain: str
    '\n    Publisher domain.\n    '
    collection_id: str
    '\n    Show id.\n    '

class SaveWholesaleProductInputInstallmentsItem(TypedDict):
    installment_id: str
    '\n    Episode id.\n    '
    collection_ref: NotRequired[SaveWholesaleProductInputInstallmentsItemCollectionRef]
    '\n    Its show.\n    '
    scheduled_at: NotRequired[str]
    '\n    Air time, ISO 8601.\n    '

class SaveWholesaleProductInputMaterialCandidate(TypedDict):
    sourceMaterialId: str
    '\n    Source Material id returned by get(material).\n    '
    sourceRevision: int
    '\n    Exact immutable Material source revision reviewed.\n    '
    candidateId: str
    '\n    Stable candidate id returned by get(material).\n    '
    advertiserRef: NotRequired[str]
    '\n    Required exact advertiser scope for advertiser-confidential Material.\n    '

class SaveWholesaleProductInputPricingOptionsItemParametersTimeUnitWeek(TypedDict):
    time_unit: Literal["week"]
    '\n    Whole weeks.\n    '
    min_duration: NotRequired[int]
    '\n    Minimum weeks.\n    '
    max_duration: NotRequired[int]
    '\n    Maximum weeks.\n    '
    ext: NotRequired[JsonValue]
    '\n    AdCP extensions.\n    '

class SaveWholesaleProductInputPricingOptionsItemParametersTypeDooh(TypedDict):
    type: Literal["dooh"]
    '\n    DOOH pricing.\n    '
    sov_percentage: float
    '\n    Share of voice, percent.\n    '
    slot_span: NotRequired[int]
    '\n    Consecutive slots.\n    '
    loop_position: NotRequired[str]
    '\n    Loop position.\n    '
    loop_duration_seconds: NotRequired[int]
    '\n    Loop duration in seconds.\n    '
    min_plays_per_hour: NotRequired[int]
    '\n    Minimum hourly plays.\n    '
    venue_package: NotRequired[str]
    '\n    Venue package.\n    '
    duration_hours: NotRequired[float]
    '\n    Duration in hours.\n    '
    daypart: NotRequired[str]
    '\n    Daypart.\n    '
    estimated_impressions: NotRequired[int]
    '\n    Estimated impressions.\n    '
    ext: NotRequired[JsonValue]
    '\n    AdCP extensions.\n    '

class SaveWholesaleProductInputPricingOptionsItem(TypedDict):
    pricing_model: Literal["cpm", "vcpm", "cpc", "cpcv", "cpv", "cpp", "cpa", "revenue_share", "flat_rate", "time"]
    '\n    AdCP pricing model. A source sells only the models its ad server books.\n    '
    currency: str
    '\n    Your settlement currency.\n    '
    fixed_price: NotRequired[float]
    '\n    Price per unit of the model. Omit for an auction.\n    '
    floor_price: NotRequired[float]
    '\n    Auction floor per unit, in this currency. Not with fixed_price.\n    '
    parameters: NotRequired[SaveWholesaleProductInputPricingOptionsItemParametersTimeUnitWeek | SaveWholesaleProductInputPricingOptionsItemParametersTypeDooh]
    '\n    AdCP time or DOOH flat-rate parameters, when the source supports them.\n    '
    min_spend_per_package: NotRequired[float]
    '\n    Least spend per package, in this currency.\n    '

SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItemKeyId: TypeAlias = str

SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItemValueIdsItem: TypeAlias = str

class SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItem(TypedDict):
    key_id: SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItemKeyId
    '\n    Synced GAM key id.\n    '
    value_ids: list[SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItemValueIdsItem]
    '\n    Synced GAM value ids; any matches.\n    '

SaveWholesaleProductRequestFixedTargetingKeyValuesExclude: TypeAlias = "list[SaveWholesaleProductRequestFixedTargetingKeyValuesExcludeItem] | None"

SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItemKeyId: TypeAlias = str

SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItemValueIdsItem: TypeAlias = str

class SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItem(TypedDict):
    key_id: SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItemKeyId
    '\n    Synced GAM key id.\n    '
    value_ids: list[SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItemValueIdsItem]
    '\n    Synced GAM value ids; any matches.\n    '

SaveWholesaleProductRequestFixedTargetingKeyValuesInclude: TypeAlias = "list[SaveWholesaleProductRequestFixedTargetingKeyValuesIncludeItem] | None"

class SaveWholesaleProductInputFixedTargetingValueKeyValuesValue(TypedDict):
    include: NotRequired[SaveWholesaleProductRequestFixedTargetingKeyValuesInclude]
    '\n    Keys every line item targets (IS). null removes.\n    '
    exclude: NotRequired[SaveWholesaleProductRequestFixedTargetingKeyValuesExclude]
    '\n    Keys every line item excludes (IS_NOT). null removes.\n    '

class SaveWholesaleProductInputFixedTargetingValue(TypedDict):
    geo: NotRequired[SaveWholesaleProductInputFixedTargetingValueGeoValue | None]
    '\n    Countries every line item runs in. null removes.\n    '
    key_values: NotRequired[SaveWholesaleProductInputFixedTargetingValueKeyValuesValue | None]
    '\n    GAM key-values; one entry per key. null removes both lists.\n    '

class SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeAll(TypedDict):
    publisher_domain: str
    '\n    Required here: the sales agent takes one publisher domain per selector.\n    '
    publisher_domains: NotRequired[list[str]]
    selection_type: Literal["all"]

class SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeById(TypedDict):
    publisher_domain: str
    '\n    Required here: the sales agent takes one publisher domain per selector.\n    '
    selection_type: Literal["by_id"]
    property_ids: list[str]

class SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeByTag(TypedDict):
    publisher_domain: str
    '\n    Required here: the sales agent takes one publisher domain per selector.\n    '
    publisher_domains: NotRequired[list[str]]
    selection_type: Literal["by_tag"]
    property_tags: list[str]

class SaveWholesaleProductRequestWholesaleInventorySettingEntryValueValue(TypedDict):
    pass

class SaveWholesaleProductRequestWholesaleInventorySettingEntry(TypedDict):
    key: str
    '\n    Path to one setting: dotted names, [n] for a list item, ["a.b"] for a name with a dot or bracket, e.g. `groups[0].criteria[0].keyId`.\n    '
    value: str | float | bool | list[str] | None | SaveWholesaleProductRequestWholesaleInventorySettingEntryValueValue
    '\n    A string, number, boolean, list of strings, null, or an empty object.\n    '

SaveWholesaleProductRequestWholesaleFormatBindingAdapterConfig: TypeAlias = "list[SaveWholesaleProductRequestWholesaleInventorySettingEntry]"

class SaveWholesaleProductRequestWholesaleFormatBinding(TypedDict):
    format_option_id: str
    '\n    The `format_option_id` of the format option it binds.\n    '
    adapter_config: NotRequired[SaveWholesaleProductRequestWholesaleFormatBindingAdapterConfig]
    '\n    Ad-server creative setup as entries, e.g. key `roadblocking`, value `as_many_as_possible`.\n    '

SaveWholesaleProductRequestWholesaleInventorySelectorOptions: TypeAlias = "list[SaveWholesaleProductRequestWholesaleInventorySettingEntry]"

class SaveWholesaleProductRequestWholesaleInventorySelector(TypedDict):
    selector_type: str
    '\n    What the selector names, such as `ad_unit` or `placement`. The adapter declares its types.\n    '
    external_id: str
    '\n    The ad server id of the selected object.\n    '
    name: NotRequired[str | None]
    '\n    Display name of the selected object.\n    '
    options: NotRequired[SaveWholesaleProductRequestWholesaleInventorySelectorOptions]
    '\n    Adapter options as entries, e.g. key `include_descendants`, value true. Omit for none.\n    '

class SaveWholesaleProductRequestWholesaleInventoryExecution(TypedDict):
    adapter: str
    '\n    The source\'s ad-server adapter, e.g. `google_ad_manager`.\n    '
    selectors: NotRequired[list[SaveWholesaleProductRequestWholesaleInventorySelector]]
    '\n    The ad-server objects the product sells.\n    '
    format_bindings: NotRequired[list[SaveWholesaleProductRequestWholesaleFormatBinding]]
    '\n    How each accepted format becomes an ad-server creative.\n    '

class SaveWholesaleProductRequestWholesaleInventory(TypedDict):
    execution: NotRequired[SaveWholesaleProductRequestWholesaleInventoryExecution | None]
    '\n    How the ad server runs the product. Needed to create. A change replaces it whole; omit or null keeps it.\n    '
    publisher_properties: NotRequired[list[SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeAll | SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeById | SaveWholesaleProductRequestWholesaleInventoryPublisherPropertiesItemSelectionTypeByTag]]
    '\n    Publisher scope buyers see, as AdCP publisher selectors. A change replaces it whole; [] clears it.\n    '

class SaveWholesaleProductInput(TypedDict):
    materialCandidate: NotRequired[SaveWholesaleProductInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    sourceId: str
    '\n    Inventory source from `search`, not an ESA connection id.\n    '
    id: NotRequired[str]
    '\n    Product to change; omit to create. Omitted fields stay unchanged.\n    '
    name: NotRequired[str]
    '\n    Buyer-facing product name.\n    '
    description: NotRequired[str]
    '\n    Buyer-facing description.\n    '
    status: NotRequired[Literal["draft", "active", "archived"]]
    '\n    `draft` is hidden; `active` is discoverable when eligible; `archived` is off market.\n    '
    deliveryType: NotRequired[Literal["guaranteed", "non_guaranteed"]]
    '\n    Every price sells under it. Required on create with pricingOptions.\n    '
    channels: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]]]
    '\n    AdCP channels. Required on create; omit keeps them.\n    '
    inventory: NotRequired[SaveWholesaleProductRequestWholesaleInventory]
    '\n    Ad-server selectors to sell and publisher scope. A create needs `execution.adapter`.\n    '
    formatOptions: NotRequired[list[SaveWholesaleProductInputFormatOptionsItem]]
    '\n    Canonical format: format_kind and params; publisher entries need publisher_domain and format_option_id.\n    '
    pricingOptions: NotRequired[list[SaveWholesaleProductInputPricingOptionsItem]]
    '\n    Price offers, replaced whole. Omitting them yields an auction with no floor.\n    '
    includedAgeSignal: NotRequired[SaveWholesaleProductInputIncludedAgeSignalValue | None]
    '\n    Fixed age cohort every impression reaches (AdCP included signal). null clears; omit keeps.\n    '
    audienceEvidence: NotRequired[list[dict[str, JsonValue]] | None]
    '\n    AdCP 3.2 audience_evidence entries: planning evidence, never targeting. null clears; omit keeps.\n    '
    fixedTargeting: NotRequired[SaveWholesaleProductInputFixedTargetingValue | None]
    '\n    GAM: geo and key_values include/exclude on every line item. Each part: omit keeps, null removes.\n    '
    overlaySupport: NotRequired[dict[str, JsonValue] | None]
    '\n    AdCP overlay_support a buyer may set; omit geo for none. null follows the ad server.\n    '
    videoPlacementTypes: NotRequired[list[Literal["instream", "accompanying_content", "interstitial", "standalone"]]]
    '\n    AdCP video placement types. [] clears; omit keeps.\n    '
    eligibleAccountIds: NotRequired[list[str] | None]
    '\n    Allowed buyer accountIds. Replaces all; null opens to all; omit keeps.\n    '
    confirmVisibilityImpact: NotRequired[bool]
    '\n    Required to restrict an open live product, hiding it from other buyers.\n    '
    collections: NotRequired[list[SaveWholesaleProductInputCollectionsItem] | None]
    '\n    AdCP collections: the shows sold. [] = not disclosed. null clears; omit keeps.\n    '
    installments: NotRequired[list[SaveWholesaleProductInputInstallmentsItem] | None]
    '\n    Episodes sold with collection_ref. null clears; omit keeps.\n    '
    collectionTargetingAllowed: NotRequired[bool | None]
    '\n    AdCP: buyers may buy some of the shows. Only if the ad server books that. null clears.\n    '
    holdPolicy: NotRequired[SaveWholesaleProductInputHoldPolicyValue | None]
    '\n    AdCP hold_policy. Refused with available: true unless the source can hold. null clears.\n    '
    dryRun: NotRequired[bool]
    '\n    Create only: validate without writing; GAM returns lineItemTargeting.\n    '
    delete: NotRequired[Literal[True]]
    '\n    Permanently delete an archived product; cannot be undone.\n    '
    confirmName: NotRequired[str]
    '\n    Delete only: exact stored product name.\n    '
    prebidIntegrationActive: NotRequired[bool]
    '\n    Declare that the Scope3 Prebid module runs on this product\'s inventory. Set true only if installed.\n    '
    sourceMaterialId: NotRequired[str]
    '\n    Library file (mat_ id) this change was read from.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Repeat with the key approval_required returned to read the outcome.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessDeleted(TypedDict):
    outcome: Literal["deleted"]
    saved: Literal[True]
    deleted: Literal[True]
    action: Literal["deleted"]
    sourceId: str
    id: str
    name: str
    previousStatus: str

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessRefused(TypedDict):
    outcome: Literal["refused"]
    saved: Literal[False]
    deleted: Literal[False]
    sourceId: str
    id: str
    refused: str

SaveWholesaleProductSuccessSaveWholesaleProductSuccessSavedWarningsItem: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessSaved(TypedDict):
    outcome: Literal["saved"]
    saved: Literal[True]
    created: bool
    sourceId: str
    id: NotRequired[str]
    status: str
    pricingStatus: str | None
    warnings: list[SaveWholesaleProductSuccessSaveWholesaleProductSuccessSavedWarningsItem]
    eligibleAccountIds: NotRequired[list[str] | None]

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessUnchanged(TypedDict):
    outcome: Literal["unchanged"]
    saved: Literal[False]
    deleted: Literal[False]
    sourceId: str
    id: str
    action: Literal["unchanged"]

SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedLineItemTargeting: TypeAlias = dict[str, JsonValue]

SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedSelectorOptionsAddedItem: TypeAlias = dict[str, JsonValue]

SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedWarningsItem: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidated(TypedDict):
    outcome: Literal["validated"]
    saved: Literal[False]
    dryRun: Literal[True]
    valid: Literal[True]
    sourceId: str
    warnings: list[SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedWarningsItem]
    lineItemTargeting: NotRequired[SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedLineItemTargeting]
    selectorOptionsAdded: NotRequired[list[SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidatedSelectorOptionsAddedItem]]

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailedErrorsItem(TypedDict):
    code: str
    message: str

SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailedWarningsItem: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailed(TypedDict):
    outcome: Literal["validation_failed"]
    saved: Literal[False]
    refused: Literal["validation_failed"]
    sourceId: str
    errors: list[SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailedErrorsItem]
    warnings: list[SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailedWarningsItem]

SaveWholesaleProductSuccessSellerSaveCandidateReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSellerSaveCandidateReplayed(TypedDict):
    outcome: Literal["candidate_replayed"]
    action: Literal["unchanged"]
    idempotentReplay: Literal[True]
    materialReceipt: SaveWholesaleProductSuccessSellerSaveCandidateReplayedMaterialReceipt

SaveWholesaleProductSuccessSellerSaveCatalogChangeApprovalRequiredApproval: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSellerSaveCatalogChangeApprovalRequired(TypedDict):
    outcome: Literal["approval_required"]
    action: Literal["approval_required"]
    message: str
    approval: SaveWholesaleProductSuccessSellerSaveCatalogChangeApprovalRequiredApproval
    idempotencyKey: str

SaveWholesaleProductSuccessSellerSaveReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveWholesaleProductSuccessSellerSaveReplayed(TypedDict):
    outcome: Literal["save_replayed"]
    action: Literal["unchanged"]
    destinationSaveReplayed: Literal[False]
    materialReceipt: SaveWholesaleProductSuccessSellerSaveReplayedMaterialReceipt

SaveWholesaleProductResult: TypeAlias = "SaveWholesaleProductSuccessSaveWholesaleProductSuccessSaved | SaveWholesaleProductSuccessSaveWholesaleProductSuccessDeleted | SaveWholesaleProductSuccessSaveWholesaleProductSuccessUnchanged | SaveWholesaleProductSuccessSaveWholesaleProductSuccessRefused | SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidationFailed | SaveWholesaleProductSuccessSaveWholesaleProductSuccessValidated | SaveWholesaleProductSuccessSellerSaveCatalogChangeApprovalRequired | SaveWholesaleProductSuccessSellerSaveCandidateReplayed | SaveWholesaleProductSuccessSellerSaveReplayed"

class SaveWorkItemInputGamCleanup(TypedDict):
    mode: Literal["archive", "manual"]
    '\n    archive: the platform re-checks and archives the order. manual: you cleaned it up in GAM.\n    '
    orderId: str
    '\n    The order id from the work item, as your confirmation.\n    '
    note: NotRequired[str]
    '\n    Required for manual: what you did in GAM.\n    '

class SaveWorkItemInputReassign(TypedDict):
    userId: str
    '\n    The user to hold the review. Ids are in the routing read.\n    '

class SaveWorkItemInputStepsItemRepeatValue(TypedDict):
    on: NotRequired[list[Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]]]
    '\n    The weekdays it repeats on; a new step needs a dueAt on one.\n    '
    until: NotRequired[str | None]
    '\n    The last date, or null for none.\n    '
    state: NotRequired[Literal["active", "paused", "ended"]]
    '\n    active resumes, ended ends; only the server pauses.\n    '
    reason: NotRequired[str | None]
    '\n    Ignored.\n    '

class SaveWorkItemInputStepsItemWaitingOn(TypedDict):
    party: Literal["person", "partner", "agent"]
    '\n    person: a person on the Project. partner: the sellers. agent: the Prime.\n    '

class SaveWorkItemInputStepsItem(TypedDict):
    id: NotRequired[str]
    '\n    An existing step, from search. Omit it to create a step; the server mints the id.\n    '
    title: NotRequired[str]
    '\n    A new step: one line. It never changes afterwards.\n    '
    waitingOn: NotRequired[SaveWorkItemInputStepsItemWaitingOn]
    '\n    Who the step waits on. Required on a new step.\n    '
    dueAt: NotRequired[str | None]
    '\n    The planned date, YYYY-MM-DD in UTC. null clears it on an existing step.\n    '
    stepType: NotRequired[Literal["account-ready", "align-objective", "gather-materials", "research-past-campaigns", "write-brief", "send-brief", "collect-answers", "another-round", "decide-plan-split", "place-buys", "creatives", "measurement", "launch", "first-report", "outcome-data", "optimise", "wrap-up"]]
    '\n    A new step: its type, when it has one.\n    '
    doneWhen: NotRequired[str | None]
    '\n    What ends the step, one line of up to 200 characters. null clears it on an existing step.\n    '
    assignedTo: NotRequired[str | None]
    '\n    A Project person\'s user id; null clears the assignment.\n    '
    status: NotRequired[Literal["completed", "cancelled"]]
    '\n    End an existing step: completed, or cancelled to drop it. An ended step is not reopened.\n    '
    repeat: NotRequired[SaveWorkItemInputStepsItemRepeatValue | None]
    '\n    A weekly routine, saved alone. On an existing step it changes the routine; null ends it.\n    '

class SaveWorkItemRequestModularDailyDelivery(TypedDict):
    date: str
    '\n    Calendar day, YYYY-MM-DD.\n    '
    impressions: int
    '\n    Impressions delivered that day.\n    '
    spend: float
    '\n    Spend that day, in the report currency.\n    '

class SaveWorkItemRequestWorkItemResultEntry(TypedDict):
    key: str
    '\n    A key from the work item `requiredResultFields`, for example `upstream.campaignId`.\n    '
    value: str | float | list[str | SaveWorkItemRequestModularDailyDelivery]
    '\n    A string or number, a list of strings, or for `reporting.dailyBreakdown` the daily delivery rows.\n    '

class SaveWorkItemInput(TypedDict):
    kind: Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "plan_step"]
    '\n    Workstream owning this item.\n    '
    id: NotRequired[str]
    '\n    Work-item identifier from search or get. Required for every kind but plan_step.\n    '
    projectId: NotRequired[str]
    '\n    For plan_step: the Project whose plan this changes.\n    '
    clientRequestId: NotRequired[str]
    '\n    For plan_step: a key of yours. A repeated create makes no second step and answers unchanged.\n    '
    steps: NotRequired[list[SaveWorkItemInputStepsItem]]
    '\n    For plan_step: one to 12 steps, saved together or not at all; at most 100 steps stay open in a Project.\n    '
    sourceId: NotRequired[str]
    '\n    Required for `modular_source`; copy it from search.\n    '
    status: NotRequired[Literal["approved", "rejected", "completed"]]
    '\n    Desired terminal state for this kind. Required unless you send reassign.\n    '
    reassign: NotRequired[SaveWorkItemInputReassign]
    '\n    Move an open creative_review or media_buy_approval to another person, with no status. Waits for an administrator to approve on our site.\n    '
    reviewerNotes: NotRequired[str]
    '\n    Note preserved with the decision. Required for `contract_conflict`: your reason for the overrule.\n    '
    expectedContentDigest: NotRequired[str]
    '\n    Required for `creative_review`; copy contentDigest from the exact search or get result.\n    '
    gamCleanup: NotRequired[SaveWorkItemInputGamCleanup]
    '\n    Required for `gam_cleanup`.\n    '
    result: NotRequired[list[SaveWorkItemRequestWorkItemResultEntry]]
    '\n    Modular completion fields named by requiredResultFields, one entry per field. Never secrets.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveWorkItemSuccessSaveWorkItemSuccessApprovalRequiredApproval(TypedDict):
    id: str
    kind: str
    state: str
    url: str
    expiresAt: str

class SaveWorkItemSuccessSaveWorkItemSuccessApprovalRequired(TypedDict):
    outcome: Literal["approval_required"]
    action: Literal["approval_required"]
    message: str
    approval: SaveWorkItemSuccessSaveWorkItemSuccessApprovalRequiredApproval
    idempotencyKey: NotRequired[str]

class SaveWorkItemSuccessSaveWorkItemSuccessCreatedActionEvidence(TypedDict):
    basis: Literal["unproven"]
    reason: str

SaveWorkItemSuccessSaveWorkItemSuccessCreatedObject: TypeAlias = dict[str, JsonValue]

SaveWorkItemSuccessSaveWorkItemSuccessCreatedResumeDue: TypeAlias = bool

class SaveWorkItemSuccessSaveWorkItemSuccessCreated(TypedDict):
    outcome: Literal["created"]
    action: Literal["created"]
    object: SaveWorkItemSuccessSaveWorkItemSuccessCreatedObject
    actionEvidence: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessCreatedActionEvidence]
    resumeDue: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessCreatedResumeDue]

class SaveWorkItemSuccessSaveWorkItemSuccessUnchangedActionEvidence(TypedDict):
    basis: Literal["unproven"]
    reason: str

SaveWorkItemSuccessSaveWorkItemSuccessUnchangedObject: TypeAlias = dict[str, JsonValue]

SaveWorkItemSuccessSaveWorkItemSuccessUnchangedResumeDue: TypeAlias = bool

class SaveWorkItemSuccessSaveWorkItemSuccessUnchanged(TypedDict):
    outcome: Literal["unchanged"]
    action: Literal["unchanged"]
    object: SaveWorkItemSuccessSaveWorkItemSuccessUnchangedObject
    actionEvidence: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessUnchangedActionEvidence]
    resumeDue: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessUnchangedResumeDue]

class SaveWorkItemSuccessSaveWorkItemSuccessUpdatedActionEvidence(TypedDict):
    basis: Literal["unproven"]
    reason: str

SaveWorkItemSuccessSaveWorkItemSuccessUpdatedObject: TypeAlias = dict[str, JsonValue]

SaveWorkItemSuccessSaveWorkItemSuccessUpdatedResumeDue: TypeAlias = bool

class SaveWorkItemSuccessSaveWorkItemSuccessUpdated(TypedDict):
    outcome: Literal["updated"]
    action: Literal["updated"]
    object: SaveWorkItemSuccessSaveWorkItemSuccessUpdatedObject
    actionEvidence: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessUpdatedActionEvidence]
    resumeDue: NotRequired[SaveWorkItemSuccessSaveWorkItemSuccessUpdatedResumeDue]

SaveWorkItemResult: TypeAlias = "SaveWorkItemSuccessSaveWorkItemSuccessCreated | SaveWorkItemSuccessSaveWorkItemSuccessUpdated | SaveWorkItemSuccessSaveWorkItemSuccessUnchanged | SaveWorkItemSuccessSaveWorkItemSuccessApprovalRequired"

class SaveWorkspaceFileInput(TypedDict):
    id: str
    '\n    The workspace file, from search or get.\n    '
    expectedRevision: int
    '\n    revision from the last read; a stale one is refused.\n    '
    restoreRevision: NotRequired[int]
    '\n    An earlier revision to restore: its bytes become a new revision. Send without isArchived.\n    '
    isArchived: NotRequired[bool]
    '\n    true archives the file, keeping every revision and freeing its path; false unarchives it. Send without restoreRevision.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveWorkspaceFileSuccessSaveWorkspaceFileAction: TypeAlias = Literal["restored", "archived", "unarchived", "unchanged"]

class SaveWorkspaceFileSuccessWorkspaceFileAuthor(TypedDict):
    kind: Literal["agent", "person"]
    agentId: str | None
    userId: str | None
    turnId: str | None

class SaveWorkspaceFileSuccessWorkspaceFile(TypedDict):
    id: str
    projectId: str | None
    path: str
    '\n    The file\'s path, fenced as untrusted text an agent wrote. Strip the fence before passing it back as pathPrefix.\n    '
    advertiserIds: list[str]
    mediaType: str
    sizeBytes: int
    contentSha256: str
    revision: int
    isArchived: bool
    lastWrittenBy: SaveWorkspaceFileSuccessWorkspaceFileAuthor
    createdAt: str
    updatedAt: str

class SaveWorkspaceFileResult(TypedDict):
    action: SaveWorkspaceFileSuccessSaveWorkspaceFileAction
    workspaceFile: SaveWorkspaceFileSuccessWorkspaceFile

class SearchInputDocsScopeCallerRelevantAndPublicResearchDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindAdServerAdvertiserDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindAdServerAdvertiser(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["ad_server_advertiser"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAdServerAdvertiserDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindAdServerTargetingDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindAdServerTargetingFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty

class SearchInputKindBuyerRfpDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindBuyerRfpFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindCreativeAssetAndCatalogDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeAssetAndCatalogFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindCreativeCollectionWithFilterAdvertiserIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindCreativeCollectionWithFilterCampaignIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeCollectionWithFilterCampaignIdFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindCreativeDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindCreativeSessionWithFilterAdvertiserIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeSessionWithFilterAdvertiserIdFilter(TypedDict):
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '

class SearchInputKindCreativeSessionWithFilterAdvertiserId(TypedDict):
    accountId: NotRequired[int | str]
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative_session"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    destination: NotRequired[SearchInputKindCreativeSessionWithFilterAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeSessionWithFilterAdvertiserIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeSessionWithFilterCampaignIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeSessionWithFilterCampaignIdFilter(TypedDict):
    campaignId: str
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '

class SearchInputKindCreativeSessionWithFilterCampaignId(TypedDict):
    accountId: NotRequired[int | str]
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative_session"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    destination: NotRequired[SearchInputKindCreativeSessionWithFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeSessionWithFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeWithFilterAndFilterCampaignIdDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindCreativeWithFilterAndFilterCampaignIdFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindEventSourceDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindEventSourceFilter(TypedDict):
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '

class SearchInputKindEventSource(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["event_source"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindEventSourceDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindEventSourceFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindInventorySourceItemDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindInventorySourceItemFilter(TypedDict):
    selectorType: str
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '

class SearchInputKindInventorySourceItem(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["inventory_source_item"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindInventorySourceItemDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindInventorySourceItemFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindProposalDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindProposalFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindSourceAccountDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindSourceAccountFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindTargetingValueDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindTargetingValueFilter(TypedDict):
    system: Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '

class SearchInputKindTargetingValue(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["targeting_value"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindTargetingValueDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindTargetingValueFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchRequestAdcpCreativeStatus: TypeAlias = Literal["processing", "pending_review", "approved", "suspended", "rejected", "archived"]

SearchRequestCreativeRole: TypeAlias = Literal["evergreen", "reference"]

SearchRequestCreativeSource: TypeAlias = Literal["uploaded", "generated", "connected"]

class SearchRequestLabelFilterEntry(TypedDict):
    dimension: str
    '\n    Key of a dimension, such as audience or vertical.\n    '
    values: list[str]
    '\n    Value slugs; ["unlabeled"] alone matches items with none.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearch(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevision(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: str
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: str
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocument(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: str
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithQuery(TypedDict):
    accountId: NotRequired[int | str]
    query: str
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindAdServerTargetingFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindAdServerTargetingFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindAdServerTargeting(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["ad_server_targeting"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAdServerTargetingDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindAdServerTargetingFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["agent", "skill", "inventory_source", "material", "coverage", "wholesale_product", "playbook_version", "business_rules_version", "house_discount", "connection", "account_relationship", "seller", "advertiser", "advertiser_grant", "signal", "work_item", "campaign", "creative_format", "creative_engine", "media_buy", "rfp", "rfp_turn", "intelligence_run", "library_request", "ask", "notification", "release_update", "conversation", "buyer_agent", "project", "dimension", "session"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter

class SearchInputKindBuyerRfpFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindBuyerRfpFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindBuyerRfp(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["buyer_rfp"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindBuyerRfpDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindBuyerRfpFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeAssetAndCatalogFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindCreativeAssetAndCatalogFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindCreativeAssetAndCatalog(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative_asset", "catalog"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeAssetAndCatalogDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeAssetAndCatalogFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: str
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindCreativeCollectionWithFilterAdvertiserId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative_collection"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeCollectionWithFilterAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeCollectionWithFilterCampaignIdFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindCreativeCollectionWithFilterCampaignIdFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: str
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindCreativeCollectionWithFilterCampaignId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative_collection"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeCollectionWithFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeCollectionWithFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindCreativeFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindCreativeFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindCreative(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindCreativeFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeWithFilterAdvertiserId: TypeAlias = SearchInputKindCreative

SearchInputKindCreativeWithFilterAdvertiserIdFilter: TypeAlias = SearchInputKindCreativeFilter

class SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindCreativeWithFilterAndFilterCampaignIdFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: str
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindCreativeWithFilterAndFilterCampaignId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["creative"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeWithFilterAndFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '

SearchInputKindCreativeWithFilterCampaignId: TypeAlias = SearchInputKindCreativeWithFilterAndFilterCampaignId

SearchInputKindCreativeWithFilterCampaignIdFilter: TypeAlias = SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter

class SearchInputKindProposalFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindProposalFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: str
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindProposal(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["proposal"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindProposalDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindProposalFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindSourceAccountFilter(TypedDict):
    targetKind: NotRequired[Literal["seller", "creative_engine"]]
    '\n    For kind connection: list connections to sellers (the default) or to creative engines.\n    '
    ids: NotRequired[list[str]]
    '\n    For kinds connection, creative_engine and creative: up to 50 exact ids. Ids not found come back in missingIds. Not used for kind seller: send sellerAccountIds.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    For kind seller (buyer account): up to 50 exact seller Account ids, not seller object ids, which are different numbers. Also narrows buyer wholesale_product browse to these sellers; omit for every seller.\n    '
    memberOf: NotRequired[int]
    '\n    For kind seller (buyer account): the sellers that belong to this network, by the network\'s seller Account id. Membership comes from properties\' own adagents.json files. Not with sellerAccountIds.\n    '
    property: NotRequired[SearchInputKindSourceAccountFilterProperty]
    '\n    For kind seller (buyer account): the sellers that can sell this property, best claim first (propertyAccess.rank), from the property\'s own adagents.json. Only a domain, such as {"type":"domain","value":"nu.nl"}. Needs country.\n    '
    country: NotRequired[str]
    '\n    For kind seller (buyer account): with property, the country to buy it in, as an ISO 3166-1 alpha-2 code. Needs property.\n    '
    status: NotRequired[Literal["PENDING", "ACTIVE", "DISABLED", "pending", "approved", "rejected", "revoked", "OPEN", "IN_PROGRESS", "BLOCKED", "COMPLETED", "CANCELLED", "ARCHIVED", "ALL", "open", "closed", "drafting", "refining", "evaluating", "finalized", "sent", "applied", "waiting_approval", "blocked"]]
    '\n    Status vocabulary depends on kind. inventory_source: PENDING, ACTIVE, DISABLED. work_item: pending (default), approved, rejected, revoked; modular_source uses OPEN, IN_PROGRESS, BLOCKED, COMPLETED, CANCELLED. Buyer advertiser: ACTIVE (default), ARCHIVED, ALL. library_request: open, closed. creative_session: drafting, refining, evaluating, finalized. decision: sent, applied, waiting_approval, blocked. Other kinds refuse it.\n    '
    originRfpTurnId: NotRequired[str]
    '\n    For kind library_request: only gaps opened from this RFP turn, by its id.\n    '
    authorization: NotRequired[str]
    '\n    For kind coverage: domains with exactly this adagents.json authorization verdict, such as authorized.\n    '
    productStatus: NotRequired[Literal["draft", "active", "archived"]]
    '\n    For kind wholesale_product in a seller account: products in this lifecycle status. Read buyerVisibility on each result to know whether buyers can find it.\n    '
    askType: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    For kind ask: requests routed as this type, such as support or supply.\n    '
    askState: NotRequired[Literal["open", "closed"]]
    '\n    For kind ask: open requests, or closed ones (closed includes requests the requester withdrew).\n    '
    filedBy: NotRequired[Literal["me"]]
    '\n    For kind ask: only requests you filed. Needs a signed-in person.\n    '
    candidateType: NotRequired[str]
    '\n    For kind ad_server_targeting: which of the source\'s targeting taxonomies to browse, as named by the source.\n    '
    parentId: NotRequired[str]
    '\n    For kind ad_server_targeting or inventory_source_item: list the children of this candidate or selector.\n    '
    selectorType: NotRequired[str]
    '\n    For kind inventory_source_item, required: which of the source\'s selector types to browse, as get include capabilities lists them.\n    '
    mediaType: NotRequired[str]
    '\n    inventory_source_item: display or video. workspace_file: a file type, such as text/x-python.\n    '
    environmentType: NotRequired[Literal["BROWSER", "VIDEO_PLAYER"]]
    '\n    For kind inventory_source_item: narrow to an environment.\n    '
    system: NotRequired[Literal["nielsen_dma", "iso_3166_1", "iso_3166_2"]]
    '\n    For kind targeting_value, required: nielsen_dma (DMA), iso_3166_1 (country) or iso_3166_2 (region).\n    '
    names: NotRequired[list[str]]
    '\n    For kind targeting_value: names to turn into the codes saves take, such as DMA names. Omit names and query to list every value.\n    '
    startTime: NotRequired[str]
    '\n    For kind audit_event: events at or after this time.\n    '
    endTime: NotRequired[str]
    '\n    For kind audit_event: events at or before this time.\n    '
    resourceTypes: NotRequired[list[Literal["ADVERTISER", "CAMPAIGN", "CREATIVE", "MEDIA_BUY", "PRODUCT", "PACKAGE", "REPORTING_PIPELINE"]]]
    '\n    For kind audit_event: only these resource types.\n    '
    workItemKind: NotRequired[Literal["creative_review", "media_buy_approval", "modular_source", "contract_conflict", "gam_cleanup", "rfp_response", "plan_step"]]
    '\n    For kind work_item: one queue. creative_review and media_buy_approval are approval decisions; contract_conflict is a spend conflict to overrule; gam_cleanup is a failed GAM order to archive or record as cleaned up; rfp_response is a buyer request your agent could not answer, held for you (answer, decline or retry it with save_rfp_turn); modular_source is follow-up work on a source and accepts the top-level sourceId.\n    '
    group: NotRequired[Literal["needs_you", "working", "done"]]
    '\n    For plan steps: needs_you, working or done.\n    '
    queue: NotRequired[Literal["overdue", "unowned"]]
    '\n    For kind work_item: only pending approvals in this queue: overdue (past their deadline) or unowned (nobody assigned). Follow-up tasks have no queues.\n    '
    buyerDomain: NotRequired[str]
    '\n    For kind house_discount: preview which discount rule applies to this buyer domain, resolved up its corporate parents.\n    '
    campaignStatus: NotRequired[list[Literal["needs_attention", "active", "draft", "completed", "paused", "canceled", "archived"]]]
    '\n    For kind campaign: campaigns in any of these statuses. archived returns archived campaigns; every other value returns campaigns that are not archived.\n    '
    campaignMode: NotRequired[Literal["managed", "tracked"]]
    '\n    For kind campaign: managed campaigns are built on this platform; tracked campaigns mirror a provider account.\n    '
    campaignName: NotRequired[str]
    '\n    For kind campaign: campaigns whose name contains this text, ignoring case. Used instead of query.\n    '
    advertiserId: NotRequired[str]
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, cursor and limit; the seller status and source filters are not available to a buyer. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search of any of these kinds that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app", "tool_server"]]
    '\n    For kind catalog: catalogs of exactly this AdCP catalog type. For kind integration: tool_server.\n    '
    rfpStatus: NotRequired[list[Literal["draft", "open", "closed"]]]
    '\n    For kind buyer_rfp: RFPs in any of these statuses.\n    '
    recordScope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    For kind agent_record: only account, advertiser, Project or your own (person) memory.\n    '
    projectId: NotRequired[str | None]
    '\n    For kind agent_record, workspace_file or prime_function: only this Project’s (a Project id); for workspace_file, null means the account’s.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    For kind agent_record: only facts, events or instructions.\n    '
    topic: NotRequired[str]
    '\n    For kind agent_record: only records on this topic, such as cpm-ceiling.\n    '
    unattended: NotRequired[bool]
    '\n    For kind agent_record: true keeps records a schedule or an event saved with nobody watching.\n    '
    includeSuperseded: NotRequired[bool]
    '\n    For kind agent_record: true also returns records a newer one on the same topic replaced.\n    '
    pathPrefix: NotRequired[str]
    '\n    For kind workspace_file: a path prefix, such as reports/.\n    '
    propertyListPurpose: NotRequired[Literal["include", "exclude"]]
    '\n    For kind property_list: only include lists or only exclude lists.\n    '
    phase: NotRequired[list[Literal["draft", "active", "completed", "canceled", "pendingApproval", "inputRequired", "failed", "rejected"]]]
    '\n    For kinds campaign and media_buy (buyer): items in any of these phases. active includes paused and cancel-pending buys. Campaigns use only draft, active, completed, and canceled. ending appears on results but is not a filter value.\n    '
    handling: NotRequired[list[Literal["tracking", "managing"]]]
    '\n    For kind campaign: tracking keeps campaigns that mirror a provider account; managing keeps campaigns built on this platform. Both or neither means no filter.\n    '
    isPaused: NotRequired[bool]
    '\n    For kinds campaign and media_buy (buyer): true keeps paused items, false keeps items that are not paused. For campaign it applies only with phase active.\n    '
    isArchived: NotRequired[bool]
    '\n    Campaign, creative, buyer media_buy, agent_record, workspace_file: true archived (forgotten); false active.\n    '
    sort: NotRequired[Literal["updatedDesc", "flightStart", "name", "spendDesc", "followers", "attention"]]
    '\n    Seller (buyer account): name, the default, or followers (refused until creator data exists). No sort: best claim first with property, best match with query. Seller media_buy or Project: attention (needs you first). Seller media_buy: updatedDesc (newest submit, review or send; not delivery). Others: not applied yet.\n    '
    campaignId: NotRequired[str]
    '\n    Campaign id. Proposal takes this or rfpId. creative, creative_collection, and creative_session take this or advertiserId, not both. Buyer media_buy needs one. creative_format: with advertiserId, only that campaign\'s formats.\n    '
    needsSorting: NotRequired[bool]
    '\n    For Buyer material or library_request: whether the assignment needs sorting.\n    '
    createdByBuyerAgentId: NotRequired[str]
    '\n    For Buyer material: the creating buyer agent principal id.\n    '
    formatKind: NotRequired[str]
    '\n    Exact format identifier for creative results.\n    '
    statuses: NotRequired[list[SearchRequestAdcpCreativeStatus]]
    '\n    Lifecycle statuses used to select creative results.\n    '
    productId: NotRequired[str]
    '\n    For kind creative_format: narrow formats to this exact product. With include executionResources: the product to read resource options for. For kind decision: decisions about this product.\n    '
    resourceKind: NotRequired[Literal["application", "catalog", "conversion_event", "destination", "event_source", "lead_form", "native_asset", "platform_identity", "product_set", "published_post", "welcome_message"]]
    '\n    Required with include executionResources, and only there: which kind of resource the product needs, such as lead_form or application, or published_post for existing posts a buyer can run.\n    '
    assetId: NotRequired[str]
    '\n    Required with include creativeFit, and only there: the asset_id of an active Creative Library asset of filter.advertiserId.\n    '
    assetType: NotRequired[Literal["IMAGE", "VIDEO", "AUDIO", "HTML", "JAVASCRIPT", "CSS", "TEXT", "URL", "VAST", "DAAST", "ZIP", "FONT", "LOGO", "DOCUMENT"]]
    '\n    Creative and creative_format: has asset type. creative_asset: IMAGE, VIDEO, or AUDIO.\n    '
    tags: NotRequired[list[str]]
    '\n    creative_asset: assets carrying every tag.\n    '
    collectionIds: NotRequired[list[str]]
    '\n    creative and creative_asset: items in these advertiser collections.\n    '
    assetState: NotRequired[Literal["active", "draft"]]
    '\n    creative_asset: active (default) or draft. Drafts expose only name, kind, and remaining review work.\n    '
    rightsState: NotRequired[Literal["none", "pending_confirmation", "confirmed", "rejected", "paused", "revoked"]]
    '\n    creative_asset: assets with this rights state, or none for assets with no rights record.\n    '
    permission: NotRequired[Literal["usable"]]
    '\n    creative_asset: only assets usable for destination.\n    '
    usesAssetWithoutPermission: NotRequired[Literal[True]]
    '\n    creative: only creatives built from an asset that needs permission. Needs filter.advertiserId. Rows name the assets and the running buys.\n    '
    catalogState: NotRequired[Literal["active", "draft"]]
    '\n    For kind catalog only. Omit for active catalogs; use draft explicitly to list person-reviewed uploads.\n    '
    labels: NotRequired[list[SearchRequestLabelFilterEntry]]
    '\n    For advertiser, campaign, material, creative, creative_asset: label filters. Every entry must match; any listed value matches within one.\n    '
    appliesTo: NotRequired[Literal["advertiser", "campaign", "material", "creative_asset", "creative"]]
    '\n    For kind dimension: only label dimensions that can tag this kind of object.\n    '
    role: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: evergreen or reference, the creative\'s role in the advertiser\'s creative library. Not the seller Library.\n    '
    libraryRole: NotRequired[SearchRequestCreativeRole]
    '\n    For kind creative: durable advertiser Library role. Same stored value as role; use evergreen for delivery-eligible reuse or reference for delivery-ineligible reference material.\n    '
    source: NotRequired[SearchRequestCreativeSource]
    '\n    For kind creative: where the creative came from: uploaded, generated, or connected.\n    '
    promoted: NotRequired[bool]
    '\n    For kind creative: true keeps creatives on the promoted shelf, false keeps the rest; omit for all.\n    '
    listState: NotRequired[Literal["running", "not_running", "not_in_library"]]
    '\n    For kind creative with include delivery: running, not_running (in the Library and not running) or not_in_library (a Meta creative not in the Library, running or not). Omit for all.\n    '
    deliveryDays: NotRequired[int]
    '\n    For kind creative with include delivery: the last 1 to 30 complete days of Meta delivery, in each ad account timezone. Default 7.\n    '
    state: NotRequired[list[Literal["quoted", "bound", "expired", "withdrawn", "open", "released", "closed", "draft", "active", "paused", "archived", "pending_approval", "disabled"]]]
    '\n    Lifecycle states to match. proposal: quoted, bound, expired, withdrawn. rfp and rfp_turn: open, released, closed. project: draft, active, paused, archived; archived implies includeArchived. prime_function: one of pending_approval, active, paused, disabled.\n    '
    triggerKind: NotRequired[Literal["schedule", "event", "webhook"]]
    '\n    For kind prime_function: only functions started by a schedule, an event or a webhook.\n    '
    workspaceFileId: NotRequired[str]
    '\n    For kind prime_function: only functions that pin this workspace file.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kinds proposal and creative_format, and in a buyer account, signal: only this seller, by its Account id, not a seller object id, which is a different number.\n    '
    dataProvider: NotRequired[list[str]]
    '\n    For buyer kind signal: exact provider names copied from a result, not a text search; partial names go in query.\n    '
    origin: NotRequired[list[Literal["quick", "uploaded", "inbound", "manual", "imported"]]]
    '\n    For kinds rfp and rfp_turn: how the RFP arrived, such as quick, uploaded, inbound, manual, or imported.\n    '
    purpose: NotRequired[list[Literal["live", "draft", "evaluation"]] | Literal["live", "draft", "evaluation"]]
    '\n    For kinds rfp and rfp_turn: a list of RFP purposes to match. For kind session: one value, live, draft, or evaluation (RFP sessions only).\n    '
    lifecycle: NotRequired[Literal["active", "closed", "archived"]]
    '\n    For kind session: active, closed, or archived. archived reads only Murph chat sessions.\n    '
    includeArchived: NotRequired[bool]
    '\n    For kind project: also list archived Projects. For kind work_item: also list the plan steps of archived Missions. Default false.\n    '
    accountLevel: NotRequired[bool]
    '\n    For kind project: true keeps only the account-level Projects (no advertiser), false only those that belong to an advertiser. Not with advertiserId. Lists and grouped counts both take it.\n    '
    parentProjectId: NotRequired[str]
    '\n    For kind project: keeps the Projects of this account that are part of the Project with this id (a prj_ id). The Project’s own get lists all its parts, in every account of the organisation. Lists and grouped counts both take it.\n    '
    live: NotRequired[bool]
    '\n    For kind session (RFP sessions): true for sessions seen live, false for those seen not live. Sessions with unknown liveness match neither.\n    '
    attention: NotRequired[Literal["approval_needed"]]
    '\n    For kind session (RFP sessions): approval_needed keeps sessions waiting on an approval.\n    '
    operatorDomain: NotRequired[str]
    '\n    For kind session (RFP sessions): the exact operator domain recorded on the session.\n    '
    actorKind: NotRequired[Literal["human", "agent"]]
    '\n    For kind session: keep sessions run by a human or by an agent, as recorded by their source.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact advertiser ids. Use ids from search, never names.\n    '
    buyerAccountIds: NotRequired[list[str]]
    '\n    For kind session: up to 50 exact buyer account ids. Use ids from search, never names.\n    '
    transport: NotRequired[Literal["chat", "mcp", "adcp", "email", "slack", "sms", "discord", "fax"]]
    '\n    For kind session (RFP sessions): the channel the session ran over, such as chat, mcp, or email.\n    '
    updatedAfter: NotRequired[str]
    '\n    For kinds session and workspace_file: updated strictly after this instant.\n    '
    sessionSource: NotRequired[Literal["murph_conversation_v1", "storefront_rfp_v1", "storefront_media_buy_v1", "storefront_compose_run_v1", "live_certification_run_v1", "agent_activity_v1", "storefront_proposal_round_v1"]]
    '\n    For kind session: read one source only. Omitted, sessions come from every source you can read. Filters marked (RFP sessions) need the RFP source; a source you cannot read is refused.\n    '
    agentId: NotRequired[str]
    '\n    For kind session in an Agents account: only this agent’s certification runs.\n    '
    buyer: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact buyer names recorded on the RFP. A label, not an account id.\n    '
    advertiser: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and session (RFP sessions): exact advertiser names recorded on the RFP. A label, not an advertiser id.\n    '
    category: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: RFPs whose recorded category matches any of these exactly.\n    '
    market: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items whose recorded market matches any of these.\n    '
    channel: NotRequired[list[str]]
    '\n    For kinds rfp, rfp_turn, and material: items recorded for any of these channels. For kind seller in a buyer account: sellers that sell any of these channels. For buyer wholesale_product browse: asks each seller for products in any of these AdCP media channels. For creative_format: formats that declare any of these channels.\n    '
    countries: NotRequired[list[str]]
    '\n    For buyer wholesale_product browse: asks each seller for products sold in any of these countries, as ISO 3166-1 alpha-2 codes such as US or GB.\n    '
    selectedPosture: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: turns that chose any of these response postures. For rfp, its latest turn is checked.\n    '
    playbookVersion: NotRequired[list[int]]
    '\n    For kinds rfp and rfp_turn: turns composed with any of these playbook versions. For rfp, its latest turn is checked.\n    '
    cacheMode: NotRequired[list[Literal["miss_full_compose", "hit_hydrated", "hit_customized", "bypassed"]]]
    '\n    For kinds rfp and rfp_turn: turns whose response came from any of these cache paths. For rfp, its latest turn is checked.\n    '
    outcome: NotRequired[list[str]]
    '\n    For kinds rfp and rfp_turn: items with a recorded outcome result matching any of these.\n    '
    rfpId: NotRequired[str]
    '\n    For kind rfp_turn: turns of this RFP. For kind proposal: proposals of this buyer RFP.\n    '
    responseState: NotRequired[list[Literal["queued", "processing", "ready", "passed", "needs_clarification", "failed"]]]
    '\n    For kind rfp_turn: turns whose response is in any of these states, from queued and processing to a finished state.\n    '
    evaluationState: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns whose evaluation is in any of these states.\n    '
    responseRecipeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns built with any of these response recipe versions.\n    '
    modelVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns written by any of these composer model versions.\n    '
    judgeVersion: NotRequired[list[str]]
    '\n    For kind rfp_turn: turns checked by any of these judge (truth gate) versions.\n    '
    feedbackStatus: NotRequired[list[Literal["unreviewed", "reviewed"]]]
    '\n    For kind rfp_turn: unreviewed keeps turns with no seller feedback; reviewed keeps turns with some.\n    '
    sellerStatus: NotRequired[Literal["pending_approval", "forwarding", "forward_failed", "awaiting_source", "rejected", "canceled", "booked", "delivering", "paused", "completed"]]
    '\n    For kind media_buy in a seller account: buys in this state of review, forwarding, and delivery.\n    '
    buyerAccountId: NotRequired[int]
    '\n    For kind media_buy or decision in a seller account: those for this buyer Account id.\n    '
    activeOnly: NotRequired[bool]
    '\n    For kind media_buy in a seller account: true leaves out finished buys.\n    '
    accountRelationshipId: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys under this account_relationship id.\n    '
    action: NotRequired[Literal["propose", "decline_brief", "refine_terms", "accept_terms", "change_price", "change_product"]]
    '\n    For kind decision: what the agent did.\n    '
    brain: NotRequired[str]
    '\n    For kind decision: prime or own (your own agent).\n    '
    shadow: NotRequired[bool]
    '\n    For kind decision: true for the shadow agent.\n    '
    after: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or after this date-time.\n    '
    through: NotRequired[str]
    '\n    For kinds decision and intelligence_run: at or before this date-time.\n    '
    buyingMode: NotRequired[Literal["brief", "wholesale", "refine"]]
    '\n    For kind intelligence_run: runs of this mode; brief is the buyer briefs the Briefs page lists.\n    '
    unreadOnly: NotRequired[bool]
    '\n    For kind notification: only the notifications you have not read.\n    '
    kind: NotRequired[Literal["situation", "notice"]]
    '\n    For notification: situations or notices only.\n    '
    releaseView: NotRequired[Literal["for_you", "explore", "all", "board"]]
    '\n    For release_update: for_you (default), explore, all, or board (features by stage).\n    '
    tier: NotRequired[list[Literal["fix", "improvement", "feature", "headline"]]]
    '\n    For release_update updates: only these tiers. feature and improvement are what changes a customer’s work; fix is a bug fix. Omit for every tier.\n    '
    accountId: NotRequired[int]
    '\n    For kind member: whose members to list. Omit for the selected account; an organization may name one direct child account.\n    '
    sandbox: NotRequired[bool]
    '\n    For kind advertiser: true keeps sandbox advertisers, false keeps live ones; omit for both. In a seller account it needs own-supply campaigns.\n    '
    linkedAccountPartnerId: NotRequired[str]
    '\n    For kind advertiser in a buyer account: advertisers linked through this sales agent, by the agent record\'s agent_id. Not a seller id.\n    '
    grantStatus: NotRequired[list[Literal["invited", "active", "expired", "rejected", "revoked"]]]
    '\n    For kind advertiser_grant: grants in any of these states, from invited and active to expired, rejected, or revoked.\n    '
    flightStartFrom: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or after this full ISO date-time.\n    '
    flightStartTo: NotRequired[str]
    '\n    For kind media_buy in a seller account: buys whose flight starts at or before this full ISO date-time.\n    '
    sellerType: NotRequired[Literal["global_market_maker", "regional_market_maker", "critical_supply", "apostra_seller"]]
    '\n    For kind seller in a buyer account: sellers of this type.\n    '
    classification: NotRequired[Literal["global_market_maker", "regional_market_maker", "marketplace_seller", "apostra_seller"]]
    '\n    Deprecated: use sellerType. This reads critical supply as a market maker, and marketplace_seller means apostra_seller.\n    '
    transactable: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers you can transact with through Apostra, false keeps the rest.\n    '
    marketplaceReady: NotRequired[bool]
    '\n    Deprecated: use transactable, which takes the same true or false value.\n    '
    partnerStatus: NotRequired[list[Literal["ACTIVE", "NEEDS_CONNECTION", "AVAILABLE"]]]
    '\n    For kind seller in a buyer account: sellers whose partnerStatus is any of these, across every seller listed on Apostra. ACTIVE are turned on for you (for filter.advertiserId when given), even while the account is still being set up (controlPlane.activation on get), NEEDS_CONNECTION need your own login on their platform, AVAILABLE are not turned on. Combines with sellerType and transactable. Not with ids.\n    '
    partnerKind: NotRequired[list[Literal["platform", "media"] | None]]
    '\n    For kind seller in a buyer account: sellers whose partnerKind is any of these: platform, media, or null for a seller with no kind. Combines with the other seller filters.\n    '
    selected: NotRequired[bool]
    '\n    For kind seller in a buyer account: true keeps sellers in your list, false the rest.\n    '
    marketplace: NotRequired[bool]
    '\n    Deprecated: use partnerStatus. true is partnerStatus with all three values. Not with partnerStatus, sellerType, classification, transactable, marketplaceReady, or ids.\n    '
    region: NotRequired[str]
    '\n    For kind seller in a buyer account: sellers in this country, a group such as EMEA, or WORLDWIDE.\n    '
    brand: NotRequired[str]
    '\n    For kind material or brand_source: the brand noun id (domain or domain/brand_id). Required for brand_source. Not combinable with unit scope or browse.\n    '
    brandSourceId: NotRequired[str]
    '\n    For kind material: the brand source id. Not combinable with unit scope or browse.\n    '
    processingState: NotRequired[list[Literal["needs_upload", "queued", "processing", "ready", "partial", "failed"]]]
    '\n    For kind material: documents whose extraction state is any of these. needs_upload has no file yet; queued and processing are waiting or running; partial kept only some content.\n    '
    materialKind: NotRequired[Literal["document", "response"]]
    '\n    For kind material: response returns RFP responses and imported past proposals; document returns everything else.\n    '
    sourceKind: NotRequired[list[Literal["url", "site", "upload", "crawl_manifest", "inline", "history"]]]
    '\n    For kind material: documents that came from any of these sources: a web page (url), a site crawl, an upload, a crawl manifest, pasted text (inline), or an imported record (history).\n    '
    visibility: NotRequired[list[Literal["public", "seller_private", "advertiser_confidential"]]]
    '\n    For kind material: documents with any of these visibility settings. New documents default to seller_private.\n    '
    sourceExtension: NotRequired[str]
    '\n    For kind material: one file extension such as pdf or pptx, matched case-insensitively against the file name, URL path, or content type.\n    '
    documentPurpose: NotRequired[Literal["sales_deck", "one_sheet", "case_study", "specification_sheet", "media_kit", "script", "skill", "scenarios", "uncategorized"]]
    '\n    For kind material: one document category. uncategorized also matches documents with none.\n    '
    vertical: NotRequired[list[str]]
    '\n    For kind material: documents tagged with any of these industry verticals, case-insensitive.\n    '
    effectiveOn: NotRequired[str]
    '\n    For kind material: documents in effect at this instant. A missing start or end date counts as open-ended.\n    '
    expiresAfter: NotRequired[str]
    '\n    For kind material: documents with no expiry date or one at or after this instant.\n    '
    hasUnits: NotRequired[bool]
    '\n    For kind material with include ["browse"]: true keeps documents with at least one page or slide, false keeps documents with none.\n    '
    documentStatus: NotRequired[list[Literal["processing", "incomplete", "ready"]]]
    '\n    For kind material: live documents whose status is any of these. processing is waiting on its file or on extraction, incomplete is failed or only partly extracted, ready is usable. Not with materialState draft or archived.\n    '
    materialState: NotRequired[Literal["live", "draft", "archived"]]
    '\n    For kind material: live (the default), draft, or archived. Drafts return review details and gaps, never content.\n    '
    conversationStartedAfter: NotRequired[str]
    '\n    For kind conversation: chats started at or after this UTC time.\n    '
    conversationStartedBefore: NotRequired[str]
    '\n    For kind conversation: chats started at or before this UTC time.\n    '

class SearchInputKindSourceAccount(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, rfp_turn and creative_session take no query.\n    '
    document: NotRequired[str]
    '\n    The document of an earlier docs hit, to read it in full; send the same query to rank its sections. Docs only: no kind, filter, or objects source.\n    '
    revision: NotRequired[str]
    '\n    The exact revision of an agreement docs hit, read together with its document. Docs only.\n    '
    section: NotRequired[str]
    '\n    One section of an agreement revision. Needs both document and revision.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    kind: Literal["source_account"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve buyer account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (page matches for query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck, creativeFit (filter.campaignId; fit per product). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindSourceAccountDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindSourceAccountFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only project takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, project: advertiserId, account-wide without filter.advertiserId. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInput: TypeAlias = "SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession | SearchInputKindCreativeAssetAndCatalog | SearchInputKindEventSource | SearchInputKindProposal | SearchInputKindCreativeWithFilterAndFilterCampaignId | SearchInputKindCreative | SearchInputKindCreativeCollectionWithFilterCampaignId | SearchInputKindCreativeCollectionWithFilterAdvertiserId | SearchInputKindCreativeSessionWithFilterCampaignId | SearchInputKindCreativeSessionWithFilterAdvertiserId | SearchInputKindAdServerTargeting | SearchInputKindInventorySourceItem | SearchInputKindAdServerAdvertiser | SearchInputKindSourceAccount | SearchInputKindTargetingValue | SearchInputKindBuyerRfp | SearchInputDocsScopeCallerRelevantAndPublicResearchWithQuery | SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocument | SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevision | SearchInputDocsScopeCallerRelevantAndPublicResearch"
