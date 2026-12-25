# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, Required, TypeAlias, TypedDict
from ._models_03 import (
    JsonValue,
    RepresentationLocale,
)

class SavePropertyListInputIdentifiersItemFeaturesValueDetails(TypedDict):
    pass

class SavePropertyListInputIdentifiersItemFeaturesValue(TypedDict):
    value: bool | float | str
    '\n    The score: a number, a string or a boolean.\n    '
    unit: NotRequired[str]
    '\n    Unit of a numeric value, for example "percentage".\n    '
    confidence: NotRequired[float]
    '\n    Confidence in the value, from 0 to 1.\n    '
    measured_at: NotRequired[str]
    '\n    ISO 8601 date-time the value was measured.\n    '
    expires_at: NotRequired[str]
    '\n    ISO 8601 date-time after which the value no longer counts; the property is then treated as not covered for this feature.\n    '
    methodology_version: NotRequired[str]
    '\n    Version of the method that produced the value.\n    '
    details: NotRequired[SavePropertyListInputIdentifiersItemFeaturesValueDetails]
    '\n    Vendor-specific detail about the measurement; stored, not applied.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values; stored, not applied.\n    '

class SavePropertyListInputIdentifiersItem(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    '\n    AdCP property identifier type, such as domain, app, CTV, DOOH, audio, radio, or network.\n    '
    value: str
    '\n    Identifier value for the selected AdCP property type.\n    '
    features: NotRequired[dict[str, SavePropertyListInputIdentifiersItemFeaturesValue]]
    '\n    Scores for this property: a map from your feature id to AdCP\'s property feature value, for example {spektre_aspi: {value: 94}}. Scores belong to the account, not the list; a later save replaces the value for that feature and keeps the earlier one as history.\n    '

class SavePropertyListRequestPropertyListFiltersFeatureRequirementsItem(TypedDict):
    feature_id: str
    '\n    Feature to judge, as saved on the identifiers, for example spektre_aspi.\n    '
    min_value: NotRequired[float | None]
    '\n    Lowest numeric value that passes.\n    '
    max_value: NotRequired[float | None]
    '\n    Highest numeric value that passes.\n    '
    allowed_values: NotRequired[list[JsonValue] | None]
    '\n    Values that pass, for boolean or categorical features.\n    '
    if_not_covered: NotRequired[Literal["exclude", "include"] | None]
    '\n    exclude (default) removes a property with no live value for this feature; include keeps it.\n    '
    policy_id: NotRequired[str]
    '\n    Optional AdCP attribution to the policy that authorizes this threshold.\n    '

class SavePropertyListRequestPropertyListFilters(TypedDict):
    channels_any: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement"]] | None]
    '\n    AdCP channel filter. Does not limit where the list applies.\n    '
    countries_all: NotRequired[list[str] | None]
    '\n    ISO 3166-1 alpha-2 country codes\n    '
    property_types: NotRequired[list[Literal["website", "mobile_app", "ctv_app", "desktop_app", "dooh", "podcast", "radio", "streaming_audio"]] | None]
    '\n    Property inventory types\n    '
    feature_requirements: NotRequired[list[SavePropertyListRequestPropertyListFiltersFeatureRequirementsItem] | None]
    '\n    AdCP feature requirements, all of which a property must meet, judged against the account\'s saved scores (e.g. spektre_aspi min_value 20).\n    '

class SavePropertyListInput(TypedDict):
    advertiserId: str
    '\n    Advertiser that owns this property list.\n    '
    propertyListId: NotRequired[str]
    '\n    Existing property-list ID from search/get. Omit to create or check.\n    '
    name: NotRequired[str]
    '\n    List name. Required when creating.\n    '
    purpose: NotRequired[Literal["include", "exclude"]]
    '\n    include or exclude. Required when creating and immutable afterwards.\n    '
    domains: NotRequired[list[str]]
    '\n    Domain shorthand for typed identifiers.\n    '
    identifiers: NotRequired[list[SavePropertyListInputIdentifiersItem]]
    '\n    AdCP typed property identifiers. Each may carry `features`: your scores for that property, e.g. {spektre_aspi: {value: 94}}.\n    '
    filters: NotRequired[SavePropertyListRequestPropertyListFilters | None]
    '\n    Filters. feature_requirements are judged against your saved scores; with them, a list may have no identifiers and resolves over every property you have scored. On update this replaces the list filters (null clears them); channels_any is fixed at creation.\n    '
    appliesToAllCampaigns: NotRequired[bool]
    '\n    Required on create. Ask the buyer: true applies to all campaigns; false saves for campaign use. Immutable.\n    '
    webhookUrl: NotRequired[str]
    '\n    HTTPS URL to notify when this list\'s resolved properties change. Empty string removes it.\n    '
    check: NotRequired[bool]
    '\n    true checks identifiers against AAO without saving a list.\n    '
    isArchived: NotRequired[bool]
    '\n    true archives an existing list; false restores it.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SavePropertyListRequestPropertyListIdentifier: TypeAlias = SavePropertyListInputIdentifiersItem

class SavePropertyListResultActionCheckedCheckSummary(TypedDict):
    total: int
    remove: int
    modify: int
    assess: int
    ok: int

class SavePropertyListResultActionCheckedCheck(TypedDict):
    summary: SavePropertyListResultActionCheckedCheckSummary
    reportId: NotRequired[str]
    reportIds: NotRequired[list[str]]

class SavePropertyListResultActionChecked(TypedDict):
    action: Literal["checked"]
    check: SavePropertyListResultActionCheckedCheck

class SavePropertyListSuccessPropertyListFiltersFeatureRequirementsItem(TypedDict):
    feature_id: str
    '\n    Feature to judge, as saved on the identifiers, for example spektre_aspi.\n    '
    min_value: NotRequired[float | None]
    '\n    Lowest numeric value that passes.\n    '
    max_value: NotRequired[float | None]
    '\n    Highest numeric value that passes.\n    '
    allowed_values: NotRequired[list[JsonValue] | None]
    '\n    Values that pass, for boolean or categorical features.\n    '
    if_not_covered: NotRequired[Literal["exclude", "include"] | None]
    '\n    exclude (default) removes a property with no live value for this feature; include keeps it.\n    '
    policy_id: NotRequired[str]
    '\n    Optional AdCP attribution to the policy that authorizes this threshold.\n    '

class SavePropertyListSuccessPropertyListFilters(TypedDict):
    channels_any: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement"]] | None]
    '\n    AdCP channel filter. Does not limit where the list applies.\n    '
    countries_all: NotRequired[list[str] | None]
    '\n    ISO 3166-1 alpha-2 country codes\n    '
    property_types: NotRequired[list[Literal["website", "mobile_app", "ctv_app", "desktop_app", "dooh", "podcast", "radio", "streaming_audio"]] | None]
    '\n    Property inventory types\n    '
    feature_requirements: NotRequired[list[SavePropertyListSuccessPropertyListFiltersFeatureRequirementsItem] | None]
    '\n    AdCP feature requirements, all of which a property must meet, judged against the account\'s saved scores (e.g. spektre_aspi min_value 20).\n    '

class SavePropertyListSuccessPropertyListIdentifierPageItemFeaturesValue(TypedDict):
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

class SavePropertyListSuccessPropertyListIdentifierPageItem(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str
    value_truncated: NotRequired[Literal[True]]
    '\n    True when value was cut to 512 bytes and ends with an ellipsis; it no longer matches a property.\n    '
    features: NotRequired[dict[str, SavePropertyListSuccessPropertyListIdentifierPageItemFeaturesValue]]
    '\n    Your current scores for this property, as saved: a map from feature id to AdCP\'s property feature value (without its free-form details and ext).\n    '

class SavePropertyListSuccessPropertyListProjectionIdentifierPage(TypedDict):
    category: Literal["all", "unresolved", "registered"]
    offset: int
    returned: int
    total: int
    items: list[SavePropertyListSuccessPropertyListIdentifierPageItem]
    nextOffset: NotRequired[int]
    valueTruncatedCount: NotRequired[int]

class SavePropertyListSuccessPropertyListPushPending(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '

class SavePropertyListSuccessPropertyListResolutionSummary(TypedDict):
    totalRequested: int
    '\n    Number of unique identifiers the caller submitted (after per-type normalization and dedup)\n    '
    resolvedCount: int
    '\n    Identifiers successfully resolved to local Property records\n    '
    registeredCount: int
    '\n    Identifiers present in the AAO registry but with no local Property record yet (not yet targetable)\n    '
    unresolvedCount: int
    '\n    Identifiers not found anywhere; they will NOT participate in targeting\n    '
    resolutionRate: float
    '\n    resolvedCount / totalRequested as a fraction 0–1 (0 when totalRequested is 0)\n    '

SavePropertyListSuccessPropertyListSaveCascadeSummaryEnforcedByAnotherRouteCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryFailedCampaignCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryPauseFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryPausedCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryPendingCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryPendingSellerApproval: TypeAlias = "list[SavePropertyListSuccessPropertyListPushPending]"

SavePropertyListSuccessPropertyListSaveCascadeSummarySellerFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummarySellerUpdatedCount: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryTotalMediaBuys: TypeAlias = int

SavePropertyListSuccessPropertyListSaveCascadeSummaryUpdatedCount: TypeAlias = int

SavePropertyListSuccessV3PropertyListCascadeSummaryEnforcedByAnotherRouteCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryEnforcedByAnotherRouteCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryEnforcedByAnotherRouteCount

SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCampaignCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryFailedCampaignCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCampaignCount

SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryFailedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCount

SavePropertyListSuccessV3PropertyListCascadeSummaryPauseFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryPauseFailedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryPauseFailedCount

SavePropertyListSuccessV3PropertyListCascadeSummaryPausedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryPausedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryPausedCount

SavePropertyListSuccessV3PropertyListCascadeSummaryPendingCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryPendingCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryPendingCount

SavePropertyListSuccessV3PropertyListCascadeSummaryPendingSellerApproval: TypeAlias = "list[SavePropertyListSuccessPropertyListPushPending]"

SavePropertyListSuccessPropertyListCascadeSummaryPendingSellerApproval: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryPendingSellerApproval

SavePropertyListSuccessV3PropertyListCascadeSummarySellerFailedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummarySellerFailedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummarySellerFailedCount

SavePropertyListSuccessV3PropertyListCascadeSummarySellerUpdatedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummarySellerUpdatedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummarySellerUpdatedCount

SavePropertyListSuccessV3PropertyListCascadeSummaryTotalMediaBuys: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryTotalMediaBuys: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryTotalMediaBuys

SavePropertyListSuccessV3PropertyListCascadeSummaryUpdatedCount: TypeAlias = int

SavePropertyListSuccessPropertyListCascadeSummaryUpdatedCount: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryUpdatedCount

class SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError(TypedDict):
    code: str
    message: str

SavePropertyListSuccessPropertyListPushActionRequiredOutcomePauseFailedPauseError: TypeAlias = SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError

SavePropertyListSuccessV3PropertyListPushActionRequiredReason: TypeAlias = Literal["list_update_not_applied", "list_not_enforceable"]

class SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailed(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '
    outcome: Literal["pause_failed"]
    '\n    The buy could not be paused. It may still be delivering without its property lists enforced.\n    '
    reason: SavePropertyListSuccessV3PropertyListPushActionRequiredReason
    pauseError: SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError
    '\n    Why the pause failed\n    '

SavePropertyListSuccessPropertyListPushActionRequiredOutcomePauseFailed: TypeAlias = SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailed

class SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseRequested(TypedDict):
    mediaBuyId: str
    outcome: Literal["pause_requested"]
    '\n    The pause is unconfirmed; delivery may continue.\n    '
    reason: SavePropertyListSuccessV3PropertyListPushActionRequiredReason

class SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePaused(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '
    outcome: Literal["paused"]
    '\n    The buy was paused. It stays paused until the buyer resumes it.\n    '
    reason: SavePropertyListSuccessV3PropertyListPushActionRequiredReason

SavePropertyListSuccessPropertyListPushActionRequiredOutcomePaused: TypeAlias = SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePaused

SavePropertyListSuccessV3PropertyListPushActionRequired: TypeAlias = "SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePaused | SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseFailed | SavePropertyListSuccessV3PropertyListPushActionRequiredOutcomePauseRequested"

SavePropertyListSuccessPropertyListPushActionRequired: TypeAlias = SavePropertyListSuccessV3PropertyListPushActionRequired

SavePropertyListSuccessPropertyListSaveCascadeSummaryActionRequired: TypeAlias = "list[SavePropertyListSuccessV3PropertyListPushActionRequired]"

class SavePropertyListSuccessPropertyListSaveCascadeSummary(TypedDict):
    totalMediaBuys: SavePropertyListSuccessPropertyListSaveCascadeSummaryTotalMediaBuys
    updatedCount: SavePropertyListSuccessPropertyListSaveCascadeSummaryUpdatedCount
    failedCount: SavePropertyListSuccessPropertyListSaveCascadeSummaryFailedCount
    sellerUpdatedCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummarySellerUpdatedCount]
    '\n    Active media buys whose seller confirmed an update_media_buy call. Present whenever at least one active media buy was checked.\n    '
    sellerFailedCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummarySellerFailedCount]
    '\n    Active media buys whose update_media_buy call failed. Present whenever at least one active media buy was checked.\n    '
    enforcedByAnotherRouteCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryEnforcedByAnotherRouteCount]
    '\n    Active media buys proved enforceable by another route, so no update_media_buy call was needed. Present whenever at least one active media buy was checked for enforcement.\n    '
    pausedCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryPausedCount]
    '\n    Active media buys that were paused because they did not take the change or no route enforces their lists. Present whenever at least one active media buy was checked.\n    '
    pauseFailedCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryPauseFailedCount]
    '\n    Active media buys that needed pausing but could not be paused. Present whenever at least one active media buy was checked.\n    '
    failedCampaignCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryFailedCampaignCount]
    '\n    Present only when the push could not run for one or more campaigns at all. Their active media buys are not counted above and were neither updated nor paused; save the list again to retry.\n    '
    pendingCount: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryPendingCount]
    '\n    Active media buys whose seller has not yet confirmed the change, either because it queued the change or because the shared cascade deadline elapsed before a push completed or started. They remain pending for the buyer to retry or follow up. Present whenever at least one active media buy was checked.\n    '
    pendingSellerApproval: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryPendingSellerApproval]
    '\n    One entry per active media buy awaiting seller confirmation, including buys whose campaign had not started before the shared cascade deadline. Present whenever at least one active media buy was checked.\n    '
    actionRequired: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummaryActionRequired]
    errorMessage: NotRequired[str]
    '\n    Active-buy updates could not be completed for part of the change, such as a restore or a score change whose affected lists could not be looked up. The counts cover only the pushes that completed.\n    '
    pushedListIds: NotRequired[list[str]]
    '\n    Property lists affected by a score change in this save whose push to active media buys finished inside the request.\n    '
    leftToRecheckListIds: NotRequired[list[str]]
    '\n    Property lists affected by a score change in this save whose push was cancelled or never started when the request ran out of time. Not a failure: the scheduled live-buy re-check catches their buys on its next run.\n    '

class SavePropertyListSuccessPropertyListProjection(TypedDict):
    id: str
    name: str
    purpose: Literal["include", "exclude"]
    '\n    Whether properties in this list should be included or excluded\n    '
    identifierCount: int
    unresolvedIdentifierCount: int
    registeredIdentifierCount: int
    identifierPage: SavePropertyListSuccessPropertyListProjectionIdentifierPage
    propertyCount: int
    filters: SavePropertyListSuccessPropertyListFilters | None
    createdAt: str
    updatedAt: str
    status: NotRequired[Literal["processing", "ready", "failed"]]
    errorMessage: NotRequired[str]
    resolutionSummary: NotRequired[SavePropertyListSuccessPropertyListResolutionSummary]
    cascadeSummary: NotRequired[SavePropertyListSuccessPropertyListSaveCascadeSummary]
    appliesToAllCampaigns: NotRequired[bool]
    replacedPropertyListIds: NotRequired[list[str]]
    webhookUrl: NotRequired[str]
    webhookStatus: NotRequired[Literal["pending_verification", "active", "suspended"]]

class SavePropertyListResultActionRestored(TypedDict):
    action: Literal["restored"]
    propertyList: SavePropertyListSuccessPropertyListProjection

SavePropertyListSuccessV3PropertyListCascadeSummaryActionRequired: TypeAlias = "list[SavePropertyListSuccessV3PropertyListPushActionRequired]"

class SavePropertyListSuccessV3PropertyListCascadeSummary(TypedDict):
    totalMediaBuys: SavePropertyListSuccessV3PropertyListCascadeSummaryTotalMediaBuys
    updatedCount: SavePropertyListSuccessV3PropertyListCascadeSummaryUpdatedCount
    failedCount: SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCount
    sellerUpdatedCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummarySellerUpdatedCount]
    '\n    Active media buys whose seller confirmed an update_media_buy call. Present whenever at least one active media buy was checked.\n    '
    sellerFailedCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummarySellerFailedCount]
    '\n    Active media buys whose update_media_buy call failed. Present whenever at least one active media buy was checked.\n    '
    enforcedByAnotherRouteCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryEnforcedByAnotherRouteCount]
    '\n    Active media buys proved enforceable by another route, so no update_media_buy call was needed. Present whenever at least one active media buy was checked for enforcement.\n    '
    pausedCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryPausedCount]
    '\n    Active media buys that were paused because they did not take the change or no route enforces their lists. Present whenever at least one active media buy was checked.\n    '
    pauseFailedCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryPauseFailedCount]
    '\n    Active media buys that needed pausing but could not be paused. Present whenever at least one active media buy was checked.\n    '
    failedCampaignCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryFailedCampaignCount]
    '\n    Present only when the push could not run for one or more campaigns at all. Their active media buys are not counted above and were neither updated nor paused; save the list again to retry.\n    '
    pendingCount: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryPendingCount]
    '\n    Active media buys whose seller has not yet confirmed the change, either because it queued the change or because the shared cascade deadline elapsed before a push completed or started. They remain pending for the buyer to retry or follow up. Present whenever at least one active media buy was checked.\n    '
    pendingSellerApproval: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryPendingSellerApproval]
    '\n    One entry per active media buy awaiting seller confirmation, including buys whose campaign had not started before the shared cascade deadline. Present whenever at least one active media buy was checked.\n    '
    actionRequired: NotRequired[SavePropertyListSuccessV3PropertyListCascadeSummaryActionRequired]

class SavePropertyListResultActionArchived(TypedDict):
    action: Literal["archived"]
    propertyListId: str
    cascadeSummary: SavePropertyListSuccessV3PropertyListCascadeSummary

SavePropertyListSuccessPropertyListCascadeSummary: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummary

SavePropertyListSuccessPropertyListCascadeSummaryActionRequired: TypeAlias = SavePropertyListSuccessV3PropertyListCascadeSummaryActionRequired

SavePropertyListSuccessPropertyListPushActionRequiredReason: TypeAlias = SavePropertyListSuccessV3PropertyListPushActionRequiredReason

SavePropertyListSuccessWarnings: TypeAlias = list[str]

class SavePropertyListResultActionCreated(TypedDict):
    object: SavePropertyListSuccessPropertyListProjection
    warnings: NotRequired[SavePropertyListSuccessWarnings]
    action: Literal["created"]

class SavePropertyListResultActionUpdated(TypedDict):
    object: SavePropertyListSuccessPropertyListProjection
    warnings: NotRequired[SavePropertyListSuccessWarnings]
    action: Literal["updated"]

SavePropertyListResult: TypeAlias = "SavePropertyListResultActionChecked | SavePropertyListResultActionCreated | SavePropertyListResultActionUpdated | SavePropertyListResultActionArchived | SavePropertyListResultActionRestored"

class SaveRfpInputOriginDetailsItem(TypedDict):
    key: str
    '\n    Entry name.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    value: str | float | bool
    '\n    Entry value: text, a number or true/false.\n    '

class SaveRfpInputOriginPresetValue(TypedDict):
    buyer: NotRequired[str]
    '\n    Stable buyer segment or buyer name.\n    '
    advertiser: NotRequired[str]
    '\n    Stable advertiser or brand segment.\n    '
    category: NotRequired[str]
    '\n    Commercial category.\n    '
    location: NotRequired[str]
    '\n    Geographic location.\n    '
    market: NotRequired[str]
    '\n    Commercial market.\n    '
    channels: NotRequired[list[str]]
    '\n    Normalized media channels.\n    '
    objective: NotRequired[str]
    '\n    Campaign objective.\n    '
    advertiserClass: NotRequired[Literal["brand", "agency", "marketplace", "other"]]
    '\n    Advertiser business class.\n    '
    budgetBand: NotRequired[Literal["under_10k", "10k_50k", "50k_250k", "250k_1m", "over_1m"]]
    '\n    Stable planning budget band, never exact budget.\n    '

class SaveRfpInputOriginPreset(TypedDict):
    kind: Literal["typed"]
    '\n    Current typed Quick preset.\n    '
    value: SaveRfpInputOriginPresetValue
    '\n    Quick preset data.\n    '

SaveRfpInputActionCreateOriginPresetKindTyped: TypeAlias = SaveRfpInputOriginPreset

SaveRfpInputOriginPresetKindLegacy: TypeAlias = SaveRfpInputOriginPreset

SaveRfpInputOriginPresetKindTyped: TypeAlias = SaveRfpInputOriginPreset

SaveRfpInputActionCreateOriginPresetKindTypedValue: TypeAlias = SaveRfpInputOriginPresetValue

SaveRfpInputActionCreateOriginPresetValue: TypeAlias = SaveRfpInputOriginPresetValue

SaveRfpInputOriginPresetKindTypedValue: TypeAlias = SaveRfpInputOriginPresetValue

class SaveRfpInputRequestBudgetKindThreeDecimal(TypedDict):
    kind: Literal["three_decimal"]
    '\n    Currency with 3 minor-unit decimal places.\n    '
    amount: float
    '\n    Budget in a currency with 3 minor-unit decimal places.\n    '
    currency: Literal["BHD", "JOD", "KWD", "LYD", "OMR", "TND"]
    '\n    Supported ISO currencies with 3 minor-unit decimal places.\n    '

SaveRfpInputActionAppendTurnRequestBudgetKindThreeDecimal: TypeAlias = SaveRfpInputRequestBudgetKindThreeDecimal

SaveRfpInputActionCreateRequestBudgetKindThreeDecimal: TypeAlias = SaveRfpInputRequestBudgetKindThreeDecimal

class SaveRfpInputRequestBudgetKindTwoDecimal(TypedDict):
    kind: Literal["two_decimal"]
    '\n    Currency with 2 minor-unit decimal places.\n    '
    amount: float
    '\n    Budget in a currency with 2 minor-unit decimal places.\n    '
    currency: Literal["AED", "AMD", "ANG", "AOA", "ARS", "AUD", "AWG", "AZN", "BAM", "BBD", "BDT", "BGN", "BMD", "BND", "BOB", "BRL", "BSD", "BTN", "BWP", "BYN", "BZD", "CAD", "CDF", "CHF", "CNY", "CRC", "CUC", "CUP", "CVE", "CZK", "DKK", "DOP", "DZD", "EGP", "ERN", "ETB", "EUR", "FJD", "FKP", "GBP", "GEL", "GHS", "GIP", "GMD", "GTQ", "GYD", "HKD", "HNL", "HRK", "HTG", "ILS", "INR", "JMD", "KES", "KGS", "KHR", "KYD", "KZT", "LKR", "LRD", "LSL", "MAD", "MDL", "MKD", "MNT", "MOP", "MRU", "MUR", "MVR", "MWK", "MXN", "MYR", "MZN", "NAD", "NGN", "NIO", "NOK", "NPR", "NZD", "PAB", "PEN", "PGK", "PHP", "PLN", "QAR", "RON", "RSD", "RUB", "SAR", "SBD", "SCR", "SDG", "SEK", "SGD", "SHP", "SLE", "SRD", "SSP", "STN", "SVC", "SZL", "THB", "TJS", "TMT", "TOP", "TRY", "TTD", "TWD", "TZS", "UAH", "USD", "UYU", "UZS", "VES", "WST", "XCD", "XCG", "XDR", "XSU", "ZAR", "ZMW", "ZWG", "ZWL"]
    '\n    Supported ISO currencies with 2 minor-unit decimal places.\n    '

SaveRfpInputActionAppendTurnRequestBudgetKindTwoDecimal: TypeAlias = SaveRfpInputRequestBudgetKindTwoDecimal

SaveRfpInputActionCreateRequestBudgetKindTwoDecimal: TypeAlias = SaveRfpInputRequestBudgetKindTwoDecimal

class SaveRfpInputRequestBudgetKindZeroDecimal(TypedDict):
    kind: Literal["zero_decimal"]
    '\n    Currency with 0 minor-unit decimal places.\n    '
    amount: int
    '\n    Budget in a currency with 0 minor-unit decimal places.\n    '
    currency: Literal["AFN", "ALL", "BIF", "CLP", "COP", "DJF", "GNF", "HUF", "IDR", "IQD", "IRR", "ISK", "JPY", "KMF", "KPW", "KRW", "LAK", "LBP", "MGA", "MMK", "PKR", "PYG", "RWF", "SLL", "SOS", "SYP", "UGX", "VND", "VUV", "XAF", "XOF", "XPF", "YER"]
    '\n    Supported ISO currencies with 0 minor-unit decimal places.\n    '

SaveRfpInputActionAppendTurnRequestBudget: TypeAlias = SaveRfpInputRequestBudgetKindZeroDecimal | SaveRfpInputRequestBudgetKindTwoDecimal | SaveRfpInputRequestBudgetKindThreeDecimal

SaveRfpInputActionAppendTurnRequestBudgetKindZeroDecimal: TypeAlias = SaveRfpInputRequestBudgetKindZeroDecimal

SaveRfpInputActionCreateRequestBudget: TypeAlias = SaveRfpInputRequestBudgetKindZeroDecimal | SaveRfpInputRequestBudgetKindTwoDecimal | SaveRfpInputRequestBudgetKindThreeDecimal

SaveRfpInputActionCreateRequestBudgetKindZeroDecimal: TypeAlias = SaveRfpInputRequestBudgetKindZeroDecimal

class SaveRfpInputRequestFlight(TypedDict):
    start: str
    '\n    Start date (inclusive), ISO 8601 calendar date.\n    '
    end: str
    '\n    End date (inclusive), ISO 8601 calendar date.\n    '

class SaveRfpInputRequiredLibraryUnitIdsItem(TypedDict):
    materialId: str
    '\n    Material id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    unitId: str
    '\n    Unit id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    renditionRevision: int
    '\n    Rendition revision.\n    '

SaveRfpInputActionAppendTurnRequiredLibraryUnitIdsItem: TypeAlias = SaveRfpInputRequiredLibraryUnitIdsItem

SaveRfpInputActionCreateRequiredLibraryUnitIdsItem: TypeAlias = SaveRfpInputRequiredLibraryUnitIdsItem

SaveRfpRequestAdvertiser: TypeAlias = str

SaveRfpRequestClientRequestId: TypeAlias = str

SaveRfpRequestJ: TypeAlias = JsonValue

SaveRfpRequestJsonValue: TypeAlias = JsonValue

SaveRfpRequestOriginAdvertiser: TypeAlias = str

SaveRfpRequestOriginBuyer: TypeAlias = str

SaveRfpRequestOriginCategory: TypeAlias = str

SaveRfpRequestOriginChannelsItem: TypeAlias = str

SaveRfpRequestOriginChannels: TypeAlias = "list[SaveRfpRequestOriginChannelsItem]"

SaveRfpRequestOriginMarket: TypeAlias = str

class SaveRfpInputOrigin(TypedDict):
    kind: Literal["quick", "uploaded", "inbound", "manual", "imported"]
    '\n    Origin type.\n    '
    presetId: NotRequired[str]
    '\n    Preset id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    preset: NotRequired[SaveRfpInputOriginPreset]
    '\n    Preset data.\n    '
    sourceMaterialId: NotRequired[str]
    '\n    Material id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    buyer: NotRequired[SaveRfpRequestOriginBuyer]
    '\n    Buyer.\n    '
    advertiser: NotRequired[SaveRfpRequestOriginAdvertiser]
    '\n    Advertiser.\n    '
    category: NotRequired[SaveRfpRequestOriginCategory]
    '\n    Category.\n    '
    market: NotRequired[SaveRfpRequestOriginMarket]
    '\n    Market.\n    '
    channels: NotRequired[SaveRfpRequestOriginChannels]
    '\n    Channels.\n    '
    details: NotRequired[list[SaveRfpInputOriginDetailsItem]]
    '\n    Origin facts as name/value entries.\n    '

SaveRfpInputActionCreateOrigin: TypeAlias = SaveRfpInputOrigin

SaveRfpRequestRepresentationLocale: TypeAlias = RepresentationLocale

SaveRfpRequestRequestConstraintsFormatKinds: TypeAlias = list[Literal["image", "html5", "display_tag", "image_carousel", "video_hosted", "video_vast", "audio_hosted", "audio_vast", "audio_daast", "sponsored_placement", "native_in_feed", "responsive_creative", "agent_placement", "seller_rendered_stateful_display", "coordinated_placements", "custom"]]

SaveRfpRequestRequestConstraintsMustIncludeItem: TypeAlias = str

SaveRfpRequestRequestConstraintsPlanRoles: TypeAlias = list[str]

SaveRfpRequestRequestConstraintsProductCount: TypeAlias = int

SaveRfpRequestRequestConstraintsRequiredCreativeInputsItem: TypeAlias = str

SaveRfpRequestRequestConstraintsRequiredCreativeInputs: TypeAlias = "list[SaveRfpRequestRequestConstraintsRequiredCreativeInputsItem]"

class SaveRfpInputRequestConstraints(TypedDict):
    format_kinds: NotRequired[SaveRfpRequestRequestConstraintsFormatKinds]
    '\n    Formats.\n    '
    productCount: NotRequired[SaveRfpRequestRequestConstraintsProductCount]
    '\n    Products.\n    '
    planRoles: NotRequired[SaveRfpRequestRequestConstraintsPlanRoles]
    '\n    Roles.\n    '
    measurementRequirements: NotRequired[list[Literal["brand_lift", "closed_loop_attribution", "sales_attribution"]]]
    '\n    Measurements.\n    '
    requiredInputs: NotRequired[list[Literal["flight", "audience"]]]
    '\n    Required inputs.\n    '
    requiredCreativeInputs: NotRequired[SaveRfpRequestRequestConstraintsRequiredCreativeInputs]
    '\n    Creative inputs.\n    '
    locale: NotRequired[str]
    '\n    Locale.\n    '
    mustInclude: NotRequired[list[SaveRfpRequestRequestConstraintsMustIncludeItem]]
    '\n    Legacy inputs (1-16, 1-160 chars).\n    '

SaveRfpInputActionAppendTurnRequestConstraints: TypeAlias = SaveRfpInputRequestConstraints

SaveRfpInputActionCreateRequestConstraints: TypeAlias = SaveRfpInputRequestConstraints

SaveRfpRequestRequestDimensionsAudience: TypeAlias = str

SaveRfpRequestRequestDimensionsChannel: TypeAlias = str

SaveRfpRequestRequestDimensionsChannelsItem: TypeAlias = str

SaveRfpRequestRequestDimensionsChannels: TypeAlias = "list[SaveRfpRequestRequestDimensionsChannelsItem]"

SaveRfpRequestRequestDimensionsCreativeInputsItem: TypeAlias = str

SaveRfpRequestRequestDimensionsCreativeInputs: TypeAlias = "list[SaveRfpRequestRequestDimensionsCreativeInputsItem]"

SaveRfpRequestRequestDimensionsFormatKinds: TypeAlias = list[Literal["image", "html5", "display_tag", "image_carousel", "video_hosted", "video_vast", "audio_hosted", "audio_vast", "audio_daast", "sponsored_placement", "native_in_feed", "responsive_creative", "agent_placement", "seller_rendered_stateful_display", "coordinated_placements", "custom"]]

SaveRfpRequestRequestDimensionsPlanRoles: TypeAlias = list[str]

SaveRfpRequestRequestDimensionsProductCount: TypeAlias = int

class SaveRfpInputRequestDimensions(TypedDict):
    channels: NotRequired[SaveRfpRequestRequestDimensionsChannels]
    '\n    Channels.\n    '
    channel: NotRequired[SaveRfpRequestRequestDimensionsChannel]
    '\n    Channel.\n    '
    format_kinds: NotRequired[SaveRfpRequestRequestDimensionsFormatKinds]
    '\n    Formats.\n    '
    productCount: NotRequired[SaveRfpRequestRequestDimensionsProductCount]
    '\n    Products.\n    '
    planRoles: NotRequired[SaveRfpRequestRequestDimensionsPlanRoles]
    '\n    Buyer requests; counter-pitch unsupported roles.\n    '
    audience: NotRequired[SaveRfpRequestRequestDimensionsAudience]
    '\n    Audience.\n    '
    creativeInputs: NotRequired[SaveRfpRequestRequestDimensionsCreativeInputs]
    '\n    Creative inputs.\n    '

class SaveRfpInputRequest(TypedDict):
    brief: str
    '\n    Brief.\n    '
    budget: NotRequired[SaveRfpInputRequestBudgetKindZeroDecimal | SaveRfpInputRequestBudgetKindTwoDecimal | SaveRfpInputRequestBudgetKindThreeDecimal]
    '\n    Budget.\n    '
    flight: NotRequired[SaveRfpInputRequestFlight]
    '\n    Flight dates: start and end, as YYYY-MM-DD.\n    '
    dimensions: NotRequired[SaveRfpInputRequestDimensions]
    '\n    Intent.\n    '
    constraints: NotRequired[SaveRfpInputRequestConstraints]
    '\n    Constraints.\n    '

SaveRfpInputActionAppendTurnRequest: TypeAlias = SaveRfpInputRequest

SaveRfpInputActionCreateRequest: TypeAlias = SaveRfpInputRequest

SaveRfpInputActionAppendTurnRequestDimensions: TypeAlias = SaveRfpInputRequestDimensions

SaveRfpInputActionCreateRequestDimensions: TypeAlias = SaveRfpInputRequestDimensions

SaveRfpRequestStrategyPosture: TypeAlias = str

class SaveRfpInputStrategy(TypedDict):
    posture: NotRequired[SaveRfpRequestStrategyPosture]
    '\n    Posture.\n    '
    passReason: NotRequired[str]
    '\n    Pass reason.\n    '

class SaveRfpInput(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: NotRequired[str]
    '\n    RFP id. Omit it to create an RFP.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    parentTurnId: NotRequired[str]
    '\n    Parent turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    origin: NotRequired[SaveRfpInputOrigin]
    '\n    Origin.\n    '
    purpose: NotRequired[Literal["live", "draft", "evaluation"]]
    '\n    Purpose.\n    '
    request: NotRequired[SaveRfpInputRequest]
    '\n    Request.\n    '
    strategy: NotRequired[SaveRfpInputStrategy]
    '\n    Strategy.\n    '
    requiredEndorsedPairId: NotRequired[str]
    '\n    Exact currently endorsed seller response pair to require for this composed turn.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    requiredLibraryUnitIds: NotRequired[list[SaveRfpInputRequiredLibraryUnitIdsItem]]
    '\n    Exact {materialId,unitId,renditionRevision} of reusable, price-free seller-offered Library units.\n    '
    endorsed: NotRequired[bool]
    '\n    true endorses the RFP response pair; false removes the endorsement.\n    '
    endorsementCommentary: NotRequired[str]
    '\n    Why it is endorsed. Only with endorsed true.\n    '
    responseMaterialId: NotRequired[str]
    '\n    Imported response material id to attach.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionAppendTurn: TypeAlias = SaveRfpInput

SaveRfpInputActionAttachResponse: TypeAlias = SaveRfpInput

SaveRfpInputActionCreate: TypeAlias = SaveRfpInput

SaveRfpInputActionEndorse: TypeAlias = SaveRfpInput

SaveRfpInputActionUnendorse: TypeAlias = SaveRfpInput

SaveRfpInputActionAppendTurnStrategy: TypeAlias = SaveRfpInputStrategy

SaveRfpInputActionCreateStrategy: TypeAlias = SaveRfpInputStrategy

SaveRfpSuccessSaveRfpSuccessFeedbackSavedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessFeedbackSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpSuccessSaveRfpSuccessFeedbackSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessFeedbackSavedNextRfpTurnArguments

SaveRfpSuccessSaveRfpSuccessFeedbackSavedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessFeedbackSavedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessFeedbackSaved(TypedDict):
    outcome: Literal["feedback_saved"]
    rfpId: SaveRfpSuccessSaveRfpSuccessFeedbackSavedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessFeedbackSavedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessFeedbackSavedIdempotentReplay
    clientRequestId: str
    feedbackId: str
    next: SaveRfpSuccessSaveRfpSuccessFeedbackSavedNextRfpTurn

SaveRfpSuccessSaveRfpSuccessOutcomeSavedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessOutcomeSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpSuccessSaveRfpSuccessOutcomeSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessOutcomeSavedNextRfpTurnArguments

SaveRfpSuccessSaveRfpSuccessOutcomeSavedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessOutcomeSavedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessOutcomeSaved(TypedDict):
    outcome: Literal["outcome_saved"]
    rfpId: SaveRfpSuccessSaveRfpSuccessOutcomeSavedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessOutcomeSavedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessOutcomeSavedIdempotentReplay
    outcomeId: str
    next: SaveRfpSuccessSaveRfpSuccessOutcomeSavedNextRfpTurn

SaveRfpSuccessSaveRfpSuccessPairedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessPairedNextRfpArguments(TypedDict):
    kind: Literal["rfp"]
    id: str

class SaveRfpSuccessSaveRfpSuccessPairedNextRfp(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessPairedNextRfpArguments

SaveRfpSuccessSaveRfpSuccessPairedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessPairedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessPaired(TypedDict):
    outcome: Literal["paired"]
    rfpId: SaveRfpSuccessSaveRfpSuccessPairedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessPairedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessPairedIdempotentReplay
    pairId: str
    paired: Literal[True]
    endorsed: bool
    responseKind: Literal["turn", "material"]
    clientRequestId: str
    next: SaveRfpSuccessSaveRfpSuccessPairedNextRfp

class SaveRfpSuccessSaveRfpSuccessReleasedDeliveryStatusNotAwaiting(TypedDict):
    status: Literal["not_awaiting"]
    reason: Literal["already_settled"]

class SaveRfpSuccessSaveRfpSuccessReleasedDeliveryStatusQueued(TypedDict):
    status: Literal["queued"]

SaveRfpSuccessSaveRfpSuccessReleasedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessReleasedNextRfpArguments(TypedDict):
    kind: Literal["rfp"]
    id: str

class SaveRfpSuccessSaveRfpSuccessReleasedNextRfp(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessReleasedNextRfpArguments

SaveRfpSuccessSaveRfpSuccessReleasedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessReleasedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessReleased(TypedDict):
    outcome: Literal["released"]
    rfpId: SaveRfpSuccessSaveRfpSuccessReleasedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessReleasedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessReleasedIdempotentReplay
    released: Literal[True]
    delivery: NotRequired[SaveRfpSuccessSaveRfpSuccessReleasedDeliveryStatusQueued | SaveRfpSuccessSaveRfpSuccessReleasedDeliveryStatusNotAwaiting]
    next: SaveRfpSuccessSaveRfpSuccessReleasedNextRfp

SaveRfpSuccessSaveRfpSuccessRepresentationSavedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessRepresentationSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpSuccessSaveRfpSuccessRepresentationSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessRepresentationSavedNextRfpTurnArguments

SaveRfpSuccessSaveRfpSuccessRepresentationSavedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessRepresentationSavedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessRepresentationSaved(TypedDict):
    outcome: Literal["representation_saved"]
    rfpId: SaveRfpSuccessSaveRfpSuccessRepresentationSavedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessRepresentationSavedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessRepresentationSavedIdempotentReplay
    clientRequestId: str
    representationId: str
    representationState: Literal["queued", "processing", "ready", "failed", "canceled"]
    next: SaveRfpSuccessSaveRfpSuccessRepresentationSavedNextRfpTurn

SaveRfpSuccessSaveRfpSuccessTurnSavedIdempotentReplay: TypeAlias = bool

class SaveRfpSuccessSaveRfpSuccessTurnSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpSuccessSaveRfpSuccessTurnSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpSuccessSaveRfpSuccessTurnSavedNextRfpTurnArguments

SaveRfpSuccessSaveRfpSuccessTurnSavedRfpId: TypeAlias = str

SaveRfpSuccessSaveRfpSuccessTurnSavedTurnId: TypeAlias = str

class SaveRfpSuccessSaveRfpSuccessTurnSaved(TypedDict):
    outcome: Literal["turn_saved"]
    rfpId: SaveRfpSuccessSaveRfpSuccessTurnSavedRfpId
    turnId: SaveRfpSuccessSaveRfpSuccessTurnSavedTurnId
    idempotentReplay: SaveRfpSuccessSaveRfpSuccessTurnSavedIdempotentReplay
    turnNumber: int
    responseState: str
    next: SaveRfpSuccessSaveRfpSuccessTurnSavedNextRfpTurn

SaveRfpResult: TypeAlias = "SaveRfpSuccessSaveRfpSuccessTurnSaved | SaveRfpSuccessSaveRfpSuccessFeedbackSaved | SaveRfpSuccessSaveRfpSuccessPaired | SaveRfpSuccessSaveRfpSuccessReleased | SaveRfpSuccessSaveRfpSuccessRepresentationSaved | SaveRfpSuccessSaveRfpSuccessOutcomeSaved"

class SaveRfpTurnInputRepresentation(TypedDict):
    format: Literal["seller_response_json", "buyer_proposal_json", "semantic_document_json", "html", "pdf", "pptx"]
    '\n    Format.\n    '
    renderProfile: NotRequired[Literal["seller_proposal_v1"]]
    '\n    Renderer profile.\n    '
    locale: NotRequired[RepresentationLocale]
    '\n    BCP-47 locale.\n    '
    audience: NotRequired[Literal["seller_preview", "buyer_delivery"]]
    '\n    Audience: buyer_delivery (default; no seller notes) or seller_preview.\n    '

SaveRfpInputActionRequestRepresentationRepresentation: TypeAlias = SaveRfpTurnInputRepresentation

SaveRfpTurnRequestCancelRepresentationId: TypeAlias = str

SaveRfpTurnRequestCommentary: TypeAlias = str

SaveRfpTurnRequestDetails: TypeAlias = JsonValue

SaveRfpTurnRequestFeedbackItemKey: TypeAlias = str

SaveRfpTurnRequestFeedbackItemValue: TypeAlias = str | float | bool

class SaveRfpTurnInputFeedbackItem(TypedDict):
    key: SaveRfpTurnRequestFeedbackItemKey
    '\n    Entry name.\n    '
    value: SaveRfpTurnRequestFeedbackItemValue
    '\n    Entry value: text, a number or true/false.\n    '

SaveRfpTurnRequestOutcomeDetailsItemKey: TypeAlias = str

SaveRfpTurnRequestOutcomeDetailsItemValue: TypeAlias = str | float | bool

class SaveRfpTurnInputOutcomeDetailsItem(TypedDict):
    key: SaveRfpTurnRequestOutcomeDetailsItemKey
    '\n    Entry name.\n    '
    value: SaveRfpTurnRequestOutcomeDetailsItemValue
    '\n    Entry value: text, a number or true/false.\n    '

class SaveRfpTurnInputOutcome(TypedDict):
    result: NotRequired[str]
    '\n    Result.\n    '
    finality: NotRequired[Literal["preliminary", "final", "mixed"]]
    '\n    Finality.\n    '
    details: NotRequired[list[SaveRfpTurnInputOutcomeDetailsItem]]
    '\n    Details as name/value entries, such as bookedBudget (number) and currency.\n    '

SaveRfpInputActionRecordOutcomeOutcome: TypeAlias = SaveRfpTurnInputOutcome

class SaveRfpTurnInputWithCancelRepresentationId(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: str
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionCancelRepresentation: TypeAlias = SaveRfpTurnInputWithCancelRepresentationId

class SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithCommentary(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: str
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: list[SaveRfpTurnInputFeedbackItem]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionRecordFeedback: TypeAlias = SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback

SaveRfpInputSaveRfpInputActionRecordFeedbackWithCommentary: TypeAlias = SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback

SaveRfpInputSaveRfpInputActionRecordFeedbackWithFeedback: TypeAlias = SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback

SaveRfpInputSaveRfpInputActionRecordFeedbackWithGrade: TypeAlias = SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback

SaveRfpInputSaveRfpInputActionRecordFeedbackWithLedBy: TypeAlias = SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback

class SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithGrade(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: Literal["A", "B", "C", "D", "F"]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithLedBy(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: Literal["agent", "human"]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveRfpTurnInputWithOutcome(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: SaveRfpTurnInputOutcome
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionRecordOutcome: TypeAlias = SaveRfpTurnInputWithOutcome

class SaveRfpTurnInputWithReleased(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: Literal[True]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: NotRequired[SaveRfpTurnInputRepresentation]
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionReleaseTurn: TypeAlias = SaveRfpTurnInputWithReleased

class SaveRfpTurnInputWithRepresentation(TypedDict):
    clientRequestId: NotRequired[str]
    '\n    Idempotency key.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    rfpId: str
    '\n    RFP id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    turnId: str
    '\n    Turn id.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    released: NotRequired[Literal[True]]
    '\n    true releases this ready turn.\n    '
    expiresAt: NotRequired[str]
    '\n    When you send a proposal your team wrote to a buyer, you can specify how long they have to accept it. The default is 24 hours, and you need to give them at least 1 hour, ending no later than the flight\'s start.\n    '
    representation: SaveRfpTurnInputRepresentation
    '\n    Request a proposal file.\n    '
    cancelRepresentationId: NotRequired[str]
    '\n    Cancel this requested proposal file.\n\nLeading/trailing whitespace is trimmed; the result must contain a visible character and no control, bidi, or line-separator characters.\n    '
    feedback: NotRequired[list[SaveRfpTurnInputFeedbackItem]]
    '\n    Feedback as name/value entries.\n    '
    grade: NotRequired[Literal["A", "B", "C", "D", "F"]]
    '\n    Seller grade.\n    '
    ledBy: NotRequired[Literal["agent", "human"]]
    '\n    Who led the response.\n    '
    commentary: NotRequired[str]
    '\n    Seller commentary.\n    '
    outcome: NotRequired[SaveRfpTurnInputOutcome]
    '\n    Outcome\n    '
    declineReason: NotRequired[str]
    '\n    Decline the unanswered request held for you. The buyer is told this reason as your decline, so write nothing private in it.\n    '
    retry: NotRequired[Literal[True]]
    '\n    true has your proposal agent answer the unanswered request again.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveRfpInputActionRequestRepresentation: TypeAlias = SaveRfpTurnInputWithRepresentation

SaveRfpTurnInput: TypeAlias = "SaveRfpTurnInputWithReleased | SaveRfpTurnInputWithRepresentation | SaveRfpTurnInputWithCancelRepresentationId | SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithFeedback | SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithGrade | SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithLedBy | SaveRfpTurnInputWithFeedbackGradeLedByCommentaryWithCommentary | SaveRfpTurnInputWithOutcome"

class SaveRfpTurnSuccessSaveRfpSuccessDeclinedDeliveryStatusNotAwaiting(TypedDict):
    status: Literal["not_awaiting"]
    reason: Literal["already_settled"]

class SaveRfpTurnSuccessSaveRfpSuccessDeclinedDeliveryStatusQueued(TypedDict):
    status: Literal["queued"]

SaveRfpTurnSuccessSaveRfpSuccessDeclinedDelivery: TypeAlias = "SaveRfpTurnSuccessSaveRfpSuccessDeclinedDeliveryStatusQueued | SaveRfpTurnSuccessSaveRfpSuccessDeclinedDeliveryStatusNotAwaiting"

SaveRfpTurnSuccessSaveRfpSuccessDeclinedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessDeclinedNextWorkItemArguments(TypedDict):
    kind: Literal["work_item"]
    workItemKind: Literal["rfp_response"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessDeclinedNextWorkItem(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessDeclinedNextWorkItemArguments

SaveRfpTurnSuccessSaveRfpSuccessDeclinedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessDeclinedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessDeclined(TypedDict):
    outcome: Literal["declined"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessDeclinedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessDeclinedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessDeclinedIdempotentReplay
    declined: Literal[True]
    delivery: SaveRfpTurnSuccessSaveRfpSuccessDeclinedDelivery
    next: SaveRfpTurnSuccessSaveRfpSuccessDeclinedNextWorkItem

SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedNextRfpTurnArguments

SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessFeedbackSaved(TypedDict):
    outcome: Literal["feedback_saved"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedIdempotentReplay
    clientRequestId: str
    feedbackId: str
    next: SaveRfpTurnSuccessSaveRfpSuccessFeedbackSavedNextRfpTurn

SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedNextRfpTurnArguments

SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessOutcomeSaved(TypedDict):
    outcome: Literal["outcome_saved"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedIdempotentReplay
    outcomeId: str
    next: SaveRfpTurnSuccessSaveRfpSuccessOutcomeSavedNextRfpTurn

class SaveRfpTurnSuccessSaveRfpSuccessReleasedDeliveryStatusNotAwaiting(TypedDict):
    status: Literal["not_awaiting"]
    reason: Literal["already_settled"]

class SaveRfpTurnSuccessSaveRfpSuccessReleasedDeliveryStatusQueued(TypedDict):
    status: Literal["queued"]

SaveRfpTurnSuccessSaveRfpSuccessReleasedDelivery: TypeAlias = "SaveRfpTurnSuccessSaveRfpSuccessReleasedDeliveryStatusQueued | SaveRfpTurnSuccessSaveRfpSuccessReleasedDeliveryStatusNotAwaiting"

SaveRfpTurnSuccessSaveRfpSuccessReleasedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessReleasedNextArguments(TypedDict):
    kind: Literal["rfp"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessReleasedNext(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessReleasedNextArguments

SaveRfpTurnSuccessSaveRfpSuccessReleasedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessReleasedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessReleased(TypedDict):
    outcome: Literal["released"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessReleasedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessReleasedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessReleasedIdempotentReplay
    released: Literal[True]
    delivery: NotRequired[SaveRfpTurnSuccessSaveRfpSuccessReleasedDelivery]
    next: SaveRfpTurnSuccessSaveRfpSuccessReleasedNext

SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedNextRfpTurnArguments(TypedDict):
    kind: Literal["rfp_turn"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedNextRfpTurn(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedNextRfpTurnArguments

SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessRepresentationSaved(TypedDict):
    outcome: Literal["representation_saved"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedIdempotentReplay
    clientRequestId: str
    representationId: str
    representationState: Literal["queued", "processing", "ready", "failed", "canceled"]
    next: SaveRfpTurnSuccessSaveRfpSuccessRepresentationSavedNextRfpTurn

class SaveRfpTurnSuccessSaveRfpSuccessRetriedDelivery(TypedDict):
    status: Literal["queued"]

SaveRfpTurnSuccessSaveRfpSuccessRetriedIdempotentReplay: TypeAlias = bool

class SaveRfpTurnSuccessSaveRfpSuccessRetriedNextWorkItemArguments(TypedDict):
    kind: Literal["work_item"]
    workItemKind: Literal["rfp_response"]
    id: str

class SaveRfpTurnSuccessSaveRfpSuccessRetriedNextWorkItem(TypedDict):
    tool: Literal["get"]
    arguments: SaveRfpTurnSuccessSaveRfpSuccessRetriedNextWorkItemArguments

SaveRfpTurnSuccessSaveRfpSuccessRetriedRfpId: TypeAlias = str

SaveRfpTurnSuccessSaveRfpSuccessRetriedTurnId: TypeAlias = str

class SaveRfpTurnSuccessSaveRfpSuccessRetried(TypedDict):
    outcome: Literal["retried"]
    rfpId: SaveRfpTurnSuccessSaveRfpSuccessRetriedRfpId
    turnId: SaveRfpTurnSuccessSaveRfpSuccessRetriedTurnId
    idempotentReplay: SaveRfpTurnSuccessSaveRfpSuccessRetriedIdempotentReplay
    retried: Literal[True]
    delivery: SaveRfpTurnSuccessSaveRfpSuccessRetriedDelivery
    next: SaveRfpTurnSuccessSaveRfpSuccessRetriedNextWorkItem

SaveRfpTurnResult: TypeAlias = "SaveRfpTurnSuccessSaveRfpSuccessFeedbackSaved | SaveRfpTurnSuccessSaveRfpSuccessReleased | SaveRfpTurnSuccessSaveRfpSuccessRepresentationSaved | SaveRfpTurnSuccessSaveRfpSuccessOutcomeSaved | SaveRfpTurnSuccessSaveRfpSuccessDeclined | SaveRfpTurnSuccessSaveRfpSuccessRetried"

class SaveSellerInputAdmissionDecisionDecline(TypedDict):
    intakeId: str
    '\n    Pending buyer-account intake ID from get(account_relationship).\n    '
    expectedVersion: int
    '\n    Current intake version from get(account_relationship).\n    '
    decision: Literal["decline"]
    '\n    Decline this pending buyer-account intake.\n    '
    message: str
    '\n    Reason recorded with the decision to decline this intake.\n    '

class SaveSellerInputAdmissionDecisionReopen(TypedDict):
    intakeId: str
    '\n    Declined buyer-account intake ID from get(account_relationship).\n    '
    expectedVersion: int
    '\n    Current intake version from get(account_relationship).\n    '
    decision: Literal["reopen"]
    '\n    Return this declined intake to pending review.\n    '
    message: NotRequired[str]
    '\n    Optional note recorded with this decision.\n    '

class SaveSellerInputConfiguredCapabilities(TypedDict):
    offersCreativeReview: NotRequired[bool]
    '\n    Advertise creative review to buyers.\n    '
    offersCampaignApproval: NotRequired[bool]
    '\n    Advertise campaign approval to buyers.\n    '

class SaveSellerInputDemandContactValue(TypedDict):
    name: str
    '\n    Name of the buyer-facing demand contact.\n    '
    email: str
    '\n    Email address of the buyer-facing demand contact.\n    '

class SaveSellerInputDemoLease(TypedDict):
    action: Literal["reset", "delete"]
    '\n    reset rebuilds the sample data; delete removes the demo and its data.\n    '
    confirm: NotRequired[bool]
    '\n    Send true after the person confirms; without it nothing changes.\n    '

class SaveSellerInputDemoRehearsal(TypedDict):
    action: Literal["prepare", "start"]
    '\n    prepare loads the teaching sources. start opens the held-out evaluation once rehearsal.state is ready.\n    '
    clientRequestId: NotRequired[str]
    '\n    Required for start. The same key returns the same run.\n    '

class SaveSellerInputDemo(TypedDict):
    rehearsal: NotRequired[SaveSellerInputDemoRehearsal]
    '\n    Demo rehearsal step. State: get(seller, include: ["demoEvaluation"]).\n    '
    lease: NotRequired[SaveSellerInputDemoLease]
    '\n    Reset or delete the demo, with confirm: true.\n    '
    expiresAt: NotRequired[str]
    '\n    New expiry: after the current one, at most 7 days past it.\n    '
    sourceRecipeIds: NotRequired[list[Literal["sample-publisher-display", "sample-publisher-ctv", "sample-retail-media"]]]
    '\n    The complete set of sample sources; keep sample-publisher-display.\n    '

class SaveSellerInputDistributionChatgptApproveListing(TypedDict):
    fingerprint: str
    '\n    listingFingerprint you reviewed.\n    '
    acknowledgeLegacyConflicts: NotRequired[Literal[True]]
    '\n    Confirm the current value of a legacy conflict.\n    '

class SaveSellerInputDistributionChatgptIconsSourceAutomatic(TypedDict):
    source: Literal["automatic"]
    '\n    Brand-identity icons.\n    '

class SaveSellerInputDistributionChatgptIconsSourceManual(TypedDict):
    source: Literal["manual"]
    '\n    Your own icons.\n    '
    directoryIconDataUrl: str
    '\n    256 px PNG data URL.\n    '
    composerIconDataUrl: str
    '\n    48 px PNG data URL.\n    '

class SaveSellerInputDistributionChatgpt(TypedDict):
    icons: NotRequired[SaveSellerInputDistributionChatgptIconsSourceAutomatic | SaveSellerInputDistributionChatgptIconsSourceManual]
    '\n    Icon choice. A change clears the listing approval.\n    '
    approveListing: NotRequired[SaveSellerInputDistributionChatgptApproveListing]
    '\n    Approve the reviewed ChatGPT listing: approval_required, an admin approves on the web.\n    '

class SaveSellerInputDistributionRequestTextLine(TypedDict):
    areaCode: str
    '\n    US area code to buy the number in.\n    '
    requestId: str
    '\n    Idempotency UUID for this intended line. Sending it again returns the same approval.\n    '

class SaveSellerInputDistribution(TypedDict):
    openaiChallengeToken: NotRequired[str | None]
    '\n    OpenAI domain-challenge token, or null to remove it.\n    '
    confirmReplace: NotRequired[bool]
    '\n    Confirm replacing the current OpenAI challenge token.\n    '
    confirmRemove: NotRequired[bool]
    '\n    Confirm removing the current OpenAI challenge token.\n    '
    hostname: NotRequired[str]
    '\n    Public listing domain. To replace a saved one, send preview: true, then confirmationToken.\n    '
    activateHostname: NotRequired[Literal[True]]
    '\n    Check DNS, TLS and ownership of the saved domain.\n    '
    checkOpenaiChallenge: NotRequired[Literal[True]]
    '\n    Re-check the OpenAI verification URL.\n    '
    visibility: NotRequired[Literal["unlisted", "interchange", "public"]]
    '\n    `unlisted` unlists now. `interchange` and `public` return approval_required: an admin approves on the web.\n    '
    chatgpt: NotRequired[SaveSellerInputDistributionChatgpt]
    '\n    ChatGPT app: icons, or approve the reviewed listing.\n    '
    revokeReviewerSandbox: NotRequired[Literal[True]]
    '\n    Revoke the ChatGPT reviewer sandbox now.\n    '
    requestTextLine: NotRequired[SaveSellerInputDistributionRequestTextLine]
    '\n    Buy the agent text line: approval_required, an admin approves on the web. It costs money.\n    '
    requestReviewerSandbox: NotRequired[Literal[True]]
    '\n    Request the ChatGPT reviewer sandbox: approval_required, an admin approves on the web. Needs a public listing.\n    '

class SaveSellerInputInformationRequestActionConfirm(TypedDict):
    action: Literal["confirm"]
    '\n    Confirm the buyer provided what you asked for.\n    '
    requestId: str
    '\n    The information request id from get(account_relationship) case.informationRequest.\n    '

class SaveSellerInputInformationRequestActionRequestSetup(TypedDict):
    message: str
    '\n    What you need from the buyer: plain text, 1-2000 characters, no markup.\n    '
    url: NotRequired[str]
    '\n    Your own HTTPS process link for the buyer (credit form, portal); no credentials.\n    '
    expires_at: str
    '\n    When the request lapses: in the future, within 365 days.\n    '

class SaveSellerInputInformationRequestActionRequest(TypedDict):
    action: Literal["request"]
    '\n    Ask the buyer for information or an external action.\n    '
    intakeId: str
    '\n    Pending intake ID from get(account_relationship).\n    '
    setup: SaveSellerInputInformationRequestActionRequestSetup
    '\n    AdCP\'s account setup object: what you ask the buyer to do.\n    '

class SaveSellerInputInformationRequestActionWithdraw(TypedDict):
    action: Literal["withdraw"]
    '\n    Drop your own pending request without deciding the intake.\n    '
    requestId: str
    '\n    The information request id from get(account_relationship) case.informationRequest.\n    '
    reason: NotRequired[str]
    '\n    Why you are withdrawing it.\n    '

class SaveSellerInputMaterialCandidate(TypedDict):
    sourceMaterialId: str
    '\n    Source Material id returned by get(material).\n    '
    sourceRevision: int
    '\n    Exact immutable Material source revision reviewed.\n    '
    candidateId: str
    '\n    Stable candidate id returned by get(material).\n    '
    advertiserRef: NotRequired[str]
    '\n    Required exact advertiser scope for advertiser-confidential Material.\n    '

class SaveSellerInputReadyToInvoiceActionAssertEvidence(TypedDict):
    reference: NotRequired[str]
    '\n    Reference in your finance system.\n    '
    note: NotRequired[str]
    '\n    Short note.\n    '

class SaveSellerInputReadyToInvoiceActionAssertOperatorUnit(TypedDict):
    id: str
    '\n    Unit id.\n    '

class SaveSellerInputReadyToInvoiceActionRevoke(TypedDict):
    action: Literal["revoke"]
    '\n    Revoke an assertion: grants billed to that party return to payment_required.\n    '
    assertionId: str
    '\n    From get(account_relationship) billingReadiness.\n    '
    reason: str
    '\n    Why billability is withdrawn.\n    '

class SaveSellerInputUseCasesItem(TypedDict):
    useCaseId: Literal["display_with_our_tag", "vast_video_or_audio_with_our_trackers", "format_with_our_trackers", "cost_per_completed_view_video", "cpa_and_conversion_tracking", "audience_or_signal_targeting", "tmp", "creator_sponsorship", "seller_reported_sandbox_buy"]
    '\n    Use case ID from seller readiness.\n    '
    stance: Literal["pursuing", "not_for_us"] | None
    '\n    Seller choice, or null to clear.\n    '

SaveSellerRequestAdmissionBillingEntityLegalName: TypeAlias = str

SaveSellerRequestAdmissionBillingEntityRegistrationNumber: TypeAlias = str

SaveSellerRequestAdmissionBillingEntityTaxId: TypeAlias = str

SaveSellerRequestAdmissionBillingEntityVatId: TypeAlias = str

class SaveSellerInputAdmissionDecisionAdmitBillingEntity(TypedDict):
    legal_name: SaveSellerRequestAdmissionBillingEntityLegalName
    '\n    Legal name of the invoiced entity.\n    '
    vat_id: NotRequired[SaveSellerRequestAdmissionBillingEntityVatId]
    '\n    VAT id of the invoiced entity.\n    '
    tax_id: NotRequired[SaveSellerRequestAdmissionBillingEntityTaxId]
    '\n    Tax id of the invoiced entity.\n    '
    registration_number: NotRequired[SaveSellerRequestAdmissionBillingEntityRegistrationNumber]
    '\n    Company registration number of the invoiced entity.\n    '

class SaveSellerInputAdmissionDecisionAdmit(TypedDict):
    intakeId: str
    '\n    Pending buyer-account intake ID from get(account_relationship).\n    '
    expectedVersion: int
    '\n    Current intake version from get(account_relationship).\n    '
    decision: Literal["admit"]
    '\n    Record admission for this pending buyer-account intake.\n    '
    billing: NotRequired[Literal["agent", "operator"]]
    '\n    Who is invoiced. Omit to accept what the buyer asked for. operator only if the buyer asked for it.\n    '
    billing_entity: NotRequired[SaveSellerInputAdmissionDecisionAdmitBillingEntity]
    '\n    Needs billing operator. Omit to use the entity the buyer named.\n    '
    message: NotRequired[str]
    '\n    Optional note recorded with this admission decision.\n    '

SaveSellerRequestChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

SaveSellerRequestCountriesItem: TypeAlias = str

SaveSellerRequestDefaultCurrency: TypeAlias = Literal["USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD", "CNY", "HKD", "SGD", "SEK", "NOK", "DKK", "PLN", "KRW", "INR", "MXN", "BRL", "ZAR", "TRY"]

SaveSellerRequestListingChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

SaveSellerRequestListingCountriesItem: TypeAlias = str

SaveSellerRequestListingPrivacyUrl: TypeAlias = str

SaveSellerRequestListingSupportUrl: TypeAlias = str

SaveSellerRequestListingTermsUrl: TypeAlias = str

SaveSellerRequestListingWebsite: TypeAlias = str

class SaveSellerRequestListing(TypedDict):
    description: NotRequired[str | None]
    '\n    Short listing description, or null to clear.\n    '
    channels: NotRequired[list[SaveSellerRequestListingChannelsItem]]
    '\n    Buyer-visible channels.\n    '
    countries: NotRequired[list[SaveSellerRequestListingCountriesItem] | None]
    '\n    Buyer-visible ISO countries, or null to clear.\n    '
    acceptsAllCountries: NotRequired[bool]
    '\n    Accept briefs from every country.\n    '
    subtitle: NotRequired[str | None]
    '\n    Channel-listing tagline; ChatGPT shows 30 characters.\n    '
    website: NotRequired[SaveSellerRequestListingWebsite | None]
    '\n    Overrides brand.json.\n    '
    supportUrl: NotRequired[SaveSellerRequestListingSupportUrl | None]
    '\n    Support page.\n    '
    privacyUrl: NotRequired[SaveSellerRequestListingPrivacyUrl | None]
    '\n    Privacy policy.\n    '
    termsUrl: NotRequired[SaveSellerRequestListingTermsUrl | None]
    '\n    Terms of service.\n    '

SaveSellerRequestMediaKitChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

SaveSellerRequestMediaKitCountriesItem: TypeAlias = str

SaveSellerRequestMediaKitPrivacyUrl: TypeAlias = str

SaveSellerRequestMediaKitSupportUrl: TypeAlias = str

SaveSellerRequestMediaKitTermsUrl: TypeAlias = str

SaveSellerRequestMediaKitWebsite: TypeAlias = str

class SaveSellerRequestMediaKit(TypedDict):
    description: NotRequired[str | None]
    '\n    Short listing description, or null to clear.\n    '
    channels: NotRequired[list[SaveSellerRequestMediaKitChannelsItem]]
    '\n    Buyer-visible channels.\n    '
    countries: NotRequired[list[SaveSellerRequestMediaKitCountriesItem] | None]
    '\n    Buyer-visible ISO countries, or null to clear.\n    '
    acceptsAllCountries: NotRequired[bool]
    '\n    Accept briefs from every country.\n    '
    subtitle: NotRequired[str | None]
    '\n    Channel-listing tagline; ChatGPT shows 30 characters.\n    '
    website: NotRequired[SaveSellerRequestMediaKitWebsite | None]
    '\n    Overrides brand.json.\n    '
    supportUrl: NotRequired[SaveSellerRequestMediaKitSupportUrl | None]
    '\n    Support page.\n    '
    privacyUrl: NotRequired[SaveSellerRequestMediaKitPrivacyUrl | None]
    '\n    Privacy policy.\n    '
    termsUrl: NotRequired[SaveSellerRequestMediaKitTermsUrl | None]
    '\n    Terms of service.\n    '

SaveSellerRequestOperatorDomain: TypeAlias = str

SaveSellerRequestPaymentCurrenciesItem: TypeAlias = Literal["USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD", "CNY", "HKD", "SGD", "SEK", "NOK", "DKK", "PLN", "KRW", "INR", "MXN", "BRL", "ZAR", "TRY"]

SaveSellerRequestReadyToInvoiceBillingEntityLegalName: TypeAlias = str

SaveSellerRequestReadyToInvoiceBillingEntityRegistrationNumber: TypeAlias = str

SaveSellerRequestReadyToInvoiceBillingEntityTaxId: TypeAlias = str

SaveSellerRequestReadyToInvoiceBillingEntityVatId: TypeAlias = str

class SaveSellerInputReadyToInvoiceActionAssertBillingEntity(TypedDict):
    legal_name: SaveSellerRequestReadyToInvoiceBillingEntityLegalName
    '\n    Legal name of the invoiced entity.\n    '
    vat_id: NotRequired[SaveSellerRequestReadyToInvoiceBillingEntityVatId]
    '\n    VAT id, if the gate shows one.\n    '
    tax_id: NotRequired[SaveSellerRequestReadyToInvoiceBillingEntityTaxId]
    '\n    Tax id, if the gate shows one.\n    '
    registration_number: NotRequired[SaveSellerRequestReadyToInvoiceBillingEntityRegistrationNumber]
    '\n    Company registration number, if the gate shows one.\n    '

class SaveSellerInputReadyToInvoiceActionAssert(TypedDict):
    action: Literal["assert"]
    '\n    Assert that the billing party is billable, for one relationship or for an operator.\n    '
    relationshipId: NotRequired[str]
    '\n    From get(account_relationship). Send this or operator, not both.\n    '
    operator: NotRequired[str]
    '\n    Operator domain. Covers that operator\'s verified brands billed to it at this billing_entity. Needs billing operator.\n    '
    operator_unit: NotRequired[SaveSellerInputReadyToInvoiceActionAssertOperatorUnit]
    '\n    AdCP operator unit. Covers only that unit; without it, only brands with no unit.\n    '
    billing: Literal["operator", "advertiser"]
    '\n    Who you invoice: operator or advertiser.\n    '
    billing_entity: SaveSellerInputReadyToInvoiceActionAssertBillingEntity
    '\n    The legal entity invoiced. Repeat the gate billing_entity exactly, including every identifier it shows.\n    '
    authority: Literal["crm", "erp", "finance_staff", "external_workflow"]
    '\n    Where the confirmation comes from.\n    '
    evidence: NotRequired[SaveSellerInputReadyToInvoiceActionAssertEvidence]
    '\n    A short reference or note; never a document.\n    '
    validUntil: NotRequired[str]
    '\n    When the assertion stops counting; in the future.\n    '

SaveSellerRequestResolveBrand: TypeAlias = str

SaveSellerRequestSellerProposalAgentInputAnswering: TypeAlias = str

SaveSellerRequestSellerProposalAgentInputShadow: TypeAlias = str

class SaveSellerRequestSellerProposalAgentInput(TypedDict):
    answering: SaveSellerRequestSellerProposalAgentInputAnswering
    '\n    Who answers your buyers: prime (default) or own.\n    '
    shadow: SaveSellerRequestSellerProposalAgentInputShadow | None
    '\n    Also gets each request; proposals are recorded, never shown. null for none.\n    '
    ownAgentId: str | None
    '\n    Your proposal agent when own is used, else null.\n    '
    expectedUpdatedAt: str | None
    '\n    proposalAgent.updatedAt as read; null if never saved.\n    '

SaveSellerRequestSourceDecisionExpectedVersion: TypeAlias = int

SaveSellerRequestSourceDecisionInventorySourceKey: TypeAlias = str

SaveSellerRequestSourceDecisionRelationshipId: TypeAlias = str

class SaveSellerInputSourceDecisionDecisionBound(TypedDict):
    relationshipId: SaveSellerRequestSourceDecisionRelationshipId
    inventorySourceKey: SaveSellerRequestSourceDecisionInventorySourceKey
    expectedVersion: SaveSellerRequestSourceDecisionExpectedVersion
    decision: Literal["bound"]
    '\n    Map an account.\n    '
    bindingMode: NotRequired[Literal["dedicated", "shared_default", "operator_shared"]]
    '\n    dedicated (the default) maps sourceExternalAccountId. shared_default binds the source default account instead and takes no account id; see the source interchangeDefault. operator_shared maps it as the operator\'s shared account.\n    '
    sourceExternalAccountId: NotRequired[str]
    '\n    Source account to map, usually a candidate. Required unless bindingMode is shared_default.\n    '

class SaveSellerInputSourceDecisionDecisionNotRequired(TypedDict):
    relationshipId: SaveSellerRequestSourceDecisionRelationshipId
    inventorySourceKey: SaveSellerRequestSourceDecisionInventorySourceKey
    expectedVersion: SaveSellerRequestSourceDecisionExpectedVersion
    decision: Literal["not_required"]
    '\n    No account needed.\n    '

class SaveSellerInputSourceDecisionDecisionRequestAgain(TypedDict):
    relationshipId: SaveSellerRequestSourceDecisionRelationshipId
    inventorySourceKey: SaveSellerRequestSourceDecisionInventorySourceKey
    expectedVersion: SaveSellerRequestSourceDecisionExpectedVersion
    decision: Literal["request_again"]
    '\n    Send the refused request again.\n    '

class SaveSellerInput(TypedDict):
    resolveBrand: NotRequired[SaveSellerRequestResolveBrand]
    '\n    Look up public brand.json without saving. Send as the only field.\n    '
    identityContract: NotRequired[Literal["confirmed-v1"]]
    '\n    Opt in to identity preview and confirmation. Guide: /v3/identity-setup.\n    '
    preview: NotRequired[bool]
    '\n    Preview an operator-domain or Distribution hostname change.\n    '
    confirmationToken: NotRequired[str]
    '\n    Token from the identity or hostname preview, sent after the human confirms.\n    '
    materialCandidate: NotRequired[SaveSellerInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    operatorDomain: NotRequired[SaveSellerRequestOperatorDomain]
    '\n    Canonical brand domain. A change can clear prior identity fields only with explicit confirmation.\n    '
    confirmOperatorDomainProfileReset: NotRequired[bool]
    '\n    Allow a changed brand domain to clear identity fields curated for the previous operator.\n    '
    configuredCapabilities: NotRequired[SaveSellerInputConfiguredCapabilities]
    '\n    Flags to patch; any omitted flag stays unchanged.\n    '
    setupIntent: NotRequired[Literal["third_party_connect", "sell_through_scope3"]]
    '\n    Records selling intent. Composition derives from Source product paths and access.\n    '
    apostraParticipation: NotRequired[Literal["PARTICIPATING", "OPTED_OUT"]]
    '\n    Whether the Seller takes part in being bought through Apostra after review by Apostra, or has opted out of it. This is not the Listed on Apostra discovery setting, and participating never grants eligibility to transact.\n    '
    marketplaceParticipation: NotRequired[Literal["PUBLISHED", "OPTED_OUT"]]
    '\n    Deprecated: use apostraParticipation. PUBLISHED means PARTICIPATING and OPTED_OUT means OPTED_OUT.\n    '
    demandContact: NotRequired[SaveSellerInputDemandContactValue | None]
    '\n    Demand contact, or null to clear it.\n    '
    description: NotRequired[str | None]
    '\n    Short listing description, or null to clear it.\n    '
    channels: NotRequired[list[SaveSellerRequestChannelsItem]]
    '\n    Buyer-visible channels.\n    '
    countries: NotRequired[list[SaveSellerRequestCountriesItem] | None]
    '\n    Buyer-visible ISO countries, or null to clear; saving confirms these markets.\n    '
    acceptsAllCountries: NotRequired[bool]
    '\n    Explicitly accept briefs from every country.\n    '
    listing: NotRequired[SaveSellerRequestListing]
    '\n    Canonical grouped Listing write; alternative to the flat fields below.\n    '
    mediaKit: NotRequired[SaveSellerRequestMediaKit]
    '\n    Deprecated alias for `listing`.\n    '
    defaultCurrency: NotRequired[SaveSellerRequestDefaultCurrency]
    '\n    Primary seller-confirmed settlement currency.\n    '
    paymentCurrencies: NotRequired[list[SaveSellerRequestPaymentCurrenciesItem]]
    '\n    Currencies the Seller Account accepts for settlement; include the primary currency.\n    '
    confirmCurrencyCatalogImpact: NotRequired[bool]
    '\n    Allow a settlement-currency change even when it hides currently buyer-visible fixed prices.\n    '
    distribution: NotRequired[SaveSellerInputDistribution]
    '\n    Admin-only. One Distribution change per call, sent alone.\n    '
    admission: NotRequired[SaveSellerInputAdmissionDecisionAdmit | SaveSellerInputAdmissionDecisionDecline | SaveSellerInputAdmissionDecisionReopen]
    '\n    Seller-only pending buyer relationship decision; read its intake version immediately before saving.\n    '
    sourceDecision: NotRequired[SaveSellerInputSourceDecisionDecisionBound | SaveSellerInputSourceDecisionDecisionNotRequired | SaveSellerInputSourceDecisionDecisionRequestAgain]
    '\n    Which account serves an admitted buyer on one source, or send a refused source\'s account request again (see get(account_relationship) sources). Send alone.\n    '
    demo: NotRequired[SaveSellerInputDemo]
    '\n    Demo expiry and sample sources, a rehearsal step, or a confirmed reset or delete. Send alone, one kind per call. Create is on the demo Page.\n    '
    informationRequest: NotRequired[SaveSellerInputInformationRequestActionRequest | SaveSellerInputInformationRequestActionConfirm | SaveSellerInputInformationRequestActionWithdraw]
    '\n    Ask a buyer for information on a pending intake, confirm it, or withdraw it (see get(account_relationship) case). Send alone.\n    '
    readyToInvoice: NotRequired[SaveSellerInputReadyToInvoiceActionAssert | SaveSellerInputReadyToInvoiceActionRevoke]
    '\n    Assert or revoke that a direct-billed buyer is billable (see get(account_relationship) billingGate). Send alone.\n    '
    isPaused: NotRequired[bool]
    '\n    Hold (true) or resume (false) new business: buyers stop discovering the Seller and buying; existing delivery continues. Send alone.\n    '
    expectedIsPaused: NotRequired[bool]
    '\n    With isPaused: the hold you last read; a changed hold returns CONFLICT.\n    '
    sellingMode: NotRequired[Literal["listing", "storefront"]]
    '\n    Change the account type in place. Direct administrator only. `listing` is refused while Storefront work runs and closes Enhanced Reporting. Send alone.\n    '
    proposalAgent: NotRequired[SaveSellerRequestSellerProposalAgentInput]
    '\n    Choose the proposal agent that answers buyer requests. Direct administrator only. Send alone.\n    '
    useCases: NotRequired[list[SaveSellerInputUseCasesItem]]
    '\n    Send useCases in its own call; offered is derived and cannot be set; null clears.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveSellerSuccessSaveSellerSuccessAdmissionRecorded(TypedDict):
    outcome: Literal["admission_recorded"]
    action: Literal["admission_recorded"]
    intakeId: str
    decision: Literal["admit"]

class SaveSellerSuccessSaveSellerSuccessApprovalRequiredApproval(TypedDict):
    id: str
    kind: str
    state: str
    url: str
    expiresAt: str

class SaveSellerSuccessSaveSellerSuccessApprovalRequired(TypedDict):
    outcome: Literal["approval_required"]
    action: Literal["approval_required"]
    message: str
    approval: SaveSellerSuccessSaveSellerSuccessApprovalRequiredApproval
    idempotencyKey: NotRequired[str]

SaveSellerSuccessSaveSellerSuccessBrandResolvedBrand: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSaveSellerSuccessBrandResolved(TypedDict):
    outcome: Literal["brand_resolved"]
    action: Literal["brand_resolved"]
    brand: SaveSellerSuccessSaveSellerSuccessBrandResolvedBrand

class SaveSellerSuccessSaveSellerSuccessDeclineRecorded(TypedDict):
    outcome: Literal["decline_recorded"]
    action: Literal["decline_recorded"]
    intakeId: str
    decision: Literal["decline"]

class SaveSellerSuccessSaveSellerSuccessDemoDeletedDemoAccountValue(TypedDict):
    outcome: str

class SaveSellerSuccessSaveSellerSuccessDemoDeleted(TypedDict):
    outcome: Literal["demo_deleted"]
    action: Literal["demo_deleted"]
    deleted: Literal[True]
    demoAccount: SaveSellerSuccessSaveSellerSuccessDemoDeletedDemoAccountValue | None

class SaveSellerSuccessSaveSellerSuccessInformationConfirmed(TypedDict):
    outcome: Literal["information_confirmed"]
    action: Literal["information_confirmed"]
    requestId: str

class SaveSellerSuccessSaveSellerSuccessInformationRequestedSetup(TypedDict):
    message: str
    url: NotRequired[str]
    expires_at: str

class SaveSellerSuccessSaveSellerSuccessInformationRequested(TypedDict):
    outcome: Literal["information_requested"]
    action: Literal["information_requested"]
    intakeId: str
    requestId: str | None
    setup: SaveSellerSuccessSaveSellerSuccessInformationRequestedSetup
    launchUrl: str | None

class SaveSellerSuccessSaveSellerSuccessInformationWithdrawn(TypedDict):
    outcome: Literal["information_withdrawn"]
    action: Literal["information_withdrawn"]
    requestId: str

SaveSellerSuccessSaveSellerSuccessPreviewAfter: TypeAlias = dict[str, JsonValue]

SaveSellerSuccessSaveSellerSuccessPreviewBefore: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSaveSellerSuccessPreview(TypedDict):
    outcome: Literal["preview"]
    action: Literal["preview"]
    identityContract: Literal["confirmed-v1"]
    requiresConfirmation: bool
    confirmationToken: str
    before: SaveSellerSuccessSaveSellerSuccessPreviewBefore
    after: SaveSellerSuccessSaveSellerSuccessPreviewAfter
    docs: str

SaveSellerSuccessSaveSellerSuccessProposalAgentAction: TypeAlias = Literal["proposal_agent_saved", "proposal_agent_unchanged"]

SaveSellerSuccessSaveSellerSuccessProposalAgentOutcome: TypeAlias = Literal["proposal_agent_saved", "proposal_agent_unchanged"]

class SaveSellerSuccessSaveSellerSuccessProposalAgentProposalAgentOwnAgentValue(TypedDict):
    id: str
    name: str
    endpointHost: str | None
    state: Literal["verified", "unverified", "archived"]

class SaveSellerSuccessSaveSellerSuccessProposalAgentProposalAgent(TypedDict):
    answering: Literal["prime", "own"]
    shadow: Literal["prime", "own"] | None
    ownAgent: SaveSellerSuccessSaveSellerSuccessProposalAgentProposalAgentOwnAgentValue | None
    updatedAt: str | None
    updatedBy: str | None

class SaveSellerSuccessSaveSellerSuccessProposalAgent(TypedDict):
    outcome: SaveSellerSuccessSaveSellerSuccessProposalAgentOutcome
    action: SaveSellerSuccessSaveSellerSuccessProposalAgentAction
    proposalAgent: SaveSellerSuccessSaveSellerSuccessProposalAgentProposalAgent

class SaveSellerSuccessSaveSellerSuccessReadbackUnavailable(TypedDict):
    outcome: Literal["readback_unavailable"]
    action: Literal["updated"]
    warning: Literal["updated_but_readback_unavailable"]
    readback: Literal["unavailable"]

class SaveSellerSuccessSaveSellerSuccessReadyToInvoiceAssertedOperatorUnit(TypedDict):
    id: str

class SaveSellerSuccessSaveSellerSuccessReadyToInvoiceAsserted(TypedDict):
    outcome: Literal["ready_to_invoice_asserted"]
    action: Literal["ready_to_invoice_asserted"]
    relationshipId: NotRequired[str]
    operator: NotRequired[str]
    operator_unit: NotRequired[SaveSellerSuccessSaveSellerSuccessReadyToInvoiceAssertedOperatorUnit]
    assertionId: str | None
    billing: Literal["operator", "advertiser"]

class SaveSellerSuccessSaveSellerSuccessReadyToInvoiceRevoked(TypedDict):
    outcome: Literal["ready_to_invoice_revoked"]
    action: Literal["ready_to_invoice_revoked"]
    assertionId: str

class SaveSellerSuccessSaveSellerSuccessReopenRecorded(TypedDict):
    outcome: Literal["reopen_recorded"]
    action: Literal["reopen_recorded"]
    intakeId: str
    decision: Literal["reopen"]

class SaveSellerSuccessSaveSellerSuccessSellingModeChangedSellingModeActivitiesItem(TypedDict):
    activityCode: str
    name: str
    ius: float
    unit: str

class SaveSellerSuccessSaveSellerSuccessSellingModeChangedSellingMode(TypedDict):
    current: Literal["listing", "storefront"]
    previous: Literal["listing", "storefront"]
    closedEnhancedReportingAccounts: int
    activitiesBecome: Literal["billable", "free"]
    activities: list[SaveSellerSuccessSaveSellerSuccessSellingModeChangedSellingModeActivitiesItem]

class SaveSellerSuccessSaveSellerSuccessSellingModeChanged(TypedDict):
    outcome: Literal["selling_mode_changed"]
    action: Literal["selling_mode_changed"]
    sellingMode: SaveSellerSuccessSaveSellerSuccessSellingModeChangedSellingMode

class SaveSellerSuccessSaveSellerSuccessSellingModeUnchanged(TypedDict):
    outcome: Literal["selling_mode_unchanged"]
    action: Literal["selling_mode_unchanged"]
    sellingMode: Literal["listing", "storefront"]

class SaveSellerSuccessSaveSellerSuccessSourceDecisionRecorded(TypedDict):
    outcome: Literal["source_decision_recorded"]
    action: Literal["source_decision_recorded"]
    relationshipId: str
    inventorySourceKey: str
    decision: Literal["bound", "not_required"]
    bindingMode: NotRequired[Literal["dedicated", "shared_default", "operator_shared"]]
    sourceExternalAccountId: str | None
    version: int | None
    operatorBrandsBound: NotRequired[int]

class SaveSellerSuccessSaveSellerSuccessSourceRequestQueued(TypedDict):
    outcome: Literal["source_request_queued"]
    action: Literal["source_request_queued"]
    relationshipId: str
    inventorySourceKey: str
    decision: Literal["request_again"]
    state: Literal["queued"]

SaveSellerSuccessSaveSellerSuccessUnchangedObject: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSaveSellerSuccessUnchanged(TypedDict):
    outcome: Literal["unchanged"]
    action: Literal["unchanged"]
    object: SaveSellerSuccessSaveSellerSuccessUnchangedObject

SaveSellerSuccessSaveSellerSuccessUpdatedObject: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSaveSellerSuccessUpdated(TypedDict):
    outcome: Literal["updated"]
    action: Literal["updated"]
    object: SaveSellerSuccessSaveSellerSuccessUpdatedObject

class SaveSellerSuccessSaveSellerSuccessUseCasesSavedResultsItem(TypedDict):
    useCaseId: str
    changed: bool

class SaveSellerSuccessSaveSellerSuccessUseCasesSaved(TypedDict):
    outcome: Literal["use_cases_saved"]
    action: Literal["use_cases_saved"]
    results: list[SaveSellerSuccessSaveSellerSuccessUseCasesSavedResultsItem]

SaveSellerSuccessSellerSaveCandidateReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSellerSaveCandidateReplayed(TypedDict):
    outcome: Literal["candidate_replayed"]
    action: Literal["unchanged"]
    idempotentReplay: Literal[True]
    materialReceipt: SaveSellerSuccessSellerSaveCandidateReplayedMaterialReceipt

SaveSellerSuccessSellerSaveReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveSellerSuccessSellerSaveReplayed(TypedDict):
    outcome: Literal["save_replayed"]
    action: Literal["unchanged"]
    destinationSaveReplayed: Literal[False]
    materialReceipt: SaveSellerSuccessSellerSaveReplayedMaterialReceipt

SaveSellerResult: TypeAlias = "SaveSellerSuccessSaveSellerSuccessUseCasesSaved | SaveSellerSuccessSaveSellerSuccessBrandResolved | SaveSellerSuccessSaveSellerSuccessAdmissionRecorded | SaveSellerSuccessSaveSellerSuccessDeclineRecorded | SaveSellerSuccessSaveSellerSuccessReopenRecorded | SaveSellerSuccessSaveSellerSuccessSourceDecisionRecorded | SaveSellerSuccessSaveSellerSuccessSourceRequestQueued | SaveSellerSuccessSaveSellerSuccessInformationRequested | SaveSellerSuccessSaveSellerSuccessInformationConfirmed | SaveSellerSuccessSaveSellerSuccessInformationWithdrawn | SaveSellerSuccessSaveSellerSuccessReadyToInvoiceAsserted | SaveSellerSuccessSaveSellerSuccessReadyToInvoiceRevoked | SaveSellerSuccessSaveSellerSuccessSellingModeChanged | SaveSellerSuccessSaveSellerSuccessSellingModeUnchanged | SaveSellerSuccessSaveSellerSuccessApprovalRequired | SaveSellerSuccessSaveSellerSuccessProposalAgent | SaveSellerSuccessSaveSellerSuccessPreview | SaveSellerSuccessSaveSellerSuccessDemoDeleted | SaveSellerSuccessSaveSellerSuccessUpdated | SaveSellerSuccessSaveSellerSuccessUnchanged | SaveSellerSuccessSaveSellerSuccessReadbackUnavailable | SaveSellerSuccessSellerSaveCandidateReplayed | SaveSellerSuccessSellerSaveReplayed"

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
    '\n    Report your own harness run to a Mission. Needs clientRequestId, no other change.\n    '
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
    product: NotRequired[dict[str, JsonValue]]
    '\n    AdCP Product JSON, unchanged. Send instead of name, channels and the other product fields.\n    '
    execution: NotRequired[SaveWholesaleProductRequestWholesaleInventoryExecution | None]
    '\n    Sent with `product`: how the ad server runs it, as `inventory.execution`.\n    '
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
    ignoredFields: NotRequired[list[str]]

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
    ignoredFields: NotRequired[list[str]]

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

class SaveWorkItemInputStepsItemAnswer(TypedDict):
    option: NotRequired[str]
    '\n    The label of the option chosen.\n    '
    text: NotRequired[str]
    '\n    Another answer in one line, when no option fits.\n    '
    reason: NotRequired[str]
    '\n    Why, one line.\n    '

class SaveWorkItemInputStepsItemDecisionEvidenceItem(TypedDict):
    label: str
    '\n    What it is, in words the reader sees.\n    '
    ref: str
    '\n    Its link or id.\n    '

class SaveWorkItemInputStepsItemDecisionOptionsItem(TypedDict):
    label: str
    '\n    The option, in a few words.\n    '
    leadsTo: str
    '\n    What happens if it is chosen, one line.\n    '

class SaveWorkItemInputStepsItemDecision(TypedDict):
    question: str
    '\n    What the person decides, one line.\n    '
    options: list[SaveWorkItemInputStepsItemDecisionOptionsItem]
    '\n    Two or three options, each with its own label.\n    '
    proposed: str
    '\n    The label of the option you recommend.\n    '
    undoable: bool
    '\n    Whether the call is easy to undo.\n    '
    answerBy: str
    '\n    The date the answer is needed by, YYYY-MM-DD in UTC. On a call you already made, the date by which a person may overrule it.\n    '
    ifUnanswered: Literal["wait", "proposed"]
    '\n    wait: the step keeps waiting; use it for a call that is hard to undo or outside the limits. proposed: your proposed answer stands at answerBy.\n    '
    evidence: NotRequired[list[SaveWorkItemInputStepsItemDecisionEvidenceItem]]
    '\n    What the answer rests on, up to 10 links.\n    '

class SaveWorkItemInputStepsItemRecordedAt(TypedDict):
    scope: Literal["company", "account", "mission"]
    '\n    How far the answer reaches.\n    '
    ref: str
    '\n    The link or id of the record.\n    '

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
    '\n    person: a person on the Mission. partner: the sellers. agent: the Prime.\n    '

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
    size: NotRequired[Literal["micro", "small", "medium", "large"] | None]
    '\n    The size of the task the step is: micro, small, medium or large. The Mission shows an estimated IUs from the sizes of its open steps; a step with no size is left out of it. null clears it on an existing step. Not for a repeating step.\n    '
    assignedTo: NotRequired[str | None]
    '\n    A Mission person\'s user id; null clears the assignment. On an Apostra internal function account, refused when somebody else already holds the step: clear it first, then claim it.\n    '
    askId: NotRequired[str | None]
    '\n    An ask the step is for, from search kind ask. The step reads done when the ask is done. null unlinks it. Not for a repeating step.\n    '
    creativeCollectionId: NotRequired[str | None]
    '\n    The creative collection the step\'s work happens in, from search kind creative_collection. One of the Mission\'s advertiser. null clears it. Not for a repeating step.\n    '
    verb: NotRequired[Literal["do", "decide", "review", "answer"]]
    '\n    A new step: what it asks of the person. do when omitted. decide needs decision.\n    '
    decision: NotRequired[SaveWorkItemInputStepsItemDecision]
    '\n    A new decide step: the question, its options and the one you propose. Ask first (ifUnanswered wait) when the call is hard to undo or outside the limits. Otherwise make the call and save the step with status completed, your answer and ifUnanswered proposed, so a person can overrule it by answerBy.\n    '
    answer: NotRequired[SaveWorkItemInputStepsItemAnswer]
    '\n    Answers a decide step, with status completed. Only a person answers a saved step, and only while its decision.availableActions lists answer or overrule. Their answer then stands; to change it, add a new step. An agent sends answer only on a new step, for a call it made itself. Send a person\'s answer only in their own words or choice.\n    '
    recordedAt: NotRequired[SaveWorkItemInputStepsItemRecordedAt]
    '\n    An answered decide step: where you recorded its answer, sent on its own with id. A company-scope answer is recorded only in the person\'s own words.\n    '
    status: NotRequired[Literal["completed", "cancelled"]]
    '\n    End an existing step: completed, or cancelled to drop it. A decide step completes with answer. An ended step is not reopened.\n    '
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
    missionId: NotRequired[str]
    '\n    For plan_step: the Mission whose plan this changes.\n    '
    clientRequestId: NotRequired[str]
    '\n    For plan_step: a key of yours. A repeated create makes no second step and answers unchanged.\n    '
    steps: NotRequired[list[SaveWorkItemInputStepsItem]]
    '\n    For plan_step: one to 12 steps, saved together or not at all; at most 100 steps stay open in a Mission.\n    '
    sourceId: NotRequired[str]
    '\n    Required for `modular_source`; copy it from search.\n    '
    status: NotRequired[Literal["approved", "rejected", "completed"]]
    '\n    Desired terminal state for this kind. Required unless you send reassign.\n    '
    reassign: NotRequired[SaveWorkItemInputReassign]
    '\n    Move an open creative_review or media_buy_approval to another person, with no status. Waits for an administrator to approve on our site.\n    '
    reviewerNotes: NotRequired[str]
    '\n    Note preserved with the decision. Required for `contract_conflict`: your reason for the overrule.\n    '
    rejectionCode: NotRequired[Literal["price", "inventory", "notice_period", "contract_terms", "creative", "policy", "account", "other"]]
    '\n    Only when rejecting a new buy (`media_buy_approval`, status rejected): why, as a code the buyer agent can act on (price, inventory, notice_period, contract_terms, creative, policy, account, other). Omitted, it records `other`. Put your words in reviewerNotes.\n    '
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
    projectId: NotRequired[str]
    '\n    Deprecated: use missionId.\n    '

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
    missionId: str | None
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
    projectId: str | None
    '\n    Deprecated: use missionId.\n    '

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
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAdServerAdvertiserDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

class SearchInputKindAdServerTargetingDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindAdServerTargetingFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionDestination(TypedDict):
    channel: Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]
    '\n    AdCP channel the asset would run on.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes. Omit for worldwide.\n    '

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilterProperty(TypedDict):
    type: Literal["domain", "subdomain", "network_id", "ios_bundle", "android_package", "apple_app_store_id", "google_play_id", "roku_store_id", "fire_tv_asin", "samsung_app_id", "apple_tv_bundle", "bundle_id", "venue_id", "screen_id", "openooh_venue_type", "rss_url", "apple_podcast_id", "spotify_collection_id", "podcast_guid", "station_id", "facility_id"]
    value: str

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilterProperty

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionDestination: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionDestination

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilterProperty

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilterProperty: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilterProperty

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
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, collection_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, formatKind, query, cursor and limit; seller status and source filters are not available. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    destination: NotRequired[SearchInputKindCreativeSessionWithFilterAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeSessionWithFilterAdvertiserIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    destination: NotRequired[SearchInputKindCreativeSessionWithFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeSessionWithFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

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
    '\n    The owning advertiser id. Required for event_source, catalog, property_list, collection_list, creative_asset, creative_format, signal, buyer_rfp, and buyer wholesale_product. A buyer wholesale_product browse takes only advertiserId, sellerAccountIds, channel, countries, assetId, formatKind, query, cursor and limit; seller status and source filters are not available. creative, creative_collection, and creative_session take this or campaignId, not both. Over MCP, a buyer search that sends neither uses the only active advertiser, or names the choices. Buyer media_buy needs this or campaignId. Narrows campaign. For seller, partnerStatus is read for this advertiser, not the account.\n    '

class SearchInputKindEventSource(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindEventSourceDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindEventSourceFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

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
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindInventorySourceItemDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindInventorySourceItemFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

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
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindTargetingValueDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindTargetingValueFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchRequestAdcpCreativeStatus: TypeAlias = Literal["processing", "pending_review", "approved", "suspended", "rejected", "archived"]

SearchRequestCreativeRole: TypeAlias = Literal["evergreen", "reference"]

SearchRequestCreativeSource: TypeAlias = Literal["uploaded", "generated", "connected"]

class SearchRequestLabelFilterEntry(TypedDict):
    dimension: str
    '\n    Key of a dimension, such as audience or vertical.\n    '
    values: list[str]
    '\n    Value slugs; ["unlabeled"] alone matches items with none.\n    '

SearchInputDocsScopeCallerRelevantAndPublicResearchFilter = TypedDict(
    "SearchInputDocsScopeCallerRelevantAndPublicResearchFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputDocsScopeCallerRelevantAndPublicResearchFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputDocsScopeCallerRelevantAndPublicResearch(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilter = TypedDict(
    "SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevision(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevisionFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilter = TypedDict(
    "SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocument(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilter = TypedDict(
    "SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputDocsScopeCallerRelevantAndPublicResearchWithQuery(TypedDict):
    accountId: NotRequired[int | str]
    query: str
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
    asOf: NotRequired[str]
    '\n    The time to evaluate docs at; defaults to now. When continuing an agreement read with cursor, send the same asOf again.\n    '
    sources: NotRequired[list[Literal["objects", "docs", "specs"]]]
    '\n    What to search: objects, docs, or specs. When omitted, a call with query searches all three and a call without query lists objects. docs and specs need a query, except an agreement read by document and revision.\n    '
    docsScope: NotRequired[Literal["caller_relevant", "public_research"]]
    '\n    Which docs to rank. caller_relevant (the default) skips docs written for other account types; public_research searches every public doc.\n    '
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputDocsScopeCallerRelevantAndPublicResearchWithQueryFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindAdServerTargetingFilter = TypedDict(
    "SearchInputKindAdServerTargetingFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindAdServerTargetingFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindAdServerTargeting(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAdServerTargetingDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindAdServerTargetingFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter = TypedDict(
    "SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    kind: Literal["agent", "skill", "inventory_source", "material", "coverage", "wholesale_product", "playbook_version", "business_rules_version", "house_discount", "connection", "account_relationship", "seller", "advertiser", "advertiser_grant", "signal", "work_item", "campaign", "creative_format", "creative_engine", "media_buy", "rfp", "rfp_turn", "intelligence_run", "library_request", "ask", "notification", "release_update", "conversation", "buyer_agent", "mission", "dimension", "session"]
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSession: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession

SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndLibraryRequestAndAskAndConversationAndBuyerAgentAndProjectAndDimensionAndSessionFilter: TypeAlias = SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSessionFilter

SearchInputKindBuyerRfpFilter = TypedDict(
    "SearchInputKindBuyerRfpFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindBuyerRfpFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": Required["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindBuyerRfp(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindBuyerRfpDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindBuyerRfpFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeAssetAndCatalogFilter = TypedDict(
    "SearchInputKindCreativeAssetAndCatalogFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindCreativeAssetAndCatalogFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": Required["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindCreativeAssetAndCatalog(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeAssetAndCatalogDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeAssetAndCatalogFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilter = TypedDict(
    "SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": Required["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindCreativeCollectionWithFilterAdvertiserId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeCollectionWithFilterAdvertiserIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeCollectionWithFilterAdvertiserIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeCollectionWithFilterCampaignIdFilter = TypedDict(
    "SearchInputKindCreativeCollectionWithFilterCampaignIdFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindCreativeCollectionWithFilterCampaignIdFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": Required["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindCreativeCollectionWithFilterCampaignId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeCollectionWithFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeCollectionWithFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeFilter = TypedDict(
    "SearchInputKindCreativeFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindCreativeFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindCreative(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindCreativeFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindCreativeWithFilterAdvertiserId: TypeAlias = SearchInputKindCreative

SearchInputKindCreativeWithFilterAdvertiserIdFilter: TypeAlias = SearchInputKindCreativeFilter

SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter = TypedDict(
    "SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindCreativeWithFilterAndFilterCampaignIdFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": Required["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindCreativeWithFilterAndFilterCampaignId(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindCreativeWithFilterAndFilterCampaignIdDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '

SearchInputKindCreativeWithFilterCampaignId: TypeAlias = SearchInputKindCreativeWithFilterAndFilterCampaignId

SearchInputKindCreativeWithFilterCampaignIdFilter: TypeAlias = SearchInputKindCreativeWithFilterAndFilterCampaignIdFilter

SearchInputKindProposalFilter = TypedDict(
    "SearchInputKindProposalFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindProposalFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": Required["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindProposal(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: NotRequired[str]
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindProposalDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: SearchInputKindProposalFilter
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInputKindSourceAccountFilter = TypedDict(
    "SearchInputKindSourceAccountFilter",
    {
        "targetKind": NotRequired["Literal[\"seller\", \"creative_engine\"]"],
        "ids": NotRequired["list[str]"],
        "sellerAccountIds": NotRequired["list[int]"],
        "memberOf": NotRequired["int"],
        "property": NotRequired["SearchInputKindSourceAccountFilterProperty"],
        "country": NotRequired["str"],
        "status": NotRequired["Literal[\"PENDING\", \"ACTIVE\", \"DISABLED\", \"pending\", \"approved\", \"rejected\", \"revoked\", \"OPEN\", \"IN_PROGRESS\", \"BLOCKED\", \"COMPLETED\", \"CANCELLED\", \"ARCHIVED\", \"ALL\", \"open\", \"closed\", \"drafting\", \"refining\", \"evaluating\", \"finalized\", \"sent\", \"applied\", \"waiting_approval\", \"blocked\"]"],
        "originRfpTurnId": NotRequired["str"],
        "authorization": NotRequired["str"],
        "productStatus": NotRequired["Literal[\"draft\", \"active\", \"archived\"]"],
        "askType": NotRequired["Literal[\"support\", \"product\", \"supply\", \"integration\", \"commercial\", \"organization_admin\"]"],
        "askState": NotRequired["Literal[\"open\", \"closed\"]"],
        "filedBy": NotRequired["Literal[\"me\"]"],
        "candidateType": NotRequired["str"],
        "parentId": NotRequired["str"],
        "selectorType": NotRequired["str"],
        "mediaType": NotRequired["str"],
        "environmentType": NotRequired["Literal[\"BROWSER\", \"VIDEO_PLAYER\"]"],
        "system": NotRequired["Literal[\"nielsen_dma\", \"iso_3166_1\", \"iso_3166_2\"]"],
        "names": NotRequired["list[str]"],
        "startTime": NotRequired["str"],
        "endTime": NotRequired["str"],
        "resourceTypes": NotRequired["list[Literal[\"ADVERTISER\", \"CAMPAIGN\", \"CREATIVE\", \"MEDIA_BUY\", \"PRODUCT\", \"PACKAGE\", \"REPORTING_PIPELINE\"]]"],
        "workItemKind": NotRequired["Literal[\"creative_review\", \"media_buy_approval\", \"modular_source\", \"contract_conflict\", \"gam_cleanup\", \"rfp_response\", \"plan_step\"]"],
        "group": NotRequired["Literal[\"needs_you\", \"working\", \"done\"]"],
        "verb": NotRequired["list[Literal[\"do\", \"decide\", \"review\", \"answer\"]]"],
        "queue": NotRequired["Literal[\"overdue\", \"unowned\"]"],
        "buyerDomain": NotRequired["str"],
        "campaignStatus": NotRequired["list[Literal[\"needs_attention\", \"active\", \"draft\", \"completed\", \"paused\", \"canceled\", \"archived\"]]"],
        "campaignMode": NotRequired["Literal[\"managed\", \"tracked\"]"],
        "campaignName": NotRequired["str"],
        "advertiserId": NotRequired["str"],
        "type": NotRequired["Literal[\"offering\", \"product\", \"inventory\", \"store\", \"promotion\", \"hotel\", \"flight\", \"job\", \"vehicle\", \"real_estate\", \"education\", \"destination\", \"app\", \"tool_server\"]"],
        "rfpStatus": NotRequired["list[Literal[\"draft\", \"open\", \"closed\"]]"],
        "from": NotRequired["str"],
        "to": NotRequired["str"],
        "sessionId": NotRequired["str"],
        "recordScope": NotRequired["Literal[\"account\", \"advertiser\", \"project\", \"person\"]"],
        "missionId": NotRequired["str | None"],
        "recordType": NotRequired["Literal[\"fact\", \"event\", \"instruction\", \"file\"]"],
        "topic": NotRequired["str"],
        "unattended": NotRequired["bool"],
        "includeSuperseded": NotRequired["bool"],
        "pathPrefix": NotRequired["str"],
        "propertyListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "collectionListPurpose": NotRequired["Literal[\"include\", \"exclude\"]"],
        "phase": NotRequired["list[Literal[\"draft\", \"active\", \"completed\", \"canceled\", \"pendingApproval\", \"inputRequired\", \"failed\", \"rejected\"]]"],
        "handling": NotRequired["list[Literal[\"tracking\", \"managing\"]]"],
        "isPaused": NotRequired["bool"],
        "isArchived": NotRequired["bool"],
        "sort": NotRequired["Literal[\"updatedDesc\", \"flightStart\", \"name\", \"spendDesc\", \"followers\", \"attention\"]"],
        "campaignId": NotRequired["str"],
        "needsSorting": NotRequired["bool"],
        "createdByBuyerAgentId": NotRequired["str"],
        "formatKind": NotRequired["str"],
        "statuses": NotRequired["list[SearchRequestAdcpCreativeStatus]"],
        "productId": NotRequired["str"],
        "resourceKind": NotRequired["Literal[\"application\", \"catalog\", \"conversion_event\", \"destination\", \"event_source\", \"lead_form\", \"native_asset\", \"platform_identity\", \"product_set\", \"published_post\", \"welcome_message\"]"],
        "assetId": NotRequired["str"],
        "assetType": NotRequired["Literal[\"IMAGE\", \"VIDEO\", \"AUDIO\", \"HTML\", \"JAVASCRIPT\", \"CSS\", \"TEXT\", \"URL\", \"VAST\", \"DAAST\", \"ZIP\", \"FONT\", \"LOGO\", \"DOCUMENT\"]"],
        "tags": NotRequired["list[str]"],
        "collectionIds": NotRequired["list[str]"],
        "assetState": NotRequired["Literal[\"active\", \"draft\"]"],
        "rightsState": NotRequired["Literal[\"none\", \"pending_confirmation\", \"confirmed\", \"rejected\", \"paused\", \"revoked\"]"],
        "permission": NotRequired["Literal[\"usable\"]"],
        "usesAssetWithoutPermission": NotRequired["Literal[True]"],
        "catalogState": NotRequired["Literal[\"active\", \"draft\"]"],
        "labels": NotRequired["list[SearchRequestLabelFilterEntry]"],
        "appliesTo": NotRequired["Literal[\"advertiser\", \"campaign\", \"material\", \"creative_asset\", \"creative\"]"],
        "role": NotRequired["SearchRequestCreativeRole"],
        "libraryRole": NotRequired["SearchRequestCreativeRole"],
        "source": NotRequired["SearchRequestCreativeSource"],
        "promoted": NotRequired["bool"],
        "listState": NotRequired["Literal[\"running\", \"not_running\", \"not_in_library\"]"],
        "deliveryDays": NotRequired["int"],
        "state": NotRequired["list[Literal[\"quoted\", \"bound\", \"expired\", \"withdrawn\", \"open\", \"released\", \"closed\", \"draft\", \"active\", \"paused\", \"archived\", \"pending_approval\", \"disabled\"]]"],
        "triggerKind": NotRequired["Literal[\"schedule\", \"event\", \"webhook\"]"],
        "workspaceFileId": NotRequired["str"],
        "sellerAccountId": NotRequired["int"],
        "dataProvider": NotRequired["list[str]"],
        "origin": NotRequired["list[Literal[\"quick\", \"uploaded\", \"inbound\", \"manual\", \"imported\"]]"],
        "purpose": NotRequired["list[Literal[\"live\", \"draft\", \"evaluation\"]] | Literal[\"live\", \"draft\", \"evaluation\"]"],
        "lifecycle": NotRequired["Literal[\"active\", \"closed\", \"archived\"]"],
        "includeArchived": NotRequired["bool"],
        "accountLevel": NotRequired["bool"],
        "mine": NotRequired["Literal[True]"],
        "parentMissionId": NotRequired["str"],
        "live": NotRequired["bool"],
        "attention": NotRequired["Literal[\"approval_needed\"]"],
        "operatorDomain": NotRequired["str"],
        "actorKind": NotRequired["Literal[\"human\", \"agent\"]"],
        "advertiserIds": NotRequired["list[str]"],
        "buyerAccountIds": NotRequired["list[str]"],
        "transport": NotRequired["Literal[\"chat\", \"mcp\", \"adcp\", \"email\", \"slack\", \"sms\", \"discord\", \"fax\"]"],
        "updatedAfter": NotRequired["str"],
        "sessionSource": NotRequired["Literal[\"murph_conversation_v1\", \"storefront_rfp_v1\", \"storefront_media_buy_v1\", \"storefront_compose_run_v1\", \"live_certification_run_v1\", \"agent_activity_v1\", \"storefront_proposal_round_v1\"]"],
        "agentId": NotRequired["str"],
        "buyer": NotRequired["list[str]"],
        "advertiser": NotRequired["list[str]"],
        "category": NotRequired["list[str]"],
        "market": NotRequired["list[str]"],
        "channel": NotRequired["list[str]"],
        "countries": NotRequired["list[str]"],
        "selectedPosture": NotRequired["list[str]"],
        "playbookVersion": NotRequired["list[int]"],
        "cacheMode": NotRequired["list[Literal[\"miss_full_compose\", \"hit_hydrated\", \"hit_customized\", \"bypassed\"]]"],
        "outcome": NotRequired["list[str]"],
        "rfpId": NotRequired["str"],
        "responseState": NotRequired["list[Literal[\"queued\", \"processing\", \"ready\", \"passed\", \"needs_clarification\", \"failed\"]]"],
        "evaluationState": NotRequired["list[str]"],
        "responseRecipeVersion": NotRequired["list[str]"],
        "modelVersion": NotRequired["list[str]"],
        "judgeVersion": NotRequired["list[str]"],
        "feedbackStatus": NotRequired["list[Literal[\"unreviewed\", \"reviewed\"]]"],
        "sellerStatus": NotRequired["Literal[\"pending_approval\", \"forwarding\", \"forward_failed\", \"awaiting_source\", \"rejected\", \"canceled\", \"booked\", \"delivering\", \"paused\", \"completed\"]"],
        "buyerAccountId": NotRequired["int"],
        "activeOnly": NotRequired["bool"],
        "accountRelationshipId": NotRequired["str"],
        "action": NotRequired["Literal[\"propose\", \"decline_brief\", \"refine_terms\", \"accept_terms\", \"change_price\", \"change_product\"]"],
        "brain": NotRequired["str"],
        "shadow": NotRequired["bool"],
        "after": NotRequired["str"],
        "through": NotRequired["str"],
        "buyingMode": NotRequired["Literal[\"brief\", \"wholesale\", \"refine\"]"],
        "unreadOnly": NotRequired["bool"],
        "kind": NotRequired["Literal[\"situation\", \"notice\"]"],
        "releaseView": NotRequired["Literal[\"for_you\", \"explore\", \"all\", \"board\"]"],
        "tier": NotRequired["list[Literal[\"fix\", \"improvement\", \"feature\", \"headline\"]]"],
        "accountId": NotRequired["int"],
        "sandbox": NotRequired["bool"],
        "management": NotRequired["Literal[\"house\", \"self_serve\", \"system\"]"],
        "needsSetup": NotRequired["bool"],
        "linkedAccountPartnerId": NotRequired["str"],
        "grantStatus": NotRequired["list[Literal[\"invited\", \"active\", \"expired\", \"rejected\", \"revoked\"]]"],
        "flightStartFrom": NotRequired["str"],
        "flightStartTo": NotRequired["str"],
        "sellerType": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"critical_supply\", \"apostra_seller\"]"],
        "classification": NotRequired["Literal[\"global_market_maker\", \"regional_market_maker\", \"marketplace_seller\", \"apostra_seller\"]"],
        "transactable": NotRequired["bool"],
        "marketplaceReady": NotRequired["bool"],
        "partnerStatus": NotRequired["list[Literal[\"ACTIVE\", \"NEEDS_CONNECTION\", \"AVAILABLE\"]]"],
        "partnerKind": NotRequired["list[Literal[\"platform\", \"media\"] | None]"],
        "selected": NotRequired["bool"],
        "marketplace": NotRequired["bool"],
        "region": NotRequired["str"],
        "brand": NotRequired["str"],
        "brandSourceId": NotRequired["str"],
        "processingState": NotRequired["list[Literal[\"needs_upload\", \"queued\", \"processing\", \"ready\", \"partial\", \"failed\"]]"],
        "materialKind": NotRequired["Literal[\"document\", \"response\"]"],
        "sourceKind": NotRequired["list[Literal[\"url\", \"site\", \"upload\", \"crawl_manifest\", \"inline\", \"history\"]]"],
        "visibility": NotRequired["list[Literal[\"public\", \"seller_private\", \"advertiser_confidential\"]]"],
        "sourceExtension": NotRequired["str"],
        "documentPurpose": NotRequired["Literal[\"sales_deck\", \"one_sheet\", \"case_study\", \"specification_sheet\", \"media_kit\", \"script\", \"skill\", \"scenarios\", \"uncategorized\"]"],
        "vertical": NotRequired["list[str]"],
        "effectiveOn": NotRequired["str"],
        "expiresAfter": NotRequired["str"],
        "hasUnits": NotRequired["bool"],
        "documentStatus": NotRequired["list[Literal[\"processing\", \"incomplete\", \"ready\"]]"],
        "materialState": NotRequired["Literal[\"live\", \"draft\", \"archived\"]"],
        "conversationStartedAfter": NotRequired["str"],
        "conversationStartedBefore": NotRequired["str"],
        "projectId": NotRequired["str | None"],
        "parentProjectId": NotRequired["str"],
    },
    total=False,
)

class SearchInputKindSourceAccount(TypedDict):
    accountId: NotRequired[int | str]
    query: NotRequired[str]
    '\n    Text to match, or a question for the docs. Omit it only to list a kind or to read an agreement by document and revision. kind conversation allows up to 200 characters; kind buyer_rfp keeps the RFPs of the advertiser whose name contains the text, ignoring case, up to 200; buyer wholesale_product keeps the products whose name or description contains the text, ignoring case, up to 200; kind rfp ranks RFPs by their latest brief, up to 512; property_list, collection_list, rfp_turn and creative_session take no query.\n    '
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
    '\n    For kind campaign in a seller account, with filter.advertiserId: the self-serve campaign management account id issued by the Campaigns Page launch. Never invent one.\n    '
    scope: NotRequired[Literal["unit"]]
    '\n    For kind material with include ["browse"] only: "unit" browses single pages, slides, and sheets instead of whole documents. Takes no query or filter. Rows go to the app; you get the count.\n    '
    include: NotRequired[list[Literal["evidence_matches", "browse", "commitmentRecord", "advertisingPolicies", "executionReadiness", "executionResources", "creativeFit", "price_paid", "brandIdentity", "authoring", "adServerMetadata", "pulse", "deliverySummary", "attention", "sources", "roster", "progress", "outcome", "delivery", "assets", "brandCheck"]]]
    '\n    One of: material: evidence_matches (query) or browse (app rows). seller: commitmentRecord, advertisingPolicies. rfp: outcome (response, result). campaign: pulse. Seller media_buy: deliverySummary. Buyer campaign, media_buy: progress. Buyer creative: delivery, assets (tag, click URL), brandCheck (ads vs brand rules), creativeFit (per product; filter.campaignId). Buyer wholesale_product: executionReadiness; executionResources (filter.productId, filter.resourceKind); creativeFit (filter.assetId). Seller wholesale_product: price_paid. Buyer advertiser: brandIdentity. ad_server_targeting: authoring (save_signal draft; reach, status; mapping). inventory_source_item: adServerMetadata (app only).\n    '
    sourceId: str
    '\n    One source to read from, sent here at the top level and not as filter.sourceId. For a Library material browse, this is a connected Library source id. Required for ad_server_targeting, inventory_source_item, ad_server_advertiser and source_account (the accounts one source holds, for a source decision). Optional for seller wholesale_product, signal, and seller media_buy, which list every source when it is omitted.\n    '
    destination: NotRequired[SearchInputKindSourceAccountDestination]
    '\n    creative_asset: where it would run. Each row then carries permission.\n    '
    filter: NotRequired[SearchInputKindSourceAccountFilter]
    '\n    Narrow the listed kind. Each filter names the kinds it applies to; most filters sent with another kind are refused.\n    '
    question: NotRequired[str]
    '\n    For kind session_event: the question the reader answers from the sessions it finds. Defaults to query.\n    '
    cursor: NotRequired[str]
    '\n    A nextCursor, or for kind seller a previousCursor, from the same search. Not accepted for kind account. For kind session_event, a reading’s cursor reads the hits it left out.\n    '
    limit: NotRequired[int]
    '\n    Results per page, default 50. A value above a kind page maximum is capped to it.\n    '
    groupBy: NotRequired[str]
    '\n    Count the kind by one field instead of listing it: each value with its count, no rows. Needs kind; only mission takes a cursor. limit caps values returned (at most 50). ask: askState, askType. creative, event_source, mission: advertiserId, account-wide without filter.advertiserId. creative_format: formatKind. inventory_source: status. seller: selected, partnerKind, channel, region (channel and region counts overlap).\n    '

SearchInput: TypeAlias = "SearchInputKindAgentAndSkillAndInventorySourceAndMaterialAndCoverageAndWholesaleProductAndPlaybookVersionAndBusinessRulesVersionAndHouseDiscountAndConnectionAndAccountRelationshipAndSellerAndAdvertiserAndAdvertiserGrantAndSignalAndWorkItemAndCampaignAndCreativeFormatAndCreativeEngineAndMediaBuyAndRfpAndRfpTurnAndIntelligenceRunAndLibraryRequestAndAskAndNotificationAndReleaseUpdateAndConversationAndBuyerAgentAndMissionAndDimensionAndSession | SearchInputKindCreativeAssetAndCatalog | SearchInputKindEventSource | SearchInputKindProposal | SearchInputKindCreativeWithFilterAndFilterCampaignId | SearchInputKindCreative | SearchInputKindCreativeCollectionWithFilterCampaignId | SearchInputKindCreativeCollectionWithFilterAdvertiserId | SearchInputKindCreativeSessionWithFilterCampaignId | SearchInputKindCreativeSessionWithFilterAdvertiserId | SearchInputKindAdServerTargeting | SearchInputKindInventorySourceItem | SearchInputKindAdServerAdvertiser | SearchInputKindSourceAccount | SearchInputKindTargetingValue | SearchInputKindBuyerRfp | SearchInputDocsScopeCallerRelevantAndPublicResearchWithQuery | SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocument | SearchInputDocsScopeCallerRelevantAndPublicResearchWithDocumentAndRevision | SearchInputDocsScopeCallerRelevantAndPublicResearch"
