# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict
from ._models_03 import (
    JsonValue,
    RepresentationLocale,
)

class SaveMissionInputBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionInputBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionInputBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionInputBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionInputBoundsBudgetPeriodsItem]]

class SaveMissionInputBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionInputBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionInputBoundsLimits(TypedDict):
    maxActionsPerDay: NotRequired[int]
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: NotRequired[float | None]
    '\n    The Project\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: NotRequired[float | None]
    '\n    The Project\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

class SaveMissionInputBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionInputCanvasDraft(TypedDict):
    version: int
    '\n    The draft\'s version.\n    '
    sha256: str
    '\n    The hash of the bundle the preview loaded.\n    '
    decision: Literal["accept", "decline"]
    '\n    accept or decline.\n    '

class SaveMissionInputCanvasPatchItem(TypedDict):
    find: str
    '\n    Text that matches exactly once.\n    '
    replace: str
    '\n    What replaces it.\n    '

class SaveMissionInputCanvasSummary(TypedDict):
    headline: list[JsonValue]
    '\n    Headline parts: {text}, {value}, {date}, {period} or {name}.\n    '
    values: list[JsonValue]
    '\n    2 or 3 values: {id, label, read: {tool: get_delivery, params}, field, advertiserId?}.\n    '

class SaveMissionInputCanvas(TypedDict):
    bundle: NotRequired[str]
    '\n    One HTML document, UTF-8, at most 1 MB. Not with patch.\n    '
    patch: NotRequired[list[SaveMissionInputCanvasPatchItem]]
    '\n    Up to 50 edits to the current bundle, in order. Not with bundle.\n    '
    kitVersion: str
    '\n    The component kit version the bundle was built on.\n    '
    summary: NotRequired[SaveMissionInputCanvasSummary]
    '\n    Headline and values every host can draw. Omit to keep the current one.\n    '

class SaveMissionInputPlanStepsItemRepeat(TypedDict):
    on: list[Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]]
    '\n    The weekdays it comes back on; dueAt is on one of them.\n    '
    until: NotRequired[str]
    '\n    The last date, or omit it for none.\n    '

class SaveMissionInputPlanStepsItemWaitingOn(TypedDict):
    party: Literal["person", "partner", "agent"]
    '\n    person: a person on the Project. partner: the sellers. agent: the Prime.\n    '

class SaveMissionInputPlanStepsItem(TypedDict):
    title: str
    '\n    One line. It never changes afterwards.\n    '
    waitingOn: SaveMissionInputPlanStepsItemWaitingOn
    '\n    Who the step waits on.\n    '
    dueAt: NotRequired[str]
    '\n    The planned date, YYYY-MM-DD in UTC.\n    '
    stepType: NotRequired[Literal["account-ready", "align-objective", "gather-materials", "research-past-campaigns", "write-brief", "send-brief", "collect-answers", "another-round", "decide-plan-split", "place-buys", "creatives", "measurement", "launch", "first-report", "outcome-data", "optimise", "wrap-up"]]
    '\n    Its type, when it has one.\n    '
    doneWhen: NotRequired[str]
    '\n    What ends the step, one line.\n    '
    repeat: NotRequired[SaveMissionInputPlanStepsItemRepeat]
    '\n    Makes the step a weekly routine: it comes back on these weekdays, starting on dueAt.\n    '

class SaveMissionInputSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    '\n    The Project works a desk of one of Apostra\'s own accounts.\n    '
    key: str
    '\n    The desk\'s product-map key, such as commercial/france. Only in one of Apostra\'s own accounts, and set by a staff member\'s approval.\n    '

SaveMissionRequestAdvertiserId: TypeAlias = str

SaveMissionRequestAttachId: TypeAlias = str

SaveMissionRequestAttachKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog"]

class SaveMissionRequestAttach(TypedDict):
    kind: SaveMissionRequestAttachKind
    '\n    What is attached: a campaign, media_buy, rfp (a buyer RFP), material, connection, a seller exchange, or an advertiser\'s creative, audience or catalog. A creative, audience or catalog can be attached to several Projects; a campaign or RFP to one.\n    '
    id: SaveMissionRequestAttachId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    relation: Literal["subject", "request", "response", "evidence", "outcome"]
    '\n    How the Project relates to it: subject, request, response, evidence or outcome.\n    '

SaveMissionRequestAttachmentsItemId: TypeAlias = str

SaveMissionRequestAttachmentsItemKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog"]

class SaveMissionRequestAttachmentsItem(TypedDict):
    kind: SaveMissionRequestAttachmentsItemKind
    '\n    What is attached: a campaign, media_buy, rfp (a buyer RFP), material, connection, a seller exchange, or an advertiser\'s creative, audience or catalog. A creative, audience or catalog can be attached to several Projects; a campaign or RFP to one.\n    '
    id: SaveMissionRequestAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    relation: Literal["subject", "request", "response", "evidence", "outcome"]
    '\n    How the Project relates to it: subject, request, response, evidence or outcome.\n    '

SaveMissionRequestBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

SaveMissionRequestBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionInputBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionRequestBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionRequestBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionInputBoundsChannelsMixTargetsValue]]

SaveMissionRequestBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionInputBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionRequestBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionInputBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionRequestBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionRequestBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionRequestBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionRequestBoundsLinesItemMinPct: TypeAlias = float

SaveMissionRequestBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionInputBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionRequestBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionInputBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionRequestBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionRequestBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionRequestBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionRequestBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionInputBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionInputBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionRequestBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionInputBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionRequestBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionInputBounds(TypedDict):
    flight: SaveMissionInputBoundsFlight
    channels: NotRequired[SaveMissionInputBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionInputBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionInputBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionInputBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionInputBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    custom_policies: NotRequired[list[JsonValue]]
    '\n    Not available yet: refused with NOT_IMPLEMENTED. Use policy_ids and policy_categories.\n    '

SaveMissionRequestClientRequestId: TypeAlias = str

SaveMissionRequestDetachId: TypeAlias = str

SaveMissionRequestDetachKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog"]

class SaveMissionInputDetach(TypedDict):
    kind: SaveMissionRequestDetachKind
    '\n    The kind of the attachment.\n    '
    id: SaveMissionRequestDetachId
    '\n    The id the attachment was attached with.\n    '

SaveMissionRequestId: TypeAlias = str

SaveMissionRequestSessionId: TypeAlias = str

SaveMissionRequestSpaceId: TypeAlias = str

class SaveMissionInputSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    '\n    The Project is for an advertiser.\n    '
    id: SaveMissionRequestSpaceId
    '\n    The advertiser; the same as sending advertiserId.\n    '

class SaveMissionInput(TypedDict):
    id: NotRequired[SaveMissionRequestId]
    '\n    The Project to change. Omit it to create a Project.\n    '
    clientRequestId: NotRequired[SaveMissionRequestClientRequestId]
    '\n    Idempotency key for a create: repeating it returns the same Project and conversation.\n    '
    name: NotRequired[str]
    '\n    Required to create. Up to 200 characters; propose at most 35, so the sidebar shows it whole: what the Project is for, not its advertiser. "Q4 media plan", not "Aviva — Q4 2027 Media Plan".\n    '
    objectives: NotRequired[str]
    '\n    What success is, in words, up to 2,000 characters (AdCP objectives).\n    '
    language: NotRequired[Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None]
    '\n    The language the Prime writes this Project in, not a targeting language. On a create it names the language; with an id it switches it, for text written from then on, and never rewrites what is saved. null clears it. Omit it on a create to take the language of the person who starts it.\n    '
    advertiserId: NotRequired[SaveMissionRequestAdvertiserId]
    '\n    The Project belongs to this advertiser; omit for an account-level Project. With an id: sets it once on an empty account-level Project. Then fixed.\n    '
    space: NotRequired[SaveMissionInputSpaceKindAdvertiser | SaveMissionInputSpaceKindDesk]
    '\n    Create only: what the Project is for, an advertiser ({kind: "advertiser", id}, the same as advertiserId) or a desk ({kind: "desk", key}). Not with advertiserId. A desk is set only on one of Apostra\'s own accounts, by a staff member\'s approval, and only a person changes it afterwards.\n    '
    parentProjectId: NotRequired[str | None]
    '\n    The Project this one is part of: another Project of the same organisation that you can read, and not itself or one of its own parts. null clears it. With an id, send it alone.\n    '
    sessionId: NotRequired[SaveMissionRequestSessionId]
    '\n    Create only: an existing active, shared chat of yours that becomes the Project\'s conversation, once. Omit it to make a new conversation.\n    '
    attachments: NotRequired[list[SaveMissionRequestAttachmentsItem]]
    '\n    Create only: what the Project is about.\n    '
    planSteps: NotRequired[list[SaveMissionInputPlanStepsItem]]
    '\n    Create only: the agreed plan, saved with the Project on the same approval, or none at all. Omit it to create a Project with no plan.\n    '
    attach: NotRequired[SaveMissionRequestAttach]
    '\n    Edit only: attach one campaign, media buy, RFP, material, connection or seller exchange.\n    '
    detach: NotRequired[SaveMissionInputDetach]
    '\n    Edit only: detach one attachment. A detached media buy leaves the bounds in a narrower revision.\n    '
    bounds: NotRequired[SaveMissionInputBounds]
    '\n    The limits the lead may work inside. A revision that is not narrower in every field waits for an administrator to approve it on our site.\n    '
    expectedRevision: NotRequired[int]
    '\n    Edit only, with bounds: the newest bounds revision from your last read of the Project, pendingBounds.revision when one waits, else bounds.revision. If the Project has moved to another revision since, the save is refused with CONFLICT and nothing changes; read the Project again and retry. Omit it to save without the check.\n    '
    autonomyPaused: NotRequired[bool]
    '\n    true stops this Project\'s lead at once. false resumes it, for an administrator signed in as themselves; the administrator who approved the bounds resumes at once, another needs approval. Send it with the id and only reason, idempotencyKey and dryRun.\n    '
    isArchived: NotRequired[bool]
    '\n    Edit only: true archives the Project, which stops its lead and makes it and its conversation read-only; false restores it, and it then needs its limits approved again. Send it alone with the id.\n    '
    follow: NotRequired[bool]
    '\n    Edit only: true follows the Project, so you get its updates without being in it; false stops following. Following gives no decision and no write. Refused when you are already in the Project. Send it alone with the id.\n    '
    canvas: NotRequired[SaveMissionInputCanvas]
    '\n    Edit only: the Prime\'s canvas for this Project, written only by the Project lead in a turn a person started. A scheduled or event turn saves a draft (reason required) that a person previews and accepts. Send it with the id, expectedVersion, and only reason, idempotencyKey and dryRun.\n    '
    canvasDraft: NotRequired[SaveMissionInputCanvasDraft]
    '\n    Edit only: accept or decline the draft you previewed. Send it with the id, expectedVersion (the current version, which must be the draft\'s basedOnVersion) and optionally idempotencyKey.\n    '
    expectedVersion: NotRequired[int]
    '\n    Edit only, with canvas or canvasDraft: the current canvas version you read, 0 when none. A stale one is refused with CONFLICT.\n    '
    reason: NotRequired[str]
    '\n    Edit only: with autonomyPaused, why, kept with the stop; with canvas in a scheduled or event turn, your one-line suggestion, such as "I\'d like to add a fatigue panel".\n    '
    idempotencyKey: NotRequired[str]
    '\n    Edit only: with autonomyPaused false, a UUID for this resume (repeat the same call to see the approval outcome; required unless dryRun); with canvas or canvasDraft, a UUID so a retry returns the same result.\n    '
    dryRun: NotRequired[bool]
    '\n    Edit only: with autonomyPaused true or canvas, checks the change and records nothing.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveMissionResultActionApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SaveMissionResultKindProjectCanvasVersion(TypedDict):
    version: int
    state: Literal["draft", "accepted", "declined", "superseded"]
    basedOnVersion: int | None
    sha256: str
    sizeBytes: int
    updatedAt: str

class SaveMissionResultKindProjectCanvas(TypedDict):
    action: Literal["saved", "draft_saved", "accepted", "declined", "unchanged", "would_save"]
    version: SaveMissionResultKindProjectCanvasVersion

class SaveMissionSuccessAgentApproval(TypedDict):
    id: str
    '\n    Approval id.\n    '
    kind: str
    '\n    Kind of sensitive action, for example `buyer_child_account.create`.\n    '
    state: Literal["pending", "executing", "succeeded", "failed", "rejected", "expired"]
    '\n    `pending` waits for a person; `executing` was approved and is running; `succeeded`, `failed`, `rejected` and `expired` are final.\n    '
    targetCustomerId: str
    '\n    Account the action applies to.\n    '
    requiredRole: Literal["WRITE", "ADMIN", "SUPER_ADMIN"] | None
    '\n    Role the approver must hold on the account. `WRITE` is write access: a member who can save changes. `ADMIN` is an administrator of the account.\n    '
    summary: str | None
    '\n    What will happen, in one line. Null once the approval is final.\n    '
    url: str
    '\n    Page on our site where a signed-in person approves or rejects the request.\n    '
    createdAt: str
    expiresAt: str
    decidedAt: str | None
    completedAt: str | None
    resultReference: dict[str, str | float | bool] | None
    '\n    Reference to the result once succeeded.\n    '
    failureCode: str | None
    '\n    Reason code when the action failed.\n    '

SaveMissionSuccessDeprecated: TypeAlias = Literal[True]

class SaveMissionSuccessObjectAdvertiserValue(TypedDict):
    id: str
    '\n    The advertiser id; equals the Project\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessObjectAttachmentsItemFlightValue(TypedDict):
    start: str
    end: str

SaveMissionSuccessObjectAttachmentsItemFlight: TypeAlias = "SaveMissionSuccessObjectAttachmentsItemFlightValue | None"

SaveMissionSuccessObjectAttachmentsItemId: TypeAlias = str

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyCampaignValue(TypedDict):
    id: str
    name: str | None

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef(TypedDict):
    publisher_domain: str
    collection_id: str

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment(TypedDict):
    installment_id: str
    collection_ref: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef]
    name: NotRequired[str]
    scheduled_at: NotRequired[str]
    status: NotRequired[Literal["scheduled", "tentative", "live", "postponed", "cancelled", "aired", "published"]]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence(TypedDict):
    url: str
    captured_at: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    notes: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef(TypedDict):
    handle: NotRequired[str]
    profile_url: NotRequired[str]
    platform_identity_id: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization(TypedDict):
    status: Literal["authorized", "pending", "expired", "revoked", "not_required", "unknown"]
    checked_at: NotRequired[str]
    expires_at: NotRequired[str]
    authorization_url: NotRequired[str]
    authorization_instructions: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem(TypedDict):
    asset_type: Literal["published_post"]
    post_url: NotRequired[str]
    platform: NotRequired[str]
    platform_post_id: NotRequired[str]
    identity_ref: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef]
    published_at: NotRequired[str]
    reference_authorization: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization]
    provenance: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo(TypedDict):
    asset_type: Literal["image"]
    url: str
    width: int
    height: int
    file_size_bytes: NotRequired[int]
    pixel_ratio: NotRequired[float]
    state_id: NotRequired[str]
    breakpoint_id: NotRequired[str]
    focal_point: NotRequired[list[JsonValue]]
    format: NotRequired[str]
    alt_text: NotRequired[str]
    provenance: NotRequired[SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride(TypedDict):
    logo: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo]
    colors: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors]
    voice: NotRequired[str]
    tagline: NotRequired[str]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation(TypedDict):
    pass

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy(TypedDict):
    domain: str
    brand_id: NotRequired[str]
    countries: NotRequired[list[str]]
    industries: NotRequired[list[str]]
    data_subject_contestation: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation]
    brand_kit_override: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue(TypedDict):
    published_at: str
    posts: list[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem]
    evidence: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence]
    verified_by: NotRequired[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItem(TypedDict):
    packageId: str
    installment: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment
    '\n    AdCP\'s installment. Its status and scheduled_at are the seller\'s latest report when statusSource is seller_report, else the product\'s.\n    '
    publication: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue | None
    '\n    Proof the drop went out (published_at, post links, evidence), as the seller reported it. Null when none reported.\n    '
    statusSource: Literal["seller_report", "product_plan"]
    '\n    Where installment.status and scheduled_at came from: the seller\'s latest delivery report, or the product\'s plan.\n    '
    reportedAt: str | None
    '\n    End of the period the seller\'s report covers. Set only when statusSource is seller_report.\n    '
    plannedScheduledAt: str | None
    '\n    The product\'s planned date, set only when installment.scheduled_at differs or is absent (postponed, no new date).\n    '

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsValue(TypedDict):
    items: list[SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItem]
    '\n    Earliest first, at most 50.\n    '
    total: int

SaveMissionSuccessObjectAttachmentsItemName: TypeAlias = str | None

SaveMissionSuccessObjectAttachmentsItemPaceVerdict: TypeAlias = Literal["far_behind", "behind", "on_pace", "ahead"] | None

class SaveMissionSuccessObjectAttachmentsItemPartnersItem(TypedDict):
    id: str
    '\n    The seller\'s id, as a media buy\'s own read gives it.\n    '
    name: str | None
    '\n    The seller name; null when it cannot be resolved.\n    '

SaveMissionSuccessObjectAttachmentsItemPartners: TypeAlias = "list[SaveMissionSuccessObjectAttachmentsItemPartnersItem]"

SaveMissionSuccessObjectAttachmentsItemRelation: TypeAlias = Literal["subject", "request", "response", "evidence", "outcome"]

class SaveMissionSuccessObjectAttachmentsItemKindAudience(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["audience"]

class SaveMissionSuccessObjectAttachmentsItemKindCampaign(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["campaign"]
    status: Literal["DRAFT", "ACTIVE", "PAUSED", "ENDING", "COMPLETED", "CANCELED", "ARCHIVED"] | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners
    flight: SaveMissionSuccessObjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessObjectAttachmentsItemPaceVerdict
    '\n    How it is pacing now, the same verdict `get_delivery` returns on its delivery goal. Null when it cannot be judged, for a paused media buy and for a campaign whose media buys are all paused.\n    '

class SaveMissionSuccessObjectAttachmentsItemKindCatalog(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["catalog"]

class SaveMissionSuccessObjectAttachmentsItemKindConnection(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["connection"]

class SaveMissionSuccessObjectAttachmentsItemKindCreative(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["creative"]

class SaveMissionSuccessObjectAttachmentsItemKindExchange(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["exchange"]

class SaveMissionSuccessObjectAttachmentsItemKindMaterial(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["material"]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuy(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["media_buy"]
    phase: Literal["draft", "pendingApproval", "inputRequired", "active", "completed", "canceled", "failed", "rejected"] | None
    isPaused: bool | None
    campaign: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyCampaignValue | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners
    flight: SaveMissionSuccessObjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessObjectAttachmentsItemPaceVerdict
    '\n    How its delivery goal is pacing, on the account\'s pacing bands: the `get_delivery` verdict, the goal-pacing detail. Null when it cannot be judged, for a paused buy, and for a buy sold by the drop, where `state` replaces it.\n    '
    state: Literal["on_plan", "at_risk", "problem"] | None
    '\n    Set only for a buy sold by the drop (an episode, post or issue on a date), judged on its drops from what you can see. `problem`: a drop is missed. `at_risk`: a drop needs attention, or its impressions goal is behind. Null for every other buy, for a paused or draft buy, and when it cannot be judged.\n    '
    installments: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsValue | None
    '\n    Dated drops inside each package\'s flight, in AdCP\'s installment shape, from the seller\'s last product answer. Null if unreadable.\n    '

class SaveMissionSuccessObjectAttachmentsItemKindRfp(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["rfp"]
    status: Literal["draft", "open", "closed"] | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners

class SaveMissionSuccessObjectAttentionItem(TypedDict):
    kind: Literal["bounds_approval_pending", "new_bounds_needed", "reapproval_needed", "resume_needed", "account_stop_on", "iu_cap_reached", "write_unsettled", "routine_paused", "plan_step_waiting", "mission_check_failed", "canvas_draft_waiting"]
    reasonCode: str
    '\n    Which wording `reason` uses, one code for each sentence the server writes, so a page can say it in the reader\'s language. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: bounds_approval_pending, new_bounds_needed_dates_ended, new_bounds_needed_restored, new_bounds_needed_draft, new_bounds_needed_draft_with_goal, new_bounds_needed_draft_internal, reapproval_needed, resume_needed_stopped_by_person, resume_needed_stopped_by_agent, account_stop_on, iu_cap_reached, write_unsettled, routine_paused_project_stopped, routine_paused_failed_twice, plan_step_waiting, canvas_draft_waiting, mission_check_failed.\n    '
    leadName: str | None
    blocking: bool
    reason: str
    url: str | None

class SaveMissionSuccessObjectAutonomyQuality(TypedDict):
    chatAnswers: float | None
    '\n    Score 0 to 1 for answering buyer questions; null until scored.\n    '
    simulatedCampaign: float | None
    '\n    Score 0 to 1 for running a simulated campaign; null until scored.\n    '

class SaveMissionSuccessObjectAutonomy(TypedDict):
    actsOnItsOwn: bool
    '\n    Whether the account\'s agent may act on its own inside the bounds. When false, a person approves each action.\n    '
    reason: str | None
    '\n    Why not, in plain words to pass on. Null when actsOnItsOwn is true.\n    '
    reasonCode: str | None
    '\n    Which wording `reason` uses, so a page can say it in the reader\'s language. Null exactly when `reason` is null. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: no_limits_approved, review_required, no_action_approved.\n    '
    quality: SaveMissionSuccessObjectAutonomyQuality
    '\n    Read-only scores; they never gate the agent.\n    '

class SaveMissionSuccessObjectBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessObjectBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessObjectBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessObjectBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessObjectBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessObjectBoundsBudgetPeriodsItem]]

SaveMissionSuccessObjectBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessObjectBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessObjectBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessObjectBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessObjectBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessObjectBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessObjectBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Project\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessObjectBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessObjectBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessObjectBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessObjectBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessObjectBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessObjectBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessObjectBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessObjectBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessObjectBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessObjectBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessObjectBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessObjectBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessObjectBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessObjectBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessObjectBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessObjectBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessObjectBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessObjectBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessObjectBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessObjectBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessObjectBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessObjectBounds(TypedDict):
    flight: SaveMissionSuccessObjectBoundsFlight
    channels: NotRequired[SaveMissionSuccessObjectBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessObjectBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessObjectBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessObjectBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessObjectBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessObjectBoundsApprovalValue | None

class SaveMissionSuccessObjectCreatedByValue(TypedDict):
    id: str
    '\n    The person\'s user id; equals the Project\'s createdByUserId.\n    '
    name: str | None
    '\n    The person\'s name, read-only. Null when no name is recorded for them.\n    '

class SaveMissionSuccessObjectIuUseValue(TypedDict):
    usedIus: float
    '\n    IUs the Prime has caused to be charged for this Project over its life.\n    '
    capIus: float | None
    '\n    The Project\'s cap over its whole life in IUs, or null when it has none.\n    '
    monthlyUsedIus: float
    '\n    IUs the Prime has caused to be charged for this Project in the current billing cycle.\n    '
    monthlyCapIus: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, or null when it has none.\n    '
    cycleStart: str
    '\n    When the current billing cycle started, as an ISO timestamp.\n    '
    cycleEnd: str
    '\n    When the current billing cycle ends, as an ISO timestamp.\n    '

SaveMissionSuccessObjectLeadPrincipalId: TypeAlias = str

class SaveMissionSuccessObjectLead(TypedDict):
    kind: Literal["agent"]
    '\n    The account\'s Prime, its own agent.\n    '
    principalId: SaveMissionSuccessObjectLeadPrincipalId
    '\n    The account\'s Prime: the agent the buyer_agent read returns as the account agent.\n    '

class SaveMissionSuccessObjectParentProjectValue(TypedDict):
    id: str
    name: str
    accountId: int
    url: str

class SaveMissionSuccessObjectPendingBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessObjectPendingBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessObjectPendingBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessObjectPendingBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessObjectPendingBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessObjectPendingBoundsBudgetPeriodsItem]]

SaveMissionSuccessObjectPendingBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectPendingBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessObjectPendingBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectPendingBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessObjectPendingBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessObjectPendingBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessObjectPendingBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessObjectPendingBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessObjectPendingBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Project\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessObjectPendingBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessObjectPendingBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessObjectPendingBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessObjectPendingBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessObjectPendingBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessObjectPendingBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessObjectPendingBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessObjectPendingBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessObjectPendingBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessObjectPendingBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessObjectPendingBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessObjectPendingBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessObjectPendingBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessObjectPendingBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessObjectPendingBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessObjectPendingBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessObjectPendingBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessObjectPendingBounds(TypedDict):
    flight: SaveMissionSuccessObjectPendingBoundsFlight
    channels: NotRequired[SaveMissionSuccessObjectPendingBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessObjectPendingBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessObjectPendingBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessObjectPendingBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessObjectPendingBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessObjectPendingBoundsApprovalValue | None

class SaveMissionSuccessObjectPlanValueNextValue(TypedDict):
    title: str
    '\n    The step\'s title, written by a person or the Prime.\n    '
    dueAt: str | None
    '\n    The date it is planned for, as a calendar date; null when undated.\n    '
    isOverdue: bool
    '\n    Whether its date has passed.\n    '

class SaveMissionSuccessObjectPlanValue(TypedDict):
    stepsDone: int
    '\n    Plan steps that were done.\n    '
    stepsTotal: int
    '\n    Plan steps in the plan: those done and those still open.\n    '
    next: SaveMissionSuccessObjectPlanValueNextValue | None
    '\n    The next open step: soonest date first, undated last, then the one made first. Null when no step is open.\n    '

class SaveMissionSuccessObjectProgressGoalValue(TypedDict):
    unit: Literal["spend", "impressions"]
    '\n    The delivery goal\'s unit: money, or a count of impressions.\n    '
    currency: str | None
    '\n    The currency of a spend goal; null for impressions.\n    '
    target: float
    '\n    What the counted buys were ordered to deliver, in `unit`.\n    '
    delivered: float
    '\n    Delivered over the flight so far, in `unit`.\n    '
    expectedByNow: float
    '\n    What the plan says should be delivered by today, in `unit`.\n    '
    pacingIndex: float | None
    '\n    Delivered divided by expectedByNow; null when it cannot be judged.\n    '
    paceVerdict: Literal["far_behind", "behind", "on_pace", "ahead"] | None
    '\n    How the Project is pacing now, from the pacing index and the account\'s pacing bands.\n    '
    neededPerDay: float | None
    '\n    What is left divided by the days left, today included, in `unit`. Null once the flight has ended.\n    '
    lastSevenDayRate: float | None
    '\n    The plain average per day over the last seven reporting days.\n    '
    shortfall: float | None
    '\n    How far short it finishes at lastSevenDayRate; null when it finishes on or over target.\n    '
    flightStart: str
    '\n    The earliest start among the counted buys, as an ISO date.\n    '
    flightEnd: str
    '\n    The latest end among the counted buys, as an ISO date.\n    '
    daysLeft: int
    '\n    Whole days from today to flightEnd, today included; 0 once it has ended.\n    '
    mediaBuysIncluded: int
    '\n    Counted media buys: the same set `spend` counts.\n    '
    mediaBuysOmitted: int
    '\n    Media buys left out because you cannot read them.\n    '

class SaveMissionSuccessObjectProgress(TypedDict):
    goal: SaveMissionSuccessObjectProgressGoalValue | None
    goalWithheld: Literal["no_delivery_goal", "mixed_units", "buy_not_judgeable", "fx_rate_unavailable", "currency_unavailable", "unavailable"] | None
    '\n    Why goal is null: no buy has a delivery goal (no_delivery_goal), the buys use different units (mixed_units), a buy has no goal that can be judged (buy_not_judgeable), a daily rate is missing (fx_rate_unavailable), a currency is missing (currency_unavailable) or delivery could not be read (unavailable). Null when goal is set.\n    '
    judge: None
    '\n    The Project judge\'s verdict on the objective and each wave. Not built yet.\n    '

class SaveMissionSuccessObjectSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    id: str
    '\n    The advertiser id; equals the Project\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessObjectSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    key: str
    '\n    The desk\'s product-map key, such as commercial/france.\n    '
    name: str
    '\n    The desk\'s name, read-only.\n    '

class SaveMissionSuccessObjectSpendDataThrough(TypedDict):
    earliest: str | None
    latest: str | None

class SaveMissionSuccessObjectSpendValue(TypedDict):
    total: float | None
    '\n    Delivered gross spend over the counted buys, in `currency`. Null when withheld (see reason), never a partial sum.\n    '
    currency: str
    '\n    The budget currency of the Project\'s current bounds revision.\n    '
    reason: Literal["fx_rate_unavailable", "currency_unavailable"] | None
    '\n    Why total is null: no daily rate to convert a day (fx_rate_unavailable) or a buy whose delivery has no currency (currency_unavailable). Null when total is a number.\n    '
    dataThrough: SaveMissionSuccessObjectSpendDataThrough
    '\n    The earliest and latest last-held reporting day across the counted buys. Null parts when no counted buy holds delivery.\n    '
    mediaBuysIncluded: int
    '\n    Counted media buys: attached ones plus those under attached campaigns that you can read.\n    '
    mediaBuysOmitted: int
    '\n    Media buys left out of the total because you cannot read them.\n    '

SaveMissionSuccessObjectUsedHereAudiencesItemsItemId: TypeAlias = str

class SaveMissionSuccessObjectUsedHereAudiencesItemsItem(TypedDict):
    id: SaveMissionSuccessObjectUsedHereAudiencesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessObjectUsedHereAudiences(TypedDict):
    items: list[SaveMissionSuccessObjectUsedHereAudiencesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

SaveMissionSuccessObjectUsedHereCatalogsItemsItemId: TypeAlias = str

class SaveMissionSuccessObjectUsedHereCatalogsItemsItem(TypedDict):
    id: SaveMissionSuccessObjectUsedHereCatalogsItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessObjectUsedHereCatalogs(TypedDict):
    items: list[SaveMissionSuccessObjectUsedHereCatalogsItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

SaveMissionSuccessObjectUsedHereCreativesItemsItemId: TypeAlias = str

class SaveMissionSuccessObjectUsedHereCreativesItemsItem(TypedDict):
    id: SaveMissionSuccessObjectUsedHereCreativesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessObjectUsedHereCreatives(TypedDict):
    items: list[SaveMissionSuccessObjectUsedHereCreativesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

class SaveMissionSuccessObjectUsedHere(TypedDict):
    creatives: SaveMissionSuccessObjectUsedHereCreatives
    audiences: SaveMissionSuccessObjectUsedHereAudiences
    catalogs: SaveMissionSuccessObjectUsedHereCatalogs

class SaveMissionSuccessObjectViewerCan(TypedDict):
    approve: bool
    '\n    You hold the role the limits approval checks on this account.\n    '
    archive: bool
    restore: bool

class SaveMissionSuccessObject(TypedDict):
    id: str
    name: str
    createdByUserId: str | None
    createdBy: SaveMissionSuccessObjectCreatedByValue | None
    advertiserId: str | None
    advertiser: SaveMissionSuccessObjectAdvertiserValue | None
    space: SaveMissionSuccessObjectSpaceKindAdvertiser | SaveMissionSuccessObjectSpaceKindDesk | None
    parentProject: SaveMissionSuccessObjectParentProjectValue | None
    sessionId: str
    sourceSessionId: str | None
    objectives: str
    language: Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None
    lead: SaveMissionSuccessObjectLead
    attachments: list[SaveMissionSuccessObjectAttachmentsItemKindCampaign | SaveMissionSuccessObjectAttachmentsItemKindMediaBuy | SaveMissionSuccessObjectAttachmentsItemKindRfp | SaveMissionSuccessObjectAttachmentsItemKindMaterial | SaveMissionSuccessObjectAttachmentsItemKindConnection | SaveMissionSuccessObjectAttachmentsItemKindExchange | SaveMissionSuccessObjectAttachmentsItemKindCreative | SaveMissionSuccessObjectAttachmentsItemKindAudience | SaveMissionSuccessObjectAttachmentsItemKindCatalog]
    usedHere: NotRequired[SaveMissionSuccessObjectUsedHere]
    plan: NotRequired[SaveMissionSuccessObjectPlanValue | None]
    bounds: SaveMissionSuccessObjectBounds | None
    pendingBounds: SaveMissionSuccessObjectPendingBounds | None
    state: Literal["draft", "active", "paused", "archived"]
    pausedReason: Literal["stopped_by_person", "stopped_by_agent", "account_stopped", "approver_lost_authority", "write_outcome_unknown", "flight_ended", "unarchived"] | None
    archivedAt: str | None
    archivedByUserId: str | None
    progress: SaveMissionSuccessObjectProgress
    spend: SaveMissionSuccessObjectSpendValue | None
    iuUse: SaveMissionSuccessObjectIuUseValue | None
    autonomy: SaveMissionSuccessObjectAutonomy
    attention: list[SaveMissionSuccessObjectAttentionItem]
    stateMark: Literal["needs_you", "awaiting_approval", "draft", "paused"] | None
    viewerCan: SaveMissionSuccessObjectViewerCan
    viewerFollows: bool
    url: str

class SaveMissionSuccessProjectAdvertiserValue(TypedDict):
    id: str
    '\n    The advertiser id; equals the Project\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessProjectAttachmentsItemFlightValue(TypedDict):
    start: str
    end: str

SaveMissionSuccessProjectAttachmentsItemFlight: TypeAlias = "SaveMissionSuccessProjectAttachmentsItemFlightValue | None"

SaveMissionSuccessProjectAttachmentsItemId: TypeAlias = str

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyCampaignValue(TypedDict):
    id: str
    name: str | None

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef(TypedDict):
    publisher_domain: str
    collection_id: str

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment(TypedDict):
    installment_id: str
    collection_ref: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef]
    name: NotRequired[str]
    scheduled_at: NotRequired[str]
    status: NotRequired[Literal["scheduled", "tentative", "live", "postponed", "cancelled", "aired", "published"]]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence(TypedDict):
    url: str
    captured_at: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    notes: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef(TypedDict):
    handle: NotRequired[str]
    profile_url: NotRequired[str]
    platform_identity_id: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization(TypedDict):
    status: Literal["authorized", "pending", "expired", "revoked", "not_required", "unknown"]
    checked_at: NotRequired[str]
    expires_at: NotRequired[str]
    authorization_url: NotRequired[str]
    authorization_instructions: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem(TypedDict):
    asset_type: Literal["published_post"]
    post_url: NotRequired[str]
    platform: NotRequired[str]
    platform_post_id: NotRequired[str]
    identity_ref: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef]
    published_at: NotRequired[str]
    reference_authorization: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization]
    provenance: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo(TypedDict):
    asset_type: Literal["image"]
    url: str
    width: int
    height: int
    file_size_bytes: NotRequired[int]
    pixel_ratio: NotRequired[float]
    state_id: NotRequired[str]
    breakpoint_id: NotRequired[str]
    focal_point: NotRequired[list[JsonValue]]
    format: NotRequired[str]
    alt_text: NotRequired[str]
    provenance: NotRequired[SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride(TypedDict):
    logo: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo]
    colors: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors]
    voice: NotRequired[str]
    tagline: NotRequired[str]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation(TypedDict):
    pass

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy(TypedDict):
    domain: str
    brand_id: NotRequired[str]
    countries: NotRequired[list[str]]
    industries: NotRequired[list[str]]
    data_subject_contestation: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation]
    brand_kit_override: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue(TypedDict):
    published_at: str
    posts: list[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem]
    evidence: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence]
    verified_by: NotRequired[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem(TypedDict):
    packageId: str
    installment: SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment
    '\n    AdCP\'s installment. Its status and scheduled_at are the seller\'s latest report when statusSource is seller_report, else the product\'s.\n    '
    publication: SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue | None
    '\n    Proof the drop went out (published_at, post links, evidence), as the seller reported it. Null when none reported.\n    '
    statusSource: Literal["seller_report", "product_plan"]
    '\n    Where installment.status and scheduled_at came from: the seller\'s latest delivery report, or the product\'s plan.\n    '
    reportedAt: str | None
    '\n    End of the period the seller\'s report covers. Set only when statusSource is seller_report.\n    '
    plannedScheduledAt: str | None
    '\n    The product\'s planned date, set only when installment.scheduled_at differs or is absent (postponed, no new date).\n    '

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue(TypedDict):
    items: list[SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem]
    '\n    Earliest first, at most 50.\n    '
    total: int

SaveMissionSuccessProjectAttachmentsItemName: TypeAlias = str | None

SaveMissionSuccessProjectAttachmentsItemPaceVerdict: TypeAlias = Literal["far_behind", "behind", "on_pace", "ahead"] | None

class SaveMissionSuccessProjectAttachmentsItemPartnersItem(TypedDict):
    id: str
    '\n    The seller\'s id, as a media buy\'s own read gives it.\n    '
    name: str | None
    '\n    The seller name; null when it cannot be resolved.\n    '

SaveMissionSuccessProjectAttachmentsItemPartners: TypeAlias = "list[SaveMissionSuccessProjectAttachmentsItemPartnersItem]"

SaveMissionSuccessProjectAttachmentsItemRelation: TypeAlias = Literal["subject", "request", "response", "evidence", "outcome"]

class SaveMissionSuccessProjectAttachmentsItemKindAudience(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["audience"]

class SaveMissionSuccessProjectAttachmentsItemKindCampaign(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["campaign"]
    status: Literal["DRAFT", "ACTIVE", "PAUSED", "ENDING", "COMPLETED", "CANCELED", "ARCHIVED"] | None
    partners: SaveMissionSuccessProjectAttachmentsItemPartners
    flight: SaveMissionSuccessProjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessProjectAttachmentsItemPaceVerdict
    '\n    How it is pacing now, the same verdict `get_delivery` returns on its delivery goal. Null when it cannot be judged, for a paused media buy and for a campaign whose media buys are all paused.\n    '

class SaveMissionSuccessProjectAttachmentsItemKindCatalog(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["catalog"]

class SaveMissionSuccessProjectAttachmentsItemKindConnection(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["connection"]

class SaveMissionSuccessProjectAttachmentsItemKindCreative(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["creative"]

class SaveMissionSuccessProjectAttachmentsItemKindExchange(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["exchange"]

class SaveMissionSuccessProjectAttachmentsItemKindMaterial(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["material"]

class SaveMissionSuccessProjectAttachmentsItemKindMediaBuy(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["media_buy"]
    phase: Literal["draft", "pendingApproval", "inputRequired", "active", "completed", "canceled", "failed", "rejected"] | None
    isPaused: bool | None
    campaign: SaveMissionSuccessProjectAttachmentsItemKindMediaBuyCampaignValue | None
    partners: SaveMissionSuccessProjectAttachmentsItemPartners
    flight: SaveMissionSuccessProjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessProjectAttachmentsItemPaceVerdict
    '\n    How its delivery goal is pacing, on the account\'s pacing bands: the `get_delivery` verdict, the goal-pacing detail. Null when it cannot be judged, for a paused buy, and for a buy sold by the drop, where `state` replaces it.\n    '
    state: Literal["on_plan", "at_risk", "problem"] | None
    '\n    Set only for a buy sold by the drop (an episode, post or issue on a date), judged on its drops from what you can see. `problem`: a drop is missed. `at_risk`: a drop needs attention, or its impressions goal is behind. Null for every other buy, for a paused or draft buy, and when it cannot be judged.\n    '
    installments: SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue | None
    '\n    Dated drops inside each package\'s flight, in AdCP\'s installment shape, from the seller\'s last product answer. Null if unreadable.\n    '

class SaveMissionSuccessProjectAttachmentsItemKindRfp(TypedDict):
    id: SaveMissionSuccessProjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id or catalog id.\n    '
    name: SaveMissionSuccessProjectAttachmentsItemName
    relation: SaveMissionSuccessProjectAttachmentsItemRelation
    kind: Literal["rfp"]
    status: Literal["draft", "open", "closed"] | None
    partners: SaveMissionSuccessProjectAttachmentsItemPartners

class SaveMissionSuccessProjectAttentionItem(TypedDict):
    kind: Literal["bounds_approval_pending", "new_bounds_needed", "reapproval_needed", "resume_needed", "account_stop_on", "iu_cap_reached", "write_unsettled", "routine_paused", "plan_step_waiting", "mission_check_failed", "canvas_draft_waiting"]
    reasonCode: str
    '\n    Which wording `reason` uses, one code for each sentence the server writes, so a page can say it in the reader\'s language. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: bounds_approval_pending, new_bounds_needed_dates_ended, new_bounds_needed_restored, new_bounds_needed_draft, new_bounds_needed_draft_with_goal, new_bounds_needed_draft_internal, reapproval_needed, resume_needed_stopped_by_person, resume_needed_stopped_by_agent, account_stop_on, iu_cap_reached, write_unsettled, routine_paused_project_stopped, routine_paused_failed_twice, plan_step_waiting, canvas_draft_waiting, mission_check_failed.\n    '
    leadName: str | None
    blocking: bool
    reason: str
    url: str | None

class SaveMissionSuccessProjectAutonomyQuality(TypedDict):
    chatAnswers: float | None
    '\n    Score 0 to 1 for answering buyer questions; null until scored.\n    '
    simulatedCampaign: float | None
    '\n    Score 0 to 1 for running a simulated campaign; null until scored.\n    '

class SaveMissionSuccessProjectAutonomy(TypedDict):
    actsOnItsOwn: bool
    '\n    Whether the account\'s agent may act on its own inside the bounds. When false, a person approves each action.\n    '
    reason: str | None
    '\n    Why not, in plain words to pass on. Null when actsOnItsOwn is true.\n    '
    reasonCode: str | None
    '\n    Which wording `reason` uses, so a page can say it in the reader\'s language. Null exactly when `reason` is null. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: no_limits_approved, review_required, no_action_approved.\n    '
    quality: SaveMissionSuccessProjectAutonomyQuality
    '\n    Read-only scores; they never gate the agent.\n    '

class SaveMissionSuccessProjectBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessProjectBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessProjectBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessProjectBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessProjectBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessProjectBoundsBudgetPeriodsItem]]

SaveMissionSuccessProjectBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessProjectBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessProjectBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessProjectBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessProjectBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessProjectBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessProjectBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Project\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessProjectBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessProjectBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessProjectBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessProjectBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessProjectBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessProjectBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessProjectBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessProjectBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessProjectBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessProjectBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessProjectBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessProjectBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessProjectBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessProjectBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessProjectBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessProjectBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessProjectBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessProjectBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessProjectBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessProjectBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessProjectBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessProjectBounds(TypedDict):
    flight: SaveMissionSuccessProjectBoundsFlight
    channels: NotRequired[SaveMissionSuccessProjectBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessProjectBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessProjectBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessProjectBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessProjectBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessProjectBoundsApprovalValue | None

class SaveMissionSuccessProjectCreatedByValue(TypedDict):
    id: str
    '\n    The person\'s user id; equals the Project\'s createdByUserId.\n    '
    name: str | None
    '\n    The person\'s name, read-only. Null when no name is recorded for them.\n    '

class SaveMissionSuccessProjectIuUseValue(TypedDict):
    usedIus: float
    '\n    IUs the Prime has caused to be charged for this Project over its life.\n    '
    capIus: float | None
    '\n    The Project\'s cap over its whole life in IUs, or null when it has none.\n    '
    monthlyUsedIus: float
    '\n    IUs the Prime has caused to be charged for this Project in the current billing cycle.\n    '
    monthlyCapIus: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, or null when it has none.\n    '
    cycleStart: str
    '\n    When the current billing cycle started, as an ISO timestamp.\n    '
    cycleEnd: str
    '\n    When the current billing cycle ends, as an ISO timestamp.\n    '

SaveMissionSuccessProjectLeadPrincipalId: TypeAlias = str

class SaveMissionSuccessProjectLead(TypedDict):
    kind: Literal["agent"]
    '\n    The account\'s Prime, its own agent.\n    '
    principalId: SaveMissionSuccessProjectLeadPrincipalId
    '\n    The account\'s Prime: the agent the buyer_agent read returns as the account agent.\n    '

class SaveMissionSuccessProjectParentProjectValue(TypedDict):
    id: str
    name: str
    accountId: int
    url: str

class SaveMissionSuccessProjectPendingBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessProjectPendingBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessProjectPendingBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessProjectPendingBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessProjectPendingBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessProjectPendingBoundsBudgetPeriodsItem]]

SaveMissionSuccessProjectPendingBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectPendingBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessProjectPendingBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectPendingBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessProjectPendingBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessProjectPendingBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessProjectPendingBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessProjectPendingBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessProjectPendingBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Project\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Project\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessProjectPendingBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessProjectPendingBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessProjectPendingBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessProjectPendingBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessProjectPendingBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessProjectPendingBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessProjectPendingBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessProjectPendingBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessProjectPendingBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessProjectPendingBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessProjectPendingBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessProjectPendingBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessProjectPendingBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessProjectPendingBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessProjectPendingBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessProjectPendingBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessProjectPendingBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessProjectPendingBounds(TypedDict):
    flight: SaveMissionSuccessProjectPendingBoundsFlight
    channels: NotRequired[SaveMissionSuccessProjectPendingBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessProjectPendingBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessProjectPendingBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessProjectPendingBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessProjectPendingBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessProjectPendingBoundsApprovalValue | None

class SaveMissionSuccessProjectPlanValueNextValue(TypedDict):
    title: str
    '\n    The step\'s title, written by a person or the Prime.\n    '
    dueAt: str | None
    '\n    The date it is planned for, as a calendar date; null when undated.\n    '
    isOverdue: bool
    '\n    Whether its date has passed.\n    '

class SaveMissionSuccessProjectPlanValue(TypedDict):
    stepsDone: int
    '\n    Plan steps that were done.\n    '
    stepsTotal: int
    '\n    Plan steps in the plan: those done and those still open.\n    '
    next: SaveMissionSuccessProjectPlanValueNextValue | None
    '\n    The next open step: soonest date first, undated last, then the one made first. Null when no step is open.\n    '

class SaveMissionSuccessProjectProgressGoalValue(TypedDict):
    unit: Literal["spend", "impressions"]
    '\n    The delivery goal\'s unit: money, or a count of impressions.\n    '
    currency: str | None
    '\n    The currency of a spend goal; null for impressions.\n    '
    target: float
    '\n    What the counted buys were ordered to deliver, in `unit`.\n    '
    delivered: float
    '\n    Delivered over the flight so far, in `unit`.\n    '
    expectedByNow: float
    '\n    What the plan says should be delivered by today, in `unit`.\n    '
    pacingIndex: float | None
    '\n    Delivered divided by expectedByNow; null when it cannot be judged.\n    '
    paceVerdict: Literal["far_behind", "behind", "on_pace", "ahead"] | None
    '\n    How the Project is pacing now, from the pacing index and the account\'s pacing bands.\n    '
    neededPerDay: float | None
    '\n    What is left divided by the days left, today included, in `unit`. Null once the flight has ended.\n    '
    lastSevenDayRate: float | None
    '\n    The plain average per day over the last seven reporting days.\n    '
    shortfall: float | None
    '\n    How far short it finishes at lastSevenDayRate; null when it finishes on or over target.\n    '
    flightStart: str
    '\n    The earliest start among the counted buys, as an ISO date.\n    '
    flightEnd: str
    '\n    The latest end among the counted buys, as an ISO date.\n    '
    daysLeft: int
    '\n    Whole days from today to flightEnd, today included; 0 once it has ended.\n    '
    mediaBuysIncluded: int
    '\n    Counted media buys: the same set `spend` counts.\n    '
    mediaBuysOmitted: int
    '\n    Media buys left out because you cannot read them.\n    '

class SaveMissionSuccessProjectProgress(TypedDict):
    goal: SaveMissionSuccessProjectProgressGoalValue | None
    goalWithheld: Literal["no_delivery_goal", "mixed_units", "buy_not_judgeable", "fx_rate_unavailable", "currency_unavailable", "unavailable"] | None
    '\n    Why goal is null: no buy has a delivery goal (no_delivery_goal), the buys use different units (mixed_units), a buy has no goal that can be judged (buy_not_judgeable), a daily rate is missing (fx_rate_unavailable), a currency is missing (currency_unavailable) or delivery could not be read (unavailable). Null when goal is set.\n    '
    judge: None
    '\n    The Project judge\'s verdict on the objective and each wave. Not built yet.\n    '

class SaveMissionSuccessProjectSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    id: str
    '\n    The advertiser id; equals the Project\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessProjectSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    key: str
    '\n    The desk\'s product-map key, such as commercial/france.\n    '
    name: str
    '\n    The desk\'s name, read-only.\n    '

class SaveMissionSuccessProjectSpendDataThrough(TypedDict):
    earliest: str | None
    latest: str | None

class SaveMissionSuccessProjectSpendValue(TypedDict):
    total: float | None
    '\n    Delivered gross spend over the counted buys, in `currency`. Null when withheld (see reason), never a partial sum.\n    '
    currency: str
    '\n    The budget currency of the Project\'s current bounds revision.\n    '
    reason: Literal["fx_rate_unavailable", "currency_unavailable"] | None
    '\n    Why total is null: no daily rate to convert a day (fx_rate_unavailable) or a buy whose delivery has no currency (currency_unavailable). Null when total is a number.\n    '
    dataThrough: SaveMissionSuccessProjectSpendDataThrough
    '\n    The earliest and latest last-held reporting day across the counted buys. Null parts when no counted buy holds delivery.\n    '
    mediaBuysIncluded: int
    '\n    Counted media buys: attached ones plus those under attached campaigns that you can read.\n    '
    mediaBuysOmitted: int
    '\n    Media buys left out of the total because you cannot read them.\n    '

SaveMissionSuccessProjectUsedHereAudiencesItemsItemId: TypeAlias = str

class SaveMissionSuccessProjectUsedHereAudiencesItemsItem(TypedDict):
    id: SaveMissionSuccessProjectUsedHereAudiencesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessProjectUsedHereAudiences(TypedDict):
    items: list[SaveMissionSuccessProjectUsedHereAudiencesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

SaveMissionSuccessProjectUsedHereCatalogsItemsItemId: TypeAlias = str

class SaveMissionSuccessProjectUsedHereCatalogsItemsItem(TypedDict):
    id: SaveMissionSuccessProjectUsedHereCatalogsItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessProjectUsedHereCatalogs(TypedDict):
    items: list[SaveMissionSuccessProjectUsedHereCatalogsItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

SaveMissionSuccessProjectUsedHereCreativesItemsItemId: TypeAlias = str

class SaveMissionSuccessProjectUsedHereCreativesItemsItem(TypedDict):
    id: SaveMissionSuccessProjectUsedHereCreativesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessProjectUsedHereCreatives(TypedDict):
    items: list[SaveMissionSuccessProjectUsedHereCreativesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Project uses.\n    '

class SaveMissionSuccessProjectUsedHere(TypedDict):
    creatives: SaveMissionSuccessProjectUsedHereCreatives
    audiences: SaveMissionSuccessProjectUsedHereAudiences
    catalogs: SaveMissionSuccessProjectUsedHereCatalogs

class SaveMissionSuccessProjectViewerCan(TypedDict):
    approve: bool
    '\n    You hold the role the limits approval checks on this account.\n    '
    archive: bool
    restore: bool

class SaveMissionSuccessProject(TypedDict):
    id: str
    name: str
    createdByUserId: str | None
    createdBy: SaveMissionSuccessProjectCreatedByValue | None
    advertiserId: str | None
    advertiser: SaveMissionSuccessProjectAdvertiserValue | None
    space: SaveMissionSuccessProjectSpaceKindAdvertiser | SaveMissionSuccessProjectSpaceKindDesk | None
    parentProject: SaveMissionSuccessProjectParentProjectValue | None
    sessionId: str
    sourceSessionId: str | None
    objectives: str
    language: Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None
    lead: SaveMissionSuccessProjectLead
    attachments: list[SaveMissionSuccessProjectAttachmentsItemKindCampaign | SaveMissionSuccessProjectAttachmentsItemKindMediaBuy | SaveMissionSuccessProjectAttachmentsItemKindRfp | SaveMissionSuccessProjectAttachmentsItemKindMaterial | SaveMissionSuccessProjectAttachmentsItemKindConnection | SaveMissionSuccessProjectAttachmentsItemKindExchange | SaveMissionSuccessProjectAttachmentsItemKindCreative | SaveMissionSuccessProjectAttachmentsItemKindAudience | SaveMissionSuccessProjectAttachmentsItemKindCatalog]
    usedHere: NotRequired[SaveMissionSuccessProjectUsedHere]
    plan: NotRequired[SaveMissionSuccessProjectPlanValue | None]
    bounds: SaveMissionSuccessProjectBounds | None
    pendingBounds: SaveMissionSuccessProjectPendingBounds | None
    state: Literal["draft", "active", "paused", "archived"]
    pausedReason: Literal["stopped_by_person", "stopped_by_agent", "account_stopped", "approver_lost_authority", "write_outcome_unknown", "flight_ended", "unarchived"] | None
    archivedAt: str | None
    archivedByUserId: str | None
    progress: SaveMissionSuccessProjectProgress
    spend: SaveMissionSuccessProjectSpendValue | None
    iuUse: SaveMissionSuccessProjectIuUseValue | None
    autonomy: SaveMissionSuccessProjectAutonomy
    attention: list[SaveMissionSuccessProjectAttentionItem]
    stateMark: Literal["needs_you", "awaiting_approval", "draft", "paused"] | None
    viewerCan: SaveMissionSuccessProjectViewerCan
    viewerFollows: bool
    url: str

class SaveMissionSuccessReplacement(TypedDict):
    tool: str

class SaveMissionResultActionApprovalRequired(TypedDict):
    action: Literal["approval_required"]
    message: str
    approval: SaveMissionSuccessAgentApproval
    approvers: NotRequired[list[SaveMissionResultActionApprovalRequiredApproversItem]]
    '\n    The account\'s direct administrators who can approve, when the caller cannot (Apostra staff, or an agent or service token acting with no person present). email is null when no person is behind the call. Absent when the caller can approve; never empty.\n    '
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    project: SaveMissionSuccessProject

class SaveMissionResultActionPreview(TypedDict):
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    action: Literal["preview"]
    change: Literal["stop", "resume"]
    outcome: Literal["would_save", "would_request_approval", "unchanged"]
    project: SaveMissionSuccessProject

class SaveMissionResultKindProject(TypedDict):
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    kind: Literal["project"]
    object: SaveMissionSuccessObject
    canvas: NotRequired[SaveMissionResultKindProjectCanvas]

SaveMissionResult: TypeAlias = "SaveMissionResultKindProject | SaveMissionResultActionApprovalRequired | SaveMissionResultActionPreview"

class SaveNotificationConfigInputContent(TypedDict):
    kind: Literal["usage.allowance_threshold"]
    '\n    "usage.allowance_threshold" is the only ratified content kind (enum of one; additive to extend).\n    '
    presentation: Literal["alert"]
    '\n    "alert" is the only ratified value; digest rendering ships with the scheduled-digest runtime.\n    '

class SaveNotificationConfigInputEventSubscriptionActionDelete(TypedDict):
    action: Literal["delete"]
    '\n    Delete one event subscription.\n    '
    subscriptionId: str
    '\n    ID of the event subscription to delete.\n    '

class SaveNotificationConfigInputScopeValue(TypedDict):
    kind: Literal["iu_allowance"]
    '\n    The only scope kind ratified today.\n    '
    allowance: Literal["trial_free_grant", "plan_included"]
    '\n    trial_free_grant: signup credit. plan_included: recurring plan allowance.\n    '

class SaveNotificationConfigInputTriggerKindConditionPredicate(TypedDict):
    metric: Literal["iu.percent_consumed"]
    '\n    "iu.percent_consumed" is the only ratified metric today (enum of one; additive to extend).\n    '
    op: Literal[">="]
    '\n    Upward comparator (enum of one): fires once at/above value; no prior state is stored.\n    '
    value: float
    '\n    Threshold percentage the metric is compared against; must be greater than 0 and at most 100.\n    '

class SaveNotificationConfigInputTriggerKindCondition(TypedDict):
    kind: Literal["condition"]
    '\n    Fires when predicate crosses, not on a schedule.\n    '
    predicate: SaveNotificationConfigInputTriggerKindConditionPredicate
    '\n    The typed condition this trigger evaluates.\n    '

class SaveNotificationConfigInputTriggerKindSchedule(TypedDict):
    kind: Literal["schedule"]
    '\n    Fires on a schedule. Not creatable/patchable here -- rejected; only managed subscriptions use it.\n    '
    schedule: str
    '\n    Cron-shaped schedule expression.\n    '
    timezone: str
    '\n    IANA timezone, explicit and required.\n    '

class SaveNotificationConfigRequestEventSubscriptionReporting(TypedDict):
    mode: Literal["interim_and_final", "final_only"]
    '\n    Whether reporting sends interim revisions as well as the required final revision.\n    '
    finalDelivery: Literal["always"]
    '\n    Final reporting revisions are always delivered.\n    '

class SaveNotificationConfigInputEventSubscriptionActionPatch(TypedDict):
    action: Literal["patch"]
    '\n    Change one existing event subscription.\n    '
    subscriptionId: str
    '\n    ID of the event subscription to change.\n    '
    endpointId: NotRequired[str]
    '\n    Replacement verified webhook endpoint ID.\n    '
    enabled: NotRequired[bool]
    '\n    Whether this subscription can receive events.\n    '
    reporting: NotRequired[SaveNotificationConfigRequestEventSubscriptionReporting]
    '\n    Replacement reporting-revision delivery mode.\n    '

class SaveNotificationConfigRequestEventSubscriptionSubscriptionDelivery(TypedDict):
    mode: Literal["every_update"]
    '\n    Send every update that this event category permits.\n    '

class SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryCampaign(TypedDict):
    endpointId: str
    '\n    ID of the verified webhook endpoint owned by this agent.\n    '
    delivery: SaveNotificationConfigRequestEventSubscriptionSubscriptionDelivery
    '\n    How often this subscription sends permitted updates.\n    '
    category: Literal["campaign"]
    '\n    Subscribe to campaign progress and Pulse verdict changes.\n    '

class SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryIndicators(TypedDict):
    endpointId: str
    '\n    ID of the verified webhook endpoint owned by this agent.\n    '
    delivery: SaveNotificationConfigRequestEventSubscriptionSubscriptionDelivery
    '\n    How often this subscription sends permitted updates.\n    '
    category: Literal["indicators"]
    '\n    Subscribe to indicators.changed: sent when a package\'s seller indicators change.\n    '

class SaveNotificationConfigRequestEventSubscriptionSubscriptionReporting(TypedDict):
    mode: Literal["interim_and_final", "final_only"]
    '\n    Whether reporting sends interim revisions as well as the required final revision.\n    '
    finalDelivery: Literal["always"]
    '\n    Final reporting revisions are always delivered.\n    '

class SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryReporting(TypedDict):
    endpointId: str
    '\n    ID of the verified webhook endpoint owned by this agent.\n    '
    delivery: SaveNotificationConfigRequestEventSubscriptionSubscriptionDelivery
    '\n    How often this subscription sends permitted updates.\n    '
    category: Literal["reporting"]
    '\n    Subscribe to reporting-revision updates.\n    '
    reporting: SaveNotificationConfigRequestEventSubscriptionSubscriptionReporting
    '\n    Which reporting revisions to send.\n    '

class SaveNotificationConfigInputEventSubscriptionActionCreate(TypedDict):
    action: Literal["create"]
    '\n    Create one event subscription.\n    '
    subscription: SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryReporting | SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryCampaign | SaveNotificationConfigInputEventSubscriptionActionCreateSubscriptionCategoryIndicators
    '\n    The category and verified endpoint to subscribe.\n    '

class SaveNotificationConfigInput(TypedDict):
    eventSubscription: NotRequired[SaveNotificationConfigInputEventSubscriptionActionCreate | SaveNotificationConfigInputEventSubscriptionActionPatch | SaveNotificationConfigInputEventSubscriptionActionDelete]
    '\n    Manage one agent-owned V3 event subscription through a verified endpoint.\n    '
    removePushDeviceId: NotRequired[str]
    '\n    Remove one of your own push devices (pushDeviceId from get). Alone.\n    '
    subscriptionId: NotRequired[str]
    '\n    Existing subscription to patch. Omit to create a new one.\n    '
    enabled: NotRequired[bool]
    '\n    Enable/disable. Create defaults true. Disabling a non-disableable subscription is rejected.\n    '
    scope: NotRequired[SaveNotificationConfigInputScopeValue]
    '\n    What this subscription is about. Required on create; fixed after that.\n    '
    content: NotRequired[SaveNotificationConfigInputContent]
    '\n    What kind of notice this is and how it renders. Required on create; fixed after that.\n    '
    trigger: NotRequired[SaveNotificationConfigInputTriggerKindSchedule | SaveNotificationConfigInputTriggerKindCondition]
    '\n    What fires this. Runtime support is not yet available.\n    '
    routeIds: NotRequired[list[Literal["email", "slack", "webhook"]]]
    '\n    Delivery channels, at most once each; empty means framework-default routing. Patchable if editable.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksWithReportingAndReportingFinalDeliveryAndReportingModeReporting(TypedDict):
    mode: Literal["interim_and_final", "final_only"]
    finalDelivery: Literal["always"]

class SaveNotificationConfigResultActionCreatedAndUpdatedOutcomeReadbackConfig(TypedDict):
    pass

class SaveNotificationConfigResultActionCreatedAndUpdatedOutcomeReadback(TypedDict):
    outcome: Literal["readback"]
    action: Literal["created", "updated"]
    subscriptionId: str
    config: SaveNotificationConfigResultActionCreatedAndUpdatedOutcomeReadbackConfig

class SaveNotificationConfigResultActionCreatedAndUpdatedWithReadbackAndWarning(TypedDict):
    outcome: Literal["readback_unavailable"]
    action: Literal["created", "updated"]
    subscriptionId: str
    config: None
    warning: Literal["created_but_readback_unavailable", "updated_but_readback_unavailable"]
    readback: Literal["unavailable"]

class SaveNotificationConfigResultOutcomePushDeviceRemovedPushDevice(TypedDict):
    pushDeviceId: str
    kind: Literal["web_push", "apns", "fcm"]
    label: str
    registeredAt: str
    lastDeliveredAt: str | None

class SaveNotificationConfigResultOutcomePushDeviceRemoved(TypedDict):
    outcome: Literal["push_device_removed"]
    pushDevice: SaveNotificationConfigResultOutcomePushDeviceRemovedPushDevice

class SaveNotificationConfigSuccessEventSubscriptionDelivery(TypedDict):
    mode: Literal["every_update"]

SaveNotificationConfigSuccessEventSubscriptionEndpointId: TypeAlias = str

class SaveNotificationConfigSuccessEventSubscriptionOwnerRegisteredBuyerAgent(TypedDict):
    kind: Literal["registered_buyer_agent"]
    principalId: str

SaveNotificationConfigSuccessEventSubscriptionSigningProfile: TypeAlias = Literal["standard_webhooks"]

class SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksCategoryCampaign(TypedDict):
    endpointId: SaveNotificationConfigSuccessEventSubscriptionEndpointId
    delivery: SaveNotificationConfigSuccessEventSubscriptionDelivery
    signingProfile: SaveNotificationConfigSuccessEventSubscriptionSigningProfile
    id: str
    owner: SaveNotificationConfigSuccessEventSubscriptionOwnerRegisteredBuyerAgent
    category: Literal["campaign"]
    enabled: bool

class SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksCategoryIndicators(TypedDict):
    endpointId: SaveNotificationConfigSuccessEventSubscriptionEndpointId
    delivery: SaveNotificationConfigSuccessEventSubscriptionDelivery
    signingProfile: SaveNotificationConfigSuccessEventSubscriptionSigningProfile
    id: str
    owner: SaveNotificationConfigSuccessEventSubscriptionOwnerRegisteredBuyerAgent
    category: Literal["indicators"]
    enabled: bool

class SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksWithReportingAndReportingFinalDeliveryAndReportingMode(TypedDict):
    endpointId: SaveNotificationConfigSuccessEventSubscriptionEndpointId
    delivery: SaveNotificationConfigSuccessEventSubscriptionDelivery
    signingProfile: SaveNotificationConfigSuccessEventSubscriptionSigningProfile
    id: str
    owner: SaveNotificationConfigSuccessEventSubscriptionOwnerRegisteredBuyerAgent
    category: Literal["reporting"]
    reporting: SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksWithReportingAndReportingFinalDeliveryAndReportingModeReporting
    enabled: bool

class SaveNotificationConfigResultActionCreatedAndUpdatedAndDeleted(TypedDict):
    outcome: Literal["event_subscription_saved"]
    action: Literal["created", "updated", "deleted"]
    eventSubscription: SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksWithReportingAndReportingFinalDeliveryAndReportingMode | SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksCategoryIndicators | SaveNotificationConfigResultActionCreatedAndUpdatedAndDeletedEventSubscriptionSigningProfileStandardWebhooksCategoryCampaign | None

SaveNotificationConfigResult: TypeAlias = "SaveNotificationConfigResultActionCreatedAndUpdatedOutcomeReadback | SaveNotificationConfigResultActionCreatedAndUpdatedWithReadbackAndWarning | SaveNotificationConfigResultActionCreatedAndUpdatedAndDeleted | SaveNotificationConfigResultOutcomePushDeviceRemoved"

class SavePlaybookInputActive(TypedDict):
    content: str
    '\n    Markdown: posture, packaging, selection guidance. Proposes Lessons for review.\n    '
    notes: NotRequired[str | None]
    '\n    Seller note retained with each V3 proposed Lesson. Not shown to buyers.\n    '

class SavePlaybookInputChangeLimits(TypedDict):
    priceBandPercent: float
    '\n    0-50: proposal agent price changes within this % of list apply at once.\n    '

class SavePlaybookInputLimitsRulesItemWhenLineItemBudgetBelow(TypedDict):
    amount: float
    '\n    Amount.\n    '
    currency: str
    '\n    ISO 4217.\n    '

class SavePlaybookInputLimitsRulesItemWhenPriceBelow(TypedDict):
    amount: float
    '\n    Amount.\n    '
    currency: str
    '\n    ISO 4217.\n    '

class SavePlaybookInputLimitsRulesItemWhen(TypedDict):
    lineItemBudgetBelow: NotRequired[SavePlaybookInputLimitsRulesItemWhenLineItemBudgetBelow]
    '\n    Line item budget below.\n    '
    discountPercentAbove: NotRequired[float]
    '\n    Discount off list above this percent.\n    '
    priceBelow: NotRequired[SavePlaybookInputLimitsRulesItemWhenPriceBelow]
    '\n    Offered price below.\n    '

class SavePlaybookInputMaterialCandidate(TypedDict):
    sourceMaterialId: str
    '\n    Source Material id returned by get(material).\n    '
    sourceRevision: int
    '\n    Exact immutable Material source revision reviewed.\n    '
    candidateId: str
    '\n    Stable candidate id returned by get(material).\n    '
    advertiserRef: NotRequired[str]
    '\n    Required exact advertiser scope for advertiser-confidential Material.\n    '

class SavePlaybookInputPricingFactsItemHintsFormatDimensionsItem(TypedDict):
    width: int
    '\n    Pixel width.\n    '
    height: int
    '\n    Pixel height.\n    '

class SavePlaybookInputPricingFactsItemHints(TypedDict):
    channels: NotRequired[list[str]]
    '\n    AdCP channel codes; any listed code may match.\n    '
    creativeTerms: NotRequired[list[str]]
    '\n    Creative terms; any listed value may match.\n    '
    publisherDomains: NotRequired[list[str]]
    '\n    Publisher domains; any listed value may match.\n    '
    countries: NotRequired[list[str]]
    '\n    ISO country codes; any listed value may match.\n    '
    advertiserVerticals: NotRequired[list[str]]
    '\n    Advertiser verticals; any listed value may match.\n    '
    seasonality: NotRequired[list[str]]
    '\n    Seasonal terms; any listed value may match.\n    '
    signalTags: NotRequired[list[str]]
    '\n    Signal tags; any listed value may match.\n    '
    placementTags: NotRequired[list[str]]
    '\n    Placement tags; any listed value may match.\n    '
    formatDimensions: NotRequired[list[SavePlaybookInputPricingFactsItemHintsFormatDimensionsItem]]
    '\n    Pixel sizes admitted by a selected canonical format option.\n    '

class SavePlaybookInputPricingFactsItemPricing(TypedDict):
    pricing_model: NotRequired[Literal["cpm", "vcpm", "cpc", "cpcv", "cpv", "cpp", "cpa", "revenue_share", "flat_rate", "time"]]
    '\n    AdCP pricing model this fact anchors.\n    '
    currency: NotRequired[str]
    '\n    ISO 4217 currency. Falls back to `pricing.currency`.\n    '
    floor_price: NotRequired[float]
    '\n    Hard minimum price when this fact applies.\n    '
    target_price: NotRequired[float]
    '\n    Preferred value price. Give this or floor_price.\n    '
    ceiling_price: NotRequired[float]
    '\n    Optional maximum price when this fact applies.\n    '

class SavePlaybookInputPricingFactsItem(TypedDict):
    id: str
    '\n    Stable id. Reuse to edit; a new id adds a fact.\n    '
    label: str
    '\n    Short display label.\n    '
    appliesWhen: str
    '\n    Natural-language applicability condition.\n    '
    hints: NotRequired[SavePlaybookInputPricingFactsItemHints]
    '\n    Preserve constraints returned by get(playbook) when replacing all facts.\n    '
    scope: NotRequired[Literal["all_inventory"]]
    '\n    all_inventory: applies to every product, in pricing.currency. Needs a currency and no hints.\n    '
    pricing: SavePlaybookInputPricingFactsItemPricing
    '\n    The price this fact anchors.\n    '
    strength: NotRequired[Literal["hard_floor", "default", "guidance"]]
    '\n    hard_floor must not be undercut; default is preferred; guidance is advisory.\n    '
    provenance: NotRequired[str]
    '\n    Where this fact came from, e.g. a rate-card page.\n    '
    notes: NotRequired[str]
    '\n    Rationale or caveats for operators.\n    '

class SavePlaybookInputPricing(TypedDict):
    currency: NotRequired[str]
    '\n    Default ISO 4217 currency for facts that omit one.\n    '
    facts: NotRequired[list[SavePlaybookInputPricingFactsItem]]
    '\n    The complete fact list — anything omitted is removed.\n    '

SavePlaybookRequestDiscountsRemoveItemHouseDomain: TypeAlias = str

class SavePlaybookInputDiscountsRemoveItem(TypedDict):
    houseDomain: SavePlaybookRequestDiscountsRemoveItemHouseDomain
    '\n    Domain of the rule to remove, exactly as it is stored.\n    '
    scope: Literal["brand", "operator"]
    '\n    brand: the buy\'s advertiser brand. operator: its buying agency.\n    '
    expectedUpdatedAt: NotRequired[str]
    '\n    The updatedAt you read; a rule that changed or is gone returns CONFLICT.\n    '

SavePlaybookRequestDiscountsRulesItemHouseDomain: TypeAlias = str

class SavePlaybookInputDiscountsRulesItem(TypedDict):
    houseDomain: SavePlaybookRequestDiscountsRulesItemHouseDomain
    '\n    Buyer domain the rule keys to, e.g. nike.com. Covers its family.\n    '
    scope: Literal["brand", "operator"]
    '\n    brand: the buy\'s advertiser brand. operator: its buying agency.\n    '
    discountPercent: float
    '\n    Percent off the quote, 0-100. Never priced below wholesale cost.\n    '
    notes: NotRequired[str | None]
    '\n    Operator note. Omit to keep the current note; null clears it.\n    '
    expectedUpdatedAt: NotRequired[str | None]
    '\n    Precondition. null: the rule must not exist yet. A timestamp: the updatedAt you read; a rule that changed returns CONFLICT. Omit to set it regardless.\n    '

class SavePlaybookInputDiscounts(TypedDict):
    rules: NotRequired[list[SavePlaybookInputDiscountsRulesItem]]
    '\n    Rules to set. Keyed by domain+scope; unmentioned rules are untouched.\n    '
    remove: NotRequired[list[SavePlaybookInputDiscountsRemoveItem]]
    '\n    Rules to delete. Name the domain and scope of each.\n    '

SavePlaybookRequestLimitsRulesItemHouseDomain: TypeAlias = str

class SavePlaybookInputLimitsRulesItem(TypedDict):
    id: NotRequired[str]
    '\n    From get(playbook) to replace that rule; omit to add.\n    '
    houseDomain: SavePlaybookRequestLimitsRulesItemHouseDomain | None
    '\n    Buyer house, e.g. nike.com; null for every buyer.\n    '
    scope: Literal["brand", "operator"] | None
    '\n    Axis of houseDomain; null when it is null.\n    '
    productIds: list[str] | None
    '\n    Wholesale product ids; null for all.\n    '
    execution: Literal["standard", "custom"] | None
    '\n    null for either.\n    '
    outcome: Literal["needs_approval", "never"]
    '\n    needs_approval: you approve first. never: not offered.\n    '
    when: SavePlaybookInputLimitsRulesItemWhen
    '\n    Holds when every condition named holds. Name at least one.\n    '

class SavePlaybookInputLimits(TypedDict):
    rules: list[SavePlaybookInputLimitsRulesItem]
    '\n    Rules to set; unmentioned rules stay.\n    '
    remove: NotRequired[list[str]]
    '\n    Rule ids to delete.\n    '

class SavePlaybookInput(TypedDict):
    materialCandidate: NotRequired[SavePlaybookInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    active: NotRequired[SavePlaybookInputActive]
    '\n    V3 proposes Lessons for review. Omit to keep the current guidance.\n    '
    pricing: NotRequired[SavePlaybookInputPricing]
    '\n    Replaces the whole fact list. Omit to leave pricing as-is.\n    '
    discounts: NotRequired[SavePlaybookInputDiscounts]
    '\n    Brand/operator rate-card discounts. Per-rule, not whole-list.\n    '
    limits: NotRequired[SavePlaybookInputLimits]
    '\n    What your agent may offer a buyer; the strictest matching rule wins. A person sets these.\n    '
    changeLimits: NotRequired[SavePlaybookInputChangeLimits]
    '\n    A person\'s limits on proposal agent catalog changes. Send alone.\n    '
    sourceMaterialId: NotRequired[str]
    '\n    Library file (mat_ id) this change was read from.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Repeat with the key approval_required returned to read the outcome.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SavePlaybookSuccessLessonsProposedLessonsProposedItemScope(TypedDict):
    kind: Literal["all_briefs", "advertiser", "buyer", "category", "channel", "market"]

class SavePlaybookSuccessLessonsProposedLessonsProposedItem(TypedDict):
    lessonId: str
    revision: int
    status: Literal["proposed"]
    scope: SavePlaybookSuccessLessonsProposedLessonsProposedItemScope
    sellerWords: str

SavePlaybookSuccessLessonsProposedPlaybook: TypeAlias = dict[str, JsonValue]

class SavePlaybookSuccessLessonsProposed(TypedDict):
    outcome: Literal["lessons_proposed"]
    activeUnchanged: Literal[True]
    lessonsProposed: list[SavePlaybookSuccessLessonsProposedLessonsProposedItem]
    deprecated: Literal[True]
    partial: NotRequired[Literal["review_remaining_playbook_manually"]]
    notesHandling: NotRequired[Literal["attached_to_proposals"]]
    proposalNote: NotRequired[str]
    playbook: SavePlaybookSuccessLessonsProposedPlaybook

SavePlaybookSuccessSavePlaybookSuccessLessonsProposed: TypeAlias = SavePlaybookSuccessLessonsProposed

SavePlaybookSuccessSavePlaybookSuccessLessonsProposedLessonsProposedItem: TypeAlias = SavePlaybookSuccessLessonsProposedLessonsProposedItem

SavePlaybookSuccessSavePlaybookSuccessLessonsProposedPlaybook: TypeAlias = SavePlaybookSuccessLessonsProposedPlaybook

SavePlaybookSuccessSavePlaybookSuccessSavedPlaybook: TypeAlias = dict[str, JsonValue]

class SavePlaybookSuccessSavePlaybookSuccessSaved(TypedDict):
    outcome: Literal["saved"]
    playbook: SavePlaybookSuccessSavePlaybookSuccessSavedPlaybook
    createdVersion: NotRequired[float]
    replacedVersion: NotRequired[float | None]

SavePlaybookSuccessSellerSaveCandidateReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SavePlaybookSuccessSellerSaveCandidateReplayed(TypedDict):
    outcome: Literal["candidate_replayed"]
    action: Literal["unchanged"]
    idempotentReplay: Literal[True]
    materialReceipt: SavePlaybookSuccessSellerSaveCandidateReplayedMaterialReceipt

SavePlaybookSuccessSellerSaveCatalogChangeApprovalRequiredApproval: TypeAlias = dict[str, JsonValue]

class SavePlaybookSuccessSellerSaveCatalogChangeApprovalRequired(TypedDict):
    outcome: Literal["approval_required"]
    action: Literal["approval_required"]
    message: str
    approval: SavePlaybookSuccessSellerSaveCatalogChangeApprovalRequiredApproval
    idempotencyKey: str

SavePlaybookSuccessSellerSaveReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SavePlaybookSuccessSellerSaveReplayed(TypedDict):
    outcome: Literal["save_replayed"]
    action: Literal["unchanged"]
    destinationSaveReplayed: Literal[False]
    materialReceipt: SavePlaybookSuccessSellerSaveReplayedMaterialReceipt

SavePlaybookResult: TypeAlias = "SavePlaybookSuccessLessonsProposed | SavePlaybookSuccessSavePlaybookSuccessSaved | SavePlaybookSuccessSellerSaveCatalogChangeApprovalRequired | SavePlaybookSuccessSellerSaveCandidateReplayed | SavePlaybookSuccessSellerSaveReplayed"

class SavePrimeFunctionInputOutputs(TypedDict):
    recordType: Literal["fact", "event"] | None
    '\n    fact, event or null for none.\n    '

class SavePrimeFunctionInputTriggerKindEvent(TypedDict):
    kind: Literal["event"]
    '\n    Runs when a platform event happens.\n    '
    eventTypes: list[Literal["creative.rejected", "creative.changes_requested", "media_buy.source_rejected", "media_buy.stuck", "proposals.received"]]
    '\n    One to 10 exact event names. No wildcards, no repeats.\n    '

class SavePrimeFunctionInputTriggerKindScheduleScheduleKindAt(TypedDict):
    kind: Literal["at"]
    '\n    One run at a set time.\n    '
    runAt: str
    '\n    When to run, an ISO 8601 time with an offset.\n    '

class SavePrimeFunctionInputTriggerKindScheduleScheduleKindCron(TypedDict):
    kind: Literal["cron"]
    '\n    A cron schedule.\n    '
    expression: str
    '\n    A cron expression, at most every 15 minutes.\n    '
    timezone: str
    '\n    An IANA timezone, such as America/New_York.\n    '

class SavePrimeFunctionInputTriggerKindScheduleScheduleKindEvery(TypedDict):
    kind: Literal["every"]
    '\n    A fixed interval.\n    '
    intervalMinutes: int
    '\n    Minutes between runs, 15 or more.\n    '

class SavePrimeFunctionInputTriggerKindSchedule(TypedDict):
    kind: Literal["schedule"]
    '\n    Runs on a schedule.\n    '
    schedule: SavePrimeFunctionInputTriggerKindScheduleScheduleKindCron | SavePrimeFunctionInputTriggerKindScheduleScheduleKindEvery | SavePrimeFunctionInputTriggerKindScheduleScheduleKindAt
    '\n    A cron expression, an interval or a single time.\n    '

class SavePrimeFunctionInputTriggerKindWebhook(TypedDict):
    kind: Literal["webhook"]
    '\n    Runs when a signed webhook arrives.\n    '

class SavePrimeFunctionInput(TypedDict):
    id: NotRequired[str]
    '\n    The function to change. Omit to propose a new one. With expectedVersion and the propose fields, proposes a new version; with state alone, pauses or resumes it.\n    '
    expectedVersion: NotRequired[int]
    '\n    version from the last read, with id, when proposing a new version. A stale one is refused.\n    '
    state: NotRequired[Literal["paused", "active"]]
    '\n    paused stops it at once. active resumes it: a person’s pause at once, by an administrator; after five failed runs, once an administrator approves it on our site.\n    '
    workspaceFileId: NotRequired[str]
    '\n    The workspace file (a .py file of at most 256 KB) the function runs: in its Project’s workspace, or the account’s when it has no Project. One over 5,000 lines fails Apostra’s review. Required to propose.\n    '
    workspaceRevision: NotRequired[int]
    '\n    The file revision it pins. A function never follows a newer revision. Required to propose.\n    '
    trigger: NotRequired[SavePrimeFunctionInputTriggerKindSchedule | SavePrimeFunctionInputTriggerKindEvent | SavePrimeFunctionInputTriggerKindWebhook]
    '\n    What starts a run: {kind:"schedule", schedule} with {kind:"cron", expression, timezone}, {kind:"every", intervalMinutes} (15 or more) or {kind:"at", runAt}; {kind:"event", eventTypes} (1 to 10 exact event names); or {kind:"webhook"}. Required to propose.\n    '
    advertiserId: NotRequired[str]
    '\n    The one advertiser it runs for. Or send advertiserIds.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    An account-level function’s advertisers, 1 to 20. Or send advertiserId.\n    '
    projectId: NotRequired[str]
    '\n    The Project (Mission) it works for and posts in, required to propose except on a seat binding: that advertiser’s, or an account-level Project holding every named advertiser. Work across a whole advertiser goes in a standing Mission for it.\n    '
    seat: NotRequired[str]
    '\n    Reserved for Apostra’s own account; always null on yours, and a proposal that sets it is refused.\n    '
    outputs: NotRequired[SavePrimeFunctionInputOutputs]
    '\n    The one memory record type a run may save (fact or event), or null for none. Required to propose.\n    '
    reason: NotRequired[str]
    '\n    Why the person asked for this function.\n    '
    idempotencyKey: NotRequired[str]
    '\n    New function only: unique key that makes a retried proposal find the first function and its approval.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SavePrimeFunctionResultActionApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SavePrimeFunctionSuccessAgentApproval(TypedDict):
    id: str
    '\n    Approval id.\n    '
    kind: str
    '\n    Kind of sensitive action, for example `buyer_child_account.create`.\n    '
    state: Literal["pending", "executing", "succeeded", "failed", "rejected", "expired"]
    '\n    `pending` waits for a person; `executing` was approved and is running; `succeeded`, `failed`, `rejected` and `expired` are final.\n    '
    targetCustomerId: str
    '\n    Account the action applies to.\n    '
    requiredRole: Literal["WRITE", "ADMIN", "SUPER_ADMIN"] | None
    '\n    Role the approver must hold on the account. `WRITE` is write access: a member who can save changes. `ADMIN` is an administrator of the account.\n    '
    summary: str | None
    '\n    What will happen, in one line. Null once the approval is final.\n    '
    url: str
    '\n    Page on our site where a signed-in person approves or rejects the request.\n    '
    createdAt: str
    expiresAt: str
    decidedAt: str | None
    completedAt: str | None
    resultReference: dict[str, str | float | bool] | None
    '\n    Reference to the result once succeeded.\n    '
    failureCode: str | None
    '\n    Reason code when the action failed.\n    '

class SavePrimeFunctionSuccessPrimeFunctionOutputs(TypedDict):
    recordType: Literal["fact", "event"] | None

class SavePrimeFunctionSuccessPrimeFunctionReviewFinding(TypedDict):
    severity: Literal["critical", "high", "medium", "low"]
    category: Literal["security", "correctness", "operability", "privacy"]
    line: int | None
    message: str

class SavePrimeFunctionSuccessPrimeFunctionReviewUsage(TypedDict):
    modelTokens: int
    sandboxSeconds: float

class SavePrimeFunctionSuccessPrimeFunctionReview(TypedDict):
    status: Literal["pending", "passed", "failed"]
    ruleSetVersion: str
    reviewedAt: str | None
    findings: list[SavePrimeFunctionSuccessPrimeFunctionReviewFinding]
    usage: SavePrimeFunctionSuccessPrimeFunctionReviewUsage
    ius: float | None

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindEvent(TypedDict):
    kind: Literal["event"]
    '\n    Runs when a platform event happens.\n    '
    eventTypes: list[Literal["creative.rejected", "creative.changes_requested", "media_buy.source_rejected", "media_buy.stuck", "proposals.received"]]
    '\n    One to 10 exact event names. No wildcards, no repeats.\n    '

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindAt(TypedDict):
    kind: Literal["at"]
    '\n    One run at a set time.\n    '
    runAt: str
    '\n    When to run, an ISO 8601 time with an offset.\n    '

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindCron(TypedDict):
    kind: Literal["cron"]
    '\n    A cron schedule.\n    '
    expression: str
    '\n    A cron expression, at most every 15 minutes.\n    '
    timezone: str
    '\n    An IANA timezone, such as America/New_York.\n    '

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindEvery(TypedDict):
    kind: Literal["every"]
    '\n    A fixed interval.\n    '
    intervalMinutes: int
    '\n    Minutes between runs, 15 or more.\n    '

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindSchedule(TypedDict):
    kind: Literal["schedule"]
    '\n    Runs on a schedule.\n    '
    schedule: SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindCron | SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindEvery | SavePrimeFunctionSuccessPrimeFunctionTriggerKindScheduleScheduleKindAt
    '\n    A cron expression, an interval or a single time.\n    '

class SavePrimeFunctionSuccessPrimeFunctionTriggerKindWebhook(TypedDict):
    kind: Literal["webhook"]
    '\n    Runs when a signed webhook arrives.\n    '

class SavePrimeFunctionSuccessPrimeFunction(TypedDict):
    id: str
    accountId: str
    advertiserId: str | None
    advertiserIds: list[str] | None
    projectId: str | None
    seat: str | None
    workspaceFileId: str | None
    workspaceRevision: int
    contentSha256: str
    interpreter: Literal["python3"]
    trigger: SavePrimeFunctionSuccessPrimeFunctionTriggerKindSchedule | SavePrimeFunctionSuccessPrimeFunctionTriggerKindEvent | SavePrimeFunctionSuccessPrimeFunctionTriggerKindWebhook
    accountableUserId: str | None
    outputs: SavePrimeFunctionSuccessPrimeFunctionOutputs
    state: Literal["pending_approval", "active", "paused", "disabled"]
    pausedReason: Literal["by_person", "accountable_person_left"] | None
    disabledReason: Literal["consecutive_failures", "script_unavailable", "script_changed", "declined", "review_failed"] | None
    consecutiveFailures: int
    version: int
    approvalId: str | None
    webhook: None
    lastRun: None
    proposedByAgentId: str | None
    approvedByUserId: str | None
    approvedAt: str | None
    createdAt: str
    updatedAt: str
    review: SavePrimeFunctionSuccessPrimeFunctionReview | None

class SavePrimeFunctionResultActionApprovalRequired(TypedDict):
    action: Literal["approval_required"]
    message: str
    approval: SavePrimeFunctionSuccessAgentApproval
    approvers: NotRequired[list[SavePrimeFunctionResultActionApprovalRequiredApproversItem]]
    '\n    The account\'s direct administrators who can approve, when the caller cannot (Apostra staff, or an agent or service token acting with no person present). email is null when no person is behind the call. Absent when the caller can approve; never empty.\n    '
    primeFunction: SavePrimeFunctionSuccessPrimeFunction

class SavePrimeFunctionResultKindPrimeFunction(TypedDict):
    kind: Literal["prime_function"]
    object: SavePrimeFunctionSuccessPrimeFunction

SavePrimeFunctionResult: TypeAlias = "SavePrimeFunctionResultKindPrimeFunction | SavePrimeFunctionResultActionApprovalRequired"

SaveProjectInput: TypeAlias = SaveMissionInput

SaveProjectInputBounds: TypeAlias = SaveMissionInputBounds

SaveProjectInputBoundsBudget: TypeAlias = SaveMissionInputBoundsBudget

SaveProjectInputBoundsBudgetAllocationsValue: TypeAlias = SaveMissionInputBoundsBudgetAllocationsValue

SaveProjectInputBoundsBudgetPeriodsItem: TypeAlias = SaveMissionInputBoundsBudgetPeriodsItem

SaveProjectInputBoundsChannels: TypeAlias = SaveMissionInputBoundsChannels

SaveProjectInputBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionInputBoundsChannelsMixTargetsValue

SaveProjectInputBoundsFlight: TypeAlias = SaveMissionInputBoundsFlight

SaveProjectInputBoundsLimits: TypeAlias = SaveMissionInputBoundsLimits

class SaveProjectInputBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveProjectInputBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionRequestBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveProjectInputBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

class SaveProjectInputBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionRequestBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveProjectInputBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionRequestBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionRequestBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionRequestBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionRequestBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveProjectInputBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveProjectInputBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveProjectInputBoundsTargets: TypeAlias = SaveMissionInputBoundsTargets

SaveProjectInputCanvas: TypeAlias = SaveMissionInputCanvas

SaveProjectInputCanvasDraft: TypeAlias = SaveMissionInputCanvasDraft

SaveProjectInputCanvasPatchItem: TypeAlias = SaveMissionInputCanvasPatchItem

SaveProjectInputCanvasSummary: TypeAlias = SaveMissionInputCanvasSummary

SaveProjectInputDetach: TypeAlias = SaveMissionInputDetach

class SaveProjectInputPlanStepsItemRepeat(TypedDict):
    on: list[Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]]
    '\n    The weekdays it comes back on; dueAt is on one of them.\n    '
    until: NotRequired[str]
    '\n    The last date, or omit it for none.\n    '

class SaveProjectInputPlanStepsItemWaitingOn(TypedDict):
    party: Literal["person", "partner", "agent"]
    '\n    person: a person on the Project. partner: the sellers. agent: the Prime.\n    '

class SaveProjectInputPlanStepsItem(TypedDict):
    title: str
    '\n    One line. It never changes afterwards.\n    '
    waitingOn: SaveProjectInputPlanStepsItemWaitingOn
    '\n    Who the step waits on.\n    '
    dueAt: NotRequired[str]
    '\n    The planned date, YYYY-MM-DD in UTC.\n    '
    stepType: NotRequired[Literal["account-ready", "align-objective", "gather-materials", "research-past-campaigns", "write-brief", "send-brief", "collect-answers", "another-round", "decide-plan-split", "place-buys", "creatives", "measurement", "launch", "first-report", "outcome-data", "optimise", "wrap-up"]]
    '\n    Its type, when it has one.\n    '
    doneWhen: NotRequired[str]
    '\n    What ends the step, one line.\n    '
    repeat: NotRequired[SaveProjectInputPlanStepsItemRepeat]
    '\n    Makes the step a weekly routine: it comes back on these weekdays, starting on dueAt.\n    '

class SaveProjectInputSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    '\n    The Project is for an advertiser.\n    '
    id: SaveMissionRequestSpaceId
    '\n    The advertiser; the same as sending advertiserId.\n    '

class SaveProjectInputSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    '\n    The Project works a desk of one of Apostra\'s own accounts.\n    '
    key: str
    '\n    The desk\'s product-map key, such as commercial/france. Only in one of Apostra\'s own accounts, and set by a staff member\'s approval.\n    '

SaveProjectRequestAttach: TypeAlias = SaveMissionRequestAttach

SaveProjectRequestAttachmentsItem: TypeAlias = SaveMissionRequestAttachmentsItem

SaveProjectResultActionApprovalRequired: TypeAlias = SaveMissionResultActionApprovalRequired

SaveProjectResultActionApprovalRequiredApproversItem: TypeAlias = SaveMissionResultActionApprovalRequiredApproversItem

SaveProjectResultActionPreview: TypeAlias = SaveMissionResultActionPreview

SaveProjectResultKindProject: TypeAlias = SaveMissionResultKindProject

SaveProjectResult: TypeAlias = "SaveProjectResultKindProject | SaveProjectResultActionApprovalRequired | SaveProjectResultActionPreview"

SaveProjectResultKindProjectCanvas: TypeAlias = SaveMissionResultKindProjectCanvas

SaveProjectResultKindProjectCanvasVersion: TypeAlias = SaveMissionResultKindProjectCanvasVersion

SaveProjectSuccessAgentApproval: TypeAlias = SaveMissionSuccessAgentApproval

SaveProjectSuccessObject: TypeAlias = SaveMissionSuccessObject

SaveProjectSuccessObjectAdvertiserValue: TypeAlias = SaveMissionSuccessObjectAdvertiserValue

SaveProjectSuccessObjectAttachmentsItemFlightValue: TypeAlias = SaveMissionSuccessObjectAttachmentsItemFlightValue

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem

SaveProjectSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessObjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessObjectAttachmentsItemKindAudience: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindAudience

SaveProjectSuccessObjectAttachmentsItemKindCampaign: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindCampaign

SaveProjectSuccessObjectAttachmentsItemKindCatalog: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindCatalog

SaveProjectSuccessObjectAttachmentsItemKindConnection: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindConnection

SaveProjectSuccessObjectAttachmentsItemKindCreative: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindCreative

SaveProjectSuccessObjectAttachmentsItemKindExchange: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindExchange

SaveProjectSuccessObjectAttachmentsItemKindMaterial: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMaterial

SaveProjectSuccessObjectAttachmentsItemKindMediaBuy: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuy

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyCampaignValue: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyCampaignValue

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItem

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation

SaveProjectSuccessObjectAttachmentsItemKindMediaBuyInstallmentsValue: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsValue

SaveProjectSuccessObjectAttachmentsItemKindRfp: TypeAlias = SaveMissionSuccessObjectAttachmentsItemKindRfp

SaveProjectSuccessObjectAttachmentsItemPartnersItem: TypeAlias = SaveMissionSuccessObjectAttachmentsItemPartnersItem

SaveProjectSuccessObjectAttentionItem: TypeAlias = SaveMissionSuccessObjectAttentionItem

SaveProjectSuccessObjectAutonomy: TypeAlias = SaveMissionSuccessObjectAutonomy

SaveProjectSuccessObjectAutonomyQuality: TypeAlias = SaveMissionSuccessObjectAutonomyQuality

SaveProjectSuccessObjectBounds: TypeAlias = SaveMissionSuccessObjectBounds

SaveProjectSuccessObjectBoundsApprovalValue: TypeAlias = SaveMissionSuccessObjectBoundsApprovalValue

SaveProjectSuccessObjectBoundsBudget: TypeAlias = SaveMissionSuccessObjectBoundsBudget

SaveProjectSuccessObjectBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessObjectBoundsBudgetAllocationsValue

SaveProjectSuccessObjectBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessObjectBoundsBudgetPeriodsItem

SaveProjectSuccessObjectBoundsChannels: TypeAlias = SaveMissionSuccessObjectBoundsChannels

SaveProjectSuccessObjectBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessObjectBoundsChannelsMixTargetsValue

SaveProjectSuccessObjectBoundsFlight: TypeAlias = SaveMissionSuccessObjectBoundsFlight

SaveProjectSuccessObjectBoundsLimits: TypeAlias = SaveMissionSuccessObjectBoundsLimits

SaveProjectSuccessObjectBoundsTargets: TypeAlias = SaveMissionSuccessObjectBoundsTargets

SaveProjectSuccessObjectCreatedByValue: TypeAlias = SaveMissionSuccessObjectCreatedByValue

SaveProjectSuccessObjectIuUseValue: TypeAlias = SaveMissionSuccessObjectIuUseValue

SaveProjectSuccessObjectLead: TypeAlias = SaveMissionSuccessObjectLead

SaveProjectSuccessObjectParentProjectValue: TypeAlias = SaveMissionSuccessObjectParentProjectValue

SaveProjectSuccessObjectPendingBounds: TypeAlias = SaveMissionSuccessObjectPendingBounds

SaveProjectSuccessObjectPendingBoundsApprovalValue: TypeAlias = SaveMissionSuccessObjectPendingBoundsApprovalValue

SaveProjectSuccessObjectPendingBoundsBudget: TypeAlias = SaveMissionSuccessObjectPendingBoundsBudget

SaveProjectSuccessObjectPendingBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessObjectPendingBoundsBudgetAllocationsValue

SaveProjectSuccessObjectPendingBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessObjectPendingBoundsBudgetPeriodsItem

SaveProjectSuccessObjectPendingBoundsChannels: TypeAlias = SaveMissionSuccessObjectPendingBoundsChannels

SaveProjectSuccessObjectPendingBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessObjectPendingBoundsChannelsMixTargetsValue

SaveProjectSuccessObjectPendingBoundsFlight: TypeAlias = SaveMissionSuccessObjectPendingBoundsFlight

SaveProjectSuccessObjectPendingBoundsLimits: TypeAlias = SaveMissionSuccessObjectPendingBoundsLimits

SaveProjectSuccessObjectPendingBoundsTargets: TypeAlias = SaveMissionSuccessObjectPendingBoundsTargets

SaveProjectSuccessObjectPlanValue: TypeAlias = SaveMissionSuccessObjectPlanValue

SaveProjectSuccessObjectPlanValueNextValue: TypeAlias = SaveMissionSuccessObjectPlanValueNextValue

SaveProjectSuccessObjectProgress: TypeAlias = SaveMissionSuccessObjectProgress

SaveProjectSuccessObjectProgressGoalValue: TypeAlias = SaveMissionSuccessObjectProgressGoalValue

SaveProjectSuccessObjectSpendDataThrough: TypeAlias = SaveMissionSuccessObjectSpendDataThrough

SaveProjectSuccessObjectSpendValue: TypeAlias = SaveMissionSuccessObjectSpendValue

SaveProjectSuccessObjectUsedHere: TypeAlias = SaveMissionSuccessObjectUsedHere

SaveProjectSuccessObjectUsedHereAudiences: TypeAlias = SaveMissionSuccessObjectUsedHereAudiences

SaveProjectSuccessObjectUsedHereAudiencesItemsItem: TypeAlias = SaveMissionSuccessObjectUsedHereAudiencesItemsItem

SaveProjectSuccessObjectUsedHereCatalogs: TypeAlias = SaveMissionSuccessObjectUsedHereCatalogs

SaveProjectSuccessObjectUsedHereCatalogsItemsItem: TypeAlias = SaveMissionSuccessObjectUsedHereCatalogsItemsItem

SaveProjectSuccessObjectUsedHereCreatives: TypeAlias = SaveMissionSuccessObjectUsedHereCreatives

SaveProjectSuccessObjectUsedHereCreativesItemsItem: TypeAlias = SaveMissionSuccessObjectUsedHereCreativesItemsItem

SaveProjectSuccessObjectViewerCan: TypeAlias = SaveMissionSuccessObjectViewerCan

SaveProjectSuccessProject: TypeAlias = SaveMissionSuccessProject

SaveProjectSuccessProjectAdvertiserValue: TypeAlias = SaveMissionSuccessProjectAdvertiserValue

SaveProjectSuccessProjectAttachmentsItemFlightValue: TypeAlias = SaveMissionSuccessProjectAttachmentsItemFlightValue

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemKindAudience: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindAudience

SaveProjectSuccessProjectAttachmentsItemKindCampaign: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindCampaign

SaveProjectSuccessProjectAttachmentsItemKindCatalog: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindCatalog

SaveProjectSuccessProjectAttachmentsItemKindConnection: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindConnection

SaveProjectSuccessProjectAttachmentsItemKindCreative: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindCreative

SaveProjectSuccessProjectAttachmentsItemKindExchange: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindExchange

SaveProjectSuccessProjectAttachmentsItemKindMaterial: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMaterial

SaveProjectSuccessProjectAttachmentsItemKindMediaBuy: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuy

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyCampaignValue: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyCampaignValue

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue

SaveProjectSuccessProjectAttachmentsItemKindRfp: TypeAlias = SaveMissionSuccessProjectAttachmentsItemKindRfp

SaveProjectSuccessProjectAttachmentsItemPartnersItem: TypeAlias = SaveMissionSuccessProjectAttachmentsItemPartnersItem

SaveProjectSuccessProjectAttentionItem: TypeAlias = SaveMissionSuccessProjectAttentionItem

SaveProjectSuccessProjectAutonomy: TypeAlias = SaveMissionSuccessProjectAutonomy

SaveProjectSuccessProjectAutonomyQuality: TypeAlias = SaveMissionSuccessProjectAutonomyQuality

SaveProjectSuccessProjectBounds: TypeAlias = SaveMissionSuccessProjectBounds

SaveProjectSuccessProjectBoundsApprovalValue: TypeAlias = SaveMissionSuccessProjectBoundsApprovalValue

SaveProjectSuccessProjectBoundsBudget: TypeAlias = SaveMissionSuccessProjectBoundsBudget

SaveProjectSuccessProjectBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessProjectBoundsBudgetAllocationsValue

SaveProjectSuccessProjectBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessProjectBoundsBudgetPeriodsItem

SaveProjectSuccessProjectBoundsChannels: TypeAlias = SaveMissionSuccessProjectBoundsChannels

SaveProjectSuccessProjectBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessProjectBoundsChannelsMixTargetsValue

SaveProjectSuccessProjectBoundsFlight: TypeAlias = SaveMissionSuccessProjectBoundsFlight

SaveProjectSuccessProjectBoundsLimits: TypeAlias = SaveMissionSuccessProjectBoundsLimits

SaveProjectSuccessProjectBoundsTargets: TypeAlias = SaveMissionSuccessProjectBoundsTargets

SaveProjectSuccessProjectCreatedByValue: TypeAlias = SaveMissionSuccessProjectCreatedByValue

SaveProjectSuccessProjectIuUseValue: TypeAlias = SaveMissionSuccessProjectIuUseValue

SaveProjectSuccessProjectLead: TypeAlias = SaveMissionSuccessProjectLead

SaveProjectSuccessProjectParentProjectValue: TypeAlias = SaveMissionSuccessProjectParentProjectValue

SaveProjectSuccessProjectPendingBounds: TypeAlias = SaveMissionSuccessProjectPendingBounds

SaveProjectSuccessProjectPendingBoundsApprovalValue: TypeAlias = SaveMissionSuccessProjectPendingBoundsApprovalValue

SaveProjectSuccessProjectPendingBoundsBudget: TypeAlias = SaveMissionSuccessProjectPendingBoundsBudget

SaveProjectSuccessProjectPendingBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessProjectPendingBoundsBudgetAllocationsValue

SaveProjectSuccessProjectPendingBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessProjectPendingBoundsBudgetPeriodsItem

SaveProjectSuccessProjectPendingBoundsChannels: TypeAlias = SaveMissionSuccessProjectPendingBoundsChannels

SaveProjectSuccessProjectPendingBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessProjectPendingBoundsChannelsMixTargetsValue

SaveProjectSuccessProjectPendingBoundsFlight: TypeAlias = SaveMissionSuccessProjectPendingBoundsFlight

SaveProjectSuccessProjectPendingBoundsLimits: TypeAlias = SaveMissionSuccessProjectPendingBoundsLimits

SaveProjectSuccessProjectPendingBoundsTargets: TypeAlias = SaveMissionSuccessProjectPendingBoundsTargets

SaveProjectSuccessProjectPlanValue: TypeAlias = SaveMissionSuccessProjectPlanValue

SaveProjectSuccessProjectPlanValueNextValue: TypeAlias = SaveMissionSuccessProjectPlanValueNextValue

SaveProjectSuccessProjectProgress: TypeAlias = SaveMissionSuccessProjectProgress

SaveProjectSuccessProjectProgressGoalValue: TypeAlias = SaveMissionSuccessProjectProgressGoalValue

SaveProjectSuccessProjectSpendDataThrough: TypeAlias = SaveMissionSuccessProjectSpendDataThrough

SaveProjectSuccessProjectSpendValue: TypeAlias = SaveMissionSuccessProjectSpendValue

SaveProjectSuccessProjectUsedHere: TypeAlias = SaveMissionSuccessProjectUsedHere

SaveProjectSuccessProjectUsedHereAudiences: TypeAlias = SaveMissionSuccessProjectUsedHereAudiences

SaveProjectSuccessProjectUsedHereAudiencesItemsItem: TypeAlias = SaveMissionSuccessProjectUsedHereAudiencesItemsItem

SaveProjectSuccessProjectUsedHereCatalogs: TypeAlias = SaveMissionSuccessProjectUsedHereCatalogs

SaveProjectSuccessProjectUsedHereCatalogsItemsItem: TypeAlias = SaveMissionSuccessProjectUsedHereCatalogsItemsItem

SaveProjectSuccessProjectUsedHereCreatives: TypeAlias = SaveMissionSuccessProjectUsedHereCreatives

SaveProjectSuccessProjectUsedHereCreativesItemsItem: TypeAlias = SaveMissionSuccessProjectUsedHereCreativesItemsItem

SaveProjectSuccessProjectViewerCan: TypeAlias = SaveMissionSuccessProjectViewerCan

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
