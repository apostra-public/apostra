# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict
from ._models_01 import (
    DownloadV3PublicDocumentRevisionErrorWithDataError,
)
from ._models_03 import (
    AdcpError,
    GetV3PublicDocumentRevisionSectionsErrorWithDataError,
    JsonValue,
)

class SearchResultObjectsKindMaterial(TypedDict):
    outcome: Literal["library_browse"]
    kind: Literal["material"]
    returned: float
    truncated: bool
    productSheetImportAvailable: NotRequired[bool]
    '\n    Whether the current seller can import products from a sheet.\n    '

class SearchResultObjectsWithGroupByAndGroupsAndTotalGroupsItem(TypedDict):
    value: str | None
    count: float
    needsYou: NotRequired[float]
    '\n    Missions only, with filter.sort attention: how many of the group Missions have something waiting on a person.\n    '

class SearchResultObjectsWithGroupByAndGroupsAndTotal(TypedDict):
    kind: str
    groupBy: str
    total: float
    groups: list[SearchResultObjectsWithGroupByAndGroupsAndTotalGroupsItem]
    truncated: bool
    otherCount: NotRequired[float]
    nextCursor: NotRequired[str]
    '\n    Missions only, when more groups remain: send it as cursor with the same search for the next groups.\n    '
    overlapping: NotRequired[bool]
    '\n    Present and true only for a field an object can have several values of (seller channel and region): the counts overlap and add up to more than total.\n    '

class SearchSuccessBrandLibrarySearchBrandKey(TypedDict):
    domain: str
    brand_id: NotRequired[str]

class SearchSuccessBrandSourceAgreementRecorder(TypedDict):
    principalKind: Literal["human", "buyer_agent"]
    userName: str | None

class SearchSuccessBrandSourceConfirmer(TypedDict):
    principalKind: Literal["human"]
    userName: str | None

class SearchSuccessCampaignGoalProgressSummary(TypedDict):
    worstVerdict: str | None
    deliveryEndState: str | None
    dataThrough: str | None
    nextCheckAt: str | None

class SearchSuccessCampaignPulseTimeRange(TypedDict):
    earliest: str
    latest: str

class SearchSuccessCampaignPulseSummary(TypedDict):
    verdict: Literal["delivering", "partially_delivering", "not_delivering", "not_expected_yet", "cannot_verify"]
    dataThrough: SearchSuccessCampaignPulseTimeRange | None
    nextCheckAt: str | None

class SearchSuccessCatalogRefreshProblem(TypedDict):
    reason: Literal["file_source_needs_reconnect", "file_source_not_found", "file_not_found", "file_access_denied", "file_outside_source", "file_type_unsupported", "file_too_large", "items_invalid", "columns_missing", "feed_unreachable"]
    '\n    What stops the refresh.\n    '
    columns: NotRequired[list[str]]
    '\n    Missing column names; columns_missing only.\n    '

class SearchSuccessLabelEntry(TypedDict):
    dimension: str
    values: list[str]

SearchSuccessSearchAccountPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAccountPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAccountPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAccountPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAccountPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAccountPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAccountPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAccountPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAccountPageOutputResultsItemCreativeFit]

SearchSuccessSearchAccountPageOutputResults: TypeAlias = "list[SearchSuccessSearchAccountPageOutputResultsItem]"

SearchSuccessSearchAccountPageOutputReturned: TypeAlias = float

SearchSuccessSearchAccountPageOutputTotal: TypeAlias = float

SearchSuccessSearchAccountPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAccountPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAccountPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAccountPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAccountPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAccountPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAccountPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAccountPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAccountPageOutputNextCursor]
    results: SearchSuccessSearchAccountPageOutputResults
    outcome: Literal["page_account"]
    kind: Literal["account"]

SearchSuccessSearchAccountPageOutputValue: TypeAlias = JsonValue

SearchSuccessSearchAccountRelationshipPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAccountRelationshipPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAccountRelationshipPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAccountRelationshipPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAccountRelationshipPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAccountRelationshipPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputResultsItemCreativeFit]

SearchSuccessSearchAccountRelationshipPageOutputResults: TypeAlias = "list[SearchSuccessSearchAccountRelationshipPageOutputResultsItem]"

SearchSuccessSearchAccountRelationshipPageOutputReturned: TypeAlias = float

SearchSuccessSearchAccountRelationshipPageOutputTotal: TypeAlias = float

SearchSuccessSearchAccountRelationshipPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAccountRelationshipPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAccountRelationshipPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAccountRelationshipPageOutputNextCursor]
    results: SearchSuccessSearchAccountRelationshipPageOutputResults
    outcome: Literal["page_account_relationship"]
    kind: Literal["account_relationship"]

SearchSuccessSearchAccountRelationshipPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAccountRelationshipUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_account_relationship"]
    kind: Literal["account_relationship"]
    unavailable: str
    message: str

class SearchSuccessSearchAccountUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_account"]
    kind: Literal["account"]
    unavailable: str
    message: str

SearchSuccessSearchAdServerAdvertiserPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAdServerAdvertiserPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAdServerAdvertiserPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputResultsItemCreativeFit]

SearchSuccessSearchAdServerAdvertiserPageOutputResults: TypeAlias = "list[SearchSuccessSearchAdServerAdvertiserPageOutputResultsItem]"

SearchSuccessSearchAdServerAdvertiserPageOutputReturned: TypeAlias = float

SearchSuccessSearchAdServerAdvertiserPageOutputTotal: TypeAlias = float

SearchSuccessSearchAdServerAdvertiserPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAdServerAdvertiserPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAdServerAdvertiserPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAdServerAdvertiserPageOutputNextCursor]
    results: SearchSuccessSearchAdServerAdvertiserPageOutputResults
    outcome: Literal["page_ad_server_advertiser"]
    kind: Literal["ad_server_advertiser"]

SearchSuccessSearchAdServerAdvertiserPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAdServerAdvertiserUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_ad_server_advertiser"]
    kind: Literal["ad_server_advertiser"]
    unavailable: str
    message: str

SearchSuccessSearchAdServerTargetingPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAdServerTargetingPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAdServerTargetingPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAdServerTargetingPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAdServerTargetingPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAdServerTargetingPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputResultsItemCreativeFit]

SearchSuccessSearchAdServerTargetingPageOutputResults: TypeAlias = "list[SearchSuccessSearchAdServerTargetingPageOutputResultsItem]"

SearchSuccessSearchAdServerTargetingPageOutputReturned: TypeAlias = float

SearchSuccessSearchAdServerTargetingPageOutputTotal: TypeAlias = float

SearchSuccessSearchAdServerTargetingPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAdServerTargetingPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAdServerTargetingPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAdServerTargetingPageOutputNextCursor]
    results: SearchSuccessSearchAdServerTargetingPageOutputResults
    outcome: Literal["page_ad_server_targeting"]
    kind: Literal["ad_server_targeting"]

SearchSuccessSearchAdServerTargetingPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAdServerTargetingUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_ad_server_targeting"]
    kind: Literal["ad_server_targeting"]
    unavailable: str
    message: str

SearchSuccessSearchAdvertiserGrantPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAdvertiserGrantPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAdvertiserGrantPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAdvertiserGrantPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAdvertiserGrantPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAdvertiserGrantPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputResultsItemCreativeFit]

SearchSuccessSearchAdvertiserGrantPageOutputResults: TypeAlias = "list[SearchSuccessSearchAdvertiserGrantPageOutputResultsItem]"

SearchSuccessSearchAdvertiserGrantPageOutputReturned: TypeAlias = float

SearchSuccessSearchAdvertiserGrantPageOutputTotal: TypeAlias = float

SearchSuccessSearchAdvertiserGrantPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAdvertiserGrantPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAdvertiserGrantPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAdvertiserGrantPageOutputNextCursor]
    results: SearchSuccessSearchAdvertiserGrantPageOutputResults
    outcome: Literal["page_advertiser_grant"]
    kind: Literal["advertiser_grant"]

SearchSuccessSearchAdvertiserGrantPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAdvertiserGrantUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_advertiser_grant"]
    kind: Literal["advertiser_grant"]
    unavailable: str
    message: str

SearchSuccessSearchAdvertiserPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAdvertiserPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAdvertiserPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAdvertiserPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAdvertiserPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAdvertiserPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAdvertiserPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAdvertiserPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAdvertiserPageOutputResultsItemCreativeFit]

SearchSuccessSearchAdvertiserPageOutputResults: TypeAlias = "list[SearchSuccessSearchAdvertiserPageOutputResultsItem]"

SearchSuccessSearchAdvertiserPageOutputReturned: TypeAlias = float

SearchSuccessSearchAdvertiserPageOutputTotal: TypeAlias = float

SearchSuccessSearchAdvertiserPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAdvertiserPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAdvertiserPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAdvertiserPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAdvertiserPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAdvertiserPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAdvertiserPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAdvertiserPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAdvertiserPageOutputNextCursor]
    results: SearchSuccessSearchAdvertiserPageOutputResults
    outcome: Literal["page_advertiser"]
    kind: Literal["advertiser"]

SearchSuccessSearchAdvertiserPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAdvertiserUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_advertiser"]
    kind: Literal["advertiser"]
    unavailable: str
    message: str

SearchSuccessSearchAgentPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAgentPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAgentPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAgentPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAgentPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAgentPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAgentPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAgentPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAgentPageOutputResultsItemCreativeFit]

SearchSuccessSearchAgentPageOutputResults: TypeAlias = "list[SearchSuccessSearchAgentPageOutputResultsItem]"

SearchSuccessSearchAgentPageOutputReturned: TypeAlias = float

SearchSuccessSearchAgentPageOutputTotal: TypeAlias = float

SearchSuccessSearchAgentPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAgentPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAgentPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAgentPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAgentPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAgentPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAgentPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAgentPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAgentPageOutputNextCursor]
    results: SearchSuccessSearchAgentPageOutputResults
    outcome: Literal["page_agent"]
    kind: Literal["agent"]

SearchSuccessSearchAgentPageOutputValue: TypeAlias = JsonValue

SearchSuccessSearchAgentRecordPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAgentRecordPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAgentRecordPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAgentRecordPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAgentRecordPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAgentRecordPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAgentRecordPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAgentRecordPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAgentRecordPageOutputResultsItemCreativeFit]

SearchSuccessSearchAgentRecordPageOutputResults: TypeAlias = "list[SearchSuccessSearchAgentRecordPageOutputResultsItem]"

SearchSuccessSearchAgentRecordPageOutputReturned: TypeAlias = float

SearchSuccessSearchAgentRecordPageOutputTotal: TypeAlias = float

SearchSuccessSearchAgentRecordPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAgentRecordPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAgentRecordPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAgentRecordPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAgentRecordPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAgentRecordPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAgentRecordPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAgentRecordPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAgentRecordPageOutputNextCursor]
    results: SearchSuccessSearchAgentRecordPageOutputResults
    outcome: Literal["page_agent_record"]
    kind: Literal["agent_record"]

SearchSuccessSearchAgentRecordPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAgentRecordUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_agent_record"]
    kind: Literal["agent_record"]
    unavailable: str
    message: str

class SearchSuccessSearchAgentUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_agent"]
    kind: Literal["agent"]
    unavailable: str
    message: str

SearchSuccessSearchApprovalPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchApprovalPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchApprovalPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchApprovalPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchApprovalPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchApprovalPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchApprovalPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchApprovalPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchApprovalPageOutputResultsItemCreativeFit]

SearchSuccessSearchApprovalPageOutputResults: TypeAlias = "list[SearchSuccessSearchApprovalPageOutputResultsItem]"

SearchSuccessSearchApprovalPageOutputReturned: TypeAlias = float

SearchSuccessSearchApprovalPageOutputTotal: TypeAlias = float

SearchSuccessSearchApprovalPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchApprovalPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchApprovalPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchApprovalPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchApprovalPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchApprovalPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchApprovalPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchApprovalPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchApprovalPageOutputNextCursor]
    results: SearchSuccessSearchApprovalPageOutputResults
    outcome: Literal["page_approval"]
    kind: Literal["approval"]

SearchSuccessSearchApprovalPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchApprovalUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_approval"]
    kind: Literal["approval"]
    unavailable: str
    message: str

SearchSuccessSearchAskPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAskPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAskPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAskPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAskPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAskPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAskPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAskPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAskPageOutputResultsItemCreativeFit]

SearchSuccessSearchAskPageOutputResults: TypeAlias = "list[SearchSuccessSearchAskPageOutputResultsItem]"

SearchSuccessSearchAskPageOutputReturned: TypeAlias = float

SearchSuccessSearchAskPageOutputTotal: TypeAlias = float

SearchSuccessSearchAskPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAskPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAskPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAskPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAskPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAskPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAskPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAskPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAskPageOutputNextCursor]
    results: SearchSuccessSearchAskPageOutputResults
    outcome: Literal["page_ask"]
    kind: Literal["ask"]

SearchSuccessSearchAskPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAskUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_ask"]
    kind: Literal["ask"]
    unavailable: str
    message: str

SearchSuccessSearchAuditEventPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchAuditEventPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchAuditEventPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchAuditEventPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchAuditEventPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchAuditEventPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchAuditEventPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchAuditEventPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchAuditEventPageOutputResultsItemCreativeFit]

SearchSuccessSearchAuditEventPageOutputResults: TypeAlias = "list[SearchSuccessSearchAuditEventPageOutputResultsItem]"

SearchSuccessSearchAuditEventPageOutputReturned: TypeAlias = float

SearchSuccessSearchAuditEventPageOutputTotal: TypeAlias = float

SearchSuccessSearchAuditEventPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchAuditEventPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchAuditEventPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchAuditEventPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchAuditEventPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchAuditEventPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchAuditEventPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchAuditEventPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchAuditEventPageOutputNextCursor]
    results: SearchSuccessSearchAuditEventPageOutputResults
    outcome: Literal["page_audit_event"]
    kind: Literal["audit_event"]

SearchSuccessSearchAuditEventPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchAuditEventUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_audit_event"]
    kind: Literal["audit_event"]
    unavailable: str
    message: str

SearchSuccessSearchBrandPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchBrandPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchBrandPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchBrandPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchBrandPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchBrandPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchBrandPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchBrandPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchBrandPageOutputResultsItemCreativeFit]

SearchSuccessSearchBrandPageOutputResults: TypeAlias = "list[SearchSuccessSearchBrandPageOutputResultsItem]"

SearchSuccessSearchBrandPageOutputReturned: TypeAlias = float

SearchSuccessSearchBrandPageOutputTotal: TypeAlias = float

SearchSuccessSearchBrandPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchBrandPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchBrandPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchBrandPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchBrandPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchBrandPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchBrandPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchBrandPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchBrandPageOutputNextCursor]
    results: SearchSuccessSearchBrandPageOutputResults
    outcome: Literal["page_brand"]
    kind: Literal["brand"]

SearchSuccessSearchBrandPageOutputValue: TypeAlias = JsonValue

SearchSuccessSearchBrandSourcePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchBrandSourcePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchBrandSourcePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchBrandSourcePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchBrandSourcePageOutputResultsItemLibraryHeldBy(TypedDict):
    accountId: int
    name: str

SearchSuccessSearchBrandSourcePageOutputResultsItemRightsConfirmedBy: TypeAlias = SearchSuccessBrandSourceConfirmer

class SearchSuccessSearchBrandSourcePageOutputResultsItemRightsPeopleItem(TypedDict):
    name: str
    role: str

class SearchSuccessSearchBrandSourcePageOutputResultsItemRightsPersonAgreementsItem(TypedDict):
    name: str
    role: str
    scope: Literal["demo", "ongoing"]
    date: str
    recordedBy: SearchSuccessBrandSourceAgreementRecorder

SearchSuccessSearchBrandSourcePageOutputResultsItemRightsPersonAgreementsItemRecordedBy: TypeAlias = SearchSuccessBrandSourceAgreementRecorder

SearchSuccessSearchBrandSourcePageOutputResultsItemRightsUsesItem: TypeAlias = Literal["agent_context", "creative_generation", "fact_proposals", "surface_publish"]

class SearchSuccessSearchBrandSourcePageOutputResultsItemRights(TypedDict):
    uses: list[SearchSuccessSearchBrandSourcePageOutputResultsItemRightsUsesItem]
    confirmedBy: SearchSuccessBrandSourceConfirmer | None
    confirmedAt: str | None
    people: list[SearchSuccessSearchBrandSourcePageOutputResultsItemRightsPeopleItem]
    personAgreements: list[SearchSuccessSearchBrandSourcePageOutputResultsItemRightsPersonAgreementsItem]

class SearchSuccessSearchBrandSourcePageOutputResultsItemSyncValue(TypedDict):
    state: Literal["syncing", "synced", "failed"]
    lastSyncedAt: str | None
    failureCode: Literal["youtube_channel_id_required", "source_unreachable", "robots_unavailable", "robots_disallowed"] | None
    lastOutcome: NotRequired[Literal["partial"]]
    attentionDetail: NotRequired[str]

class SearchSuccessSearchBrandSourcePageOutputResultsItemTranscriptionValue(TypedDict):
    blockedReason: Literal["reconfirm_required"] | None

class SearchSuccessSearchBrandSourcePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchBrandSourcePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: str | None
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchBrandSourcePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchBrandSourcePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchBrandSourcePageOutputResultsItemCreativeFit]
    id: str
    brand: str
    provider: Literal["website", "rss", "youtube_channel"]
    url: str
    origin: Literal["suggested", "person", "agent"]
    evidence: list[str]
    state: Literal["suggested", "pending_confirmation", "active", "held", "paused", "archived"]
    rights: SearchSuccessSearchBrandSourcePageOutputResultsItemRights
    libraryHeldBy: SearchSuccessSearchBrandSourcePageOutputResultsItemLibraryHeldBy
    sync: SearchSuccessSearchBrandSourcePageOutputResultsItemSyncValue | None
    transcription: SearchSuccessSearchBrandSourcePageOutputResultsItemTranscriptionValue | None
    links: list[JsonValue]

SearchSuccessSearchBrandSourcePageOutputResults: TypeAlias = "list[SearchSuccessSearchBrandSourcePageOutputResultsItem]"

SearchSuccessSearchBrandSourcePageOutputReturned: TypeAlias = float

SearchSuccessSearchBrandSourcePageOutputTotal: TypeAlias = float

SearchSuccessSearchBrandSourcePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchBrandSourcePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchBrandSourcePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchBrandSourcePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchBrandSourcePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchBrandSourcePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchBrandSourcePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchBrandSourcePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchBrandSourcePageOutputNextCursor]
    results: SearchSuccessSearchBrandSourcePageOutputResults
    outcome: Literal["page_brand_source"]
    kind: Literal["brand_source"]

SearchSuccessSearchBrandSourcePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchBrandSourceUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_brand_source"]
    kind: Literal["brand_source"]
    unavailable: str
    message: str

class SearchSuccessSearchBrandUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_brand"]
    kind: Literal["brand"]
    unavailable: str
    message: str

SearchSuccessSearchBusinessRulesVersionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchBusinessRulesVersionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchBusinessRulesVersionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputResultsItemCreativeFit]

SearchSuccessSearchBusinessRulesVersionPageOutputResults: TypeAlias = "list[SearchSuccessSearchBusinessRulesVersionPageOutputResultsItem]"

SearchSuccessSearchBusinessRulesVersionPageOutputReturned: TypeAlias = float

SearchSuccessSearchBusinessRulesVersionPageOutputTotal: TypeAlias = float

SearchSuccessSearchBusinessRulesVersionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchBusinessRulesVersionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchBusinessRulesVersionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchBusinessRulesVersionPageOutputNextCursor]
    results: SearchSuccessSearchBusinessRulesVersionPageOutputResults
    outcome: Literal["page_business_rules_version"]
    kind: Literal["business_rules_version"]

SearchSuccessSearchBusinessRulesVersionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchBusinessRulesVersionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_business_rules_version"]
    kind: Literal["business_rules_version"]
    unavailable: str
    message: str

SearchSuccessSearchBuyerAgentPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchBuyerAgentPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchBuyerAgentPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchBuyerAgentPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchBuyerAgentPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchBuyerAgentPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchBuyerAgentPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchBuyerAgentPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchBuyerAgentPageOutputResultsItemCreativeFit]

SearchSuccessSearchBuyerAgentPageOutputResults: TypeAlias = "list[SearchSuccessSearchBuyerAgentPageOutputResultsItem]"

SearchSuccessSearchBuyerAgentPageOutputReturned: TypeAlias = float

SearchSuccessSearchBuyerAgentPageOutputTotal: TypeAlias = float

SearchSuccessSearchBuyerAgentPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchBuyerAgentPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchBuyerAgentPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchBuyerAgentPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchBuyerAgentPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchBuyerAgentPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchBuyerAgentPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchBuyerAgentPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchBuyerAgentPageOutputNextCursor]
    results: SearchSuccessSearchBuyerAgentPageOutputResults
    outcome: Literal["page_buyer_agent"]
    kind: Literal["buyer_agent"]

SearchSuccessSearchBuyerAgentPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchBuyerAgentUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_buyer_agent"]
    kind: Literal["buyer_agent"]
    unavailable: str
    message: str

SearchSuccessSearchBuyerRfpPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchBuyerRfpPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchBuyerRfpPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchBuyerRfpPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchBuyerRfpPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchBuyerRfpPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchBuyerRfpPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchBuyerRfpPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchBuyerRfpPageOutputResultsItemCreativeFit]

SearchSuccessSearchBuyerRfpPageOutputResults: TypeAlias = "list[SearchSuccessSearchBuyerRfpPageOutputResultsItem]"

SearchSuccessSearchBuyerRfpPageOutputReturned: TypeAlias = float

SearchSuccessSearchBuyerRfpPageOutputTotal: TypeAlias = float

SearchSuccessSearchBuyerRfpPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchBuyerRfpPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchBuyerRfpPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchBuyerRfpPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchBuyerRfpPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchBuyerRfpPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchBuyerRfpPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchBuyerRfpPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchBuyerRfpPageOutputNextCursor]
    results: SearchSuccessSearchBuyerRfpPageOutputResults
    outcome: Literal["page_buyer_rfp"]
    kind: Literal["buyer_rfp"]

SearchSuccessSearchBuyerRfpPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchBuyerRfpUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_buyer_rfp"]
    kind: Literal["buyer_rfp"]
    unavailable: str
    message: str

SearchSuccessSearchCampaignPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCampaignPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCampaignPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCampaignPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCampaignPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCampaignPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCampaignPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCampaignPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCampaignPageOutputResultsItemCreativeFit]

SearchSuccessSearchCampaignPageOutputResults: TypeAlias = "list[SearchSuccessSearchCampaignPageOutputResultsItem]"

SearchSuccessSearchCampaignPageOutputReturned: TypeAlias = float

SearchSuccessSearchCampaignPageOutputTotal: TypeAlias = float

SearchSuccessSearchCampaignPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCampaignPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCampaignPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCampaignPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCampaignPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCampaignPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCampaignPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCampaignPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCampaignPageOutputNextCursor]
    results: SearchSuccessSearchCampaignPageOutputResults
    outcome: Literal["page_campaign"]
    kind: Literal["campaign"]

SearchSuccessSearchCampaignPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCampaignUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_campaign"]
    kind: Literal["campaign"]
    unavailable: str
    message: str

SearchSuccessSearchCatalogPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCatalogPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCatalogPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCatalogPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCatalogPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCatalogPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCatalogPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCatalogPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCatalogPageOutputResultsItemCreativeFit]

SearchSuccessSearchCatalogPageOutputResults: TypeAlias = "list[SearchSuccessSearchCatalogPageOutputResultsItem]"

SearchSuccessSearchCatalogPageOutputReturned: TypeAlias = float

SearchSuccessSearchCatalogPageOutputTotal: TypeAlias = float

SearchSuccessSearchCatalogPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCatalogPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCatalogPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCatalogPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCatalogPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCatalogPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCatalogPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCatalogPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCatalogPageOutputNextCursor]
    results: SearchSuccessSearchCatalogPageOutputResults
    outcome: Literal["page_catalog"]
    kind: Literal["catalog"]

SearchSuccessSearchCatalogPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCatalogUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_catalog"]
    kind: Literal["catalog"]
    unavailable: str
    message: str

SearchSuccessSearchCollectionListPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCollectionListPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCollectionListPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCollectionListPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCollectionListPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCollectionListPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCollectionListPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCollectionListPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCollectionListPageOutputResultsItemCreativeFit]

SearchSuccessSearchCollectionListPageOutputResults: TypeAlias = "list[SearchSuccessSearchCollectionListPageOutputResultsItem]"

SearchSuccessSearchCollectionListPageOutputReturned: TypeAlias = float

SearchSuccessSearchCollectionListPageOutputTotal: TypeAlias = float

SearchSuccessSearchCollectionListPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCollectionListPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCollectionListPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCollectionListPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCollectionListPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCollectionListPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCollectionListPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCollectionListPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCollectionListPageOutputNextCursor]
    results: SearchSuccessSearchCollectionListPageOutputResults
    outcome: Literal["page_collection_list"]
    kind: Literal["collection_list"]

SearchSuccessSearchCollectionListPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCollectionListUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_collection_list"]
    kind: Literal["collection_list"]
    unavailable: str
    message: str

SearchSuccessSearchConnectionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchConnectionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchConnectionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchConnectionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchConnectionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchConnectionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchConnectionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchConnectionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchConnectionPageOutputResultsItemCreativeFit]

SearchSuccessSearchConnectionPageOutputResults: TypeAlias = "list[SearchSuccessSearchConnectionPageOutputResultsItem]"

SearchSuccessSearchConnectionPageOutputReturned: TypeAlias = float

SearchSuccessSearchConnectionPageOutputTotal: TypeAlias = float

SearchSuccessSearchConnectionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchConnectionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchConnectionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchConnectionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchConnectionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchConnectionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchConnectionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchConnectionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchConnectionPageOutputNextCursor]
    results: SearchSuccessSearchConnectionPageOutputResults
    outcome: Literal["page_connection"]
    kind: Literal["connection"]

SearchSuccessSearchConnectionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchConnectionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_connection"]
    kind: Literal["connection"]
    unavailable: str
    message: str

SearchSuccessSearchConversationPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchConversationPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchConversationPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchConversationPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchConversationPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchConversationPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchConversationPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchConversationPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchConversationPageOutputResultsItemCreativeFit]

SearchSuccessSearchConversationPageOutputResults: TypeAlias = "list[SearchSuccessSearchConversationPageOutputResultsItem]"

SearchSuccessSearchConversationPageOutputReturned: TypeAlias = float

SearchSuccessSearchConversationPageOutputTotal: TypeAlias = float

SearchSuccessSearchConversationPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchConversationPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchConversationPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchConversationPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchConversationPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchConversationPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchConversationPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchConversationPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchConversationPageOutputNextCursor]
    results: SearchSuccessSearchConversationPageOutputResults
    outcome: Literal["page_conversation"]
    kind: Literal["conversation"]

SearchSuccessSearchConversationPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchConversationUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_conversation"]
    kind: Literal["conversation"]
    unavailable: str
    message: str

SearchSuccessSearchCoveragePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCoveragePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCoveragePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCoveragePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCoveragePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCoveragePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCoveragePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCoveragePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCoveragePageOutputResultsItemCreativeFit]

SearchSuccessSearchCoveragePageOutputResults: TypeAlias = "list[SearchSuccessSearchCoveragePageOutputResultsItem]"

SearchSuccessSearchCoveragePageOutputReturned: TypeAlias = float

SearchSuccessSearchCoveragePageOutputTotal: TypeAlias = float

SearchSuccessSearchCoveragePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCoveragePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCoveragePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCoveragePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCoveragePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCoveragePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCoveragePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCoveragePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCoveragePageOutputNextCursor]
    results: SearchSuccessSearchCoveragePageOutputResults
    outcome: Literal["page_coverage"]
    kind: Literal["coverage"]

SearchSuccessSearchCoveragePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCoverageUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_coverage"]
    kind: Literal["coverage"]
    unavailable: str
    message: str

SearchSuccessSearchCreativeAssetPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativeAssetPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativeAssetPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativeAssetPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativeAssetPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativeAssetPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativeAssetPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativeAssetPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativeAssetPageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativeAssetPageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativeAssetPageOutputResultsItem]"

SearchSuccessSearchCreativeAssetPageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativeAssetPageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativeAssetPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativeAssetPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativeAssetPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativeAssetPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativeAssetPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativeAssetPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativeAssetPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativeAssetPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativeAssetPageOutputNextCursor]
    results: SearchSuccessSearchCreativeAssetPageOutputResults
    outcome: Literal["page_creative_asset"]
    kind: Literal["creative_asset"]

SearchSuccessSearchCreativeAssetPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCreativeAssetUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative_asset"]
    kind: Literal["creative_asset"]
    unavailable: str
    message: str

SearchSuccessSearchCreativeCollectionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativeCollectionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativeCollectionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativeCollectionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativeCollectionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativeCollectionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativeCollectionPageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativeCollectionPageOutputResultsItem]"

SearchSuccessSearchCreativeCollectionPageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativeCollectionPageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativeCollectionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativeCollectionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativeCollectionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativeCollectionPageOutputNextCursor]
    results: SearchSuccessSearchCreativeCollectionPageOutputResults
    outcome: Literal["page_creative_collection"]
    kind: Literal["creative_collection"]

SearchSuccessSearchCreativeCollectionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCreativeCollectionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative_collection"]
    kind: Literal["creative_collection"]
    unavailable: str
    message: str

SearchSuccessSearchCreativeEnginePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativeEnginePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativeEnginePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativeEnginePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativeEnginePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativeEnginePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativeEnginePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativeEnginePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativeEnginePageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativeEnginePageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativeEnginePageOutputResultsItem]"

SearchSuccessSearchCreativeEnginePageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativeEnginePageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativeEnginePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativeEnginePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativeEnginePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativeEnginePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativeEnginePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativeEnginePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativeEnginePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativeEnginePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativeEnginePageOutputNextCursor]
    results: SearchSuccessSearchCreativeEnginePageOutputResults
    outcome: Literal["page_creative_engine"]
    kind: Literal["creative_engine"]

SearchSuccessSearchCreativeEnginePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCreativeEngineUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative_engine"]
    kind: Literal["creative_engine"]
    unavailable: str
    message: str

SearchSuccessSearchCreativeFormatPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativeFormatPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativeFormatPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativeFormatPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativeFormatPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativeFormatPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativeFormatPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativeFormatPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativeFormatPageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativeFormatPageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativeFormatPageOutputResultsItem]"

SearchSuccessSearchCreativeFormatPageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativeFormatPageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativeFormatPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativeFormatPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativeFormatPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativeFormatPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativeFormatPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativeFormatPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativeFormatPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativeFormatPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativeFormatPageOutputNextCursor]
    results: SearchSuccessSearchCreativeFormatPageOutputResults
    outcome: Literal["page_creative_format"]
    kind: Literal["creative_format"]

SearchSuccessSearchCreativeFormatPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCreativeFormatUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative_format"]
    kind: Literal["creative_format"]
    unavailable: str
    message: str

SearchSuccessSearchCreativePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativePageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativePageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativePageOutputResultsItem]"

SearchSuccessSearchCreativePageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativePageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativePageOutputNextCursor]
    results: SearchSuccessSearchCreativePageOutputResults
    outcome: Literal["page_creative"]
    kind: Literal["creative"]

SearchSuccessSearchCreativePageOutputValue: TypeAlias = JsonValue

SearchSuccessSearchCreativeSessionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchCreativeSessionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchCreativeSessionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchCreativeSessionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchCreativeSessionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchCreativeSessionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchCreativeSessionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchCreativeSessionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchCreativeSessionPageOutputResultsItemCreativeFit]

SearchSuccessSearchCreativeSessionPageOutputResults: TypeAlias = "list[SearchSuccessSearchCreativeSessionPageOutputResultsItem]"

SearchSuccessSearchCreativeSessionPageOutputReturned: TypeAlias = float

SearchSuccessSearchCreativeSessionPageOutputTotal: TypeAlias = float

SearchSuccessSearchCreativeSessionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchCreativeSessionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchCreativeSessionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchCreativeSessionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchCreativeSessionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchCreativeSessionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchCreativeSessionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchCreativeSessionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchCreativeSessionPageOutputNextCursor]
    results: SearchSuccessSearchCreativeSessionPageOutputResults
    outcome: Literal["page_creative_session"]
    kind: Literal["creative_session"]

SearchSuccessSearchCreativeSessionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchCreativeSessionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative_session"]
    kind: Literal["creative_session"]
    unavailable: str
    message: str

class SearchSuccessSearchCreativeUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_creative"]
    kind: Literal["creative"]
    unavailable: str
    message: str

SearchSuccessSearchDecisionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchDecisionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchDecisionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchDecisionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchDecisionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchDecisionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchDecisionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchDecisionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchDecisionPageOutputResultsItemCreativeFit]

SearchSuccessSearchDecisionPageOutputResults: TypeAlias = "list[SearchSuccessSearchDecisionPageOutputResultsItem]"

SearchSuccessSearchDecisionPageOutputReturned: TypeAlias = float

SearchSuccessSearchDecisionPageOutputTotal: TypeAlias = float

SearchSuccessSearchDecisionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchDecisionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchDecisionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchDecisionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchDecisionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchDecisionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchDecisionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchDecisionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchDecisionPageOutputNextCursor]
    results: SearchSuccessSearchDecisionPageOutputResults
    outcome: Literal["page_decision"]
    kind: Literal["decision"]

SearchSuccessSearchDecisionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchDecisionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_decision"]
    kind: Literal["decision"]
    unavailable: str
    message: str

SearchSuccessSearchDimensionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchDimensionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchDimensionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchDimensionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchDimensionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchDimensionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchDimensionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchDimensionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchDimensionPageOutputResultsItemCreativeFit]

SearchSuccessSearchDimensionPageOutputResults: TypeAlias = "list[SearchSuccessSearchDimensionPageOutputResultsItem]"

SearchSuccessSearchDimensionPageOutputReturned: TypeAlias = float

SearchSuccessSearchDimensionPageOutputTotal: TypeAlias = float

SearchSuccessSearchDimensionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchDimensionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchDimensionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchDimensionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchDimensionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchDimensionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchDimensionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchDimensionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchDimensionPageOutputNextCursor]
    results: SearchSuccessSearchDimensionPageOutputResults
    outcome: Literal["page_dimension"]
    kind: Literal["dimension"]

SearchSuccessSearchDimensionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchDimensionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_dimension"]
    kind: Literal["dimension"]
    unavailable: str
    message: str

SearchSuccessSearchEventSourcePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchEventSourcePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchEventSourcePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchEventSourcePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchEventSourcePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchEventSourcePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchEventSourcePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchEventSourcePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchEventSourcePageOutputResultsItemCreativeFit]

SearchSuccessSearchEventSourcePageOutputResults: TypeAlias = "list[SearchSuccessSearchEventSourcePageOutputResultsItem]"

SearchSuccessSearchEventSourcePageOutputReturned: TypeAlias = float

SearchSuccessSearchEventSourcePageOutputTotal: TypeAlias = float

SearchSuccessSearchEventSourcePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchEventSourcePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchEventSourcePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchEventSourcePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchEventSourcePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchEventSourcePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchEventSourcePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchEventSourcePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchEventSourcePageOutputNextCursor]
    results: SearchSuccessSearchEventSourcePageOutputResults
    outcome: Literal["page_event_source"]
    kind: Literal["event_source"]

SearchSuccessSearchEventSourcePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchEventSourceUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_event_source"]
    kind: Literal["event_source"]
    unavailable: str
    message: str

SearchSuccessSearchHouseDiscountPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchHouseDiscountPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchHouseDiscountPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchHouseDiscountPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchHouseDiscountPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchHouseDiscountPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchHouseDiscountPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchHouseDiscountPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchHouseDiscountPageOutputResultsItemCreativeFit]

SearchSuccessSearchHouseDiscountPageOutputResults: TypeAlias = "list[SearchSuccessSearchHouseDiscountPageOutputResultsItem]"

SearchSuccessSearchHouseDiscountPageOutputReturned: TypeAlias = float

SearchSuccessSearchHouseDiscountPageOutputTotal: TypeAlias = float

SearchSuccessSearchHouseDiscountPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchHouseDiscountPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchHouseDiscountPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchHouseDiscountPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchHouseDiscountPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchHouseDiscountPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchHouseDiscountPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchHouseDiscountPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchHouseDiscountPageOutputNextCursor]
    results: SearchSuccessSearchHouseDiscountPageOutputResults
    outcome: Literal["page_house_discount"]
    kind: Literal["house_discount"]

SearchSuccessSearchHouseDiscountPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchHouseDiscountUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_house_discount"]
    kind: Literal["house_discount"]
    unavailable: str
    message: str

SearchSuccessSearchIntegrationPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchIntegrationPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchIntegrationPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchIntegrationPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchIntegrationPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchIntegrationPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchIntegrationPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchIntegrationPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchIntegrationPageOutputResultsItemCreativeFit]

SearchSuccessSearchIntegrationPageOutputResults: TypeAlias = "list[SearchSuccessSearchIntegrationPageOutputResultsItem]"

SearchSuccessSearchIntegrationPageOutputReturned: TypeAlias = float

SearchSuccessSearchIntegrationPageOutputTotal: TypeAlias = float

SearchSuccessSearchIntegrationPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchIntegrationPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchIntegrationPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchIntegrationPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchIntegrationPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchIntegrationPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchIntegrationPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchIntegrationPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchIntegrationPageOutputNextCursor]
    results: SearchSuccessSearchIntegrationPageOutputResults
    outcome: Literal["page_integration"]
    kind: Literal["integration"]

SearchSuccessSearchIntegrationPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchIntegrationUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_integration"]
    kind: Literal["integration"]
    unavailable: str
    message: str

SearchSuccessSearchIntelligenceRunPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchIntelligenceRunPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchIntelligenceRunPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchIntelligenceRunPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchIntelligenceRunPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchIntelligenceRunPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputResultsItemCreativeFit]

SearchSuccessSearchIntelligenceRunPageOutputResults: TypeAlias = "list[SearchSuccessSearchIntelligenceRunPageOutputResultsItem]"

SearchSuccessSearchIntelligenceRunPageOutputReturned: TypeAlias = float

SearchSuccessSearchIntelligenceRunPageOutputTotal: TypeAlias = float

SearchSuccessSearchIntelligenceRunPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchIntelligenceRunPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchIntelligenceRunPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchIntelligenceRunPageOutputNextCursor]
    results: SearchSuccessSearchIntelligenceRunPageOutputResults
    outcome: Literal["page_intelligence_run"]
    kind: Literal["intelligence_run"]

SearchSuccessSearchIntelligenceRunPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchIntelligenceRunUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_intelligence_run"]
    kind: Literal["intelligence_run"]
    unavailable: str
    message: str

SearchSuccessSearchInventorySourceItemPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchInventorySourceItemPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchInventorySourceItemPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchInventorySourceItemPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchInventorySourceItemPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchInventorySourceItemPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputResultsItemCreativeFit]

SearchSuccessSearchInventorySourceItemPageOutputResults: TypeAlias = "list[SearchSuccessSearchInventorySourceItemPageOutputResultsItem]"

SearchSuccessSearchInventorySourceItemPageOutputReturned: TypeAlias = float

SearchSuccessSearchInventorySourceItemPageOutputTotal: TypeAlias = float

SearchSuccessSearchInventorySourceItemPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchInventorySourceItemPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchInventorySourceItemPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchInventorySourceItemPageOutputNextCursor]
    results: SearchSuccessSearchInventorySourceItemPageOutputResults
    outcome: Literal["page_inventory_source_item"]
    kind: Literal["inventory_source_item"]

SearchSuccessSearchInventorySourceItemPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchInventorySourceItemUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_inventory_source_item"]
    kind: Literal["inventory_source_item"]
    unavailable: str
    message: str

SearchSuccessSearchInventorySourcePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchInventorySourcePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchInventorySourcePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchInventorySourcePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchInventorySourcePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchInventorySourcePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchInventorySourcePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchInventorySourcePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchInventorySourcePageOutputResultsItemCreativeFit]

SearchSuccessSearchInventorySourcePageOutputResults: TypeAlias = "list[SearchSuccessSearchInventorySourcePageOutputResultsItem]"

SearchSuccessSearchInventorySourcePageOutputReturned: TypeAlias = float

SearchSuccessSearchInventorySourcePageOutputTotal: TypeAlias = float

SearchSuccessSearchInventorySourcePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchInventorySourcePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchInventorySourcePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchInventorySourcePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchInventorySourcePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchInventorySourcePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchInventorySourcePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchInventorySourcePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchInventorySourcePageOutputNextCursor]
    results: SearchSuccessSearchInventorySourcePageOutputResults
    outcome: Literal["page_inventory_source"]
    kind: Literal["inventory_source"]

SearchSuccessSearchInventorySourcePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchInventorySourceUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_inventory_source"]
    kind: Literal["inventory_source"]
    unavailable: str
    message: str

SearchSuccessSearchLibraryRequestPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchLibraryRequestPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchLibraryRequestPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchLibraryRequestPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchLibraryRequestPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchLibraryRequestPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchLibraryRequestPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchLibraryRequestPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchLibraryRequestPageOutputResultsItemCreativeFit]
    advertiserIds: NotRequired[list[str]]
    campaignId: NotRequired[str | None]

SearchSuccessSearchLibraryRequestPageOutputResults: TypeAlias = "list[SearchSuccessSearchLibraryRequestPageOutputResultsItem]"

SearchSuccessSearchLibraryRequestPageOutputReturned: TypeAlias = float

SearchSuccessSearchLibraryRequestPageOutputTotal: TypeAlias = float

SearchSuccessSearchLibraryRequestPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchLibraryRequestPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchLibraryRequestPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchLibraryRequestPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchLibraryRequestPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchLibraryRequestPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchLibraryRequestPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchLibraryRequestPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchLibraryRequestPageOutputNextCursor]
    results: SearchSuccessSearchLibraryRequestPageOutputResults
    outcome: Literal["page_library_request"]
    kind: Literal["library_request"]

SearchSuccessSearchLibraryRequestPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchLibraryRequestUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_library_request"]
    kind: Literal["library_request"]
    unavailable: str
    message: str

class SearchSuccessSearchMaterialPageOutputCountScope(TypedDict):
    principal: Literal["current_seller_customer", "current_buyer_customer"]
    resultSet: str
    counts: str

class SearchSuccessSearchMaterialPageOutputEvidenceMatchesCountScope(TypedDict):
    principal: Literal["current_seller_customer", "current_buyer_customer"]
    resultSet: str
    counts: str

class SearchSuccessSearchMaterialPageOutputEvidenceMatches(TypedDict):
    countScope: SearchSuccessSearchMaterialPageOutputEvidenceMatchesCountScope

SearchSuccessSearchMaterialPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchMaterialPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchMaterialPageOutputResultsItemAssignmentValue(TypedDict):
    by: Literal["intake", "rule", "agent", "person"]
    at: str
    needsSorting: bool

class SearchSuccessSearchMaterialPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchMaterialPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchMaterialPageOutputResultsItemListingProviderWebsiteAndRssAndYoutubeChannelListenLinksItem(TypedDict):
    platform: Literal["apple_podcasts", "spotify", "youtube", "web"]
    url: str

SearchSuccessSearchMaterialPageOutputResultsItemListingListenLinksItem: TypeAlias = SearchSuccessSearchMaterialPageOutputResultsItemListingProviderWebsiteAndRssAndYoutubeChannelListenLinksItem

SearchSuccessSearchMaterialPageOutputResultsItemListingUsesItem: TypeAlias = Literal["agent_context", "creative_generation", "fact_proposals", "surface_publish"]

class SearchSuccessSearchMaterialPageOutputResultsItemListingValueTranscriptValue(TypedDict):
    source: Literal["publisher", "apostra"] | None
    state: Literal["available", "pending", "not_available"]

class SearchSuccessSearchMaterialPageOutputResultsItemListingValue(TypedDict):
    itemId: str
    provider: Literal["website", "rss", "youtube_channel"]
    showNotes: str | None
    uses: list[SearchSuccessSearchMaterialPageOutputResultsItemListingUsesItem]
    brandSourceId: str | None
    itemUrl: str | None
    itemKind: Literal["page", "episode", "article", "post", "video"] | None
    publishedAt: str | None
    durationSeconds: float | None
    listenLinks: list[SearchSuccessSearchMaterialPageOutputResultsItemListingProviderWebsiteAndRssAndYoutubeChannelListenLinksItem]
    transcript: SearchSuccessSearchMaterialPageOutputResultsItemListingValueTranscriptValue | None

class SearchSuccessSearchMaterialPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchMaterialPageOutputResultsItem(TypedDict):
    materialId: NotRequired[str]
    advertiserIds: NotRequired[list[str]]
    campaignId: NotRequired[str | None]
    assignment: NotRequired[SearchSuccessSearchMaterialPageOutputResultsItemAssignmentValue | None]
    origin: NotRequired[Literal["agent", "person", "source", "platform"] | None]
    createdByBuyerAgentId: NotRequired[str | None]
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    brandRef: NotRequired[SearchSuccessBrandLibrarySearchBrandKey | None]
    listing: NotRequired[SearchSuccessSearchMaterialPageOutputResultsItemListingValue | None]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchMaterialPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchMaterialPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchMaterialPageOutputResultsItemCreativeFit]

SearchSuccessSearchMaterialPageOutputResults: TypeAlias = "list[SearchSuccessSearchMaterialPageOutputResultsItem]"

SearchSuccessSearchMaterialPageOutputReturned: TypeAlias = float

SearchSuccessSearchMaterialPageOutputTotal: TypeAlias = float

SearchSuccessSearchMaterialPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchMaterialPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchMaterialPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchMaterialPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchMaterialPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchMaterialPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchMaterialPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchMaterialPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchMaterialPageOutputNextCursor]
    results: SearchSuccessSearchMaterialPageOutputResults
    outcome: Literal["page_material"]
    kind: Literal["material"]
    countScope: NotRequired[SearchSuccessSearchMaterialPageOutputCountScope]
    evidenceMatches: NotRequired[SearchSuccessSearchMaterialPageOutputEvidenceMatches]

SearchSuccessSearchMaterialPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchMaterialUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_material"]
    kind: Literal["material"]
    unavailable: str
    message: str

SearchSuccessSearchMediaBuyPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchMediaBuyPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchMediaBuyPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchMediaBuyPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchMediaBuyPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchMediaBuyPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchMediaBuyPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchMediaBuyPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchMediaBuyPageOutputResultsItemCreativeFit]

SearchSuccessSearchMediaBuyPageOutputResults: TypeAlias = "list[SearchSuccessSearchMediaBuyPageOutputResultsItem]"

SearchSuccessSearchMediaBuyPageOutputReturned: TypeAlias = float

SearchSuccessSearchMediaBuyPageOutputTotal: TypeAlias = float

SearchSuccessSearchMediaBuyPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchMediaBuyPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchMediaBuyPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchMediaBuyPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchMediaBuyPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchMediaBuyPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchMediaBuyPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchMediaBuyPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchMediaBuyPageOutputNextCursor]
    results: SearchSuccessSearchMediaBuyPageOutputResults
    outcome: Literal["page_media_buy"]
    kind: Literal["media_buy"]

SearchSuccessSearchMediaBuyPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchMediaBuyUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_media_buy"]
    kind: Literal["media_buy"]
    unavailable: str
    message: str

SearchSuccessSearchMemberPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchMemberPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchMemberPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchMemberPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchMemberPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchMemberPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchMemberPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchMemberPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchMemberPageOutputResultsItemCreativeFit]

SearchSuccessSearchMemberPageOutputResults: TypeAlias = "list[SearchSuccessSearchMemberPageOutputResultsItem]"

SearchSuccessSearchMemberPageOutputReturned: TypeAlias = float

SearchSuccessSearchMemberPageOutputTotal: TypeAlias = float

SearchSuccessSearchMemberPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchMemberPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchMemberPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchMemberPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchMemberPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchMemberPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchMemberPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchMemberPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchMemberPageOutputNextCursor]
    results: SearchSuccessSearchMemberPageOutputResults
    outcome: Literal["page_member"]
    kind: Literal["member"]

SearchSuccessSearchMemberPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchMemberUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_member"]
    kind: Literal["member"]
    unavailable: str
    message: str

SearchSuccessSearchMissionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchMissionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchMissionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchMissionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchMissionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchMissionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchMissionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchMissionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchMissionPageOutputResultsItemCreativeFit]

SearchSuccessSearchMissionPageOutputResults: TypeAlias = "list[SearchSuccessSearchMissionPageOutputResultsItem]"

SearchSuccessSearchMissionPageOutputReturned: TypeAlias = float

SearchSuccessSearchMissionPageOutputTotal: TypeAlias = float

SearchSuccessSearchMissionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchMissionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchMissionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchMissionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchMissionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchMissionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchMissionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchMissionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchMissionPageOutputNextCursor]
    results: SearchSuccessSearchMissionPageOutputResults
    outcome: Literal["page_mission"]
    kind: Literal["mission"]

SearchSuccessSearchMissionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchMissionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_mission"]
    kind: Literal["mission"]
    unavailable: str
    message: str

SearchSuccessSearchNotificationPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchNotificationPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchNotificationPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchNotificationPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchNotificationPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchNotificationPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchNotificationPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchNotificationPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchNotificationPageOutputResultsItemCreativeFit]

SearchSuccessSearchNotificationPageOutputResults: TypeAlias = "list[SearchSuccessSearchNotificationPageOutputResultsItem]"

SearchSuccessSearchNotificationPageOutputReturned: TypeAlias = float

SearchSuccessSearchNotificationPageOutputTotal: TypeAlias = float

SearchSuccessSearchNotificationPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchNotificationPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchNotificationPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchNotificationPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchNotificationPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchNotificationPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchNotificationPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchNotificationPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchNotificationPageOutputNextCursor]
    results: SearchSuccessSearchNotificationPageOutputResults
    outcome: Literal["page_notification"]
    kind: Literal["notification"]

SearchSuccessSearchNotificationPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchNotificationUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_notification"]
    kind: Literal["notification"]
    unavailable: str
    message: str

SearchSuccessSearchPlaybookVersionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchPlaybookVersionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchPlaybookVersionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchPlaybookVersionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchPlaybookVersionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchPlaybookVersionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputResultsItemCreativeFit]

SearchSuccessSearchPlaybookVersionPageOutputResults: TypeAlias = "list[SearchSuccessSearchPlaybookVersionPageOutputResultsItem]"

SearchSuccessSearchPlaybookVersionPageOutputReturned: TypeAlias = float

SearchSuccessSearchPlaybookVersionPageOutputTotal: TypeAlias = float

SearchSuccessSearchPlaybookVersionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchPlaybookVersionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchPlaybookVersionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchPlaybookVersionPageOutputNextCursor]
    results: SearchSuccessSearchPlaybookVersionPageOutputResults
    outcome: Literal["page_playbook_version"]
    kind: Literal["playbook_version"]

SearchSuccessSearchPlaybookVersionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchPlaybookVersionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_playbook_version"]
    kind: Literal["playbook_version"]
    unavailable: str
    message: str

SearchSuccessSearchPrimeFunctionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchPrimeFunctionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchPrimeFunctionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchPrimeFunctionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchPrimeFunctionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchPrimeFunctionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputResultsItemCreativeFit]

SearchSuccessSearchPrimeFunctionPageOutputResults: TypeAlias = "list[SearchSuccessSearchPrimeFunctionPageOutputResultsItem]"

SearchSuccessSearchPrimeFunctionPageOutputReturned: TypeAlias = float

SearchSuccessSearchPrimeFunctionPageOutputTotal: TypeAlias = float

SearchSuccessSearchPrimeFunctionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchPrimeFunctionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchPrimeFunctionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchPrimeFunctionPageOutputNextCursor]
    results: SearchSuccessSearchPrimeFunctionPageOutputResults
    outcome: Literal["page_prime_function"]
    kind: Literal["prime_function"]

SearchSuccessSearchPrimeFunctionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchPrimeFunctionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_prime_function"]
    kind: Literal["prime_function"]
    unavailable: str
    message: str

SearchSuccessSearchProjectPageOutput: TypeAlias = SearchSuccessSearchMissionPageOutput

SearchSuccessSearchProjectPageOutputResultsItem: TypeAlias = SearchSuccessSearchMissionPageOutputResultsItem

SearchSuccessSearchProjectPageOutputResultsItemCreativeFit: TypeAlias = SearchSuccessSearchMissionPageOutputResultsItemCreativeFit

SearchSuccessSearchProjectPageOutputResultsItemLastChangeSummaryValue: TypeAlias = SearchSuccessSearchMissionPageOutputResultsItemLastChangeSummaryValue

SearchSuccessSearchProjectPageOutputResultsItemTransformValue: TypeAlias = SearchSuccessSearchMissionPageOutputResultsItemTransformValue

SearchSuccessSearchProjectUnavailableOutput: TypeAlias = SearchSuccessSearchMissionUnavailableOutput

SearchSuccessSearchPropertyListPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchPropertyListPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchPropertyListPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchPropertyListPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchPropertyListPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchPropertyListPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchPropertyListPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchPropertyListPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchPropertyListPageOutputResultsItemCreativeFit]

SearchSuccessSearchPropertyListPageOutputResults: TypeAlias = "list[SearchSuccessSearchPropertyListPageOutputResultsItem]"

SearchSuccessSearchPropertyListPageOutputReturned: TypeAlias = float

SearchSuccessSearchPropertyListPageOutputTotal: TypeAlias = float

SearchSuccessSearchPropertyListPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchPropertyListPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchPropertyListPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchPropertyListPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchPropertyListPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchPropertyListPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchPropertyListPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchPropertyListPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchPropertyListPageOutputNextCursor]
    results: SearchSuccessSearchPropertyListPageOutputResults
    outcome: Literal["page_property_list"]
    kind: Literal["property_list"]

SearchSuccessSearchPropertyListPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchPropertyListUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_property_list"]
    kind: Literal["property_list"]
    unavailable: str
    message: str

SearchSuccessSearchProposalPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchProposalPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchProposalPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchProposalPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchProposalPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchProposalPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchProposalPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchProposalPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchProposalPageOutputResultsItemCreativeFit]

SearchSuccessSearchProposalPageOutputResults: TypeAlias = "list[SearchSuccessSearchProposalPageOutputResultsItem]"

SearchSuccessSearchProposalPageOutputReturned: TypeAlias = float

SearchSuccessSearchProposalPageOutputTotal: TypeAlias = float

SearchSuccessSearchProposalPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchProposalPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchProposalPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchProposalPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchProposalPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchProposalPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchProposalPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchProposalPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchProposalPageOutputNextCursor]
    results: SearchSuccessSearchProposalPageOutputResults
    outcome: Literal["page_proposal"]
    kind: Literal["proposal"]

SearchSuccessSearchProposalPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchProposalUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_proposal"]
    kind: Literal["proposal"]
    unavailable: str
    message: str

SearchSuccessSearchReleaseUpdatePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchReleaseUpdatePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchReleaseUpdatePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchReleaseUpdatePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchReleaseUpdatePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchReleaseUpdatePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputResultsItemCreativeFit]

SearchSuccessSearchReleaseUpdatePageOutputResults: TypeAlias = "list[SearchSuccessSearchReleaseUpdatePageOutputResultsItem]"

SearchSuccessSearchReleaseUpdatePageOutputReturned: TypeAlias = float

SearchSuccessSearchReleaseUpdatePageOutputTotal: TypeAlias = float

SearchSuccessSearchReleaseUpdatePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchReleaseUpdatePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchReleaseUpdatePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchReleaseUpdatePageOutputNextCursor]
    results: SearchSuccessSearchReleaseUpdatePageOutputResults
    outcome: Literal["page_release_update"]
    kind: Literal["release_update"]

SearchSuccessSearchReleaseUpdatePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchReleaseUpdateUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_release_update"]
    kind: Literal["release_update"]
    unavailable: str
    message: str

SearchSuccessSearchRfpPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchRfpPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchRfpPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchRfpPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchRfpPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchRfpPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchRfpPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchRfpPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchRfpPageOutputResultsItemCreativeFit]

SearchSuccessSearchRfpPageOutputResults: TypeAlias = "list[SearchSuccessSearchRfpPageOutputResultsItem]"

SearchSuccessSearchRfpPageOutputReturned: TypeAlias = float

SearchSuccessSearchRfpPageOutputTotal: TypeAlias = float

SearchSuccessSearchRfpPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchRfpPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchRfpPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchRfpPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchRfpPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchRfpPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchRfpPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchRfpPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchRfpPageOutputNextCursor]
    results: SearchSuccessSearchRfpPageOutputResults
    outcome: Literal["page_rfp"]
    kind: Literal["rfp"]

SearchSuccessSearchRfpPageOutputValue: TypeAlias = JsonValue

SearchSuccessSearchRfpTurnPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchRfpTurnPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchRfpTurnPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchRfpTurnPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchRfpTurnPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchRfpTurnPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchRfpTurnPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchRfpTurnPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchRfpTurnPageOutputResultsItemCreativeFit]

SearchSuccessSearchRfpTurnPageOutputResults: TypeAlias = "list[SearchSuccessSearchRfpTurnPageOutputResultsItem]"

SearchSuccessSearchRfpTurnPageOutputReturned: TypeAlias = float

SearchSuccessSearchRfpTurnPageOutputTotal: TypeAlias = float

SearchSuccessSearchRfpTurnPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchRfpTurnPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchRfpTurnPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchRfpTurnPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchRfpTurnPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchRfpTurnPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchRfpTurnPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchRfpTurnPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchRfpTurnPageOutputNextCursor]
    results: SearchSuccessSearchRfpTurnPageOutputResults
    outcome: Literal["page_rfp_turn"]
    kind: Literal["rfp_turn"]

SearchSuccessSearchRfpTurnPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchRfpTurnUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_rfp_turn"]
    kind: Literal["rfp_turn"]
    unavailable: str
    message: str

class SearchSuccessSearchRfpUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_rfp"]
    kind: Literal["rfp"]
    unavailable: str
    message: str

SearchSuccessSearchSellerPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSellerPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSellerPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSellerPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSellerPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSellerPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSellerPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSellerPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSellerPageOutputResultsItemCreativeFit]

SearchSuccessSearchSellerPageOutputResults: TypeAlias = "list[SearchSuccessSearchSellerPageOutputResultsItem]"

SearchSuccessSearchSellerPageOutputReturned: TypeAlias = float

SearchSuccessSearchSellerPageOutputTotal: TypeAlias = float

SearchSuccessSearchSellerPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSellerPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSellerPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSellerPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSellerPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSellerPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSellerPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSellerPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSellerPageOutputNextCursor]
    results: SearchSuccessSearchSellerPageOutputResults
    outcome: Literal["page_seller"]
    kind: Literal["seller"]
    previousCursor: NotRequired[str]

SearchSuccessSearchSellerPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSellerUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_seller"]
    kind: Literal["seller"]
    unavailable: str
    message: str

SearchSuccessSearchSessionEventPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSessionEventPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSessionEventPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSessionEventPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSessionEventPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSessionEventPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSessionEventPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSessionEventPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSessionEventPageOutputResultsItemCreativeFit]

SearchSuccessSearchSessionEventPageOutputResults: TypeAlias = "list[SearchSuccessSearchSessionEventPageOutputResultsItem]"

SearchSuccessSearchSessionEventPageOutputReturned: TypeAlias = float

SearchSuccessSearchSessionEventPageOutputTotal: TypeAlias = float

SearchSuccessSearchSessionEventPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSessionEventPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSessionEventPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSessionEventPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSessionEventPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSessionEventPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSessionEventPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSessionEventPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSessionEventPageOutputNextCursor]
    results: SearchSuccessSearchSessionEventPageOutputResults
    outcome: Literal["page_session_event"]
    kind: Literal["session_event"]

SearchSuccessSearchSessionEventPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSessionEventUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_session_event"]
    kind: Literal["session_event"]
    unavailable: str
    message: str

SearchSuccessSearchSessionPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSessionPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSessionPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSessionPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSessionPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSessionPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSessionPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSessionPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSessionPageOutputResultsItemCreativeFit]

SearchSuccessSearchSessionPageOutputResults: TypeAlias = "list[SearchSuccessSearchSessionPageOutputResultsItem]"

SearchSuccessSearchSessionPageOutputReturned: TypeAlias = float

SearchSuccessSearchSessionPageOutputTotal: TypeAlias = float

SearchSuccessSearchSessionPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSessionPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSessionPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSessionPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSessionPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSessionPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSessionPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSessionPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSessionPageOutputNextCursor]
    results: SearchSuccessSearchSessionPageOutputResults
    outcome: Literal["page_session"]
    kind: Literal["session"]

SearchSuccessSearchSessionPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSessionUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_session"]
    kind: Literal["session"]
    unavailable: str
    message: str

SearchSuccessSearchSignalPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSignalPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSignalPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSignalPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSignalPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSignalPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSignalPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSignalPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSignalPageOutputResultsItemCreativeFit]

SearchSuccessSearchSignalPageOutputResults: TypeAlias = "list[SearchSuccessSearchSignalPageOutputResultsItem]"

SearchSuccessSearchSignalPageOutputReturned: TypeAlias = float

SearchSuccessSearchSignalPageOutputTotal: TypeAlias = float

SearchSuccessSearchSignalPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSignalPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSignalPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSignalPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSignalPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSignalPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSignalPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSignalPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSignalPageOutputNextCursor]
    results: SearchSuccessSearchSignalPageOutputResults
    outcome: Literal["page_signal"]
    kind: Literal["signal"]

SearchSuccessSearchSignalPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSignalUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_signal"]
    kind: Literal["signal"]
    unavailable: str
    message: str

SearchSuccessSearchSkillPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSkillPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSkillPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSkillPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSkillPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSkillPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSkillPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSkillPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSkillPageOutputResultsItemCreativeFit]

SearchSuccessSearchSkillPageOutputResults: TypeAlias = "list[SearchSuccessSearchSkillPageOutputResultsItem]"

SearchSuccessSearchSkillPageOutputReturned: TypeAlias = float

SearchSuccessSearchSkillPageOutputTotal: TypeAlias = float

SearchSuccessSearchSkillPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSkillPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSkillPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSkillPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSkillPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSkillPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSkillPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSkillPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSkillPageOutputNextCursor]
    results: SearchSuccessSearchSkillPageOutputResults
    outcome: Literal["page_skill"]
    kind: Literal["skill"]

SearchSuccessSearchSkillPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSkillUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_skill"]
    kind: Literal["skill"]
    unavailable: str
    message: str

SearchSuccessSearchSourceAccountPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchSourceAccountPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchSourceAccountPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchSourceAccountPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchSourceAccountPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchSourceAccountPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchSourceAccountPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchSourceAccountPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchSourceAccountPageOutputResultsItemCreativeFit]

SearchSuccessSearchSourceAccountPageOutputResults: TypeAlias = "list[SearchSuccessSearchSourceAccountPageOutputResultsItem]"

SearchSuccessSearchSourceAccountPageOutputReturned: TypeAlias = float

SearchSuccessSearchSourceAccountPageOutputTotal: TypeAlias = float

SearchSuccessSearchSourceAccountPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchSourceAccountPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchSourceAccountPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchSourceAccountPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchSourceAccountPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchSourceAccountPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchSourceAccountPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchSourceAccountPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchSourceAccountPageOutputNextCursor]
    results: SearchSuccessSearchSourceAccountPageOutputResults
    outcome: Literal["page_source_account"]
    kind: Literal["source_account"]

SearchSuccessSearchSourceAccountPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchSourceAccountUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_source_account"]
    kind: Literal["source_account"]
    unavailable: str
    message: str

SearchSuccessSearchTargetingValuePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchTargetingValuePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchTargetingValuePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchTargetingValuePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchTargetingValuePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchTargetingValuePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchTargetingValuePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchTargetingValuePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchTargetingValuePageOutputResultsItemCreativeFit]

SearchSuccessSearchTargetingValuePageOutputResults: TypeAlias = "list[SearchSuccessSearchTargetingValuePageOutputResultsItem]"

SearchSuccessSearchTargetingValuePageOutputReturned: TypeAlias = float

SearchSuccessSearchTargetingValuePageOutputTotal: TypeAlias = float

SearchSuccessSearchTargetingValuePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchTargetingValuePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchTargetingValuePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchTargetingValuePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchTargetingValuePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchTargetingValuePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchTargetingValuePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchTargetingValuePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchTargetingValuePageOutputNextCursor]
    results: SearchSuccessSearchTargetingValuePageOutputResults
    outcome: Literal["page_targeting_value"]
    kind: Literal["targeting_value"]

SearchSuccessSearchTargetingValuePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchTargetingValueUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_targeting_value"]
    kind: Literal["targeting_value"]
    unavailable: str
    message: str

SearchSuccessSearchWholesaleProductPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchWholesaleProductPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchWholesaleProductPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchWholesaleProductPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchWholesaleProductPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchWholesaleProductPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchWholesaleProductPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchWholesaleProductPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchWholesaleProductPageOutputResultsItemCreativeFit]

SearchSuccessSearchWholesaleProductPageOutputResults: TypeAlias = "list[SearchSuccessSearchWholesaleProductPageOutputResultsItem]"

SearchSuccessSearchWholesaleProductPageOutputReturned: TypeAlias = float

SearchSuccessSearchWholesaleProductPageOutputTotal: TypeAlias = float

SearchSuccessSearchWholesaleProductPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchWholesaleProductPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchWholesaleProductPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchWholesaleProductPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchWholesaleProductPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchWholesaleProductPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchWholesaleProductPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchWholesaleProductPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchWholesaleProductPageOutputNextCursor]
    results: SearchSuccessSearchWholesaleProductPageOutputResults
    outcome: Literal["page_wholesale_product"]
    kind: Literal["wholesale_product"]

SearchSuccessSearchWholesaleProductPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchWholesaleProductUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_wholesale_product"]
    kind: Literal["wholesale_product"]
    unavailable: str
    message: str

SearchSuccessSearchWorkItemPageOutputHasMore: TypeAlias = bool

SearchSuccessSearchWorkItemPageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchWorkItemPageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchWorkItemPageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchWorkItemPageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchWorkItemPageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchWorkItemPageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchWorkItemPageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchWorkItemPageOutputResultsItemCreativeFit]

SearchSuccessSearchWorkItemPageOutputResults: TypeAlias = "list[SearchSuccessSearchWorkItemPageOutputResultsItem]"

SearchSuccessSearchWorkItemPageOutputReturned: TypeAlias = float

SearchSuccessSearchWorkItemPageOutputTotal: TypeAlias = float

SearchSuccessSearchWorkItemPageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchWorkItemPageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchWorkItemPageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchWorkItemPageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchWorkItemPageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchWorkItemPageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchWorkItemPageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchWorkItemPageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchWorkItemPageOutputNextCursor]
    results: SearchSuccessSearchWorkItemPageOutputResults
    outcome: Literal["page_work_item"]
    kind: Literal["work_item"]

SearchSuccessSearchWorkItemPageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchWorkItemUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_work_item"]
    kind: Literal["work_item"]
    unavailable: str
    message: str

SearchSuccessSearchWorkspaceFilePageOutputHasMore: TypeAlias = bool

SearchSuccessSearchWorkspaceFilePageOutputNextCursor: TypeAlias = str

class SearchSuccessSearchWorkspaceFilePageOutputResultsItemCreativeFit(TypedDict):
    fits: bool
    reasons: list[str]
    requirements: list[str]
    formatName: NotRequired[str]

class SearchSuccessSearchWorkspaceFilePageOutputResultsItemLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SearchSuccessSearchWorkspaceFilePageOutputResultsItemTransformValue(TypedDict):
    name: str
    updatedAt: str

class SearchSuccessSearchWorkspaceFilePageOutputResultsItem(TypedDict):
    advertiserId: NotRequired[str]
    name: NotRequired[str | None]
    sandbox: NotRequired[bool]
    sourceType: NotRequired[Literal["inline", "url", "file"] | None]
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    lastChangeSummary: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputResultsItemLastChangeSummaryValue | None]
    '\n    Items in the latest version against the one before it.\n    '
    transform: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputResultsItemTransformValue | None]
    '\n    The active transform, if any.\n    '
    refreshProblem: NotRequired[SearchSuccessCatalogRefreshProblem | None]
    '\n    What stops the refresh; null if nothing does.\n    '
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]
    creativeFit: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputResultsItemCreativeFit]

SearchSuccessSearchWorkspaceFilePageOutputResults: TypeAlias = "list[SearchSuccessSearchWorkspaceFilePageOutputResultsItem]"

SearchSuccessSearchWorkspaceFilePageOutputReturned: TypeAlias = float

SearchSuccessSearchWorkspaceFilePageOutputTotal: TypeAlias = float

SearchSuccessSearchWorkspaceFilePageOutputTotalLowerBound: TypeAlias = float

SearchSuccessSearchWorkspaceFilePageOutputTruncated: TypeAlias = bool

class SearchSuccessSearchWorkspaceFilePageOutput(TypedDict):
    total: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputTotal]
    totalLowerBound: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputTotalLowerBound]
    returned: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputReturned]
    hasMore: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputHasMore]
    truncated: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputTruncated]
    nextCursor: NotRequired[SearchSuccessSearchWorkspaceFilePageOutputNextCursor]
    results: SearchSuccessSearchWorkspaceFilePageOutputResults
    outcome: Literal["page_workspace_file"]
    kind: Literal["workspace_file"]

SearchSuccessSearchWorkspaceFilePageOutputValue: TypeAlias = JsonValue

class SearchSuccessSearchWorkspaceFileUnavailableOutput(TypedDict):
    outcome: Literal["unavailable_workspace_file"]
    kind: Literal["workspace_file"]
    unavailable: str
    message: str

class SearchResultObjectsKindMixed(TypedDict):
    outcome: Literal["mixed"]
    kind: Literal["mixed"]
    sections: list[SearchSuccessSearchAccountPageOutput | SearchSuccessSearchMemberPageOutput | SearchSuccessSearchAgentPageOutput | SearchSuccessSearchSkillPageOutput | SearchSuccessSearchInventorySourcePageOutput | SearchSuccessSearchMaterialPageOutput | SearchSuccessSearchCoveragePageOutput | SearchSuccessSearchWholesaleProductPageOutput | SearchSuccessSearchPlaybookVersionPageOutput | SearchSuccessSearchBusinessRulesVersionPageOutput | SearchSuccessSearchHouseDiscountPageOutput | SearchSuccessSearchConnectionPageOutput | SearchSuccessSearchAccountRelationshipPageOutput | SearchSuccessSearchSourceAccountPageOutput | SearchSuccessSearchSellerPageOutput | SearchSuccessSearchAdvertiserPageOutput | SearchSuccessSearchAdvertiserGrantPageOutput | SearchSuccessSearchBrandPageOutput | SearchSuccessSearchBrandSourcePageOutput | SearchSuccessSearchSignalPageOutput | SearchSuccessSearchAdServerTargetingPageOutput | SearchSuccessSearchInventorySourceItemPageOutput | SearchSuccessSearchAdServerAdvertiserPageOutput | SearchSuccessSearchWorkItemPageOutput | SearchSuccessSearchCampaignPageOutput | SearchSuccessSearchCatalogPageOutput | SearchSuccessSearchEventSourcePageOutput | SearchSuccessSearchPropertyListPageOutput | SearchSuccessSearchCollectionListPageOutput | SearchSuccessSearchCreativePageOutput | SearchSuccessSearchCreativeFormatPageOutput | SearchSuccessSearchCreativeAssetPageOutput | SearchSuccessSearchCreativeEnginePageOutput | SearchSuccessSearchCreativeSessionPageOutput | SearchSuccessSearchCreativeCollectionPageOutput | SearchSuccessSearchMediaBuyPageOutput | SearchSuccessSearchProposalPageOutput | SearchSuccessSearchRfpPageOutput | SearchSuccessSearchRfpTurnPageOutput | SearchSuccessSearchIntelligenceRunPageOutput | SearchSuccessSearchLibraryRequestPageOutput | SearchSuccessSearchDecisionPageOutput | SearchSuccessSearchApprovalPageOutput | SearchSuccessSearchAskPageOutput | SearchSuccessSearchNotificationPageOutput | SearchSuccessSearchReleaseUpdatePageOutput | SearchSuccessSearchConversationPageOutput | SearchSuccessSearchBuyerAgentPageOutput | SearchSuccessSearchDimensionPageOutput | SearchSuccessSearchBuyerRfpPageOutput | SearchSuccessSearchAgentRecordPageOutput | SearchSuccessSearchSessionEventPageOutput | SearchSuccessSearchWorkspaceFilePageOutput | SearchSuccessSearchPrimeFunctionPageOutput | SearchSuccessSearchIntegrationPageOutput | SearchSuccessSearchTargetingValuePageOutput | SearchSuccessSearchMissionPageOutput | SearchSuccessSearchAuditEventPageOutput | SearchSuccessSearchSessionPageOutput | SearchSuccessSearchAccountUnavailableOutput | SearchSuccessSearchMemberUnavailableOutput | SearchSuccessSearchAgentUnavailableOutput | SearchSuccessSearchSkillUnavailableOutput | SearchSuccessSearchInventorySourceUnavailableOutput | SearchSuccessSearchMaterialUnavailableOutput | SearchSuccessSearchCoverageUnavailableOutput | SearchSuccessSearchWholesaleProductUnavailableOutput | SearchSuccessSearchPlaybookVersionUnavailableOutput | SearchSuccessSearchBusinessRulesVersionUnavailableOutput | SearchSuccessSearchHouseDiscountUnavailableOutput | SearchSuccessSearchConnectionUnavailableOutput | SearchSuccessSearchAccountRelationshipUnavailableOutput | SearchSuccessSearchSourceAccountUnavailableOutput | SearchSuccessSearchSellerUnavailableOutput | SearchSuccessSearchAdvertiserUnavailableOutput | SearchSuccessSearchAdvertiserGrantUnavailableOutput | SearchSuccessSearchBrandUnavailableOutput | SearchSuccessSearchBrandSourceUnavailableOutput | SearchSuccessSearchSignalUnavailableOutput | SearchSuccessSearchAdServerTargetingUnavailableOutput | SearchSuccessSearchInventorySourceItemUnavailableOutput | SearchSuccessSearchAdServerAdvertiserUnavailableOutput | SearchSuccessSearchWorkItemUnavailableOutput | SearchSuccessSearchCampaignUnavailableOutput | SearchSuccessSearchCatalogUnavailableOutput | SearchSuccessSearchEventSourceUnavailableOutput | SearchSuccessSearchPropertyListUnavailableOutput | SearchSuccessSearchCollectionListUnavailableOutput | SearchSuccessSearchCreativeUnavailableOutput | SearchSuccessSearchCreativeFormatUnavailableOutput | SearchSuccessSearchCreativeAssetUnavailableOutput | SearchSuccessSearchCreativeEngineUnavailableOutput | SearchSuccessSearchCreativeSessionUnavailableOutput | SearchSuccessSearchCreativeCollectionUnavailableOutput | SearchSuccessSearchMediaBuyUnavailableOutput | SearchSuccessSearchProposalUnavailableOutput | SearchSuccessSearchRfpUnavailableOutput | SearchSuccessSearchRfpTurnUnavailableOutput | SearchSuccessSearchIntelligenceRunUnavailableOutput | SearchSuccessSearchLibraryRequestUnavailableOutput | SearchSuccessSearchDecisionUnavailableOutput | SearchSuccessSearchApprovalUnavailableOutput | SearchSuccessSearchAskUnavailableOutput | SearchSuccessSearchNotificationUnavailableOutput | SearchSuccessSearchReleaseUpdateUnavailableOutput | SearchSuccessSearchConversationUnavailableOutput | SearchSuccessSearchBuyerAgentUnavailableOutput | SearchSuccessSearchDimensionUnavailableOutput | SearchSuccessSearchBuyerRfpUnavailableOutput | SearchSuccessSearchAgentRecordUnavailableOutput | SearchSuccessSearchSessionEventUnavailableOutput | SearchSuccessSearchWorkspaceFileUnavailableOutput | SearchSuccessSearchPrimeFunctionUnavailableOutput | SearchSuccessSearchIntegrationUnavailableOutput | SearchSuccessSearchTargetingValueUnavailableOutput | SearchSuccessSearchMissionUnavailableOutput | SearchSuccessSearchAuditEventUnavailableOutput | SearchSuccessSearchSessionUnavailableOutput]

class SearchSuccessV3CampaignListBudget(TypedDict):
    total: float
    currency: str
    dailyCap: NotRequired[float]
    pacing: NotRequired[Literal["even", "asap", "front_loaded"]]

class SearchSuccessV3CampaignListChannelGroupInventory(TypedDict):
    channels: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]]]
    '\n    AdCP media channels to include.\n    '
    property_types: NotRequired[list[Literal["website", "mobile_app", "ctv_app", "desktop_app", "dooh", "podcast", "radio", "linear_tv", "streaming_audio", "ai_assistant"]]]
    '\n    AdCP property types to include.\n    '
    device_type: NotRequired[list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]]
    '\n    AdCP device types to include.\n    '
    format_kinds: NotRequired[list[Literal["image", "html5", "display_tag", "image_carousel", "video_hosted", "video_vast", "audio_hosted", "audio_vast", "audio_daast", "sponsored_placement", "native_in_feed", "responsive_creative", "agent_placement", "seller_rendered_stateful_display", "coordinated_placements", "custom"]]]
    '\n    AdCP format kinds to include.\n    '

class SearchSuccessV3CampaignListChannelGroupSourceKindCustom(TypedDict):
    kind: Literal["custom"]

class SearchSuccessV3CampaignListChannelGroupSourceKindPreset(TypedDict):
    kind: Literal["preset"]
    presetId: Literal["display", "olv", "mobile_web_display", "mobile_web_olv", "ctv"]
    '\n    Versioned channel group preset to expand into AdCP inventory dimensions.\n    '
    presetVersion: int

class SearchSuccessV3CampaignListChannelGroup(TypedDict):
    channelGroupId: str
    name: str
    source: SearchSuccessV3CampaignListChannelGroupSourceKindPreset | SearchSuccessV3CampaignListChannelGroupSourceKindCustom
    inventory: SearchSuccessV3CampaignListChannelGroupInventory

class SearchSuccessV3CampaignListItemAdvertiser(TypedDict):
    advertiserId: str | None
    name: str

class SearchSuccessV3CampaignListItemCampaignAutonomyInventorySelection(TypedDict):
    mode: Literal["manual", "propose", "automatic"]
    source: Literal["inherited", "overridden"]

class SearchSuccessV3CampaignListItemCampaignAutonomyRebriefing(TypedDict):
    mode: Literal["manual", "propose", "automatic"]
    source: Literal["inherited", "overridden"]

class SearchSuccessV3CampaignListItemCampaignAutonomy(TypedDict):
    inventorySelection: SearchSuccessV3CampaignListItemCampaignAutonomyInventorySelection
    rebriefing: SearchSuccessV3CampaignListItemCampaignAutonomyRebriefing

class SearchSuccessV3CampaignListItemCampaignSource(TypedDict):
    kind: Literal["interchange", "connected_account", "adcp"]
    sellerId: NotRequired[str]
    freshness: NotRequired[Literal["live", "stale", "error"]]
    lastSyncedAt: NotRequired[str]

class SearchSuccessV3CampaignListItemCampaign(TypedDict):
    campaignId: str
    name: str
    handling: Literal["tracking", "managing"]
    phase: Literal["draft", "active", "ending", "completed", "canceled"]
    isPaused: bool
    isArchived: bool
    autonomy: NotRequired[SearchSuccessV3CampaignListItemCampaignAutonomy]
    source: NotRequired[SearchSuccessV3CampaignListItemCampaignSource]
    createdAt: str
    updatedAt: str
    labels: NotRequired[list[SearchSuccessLabelEntry]]
    budget: NotRequired[SearchSuccessV3CampaignListBudget]
    channelGroups: NotRequired[list[SearchSuccessV3CampaignListChannelGroup]]

class SearchSuccessV3CampaignListItemFinancialsBudgetPending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemFinancialsBudgetUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemFinancialsBudgetValue(TypedDict):
    total: float
    currency: str

class SearchSuccessV3CampaignListItemFinancialsBudgetStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemFinancialsBudgetValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemFinancialsBudgetStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemFinancialsBudgetValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItemFinancialsDailyBudgetPending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemFinancialsDailyBudgetUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemFinancialsDailyBudgetValue(TypedDict):
    total: float
    currency: str

class SearchSuccessV3CampaignListItemFinancialsDailyBudgetStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemFinancialsDailyBudgetValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemFinancialsDailyBudgetStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemFinancialsDailyBudgetValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItemFinancialsPacingPending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemFinancialsPacingUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemFinancialsPacingValue(TypedDict):
    percent: float
    verdict: Literal["behind", "on_track", "ahead"]

class SearchSuccessV3CampaignListItemFinancialsPacingStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemFinancialsPacingValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemFinancialsPacingStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemFinancialsPacingValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItemFinancialsSpendPending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemFinancialsSpendTodayPending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemFinancialsSpendTodayUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemFinancialsSpendTodayValue(TypedDict):
    total: float
    currency: str

class SearchSuccessV3CampaignListItemFinancialsSpendTodayStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemFinancialsSpendTodayValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemFinancialsSpendTodayStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemFinancialsSpendTodayValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItemFinancialsSpendUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemFinancialsSpendValue(TypedDict):
    total: float
    currency: str

class SearchSuccessV3CampaignListItemFinancialsSpendStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemFinancialsSpendValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemFinancialsSpendStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemFinancialsSpendValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItemFinancials(TypedDict):
    budget: SearchSuccessV3CampaignListItemFinancialsBudgetStateAvailable | SearchSuccessV3CampaignListItemFinancialsBudgetPending | SearchSuccessV3CampaignListItemFinancialsBudgetUnavailable | SearchSuccessV3CampaignListItemFinancialsBudgetStateStale
    spend: SearchSuccessV3CampaignListItemFinancialsSpendStateAvailable | SearchSuccessV3CampaignListItemFinancialsSpendPending | SearchSuccessV3CampaignListItemFinancialsSpendUnavailable | SearchSuccessV3CampaignListItemFinancialsSpendStateStale
    pacing: SearchSuccessV3CampaignListItemFinancialsPacingStateAvailable | SearchSuccessV3CampaignListItemFinancialsPacingPending | SearchSuccessV3CampaignListItemFinancialsPacingUnavailable | SearchSuccessV3CampaignListItemFinancialsPacingStateStale
    dailyBudget: NotRequired[SearchSuccessV3CampaignListItemFinancialsDailyBudgetStateAvailable | SearchSuccessV3CampaignListItemFinancialsDailyBudgetPending | SearchSuccessV3CampaignListItemFinancialsDailyBudgetUnavailable | SearchSuccessV3CampaignListItemFinancialsDailyBudgetStateStale]
    spendToday: NotRequired[SearchSuccessV3CampaignListItemFinancialsSpendTodayStateAvailable | SearchSuccessV3CampaignListItemFinancialsSpendTodayPending | SearchSuccessV3CampaignListItemFinancialsSpendTodayUnavailable | SearchSuccessV3CampaignListItemFinancialsSpendTodayStateStale]

class SearchSuccessV3CampaignListItemFlight(TypedDict):
    startAt: str
    endAt: str
    progress: NotRequired[float]

class SearchSuccessV3CampaignListItemNextAction(TypedDict):
    action: str
    label: str
    params: NotRequired[dict[str, JsonValue]]

class SearchSuccessV3CampaignListItemOutcomePending(TypedDict):
    state: Literal["pending"]
    reason: str
    retryAfterMs: NotRequired[float]

class SearchSuccessV3CampaignListItemOutcomeUnavailable(TypedDict):
    state: Literal["unavailable"]
    reason: str

class SearchSuccessV3CampaignListItemOutcomeValue(TypedDict):
    label: str
    actual: float
    target: NotRequired[float]
    unit: str
    verdict: Literal["working", "off_goal", "neutral"]

class SearchSuccessV3CampaignListItemOutcomeStateAvailable(TypedDict):
    state: Literal["available"]
    value: SearchSuccessV3CampaignListItemOutcomeValue
    asOf: NotRequired[str]
    source: str

class SearchSuccessV3CampaignListItemOutcomeStateStale(TypedDict):
    state: Literal["stale"]
    value: SearchSuccessV3CampaignListItemOutcomeValue
    asOf: str
    source: str
    reason: str

class SearchSuccessV3CampaignListItem(TypedDict):
    campaign: SearchSuccessV3CampaignListItemCampaign
    advertiser: SearchSuccessV3CampaignListItemAdvertiser
    flight: NotRequired[SearchSuccessV3CampaignListItemFlight]
    market: NotRequired[str]
    financials: SearchSuccessV3CampaignListItemFinancials
    outcome: SearchSuccessV3CampaignListItemOutcomeStateAvailable | SearchSuccessV3CampaignListItemOutcomePending | SearchSuccessV3CampaignListItemOutcomeUnavailable | SearchSuccessV3CampaignListItemOutcomeStateStale
    attention: list[Literal["blocked", "off_goal", "drifted", "stale"]]
    attentionNote: NotRequired[str]
    nextAction: NotRequired[SearchSuccessV3CampaignListItemNextAction]
    pulse: NotRequired[SearchSuccessCampaignPulseSummary]
    progressSummary: NotRequired[SearchSuccessCampaignGoalProgressSummary]

class SearchSuccessV3CampaignPhaseCounts(TypedDict):
    draft: int
    active: int
    completed: int
    canceled: int

class SearchSuccessV3CampaignListResponse(TypedDict):
    kind: Literal["campaign"]
    total: int
    returned: int
    truncated: bool
    hasMore: bool
    nextCursor: NotRequired[str]
    ownSupplyScope: NotRequired[bool]
    defaultStatusScope: bool
    phaseCounts: NotRequired[SearchSuccessV3CampaignPhaseCounts]
    droppedFilters: NotRequired[list[str]]
    results: list[SearchSuccessV3CampaignListItem]

class SearchResult(TypedDict):
    sources: list[Literal["objects", "docs", "specs"]]
    objects: NotRequired[SearchSuccessV3CampaignListResponse | SearchSuccessSearchAccountPageOutput | SearchSuccessSearchMemberPageOutput | SearchSuccessSearchAgentPageOutput | SearchSuccessSearchSkillPageOutput | SearchSuccessSearchInventorySourcePageOutput | SearchSuccessSearchMaterialPageOutput | SearchSuccessSearchCoveragePageOutput | SearchSuccessSearchWholesaleProductPageOutput | SearchSuccessSearchPlaybookVersionPageOutput | SearchSuccessSearchBusinessRulesVersionPageOutput | SearchSuccessSearchHouseDiscountPageOutput | SearchSuccessSearchConnectionPageOutput | SearchSuccessSearchAccountRelationshipPageOutput | SearchSuccessSearchSourceAccountPageOutput | SearchSuccessSearchSellerPageOutput | SearchSuccessSearchAdvertiserPageOutput | SearchSuccessSearchAdvertiserGrantPageOutput | SearchSuccessSearchBrandPageOutput | SearchSuccessSearchBrandSourcePageOutput | SearchSuccessSearchSignalPageOutput | SearchSuccessSearchAdServerTargetingPageOutput | SearchSuccessSearchInventorySourceItemPageOutput | SearchSuccessSearchAdServerAdvertiserPageOutput | SearchSuccessSearchWorkItemPageOutput | SearchSuccessSearchCampaignPageOutput | SearchSuccessSearchCatalogPageOutput | SearchSuccessSearchEventSourcePageOutput | SearchSuccessSearchPropertyListPageOutput | SearchSuccessSearchCollectionListPageOutput | SearchSuccessSearchCreativePageOutput | SearchSuccessSearchCreativeFormatPageOutput | SearchSuccessSearchCreativeAssetPageOutput | SearchSuccessSearchCreativeEnginePageOutput | SearchSuccessSearchCreativeSessionPageOutput | SearchSuccessSearchCreativeCollectionPageOutput | SearchSuccessSearchMediaBuyPageOutput | SearchSuccessSearchProposalPageOutput | SearchSuccessSearchRfpPageOutput | SearchSuccessSearchRfpTurnPageOutput | SearchSuccessSearchIntelligenceRunPageOutput | SearchSuccessSearchLibraryRequestPageOutput | SearchSuccessSearchDecisionPageOutput | SearchSuccessSearchApprovalPageOutput | SearchSuccessSearchAskPageOutput | SearchSuccessSearchNotificationPageOutput | SearchSuccessSearchReleaseUpdatePageOutput | SearchSuccessSearchConversationPageOutput | SearchSuccessSearchBuyerAgentPageOutput | SearchSuccessSearchDimensionPageOutput | SearchSuccessSearchBuyerRfpPageOutput | SearchSuccessSearchAgentRecordPageOutput | SearchSuccessSearchSessionEventPageOutput | SearchSuccessSearchWorkspaceFilePageOutput | SearchSuccessSearchPrimeFunctionPageOutput | SearchSuccessSearchIntegrationPageOutput | SearchSuccessSearchTargetingValuePageOutput | SearchSuccessSearchMissionPageOutput | SearchSuccessSearchAuditEventPageOutput | SearchSuccessSearchSessionPageOutput | SearchResultObjectsWithGroupByAndGroupsAndTotal | SearchResultObjectsKindMaterial | SearchResultObjectsKindMixed]
    objectsUnavailable: NotRequired[str]
    knowledge: NotRequired[list[JsonValue]]
    knowledgeRelevance: NotRequired[JsonValue]
    knowledgeDocuments: NotRequired[list[JsonValue]]
    knowledgeUnavailable: NotRequired[str]
    knowledgeDocumentNotFound: NotRequired[str]
    knowledgeNextAction: NotRequired[JsonValue]
    knowledgeNoMatch: NotRequired[JsonValue]

class StartCertificationRunInput(TypedDict):
    sourceId: NotRequired[str]
    '\n    The source to certify through, by either id a read returns: its sourceId or its numeric id. Required for a seller. An agent owner may leave it out when the agent has exactly one bound source.\n    '
    agentId: NotRequired[str]
    '\n    The agent to certify, for an owner. Without sourceId it must have exactly one bound source.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class StartCertificationRunResultRun(TypedDict):
    id: str
    startedAt: str
    familyCount: int

class StartCertificationRunResult(TypedDict):
    sourceId: str
    run: StartCertificationRunResultRun
    nextRunAllowedAt: str

class TestCreativeMacrosInput(TypedDict):
    requiredMacros: NotRequired[list[Literal["MEDIA_BUY_ID", "PACKAGE_ID", "CREATIVE_ID", "CACHEBUSTER", "TIMESTAMP", "CLICK_URL", "GDPR", "GDPR_CONSENT", "ADDTL_CONSENT", "US_PRIVACY", "GPP_STRING", "GPP_SID", "IP_ADDRESS", "LIMIT_AD_TRACKING", "DEVICE_TYPE", "OS", "OS_VERSION", "DEVICE_MAKE", "DEVICE_MODEL", "USER_AGENT", "APP_BUNDLE", "APP_NAME", "COUNTRY", "REGION", "CITY", "ZIP", "DMA", "LAT", "LONG", "DEVICE_ID", "DEVICE_ID_TYPE", "DOMAIN", "PAGE_URL", "REFERRER", "KEYWORDS", "PLACEMENT_ID", "FOLD_POSITION", "AD_WIDTH", "AD_HEIGHT", "VIDEO_ID", "VIDEO_TITLE", "VIDEO_DURATION", "VIDEO_CATEGORY", "CONTENT_GENRE", "CONTENT_RATING", "PLAYER_WIDTH", "PLAYER_HEIGHT", "POD_POSITION", "POD_SIZE", "AD_BREAK_ID", "STATION_ID", "COLLECTION_NAME", "INSTALLMENT_ID", "AUDIO_DURATION", "TMPX", "IMPRESSION_ID", "AXEM", "CATALOG_ID", "SKU", "GTIN", "OFFERING_ID", "JOB_ID", "HOTEL_ID", "FLIGHT_ID", "VEHICLE_ID", "LISTING_ID", "STORE_ID", "PROGRAM_ID", "DESTINATION_ID", "CREATIVE_VARIANT_ID", "APP_ITEM_ID", "ITEM_NAME", "ITEM_DESCRIPTION", "ITEM_TAGLINE", "ITEM_PRICE", "ITEM_PRICE_CURRENCY"]]]
    '\n    Required macros must occur and have values. Absence fails; defaults to all canonical macros present.\n    '
    rawInput: str
    '\n    Exact tracker URL to test. It is preserved separately from compiled output.\n    '
    sourceDialect: NotRequired[Literal["adcp", "iab_vast", "vendor"]]
    '\n    AdCP macro dialect of the tracker\'s tokens: adcp, iab_vast or vendor. Omit to detect it from the URL\'s origin; never guess ambiguous vendor tokens.\n    '
    sourceDialectNamespace: NotRequired[str]
    '\n    URI of the macro reference that defines a vendor dialect. Required for vendor; optional for iab_vast.\n    '
    sourceDialectRevision: NotRequired[str]
    '\n    Revision of that reference. Required for a vendor namespace Apostra has no mapping for.\n    '
    targetDialect: Literal["adcp", "gam"]
    '\n    Recipient syntax to inspect. GAM emits native ad-server macros; AdCP retains universal macros.\n    '
    scenario: Literal["device_id_present", "device_id_unavailable", "gdpr_applies_with_consent", "gdpr_does_not_apply", "missing_required_value"]
    '\n    Deterministic privacy/runtime scenario. Values are synthetic unless explicit overrides are supplied.\n    '
    scenarioKey: NotRequired[str]
    '\n    Stable synthetic run key. Change it to test a different deterministic cachebuster.\n    '
    gvlVendorId: NotRequired[int]
    '\n    Syntax-only IAB GVL vendor ID for GAM consent. Never treated as verified or inferred from the URL.\n    '
    macro_values: NotRequired[dict[str, str]]
    '\n    Optional explicit synthetic values keyed by AdCP universal macro name without braces, such as DEVICE_ID. Their output source is labeled provided, not synthetic.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

TestCreativeMacrosInputValuesItem: TypeAlias = TestCreativeMacrosInput

class TestCreativeMacrosResultBindingsItem(TypedDict):
    macro: Literal["MEDIA_BUY_ID", "PACKAGE_ID", "CREATIVE_ID", "CACHEBUSTER", "TIMESTAMP", "CLICK_URL", "GDPR", "GDPR_CONSENT", "ADDTL_CONSENT", "US_PRIVACY", "GPP_STRING", "GPP_SID", "IP_ADDRESS", "LIMIT_AD_TRACKING", "DEVICE_TYPE", "OS", "OS_VERSION", "DEVICE_MAKE", "DEVICE_MODEL", "USER_AGENT", "APP_BUNDLE", "APP_NAME", "COUNTRY", "REGION", "CITY", "ZIP", "DMA", "LAT", "LONG", "DEVICE_ID", "DEVICE_ID_TYPE", "DOMAIN", "PAGE_URL", "REFERRER", "KEYWORDS", "PLACEMENT_ID", "FOLD_POSITION", "AD_WIDTH", "AD_HEIGHT", "VIDEO_ID", "VIDEO_TITLE", "VIDEO_DURATION", "VIDEO_CATEGORY", "CONTENT_GENRE", "CONTENT_RATING", "PLAYER_WIDTH", "PLAYER_HEIGHT", "POD_POSITION", "POD_SIZE", "AD_BREAK_ID", "STATION_ID", "COLLECTION_NAME", "INSTALLMENT_ID", "AUDIO_DURATION", "TMPX", "IMPRESSION_ID", "AXEM", "CATALOG_ID", "SKU", "GTIN", "OFFERING_ID", "JOB_ID", "HOTEL_ID", "FLIGHT_ID", "VEHICLE_ID", "LISTING_ID", "STORE_ID", "PROGRAM_ID", "DESTINATION_ID", "CREATIVE_VARIANT_ID", "APP_ITEM_ID", "ITEM_NAME", "ITEM_DESCRIPTION", "ITEM_TAGLINE", "ITEM_PRICE", "ITEM_PRICE_CURRENCY"]
    '\n    AdCP universal macro name.\n    '
    value: NotRequired[str]
    source: Literal["synthetic", "provided", "privacy_suppressed", "missing"]

class TestCreativeMacrosResultDiagnosticsItem(TypedDict):
    stage: Literal["source", "target", "substitution"]
    code: str
    severity: Literal["info", "warning", "error"]
    message: str
    macro: NotRequired[str]
    parameter: NotRequired[str]

class TestCreativeMacrosResultMappingsItem(TypedDict):
    token: str
    dialect: Literal["adcp", "iab_vast", "iab_daast", "vendor", "unknown"]
    dialect_namespace: NotRequired[str]
    dialect_revision: NotRequired[str]
    dialect_semantic: NotRequired[str]
    mapping_status: Literal["verified_universal", "dialect_defined", "unresolved"]
    universal_semantic: NotRequired[str]
    '\n    AdCP universal macro name without braces. Present exactly when mapping_status is verified_universal.\n    '
    start: int
    end: int
    registryVersion: NotRequired[str]

class TestCreativeMacrosResultProjection(TypedDict):
    maxBytes: int
    truncated: bool
    stageTemplatePreviewsTruncated: int
    bindingValuePreviewsTruncated: int
    omittedBindingValues: int
    omittedBindings: int
    omittedMappings: int
    omittedDiagnostics: int
    detailReduced: bool

class TestCreativeMacrosResultStagesCanonical(TypedDict):
    template: str
    compilerVersion: str
    publishable: bool

class TestCreativeMacrosResultStagesRaw(TypedDict):
    template: str

class TestCreativeMacrosResultStagesSubstituted(TypedDict):
    template: str
    droppedParameters: list[str]
    unresolvedMacros: list[str]

class TestCreativeMacrosResultStagesTarget(TypedDict):
    template: str
    droppedParameters: list[str]
    unmappedMacros: list[str]
    droppedConsentMacros: list[str]

class TestCreativeMacrosResultStages(TypedDict):
    raw: TestCreativeMacrosResultStagesRaw
    canonical: TestCreativeMacrosResultStagesCanonical
    target: TestCreativeMacrosResultStagesTarget
    substituted: TestCreativeMacrosResultStagesSubstituted

class TestCreativeMacrosResult(TypedDict):
    testerVersion: str
    passed: bool
    readyForPreview: bool
    syntheticDataOnly: bool
    scenario: Literal["device_id_present", "device_id_unavailable", "gdpr_applies_with_consent", "gdpr_does_not_apply", "missing_required_value"]
    scenarioKey: str
    sourceDialect: NotRequired[Literal["adcp", "iab_vast", "vendor"]]
    sourceDialectNamespace: NotRequired[str]
    sourceDialectRevision: NotRequired[str]
    targetDialect: Literal["adcp", "gam"]
    stages: TestCreativeMacrosResultStages
    mappings: list[TestCreativeMacrosResultMappingsItem]
    bindings: list[TestCreativeMacrosResultBindingsItem]
    diagnostics: list[TestCreativeMacrosResultDiagnosticsItem]
    projection: TestCreativeMacrosResultProjection

UploadCreativeAssetRequestAdvertiserId: TypeAlias = str

UploadCreativeAssetRequestCampaignCompositionAdvertiserId: TypeAlias = str

class UploadCreativeAssetInputCampaignComposition(TypedDict):
    campaign_id: str
    '\n    Campaign receiving the uploaded creative.\n    '
    advertiser_id: NotRequired[UploadCreativeAssetRequestCampaignCompositionAdvertiserId]
    '\n    Optional campaign advertiser; when supplied, it must match advertiserId.\n    '
    campaign_name: NotRequired[str]
    '\n    Optional campaign name for the upload experience.\n    '
    creative_name: NotRequired[str]
    '\n    Optional creative name for the upload experience.\n    '

class UploadCreativeAssetInput(TypedDict):
    advertiserId: UploadCreativeAssetRequestAdvertiserId
    campaign_composition: NotRequired[UploadCreativeAssetInputCampaignComposition]
    '\n    Optional campaign context for composing the uploaded creative.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

UploadCreativeAssetSuccessAdvertiserId: TypeAlias = str

UploadCreativeAssetSuccessCampaignCompositionAdvertiserId: TypeAlias = str

class UploadCreativeAssetResultCampaignComposition(TypedDict):
    campaign_id: str
    '\n    Campaign receiving the uploaded creative.\n    '
    advertiser_id: NotRequired[UploadCreativeAssetSuccessCampaignCompositionAdvertiserId]
    '\n    Optional campaign advertiser; when supplied, it must match advertiserId.\n    '
    campaign_name: NotRequired[str]
    '\n    Optional campaign name for the upload experience.\n    '
    creative_name: NotRequired[str]
    '\n    Optional creative name for the upload experience.\n    '
    required_authored_fields: list[Literal["headline", "primary_text", "cta", "brand_name"]]
    '\n    Deprecated: read format slots with search kind creative_format, filter.campaignId. Copy all campaign image formats require.\n    '

class UploadCreativeAssetResult(TypedDict):
    advertiserId: UploadCreativeAssetSuccessAdvertiserId
    advertiserName: NotRequired[str]
    accepted_content_types: list[Literal["image/jpeg", "image/png", "video/mp4", "application/xml", "application/zip", "application/json", "text/csv", "audio/wav", "audio/x-wav", "audio/wave", "audio/mpeg", "audio/mp3"]]
    max_size_bytes: int
    '\n    Largest byte limit among the accepted content types.\n    '
    max_size_bytes_by_content_type: dict[str, int]
    '\n    Exact byte limits keyed by accepted_content_types.\n    '
    fallback_url: str
    campaign_composition: NotRequired[UploadCreativeAssetResultCampaignComposition]

class V3ToolErrorResponse(TypedDict):
    data: None
    error: AdcpError

ConfirmPaymentAuthorityError: TypeAlias = "V3ToolErrorResponse"

DeclineProposalsError: TypeAlias = "V3ToolErrorResponse"

DownloadV3PublicDocumentRevisionError: TypeAlias = "DownloadV3PublicDocumentRevisionErrorWithDataError | V3ToolErrorResponse"

GenerateVariantsError: TypeAlias = "V3ToolErrorResponse"

GetDeliveryError: TypeAlias = "V3ToolErrorResponse"

GetError: TypeAlias = "V3ToolErrorResponse"

GetRfpPerformanceError: TypeAlias = "V3ToolErrorResponse"

GetSellerReportingReceiptsError: TypeAlias = "V3ToolErrorResponse"

GetStatusError: TypeAlias = "V3ToolErrorResponse"

GetV3PublicDocumentRevisionSectionsError: TypeAlias = "GetV3PublicDocumentRevisionSectionsErrorWithDataError | V3ToolErrorResponse"

GetV3PublicMutationReceiptError: TypeAlias = "V3ToolErrorResponse"

LogEventError: TypeAlias = "V3ToolErrorResponse"

OpenAdvertisersPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentActivityPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentSourcesPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentTestAndCertifyPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentWebhooksPageError: TypeAlias = "V3ToolErrorResponse"

OpenAgentsPageError: TypeAlias = "V3ToolErrorResponse"

OpenApprovalsError: TypeAlias = "V3ToolErrorResponse"

OpenBrandStudioError: TypeAlias = "V3ToolErrorResponse"

OpenBuyerAgentsPageError: TypeAlias = "V3ToolErrorResponse"

OpenBuyerRfpPageError: TypeAlias = "V3ToolErrorResponse"

OpenCampaignReceiptError: TypeAlias = "V3ToolErrorResponse"

OpenCampaignsPageError: TypeAlias = "V3ToolErrorResponse"

OpenCanvasPageError: TypeAlias = "V3ToolErrorResponse"

OpenCatalogFilePickerError: TypeAlias = "V3ToolErrorResponse"

OpenCatalogsPageError: TypeAlias = "V3ToolErrorResponse"

OpenCreativeEnginesPageError: TypeAlias = "V3ToolErrorResponse"

OpenCreativeLibraryError: TypeAlias = "V3ToolErrorResponse"

OpenDeveloperHomeError: TypeAlias = "V3ToolErrorResponse"

OpenDomainsPageError: TypeAlias = "V3ToolErrorResponse"

OpenMediaBuysPageError: TypeAlias = "V3ToolErrorResponse"

OpenMediaPartnersPageError: TypeAlias = "V3ToolErrorResponse"

OpenMissionPageError: TypeAlias = "V3ToolErrorResponse"

OpenPageError: TypeAlias = "V3ToolErrorResponse"

OpenPendingApprovalsError: TypeAlias = "V3ToolErrorResponse"

OpenPlanAndBillingError: TypeAlias = "V3ToolErrorResponse"

OpenProjectPageError: TypeAlias = "V3ToolErrorResponse"

OpenProposalPassError: TypeAlias = "V3ToolErrorResponse"

OpenSellerDashboardError: TypeAlias = "V3ToolErrorResponse"

OpenSettingsError: TypeAlias = "V3ToolErrorResponse"

OpenVariantGalleryError: TypeAlias = "V3ToolErrorResponse"

RefineProposalsError: TypeAlias = "V3ToolErrorResponse"

RefreshInventorySourceHealthError: TypeAlias = "V3ToolErrorResponse"

RequestBuyerChildAccountError: TypeAlias = "V3ToolErrorResponse"

RequestPaymentAuthorityError: TypeAlias = "V3ToolErrorResponse"

RequestProposalsError: TypeAlias = "V3ToolErrorResponse"

RequestSellerReportingUpdateError: TypeAlias = "V3ToolErrorResponse"

ReviewBuyerChildAccountError: TypeAlias = "V3ToolErrorResponse"

SaveAccountError: TypeAlias = "V3ToolErrorResponse"

SaveAdvertiserAccessError: TypeAlias = "V3ToolErrorResponse"

SaveAdvertiserError: TypeAlias = "V3ToolErrorResponse"

SaveAdvertiserGrantError: TypeAlias = "V3ToolErrorResponse"

SaveAdvertiserInstructionsError: TypeAlias = "V3ToolErrorResponse"

SaveAgentError: TypeAlias = "V3ToolErrorResponse"

SaveAgentRecordError: TypeAlias = "V3ToolErrorResponse"

SaveAskError: TypeAlias = "V3ToolErrorResponse"

SaveAudienceError: TypeAlias = "V3ToolErrorResponse"

SaveBillingError: TypeAlias = "V3ToolErrorResponse"

SaveBrandError: TypeAlias = "V3ToolErrorResponse"

SaveBrandSourceError: TypeAlias = "V3ToolErrorResponse"

SaveBusinessRulesError: TypeAlias = "V3ToolErrorResponse"

SaveBuyerAgentError: TypeAlias = "V3ToolErrorResponse"

SaveBuyerOperatorError: TypeAlias = "V3ToolErrorResponse"

SaveBuyerRfpError: TypeAlias = "V3ToolErrorResponse"

SaveCampaignError: TypeAlias = "V3ToolErrorResponse"

SaveCatalogError: TypeAlias = "V3ToolErrorResponse"

SaveCollectionListError: TypeAlias = "V3ToolErrorResponse"

SaveCommentError: TypeAlias = "V3ToolErrorResponse"

SaveConnectionError: TypeAlias = "V3ToolErrorResponse"

SaveCoverageError: TypeAlias = "V3ToolErrorResponse"

SaveCreativeAssetError: TypeAlias = "V3ToolErrorResponse"

SaveCreativeCollectionError: TypeAlias = "V3ToolErrorResponse"

SaveCreativeError: TypeAlias = "V3ToolErrorResponse"

SaveCreativeSessionError: TypeAlias = "V3ToolErrorResponse"

SaveDimensionError: TypeAlias = "V3ToolErrorResponse"

SaveDirectedCampaignSubscriptionError: TypeAlias = "V3ToolErrorResponse"

SaveEventSourceError: TypeAlias = "V3ToolErrorResponse"

SaveIntegrationError: TypeAlias = "V3ToolErrorResponse"

SaveInventorySourceError: TypeAlias = "V3ToolErrorResponse"

SaveLessonError: TypeAlias = "V3ToolErrorResponse"

SaveLibraryRequestError: TypeAlias = "V3ToolErrorResponse"

SaveMaterialError: TypeAlias = "V3ToolErrorResponse"

SaveMediaBuyError: TypeAlias = "V3ToolErrorResponse"

SaveMediaKitError: TypeAlias = "V3ToolErrorResponse"

SaveMissionError: TypeAlias = "V3ToolErrorResponse"

SaveNotificationConfigError: TypeAlias = "V3ToolErrorResponse"

SavePlaybookError: TypeAlias = "V3ToolErrorResponse"

SavePrimeFunctionError: TypeAlias = "V3ToolErrorResponse"

SaveProjectError: TypeAlias = "V3ToolErrorResponse"

SavePropertyListError: TypeAlias = "V3ToolErrorResponse"

SaveRfpError: TypeAlias = "V3ToolErrorResponse"

SaveRfpTurnError: TypeAlias = "V3ToolErrorResponse"

SaveSellerError: TypeAlias = "V3ToolErrorResponse"

SaveSessionError: TypeAlias = "V3ToolErrorResponse"

SaveSignalError: TypeAlias = "V3ToolErrorResponse"

SaveWholesaleProductError: TypeAlias = "V3ToolErrorResponse"

SaveWorkItemError: TypeAlias = "V3ToolErrorResponse"

SaveWorkspaceFileError: TypeAlias = "V3ToolErrorResponse"

SearchError: TypeAlias = "V3ToolErrorResponse"

StartCertificationRunError: TypeAlias = "V3ToolErrorResponse"

TestCreativeMacrosError: TypeAlias = "V3ToolErrorResponse"

UploadCreativeAssetError: TypeAlias = "V3ToolErrorResponse"
