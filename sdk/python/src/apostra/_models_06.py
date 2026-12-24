# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict
from ._models_03 import (
    JsonValue,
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
    '\n    The Mission\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: NotRequired[float | None]
    '\n    The Mission\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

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

class SaveMissionInputLineOptionsItemOptionsItemProductsItem(TypedDict):
    productId: str
    '\n    Qualified ID returned by discovery. Pass it unchanged.\n    '
    inventorySourceId: NotRequired[str]
    '\n    Returned inventory source ID. Pass unchanged when present to keep modular products unambiguous.\n    '
    salesAgentId: NotRequired[str]
    '\n    Returned sales agent ID. Pass unchanged when present to preserve the selected seller route.\n    '
    pricingOptionId: NotRequired[str]
    '\n    Returned Product pricing option ID. Pass unchanged when present.\n    '
    productQueryId: str
    '\n    The `productQueryId` of the search that returned this product, the id `save_media_buy` takes. It is checked when you save: that search must list this product for this option\'s seller. A read returns no search id, so search again before you save a shortlist you read back.\n    '

class SaveMissionInputPlanStepsItemRepeat(TypedDict):
    on: list[Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]]
    '\n    The weekdays it comes back on; dueAt is on one of them.\n    '
    until: NotRequired[str]
    '\n    The last date, or omit it for none.\n    '

class SaveMissionInputPlanStepsItemWaitingOn(TypedDict):
    party: Literal["person", "partner", "agent"]
    '\n    person: a person on the Mission. partner: the sellers. agent: the Prime.\n    '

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
    size: NotRequired[Literal["micro", "small", "medium", "large"]]
    '\n    The size of the task the step is, set by whoever proposes the plan, so the Mission can show its estimated IUs. A step with no size is left out of the estimate and counted as unsized.\n    '
    repeat: NotRequired[SaveMissionInputPlanStepsItemRepeat]
    '\n    Makes the step a weekly routine: it comes back on these weekdays, starting on dueAt.\n    '

class SaveMissionInputSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    '\n    The Mission works a desk of one of Apostra\'s own accounts.\n    '
    key: str
    '\n    The desk\'s product-map key, such as commercial/france. Only in one of Apostra\'s own accounts, and set by a staff member\'s approval.\n    '

SaveMissionRequestAdvertiserId: TypeAlias = str

SaveMissionRequestAttachId: TypeAlias = str

SaveMissionRequestAttachKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog", "creative_collection"]

class SaveMissionRequestAttach(TypedDict):
    kind: SaveMissionRequestAttachKind
    '\n    What is attached: a campaign, media_buy, rfp (a buyer RFP), material, connection, a seller exchange, or an advertiser\'s creative, audience, catalog or creative_collection. Those four can be attached to several Missions; a campaign or RFP to one. A creative_collection is also linked to the Mission\'s campaigns.\n    '
    id: SaveMissionRequestAttachId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    relation: Literal["subject", "request", "response", "evidence", "outcome"]
    '\n    How the Mission relates to it: subject, request, response, evidence or outcome.\n    '

SaveMissionRequestAttachmentsItemId: TypeAlias = str

SaveMissionRequestAttachmentsItemKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog", "creative_collection"]

class SaveMissionRequestAttachmentsItem(TypedDict):
    kind: SaveMissionRequestAttachmentsItemKind
    '\n    What is attached: a campaign, media_buy, rfp (a buyer RFP), material, connection, a seller exchange, or an advertiser\'s creative, audience, catalog or creative_collection. Those four can be attached to several Missions; a campaign or RFP to one. A creative_collection is also linked to the Mission\'s campaigns.\n    '
    id: SaveMissionRequestAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    relation: Literal["subject", "request", "response", "evidence", "outcome"]
    '\n    How the Mission relates to it: subject, request, response, evidence or outcome.\n    '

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

SaveMissionRequestDetachKind: TypeAlias = Literal["campaign", "media_buy", "rfp", "material", "connection", "exchange", "creative", "audience", "catalog", "creative_collection"]

class SaveMissionInputDetach(TypedDict):
    kind: SaveMissionRequestDetachKind
    '\n    The kind of the attachment.\n    '
    id: SaveMissionRequestDetachId
    '\n    The id the attachment was attached with.\n    '

SaveMissionRequestId: TypeAlias = str

SaveMissionRequestLineOptionsItemOptionsItemSellerAccountId: TypeAlias = str

class SaveMissionInputLineOptionsItemOptionsItem(TypedDict):
    sellerAccountId: SaveMissionRequestLineOptionsItemOptionsItemSellerAccountId
    '\n    The seller\'s Account id, as `search` returns it.\n    '
    products: list[SaveMissionInputLineOptionsItemOptionsItemProductsItem]
    '\n    The products to pick at this seller, named as `save_media_buy` names a product, so the pick goes into a buy unchanged, with the `productQueryId` of the search that returned each one. Each pick must come from a search of this option\'s seller and is checked when you save. At most 10 products per option, each id at most 512 characters (a pricing option id at most 180).\n    '
    budget: NotRequired[float]
    '\n    What you would spend on this option, in the plan\'s currency. Omit it if you wouldn\'t size it yet.\n    '
    fit: str
    '\n    One short summary of why this option fits the line, up to 300 characters.\n    '

class SaveMissionInputLineOptionsItem(TypedDict):
    planLineId: str
    '\n    A line of this Mission that is still in its plan, by its `planLineId`.\n    '
    featured: int
    '\n    How many of the options, from the first, the line shows without being opened.\n    '
    sellersConsidered: int
    '\n    How many sellers you judged to match this line. It can\'t be fewer than the distinct sellers in `options`.\n    '
    options: list[SaveMissionInputLineOptionsItemOptionsItem]
    '\n    Your picks, best first; the order is kept. At most 20 options per line and 100 across the Mission, counting the options kept for sellers you are not shown right now. An empty list clears the options you are shown.\n    '

SaveMissionRequestSessionId: TypeAlias = str

SaveMissionRequestSpaceId: TypeAlias = str

class SaveMissionInputSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    '\n    The Mission is for an advertiser.\n    '
    id: SaveMissionRequestSpaceId
    '\n    The advertiser; the same as sending advertiserId.\n    '

class SaveMissionInput(TypedDict):
    id: NotRequired[SaveMissionRequestId]
    '\n    The Mission to change. Omit it to create a Mission.\n    '
    clientRequestId: NotRequired[SaveMissionRequestClientRequestId]
    '\n    Idempotency key for a create: repeating it returns the same Mission and conversation.\n    '
    name: NotRequired[str]
    '\n    Required to create. Up to 200 characters; propose at most 35, so the sidebar shows it whole: what the Mission is for, not its advertiser. "Q4 media plan", not "Aviva — Q4 2027 Media Plan".\n    '
    objectives: NotRequired[str]
    '\n    What success is, in words, up to 2,000 characters (AdCP objectives).\n    '
    language: NotRequired[Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None]
    '\n    The language the Prime writes this Mission in, not a targeting language. On a create it names the language; with an id it switches it, for text written from then on, and never rewrites what is saved. null clears it. Omit it on a create to take the language of the person who starts it.\n    '
    advertiserId: NotRequired[SaveMissionRequestAdvertiserId]
    '\n    The Mission belongs to this advertiser; omit for an account-level Mission. With an id: sets it once on an empty account-level Mission. Then fixed.\n    '
    space: NotRequired[SaveMissionInputSpaceKindAdvertiser | SaveMissionInputSpaceKindDesk]
    '\n    Create only: what the Mission is for, an advertiser ({kind: "advertiser", id}, the same as advertiserId) or a desk ({kind: "desk", key}). Not with advertiserId. A desk is set only on one of Apostra\'s own accounts, by a staff member\'s approval, and only a person changes it afterwards.\n    '
    parentMissionId: NotRequired[str | None]
    '\n    The Mission this one is part of: another Mission of the same organisation that you can read, and not itself or one of its own parts. null clears it. With an id, send it alone.\n    '
    sessionId: NotRequired[SaveMissionRequestSessionId]
    '\n    Create only: an existing active, shared chat of yours that becomes the Mission\'s conversation, once. Omit it to make a new conversation.\n    '
    attachments: NotRequired[list[SaveMissionRequestAttachmentsItem]]
    '\n    Create only: what the Mission is about.\n    '
    planSteps: NotRequired[list[SaveMissionInputPlanStepsItem]]
    '\n    Create only: the agreed plan, saved with the Mission on the same approval, or none at all. Omit it to create a Mission with no plan.\n    '
    attach: NotRequired[SaveMissionRequestAttach]
    '\n    Edit only: attach one campaign, media buy, RFP, material, connection or seller exchange.\n    '
    detach: NotRequired[SaveMissionInputDetach]
    '\n    Edit only: detach one attachment. A detached media buy leaves the bounds in a narrower revision.\n    '
    bounds: NotRequired[SaveMissionInputBounds]
    '\n    The limits the lead may work inside. A revision that is not narrower in every field waits for an administrator to approve it on our site.\n    '
    lineOptions: NotRequired[list[SaveMissionInputLineOptionsItem]]
    '\n    Edit only: the Prime\'s shortlist of off-the-shelf options for each plan line. A save replaces the options you are shown, so send a line\'s full list. Options of sellers you are not shown right now are kept after yours, count toward the caps and show again if the seller is listed again. An empty `options` clears the options you are shown. It spends nothing, needs no approval, is not a plan revision and sends nothing to any seller. Only the Mission\'s Prime or a person who can edit the Mission may send it. A line not in the plan is NOT_FOUND. Each pick carries the `productQueryId` of the search that returned it. A shortlist you read back has none, so search again before you save it again.\n    '
    expectedRevision: NotRequired[int]
    '\n    Edit only, with bounds: the newest bounds revision from your last read of the Mission, pendingBounds.revision when one waits, else bounds.revision. If the Mission has moved to another revision since, the save is refused with CONFLICT and nothing changes; read the Mission again and retry. Omit it to save without the check.\n    '
    autonomyPaused: NotRequired[bool]
    '\n    true stops this Mission\'s lead at once. false resumes it, for an administrator signed in as themselves; the administrator who approved the bounds resumes at once, another needs approval. Send it with the id and only reason, idempotencyKey and dryRun.\n    '
    isArchived: NotRequired[bool]
    '\n    Edit only: true archives the Mission, which stops its lead and makes it and its conversation read-only; false restores it, and it then needs its limits approved again. Send it alone with the id.\n    '
    follow: NotRequired[bool]
    '\n    Edit only: true follows the Mission, so you get its updates without being in it; false stops following. Following gives no decision and no write. Refused when you are already in the Mission. Send it alone with the id.\n    '
    canvas: NotRequired[SaveMissionInputCanvas]
    '\n    Edit only: the Prime\'s canvas for this Mission, written only by the Mission lead in a turn a person started. A scheduled or event turn saves a draft (reason required) that a person previews and accepts. Send it with the id, expectedVersion, and only reason, idempotencyKey and dryRun.\n    '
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
    parentProjectId: NotRequired[str | None]
    '\n    Deprecated: use parentMissionId.\n    '

class SaveMissionResultActionApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SaveMissionResultKindMissionCanvasVersion(TypedDict):
    version: int
    state: Literal["draft", "accepted", "declined", "superseded"]
    basedOnVersion: int | None
    sha256: str
    sizeBytes: int
    updatedAt: str

class SaveMissionResultKindMissionCanvas(TypedDict):
    action: Literal["saved", "draft_saved", "accepted", "declined", "unchanged", "would_save"]
    version: SaveMissionResultKindMissionCanvasVersion

SaveMissionResultKindProjectCanvas: TypeAlias = SaveMissionResultKindMissionCanvas

SaveMissionResultKindProjectCanvasVersion: TypeAlias = SaveMissionResultKindMissionCanvasVersion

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

class SaveMissionSuccessMissionAdvertiserValue(TypedDict):
    id: str
    '\n    The advertiser id; equals the Mission\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessMissionAttachmentsItemFlightValue(TypedDict):
    start: str
    end: str

SaveMissionSuccessMissionAttachmentsItemFlight: TypeAlias = "SaveMissionSuccessMissionAttachmentsItemFlightValue | None"

SaveMissionSuccessMissionAttachmentsItemId: TypeAlias = str

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceExt]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem]]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure]
    verification: NotRequired[list[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem]]
    ext: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceExt]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyCampaignValue(TypedDict):
    id: str
    name: str | None

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef(TypedDict):
    publisher_domain: str
    collection_id: str

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment(TypedDict):
    installment_id: str
    collection_ref: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef]
    name: NotRequired[str]
    scheduled_at: NotRequired[str]
    status: NotRequired[Literal["scheduled", "tentative", "live", "postponed", "cancelled", "aired", "published"]]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence(TypedDict):
    url: str
    captured_at: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    notes: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef(TypedDict):
    handle: NotRequired[str]
    profile_url: NotRequired[str]
    platform_identity_id: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization(TypedDict):
    status: Literal["authorized", "pending", "expired", "revoked", "not_required", "unknown"]
    checked_at: NotRequired[str]
    expires_at: NotRequired[str]
    authorization_url: NotRequired[str]
    authorization_instructions: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem(TypedDict):
    asset_type: Literal["published_post"]
    post_url: NotRequired[str]
    platform: NotRequired[str]
    platform_post_id: NotRequired[str]
    identity_ref: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef]
    published_at: NotRequired[str]
    reference_authorization: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization]
    provenance: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo(TypedDict):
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
    provenance: NotRequired[SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride(TypedDict):
    logo: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo]
    colors: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors]
    voice: NotRequired[str]
    tagline: NotRequired[str]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation(TypedDict):
    pass

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy(TypedDict):
    domain: str
    brand_id: NotRequired[str]
    countries: NotRequired[list[str]]
    industries: NotRequired[list[str]]
    data_subject_contestation: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation]
    brand_kit_override: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue(TypedDict):
    published_at: str
    posts: list[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem]
    evidence: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence]
    verified_by: NotRequired[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItem(TypedDict):
    packageId: str
    installment: SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment
    '\n    AdCP\'s installment. Its status and scheduled_at are the seller\'s latest report when statusSource is seller_report, else the product\'s.\n    '
    publication: SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue | None
    '\n    Proof the drop went out (published_at, post links, evidence), as the seller reported it. Null when none reported.\n    '
    statusSource: Literal["seller_report", "product_plan"]
    '\n    Where installment.status and scheduled_at came from: the seller\'s latest delivery report, or the product\'s plan.\n    '
    reportedAt: str | None
    '\n    End of the period the seller\'s report covers. Set only when statusSource is seller_report.\n    '
    plannedScheduledAt: str | None
    '\n    The product\'s planned date, set only when installment.scheduled_at differs or is absent (postponed, no new date).\n    '

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsValue(TypedDict):
    items: list[SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItem]
    '\n    Earliest first, at most 50.\n    '
    total: int

SaveMissionSuccessMissionAttachmentsItemName: TypeAlias = str | None

SaveMissionSuccessMissionAttachmentsItemPaceVerdict: TypeAlias = Literal["far_behind", "behind", "on_pace", "ahead"] | None

class SaveMissionSuccessMissionAttachmentsItemPartnersItem(TypedDict):
    id: str
    '\n    The seller\'s id, as a media buy\'s own read gives it.\n    '
    name: str | None
    '\n    The seller name; null when it cannot be resolved.\n    '

SaveMissionSuccessMissionAttachmentsItemPartners: TypeAlias = "list[SaveMissionSuccessMissionAttachmentsItemPartnersItem]"

SaveMissionSuccessMissionAttachmentsItemPlanLineId: TypeAlias = str | None

SaveMissionSuccessMissionAttachmentsItemRelation: TypeAlias = Literal["subject", "request", "response", "evidence", "outcome"]

class SaveMissionSuccessMissionAttachmentsItemKindAudience(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["audience"]

class SaveMissionSuccessMissionAttachmentsItemKindCampaign(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["campaign"]
    status: Literal["DRAFT", "ACTIVE", "PAUSED", "ENDING", "COMPLETED", "CANCELED", "ARCHIVED"] | None
    partners: SaveMissionSuccessMissionAttachmentsItemPartners
    planLineId: SaveMissionSuccessMissionAttachmentsItemPlanLineId
    flight: SaveMissionSuccessMissionAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessMissionAttachmentsItemPaceVerdict
    '\n    How it is pacing now, the same verdict `get_delivery` returns on its delivery goal. Null when it cannot be judged, for a paused media buy and for a campaign whose media buys are all paused.\n    '

class SaveMissionSuccessMissionAttachmentsItemKindCatalog(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["catalog"]

class SaveMissionSuccessMissionAttachmentsItemKindConnection(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["connection"]

class SaveMissionSuccessMissionAttachmentsItemKindCreative(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["creative"]

class SaveMissionSuccessMissionAttachmentsItemKindCreativeCollection(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["creative_collection"]

class SaveMissionSuccessMissionAttachmentsItemKindExchange(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["exchange"]

class SaveMissionSuccessMissionAttachmentsItemKindMaterial(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["material"]

class SaveMissionSuccessMissionAttachmentsItemKindMediaBuy(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["media_buy"]
    phase: Literal["draft", "pendingApproval", "inputRequired", "active", "completed", "canceled", "failed", "rejected"] | None
    isPaused: bool | None
    campaign: SaveMissionSuccessMissionAttachmentsItemKindMediaBuyCampaignValue | None
    partners: SaveMissionSuccessMissionAttachmentsItemPartners
    planLineId: SaveMissionSuccessMissionAttachmentsItemPlanLineId
    flight: SaveMissionSuccessMissionAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessMissionAttachmentsItemPaceVerdict
    '\n    How its delivery goal is pacing, on the account\'s pacing bands: the `get_delivery` verdict, the goal-pacing detail. Null when it cannot be judged, for a paused buy, and for a buy sold by the drop, where `state` replaces it.\n    '
    state: Literal["on_plan", "at_risk", "problem"] | None
    '\n    Set only for a buy sold by the drop (an episode, post or issue on a date), judged on its drops from what you can see. `problem`: a drop is missed. `at_risk`: a drop needs attention, or its impressions goal is behind. Null for every other buy, for a paused or draft buy, and when it cannot be judged.\n    '
    installments: SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsValue | None
    '\n    Dated drops inside each package\'s flight, in AdCP\'s installment shape, from the seller\'s last product answer. Null if unreadable.\n    '

class SaveMissionSuccessMissionAttachmentsItemKindRfp(TypedDict):
    id: SaveMissionSuccessMissionAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessMissionAttachmentsItemName
    relation: SaveMissionSuccessMissionAttachmentsItemRelation
    kind: Literal["rfp"]
    status: Literal["draft", "open", "closed"] | None
    partners: SaveMissionSuccessMissionAttachmentsItemPartners
    planLineId: SaveMissionSuccessMissionAttachmentsItemPlanLineId

class SaveMissionSuccessMissionAttentionItem(TypedDict):
    kind: Literal["bounds_approval_pending", "new_bounds_needed", "reapproval_needed", "resume_needed", "account_stop_on", "iu_cap_reached", "write_unsettled", "routine_paused", "plan_step_waiting", "mission_check_failed", "canvas_draft_waiting"]
    reasonCode: str
    '\n    Which wording `reason` uses, one code for each sentence the server writes, so a page can say it in the reader\'s language. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: bounds_approval_pending, new_bounds_needed_dates_ended, new_bounds_needed_restored, new_bounds_needed_draft, new_bounds_needed_draft_with_goal, new_bounds_needed_draft_internal, reapproval_needed, resume_needed_stopped_by_person, resume_needed_stopped_by_agent, account_stop_on, iu_cap_reached, write_unsettled, routine_paused_project_stopped, routine_paused_failed_twice, plan_step_waiting, canvas_draft_waiting, mission_check_failed.\n    '
    leadName: str | None
    blocking: bool
    reason: str
    url: str | None

class SaveMissionSuccessMissionAutonomyQuality(TypedDict):
    chatAnswers: float | None
    '\n    Score 0 to 1 for answering buyer questions; null until scored.\n    '
    simulatedCampaign: float | None
    '\n    Score 0 to 1 for running a simulated campaign; null until scored.\n    '

class SaveMissionSuccessMissionAutonomy(TypedDict):
    actsOnItsOwn: bool
    '\n    Whether the account\'s agent may act on its own inside the bounds. When false, a person approves each action.\n    '
    reason: str | None
    '\n    Why not, in plain words to pass on. Null when actsOnItsOwn is true.\n    '
    reasonCode: str | None
    '\n    Which wording `reason` uses, so a page can say it in the reader\'s language. Null exactly when `reason` is null. The list may grow: a client that does not recognise a code draws `reason` as sent. Known values: no_limits_approved, review_required, no_action_approved.\n    '
    quality: SaveMissionSuccessMissionAutonomyQuality
    '\n    Read-only scores; they never gate the agent.\n    '

class SaveMissionSuccessMissionBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessMissionBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessMissionBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessMissionBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessMissionBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessMissionBoundsBudgetPeriodsItem]]

SaveMissionSuccessMissionBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessMissionBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessMissionBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessMissionBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessMissionBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessMissionBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessMissionBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Mission\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessMissionBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessMissionBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessMissionBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessMissionBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessMissionBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessMissionBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessMissionBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessMissionBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessMissionBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessMissionBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessMissionBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessMissionBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessMissionBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessMissionBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessMissionBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessMissionBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessMissionBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessMissionBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessMissionBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessMissionBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessMissionBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessMissionBounds(TypedDict):
    flight: SaveMissionSuccessMissionBoundsFlight
    channels: NotRequired[SaveMissionSuccessMissionBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessMissionBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessMissionBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessMissionBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessMissionBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessMissionBoundsApprovalValue | None

class SaveMissionSuccessMissionCreatedByValue(TypedDict):
    id: str
    '\n    The person\'s user id; equals the Mission\'s createdByUserId.\n    '
    name: str | None
    '\n    The person\'s name, read-only. Null when no name is recorded for them.\n    '

class SaveMissionSuccessMissionEstimateAgentTasksLinesItem(TypedDict):
    title: str
    '\n    The step\'s title, written by a person or the Prime.\n    '
    size: Literal["micro", "small", "medium", "large"]
    count: int
    ius: float

class SaveMissionSuccessMissionEstimateAgentTasks(TypedDict):
    ius: float
    '\n    The agent\'s tasks, each at its size.\n    '
    lines: list[SaveMissionSuccessMissionEstimateAgentTasksLinesItem]
    '\n    One line for each open sized plan step.\n    '

class SaveMissionSuccessMissionEstimateGateway(TypedDict):
    mediaBuys: int
    '\n    Media buys attached to the Mission and still running.\n    '
    ius: float

class SaveMissionSuccessMissionEstimatePlatform(TypedDict):
    reportingAccounts: int
    '\n    Connected accounts of the Mission’s advertiser with Enhanced Reporting on.\n    '
    ius: float

class SaveMissionSuccessMissionEstimateSpentValue(TypedDict):
    turns: int
    '\n    Turns of chat in the chat the Mission was made in.\n    '
    settings: list[Literal["balanced", "deep_think"]]
    '\n    The chat settings those turns ran on, Balanced first.\n    '
    ius: float
    '\n    What those turns count for under the account’s plan; 0 while the plan prices none of their sizes.\n    '

class SaveMissionSuccessMissionEstimate(TypedDict):
    agentTasks: SaveMissionSuccessMissionEstimateAgentTasks
    '\n    The agent\'s own work: each open sized plan step at its size.\n    '
    gateway: SaveMissionSuccessMissionEstimateGateway
    '\n    The Gateway charge for one billing period: 1 IU for each media buy still to run. A buy active in more than one period is charged again in each later one, which this estimate does not forecast.\n    '
    platform: SaveMissionSuccessMissionEstimatePlatform
    '\n    The platform charge for one billing period, for what the plan leaves behind: Enhanced Reporting, the only one at launch. It is charged again in each later period, which this estimate does not forecast.\n    '
    totalIus: float
    '\n    The estimated IUs: the sum of the three groups.\n    '
    unsizedSteps: int
    '\n    Open plan steps that carry no size, left out of the estimate.\n    '
    unpricedSizes: list[Literal["micro", "small", "medium", "large"]]
    '\n    Sizes in the plan that the account’s plan does not price yet. They count for 0 and are never charged.\n    '
    notice: str | None
    '\n    A line to show beside the estimate, or null. Set while the plan prices no size the Mission uses.\n    '
    spent: SaveMissionSuccessMissionEstimateSpentValue | None
    '\n    Chat already spent setting the Mission up, shown beside the estimate and not inside it. Null when the Mission was not made in a chat or no turn ran there before it was made.\n    '
    changeIus: float | None
    '\n    By how much the last change to the plan moved the agent’s tasks, in IUs (negative when it came down). Null when the last change is more than an hour old, the plan has not changed since the Mission was made, or the change moved nothing.\n    '

class SaveMissionSuccessMissionIuUseValue(TypedDict):
    usedIus: float
    '\n    IUs the Prime has caused to be charged for this Mission over its life.\n    '
    capIus: float | None
    '\n    The Mission\'s cap over its whole life in IUs, or null when it has none.\n    '
    monthlyUsedIus: float
    '\n    IUs the Prime has caused to be charged for this Mission in the current billing cycle.\n    '
    monthlyCapIus: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, or null when it has none.\n    '
    cycleStart: str
    '\n    When the current billing cycle started, as an ISO timestamp.\n    '
    cycleEnd: str
    '\n    When the current billing cycle ends, as an ISO timestamp.\n    '

SaveMissionSuccessMissionLeadPrincipalId: TypeAlias = str

class SaveMissionSuccessMissionLead(TypedDict):
    kind: Literal["agent"]
    '\n    The account\'s Prime, its own agent.\n    '
    principalId: SaveMissionSuccessMissionLeadPrincipalId
    '\n    The account\'s Prime: the agent the buyer_agent read returns as the account agent.\n    '

class SaveMissionSuccessMissionLineOptionsItemOptionsItemFit(TypedDict):
    untrusted: Literal[True]
    source: Literal["apostra"]
    text: str

class SaveMissionSuccessMissionLineOptionsItemOptionsItemProductsItem(TypedDict):
    productId: str
    '\n    Qualified ID returned by discovery. Pass it unchanged.\n    '
    inventorySourceId: NotRequired[str]
    '\n    Returned inventory source ID. Pass unchanged when present to keep modular products unambiguous.\n    '
    salesAgentId: NotRequired[str]
    '\n    Returned sales agent ID. Pass unchanged when present to preserve the selected seller route.\n    '
    pricingOptionId: NotRequired[str]
    '\n    Returned Product pricing option ID. Pass unchanged when present.\n    '

class SaveMissionSuccessMissionLineOptionsItemOptionsItemSellerName(TypedDict):
    untrusted: Literal[True]
    source: Literal["seller"]
    text: str

class SaveMissionSuccessMissionLineOptionsItemOptionsItem(TypedDict):
    sellerAccountId: str
    sellerName: NotRequired[SaveMissionSuccessMissionLineOptionsItemOptionsItemSellerName]
    '\n    Read only: the seller\'s display name, as seller-written untrusted text. Absent when it could not be read.\n    '
    products: list[SaveMissionSuccessMissionLineOptionsItemOptionsItemProductsItem]
    budget: float | None
    fit: SaveMissionSuccessMissionLineOptionsItemOptionsItemFit

class SaveMissionSuccessMissionLineOptionsItem(TypedDict):
    planLineId: str
    featured: int
    sellersConsidered: int
    options: list[SaveMissionSuccessMissionLineOptionsItemOptionsItem]

class SaveMissionSuccessMissionParentMissionValue(TypedDict):
    id: str
    name: str
    accountId: int
    url: str

class SaveMissionSuccessMissionParentProjectValue(TypedDict):
    id: str
    name: str
    accountId: int
    url: str

class SaveMissionSuccessMissionPendingBoundsApprovalValue(TypedDict):
    approvedBy: str | None
    approvedAt: str
    approvedRevision: int

class SaveMissionSuccessMissionPendingBoundsBudgetAllocationsValue(TypedDict):
    amount: NotRequired[float]
    max_pct: NotRequired[float]

class SaveMissionSuccessMissionPendingBoundsBudgetPeriodsItem(TypedDict):
    budget_period_id: str
    start: str
    end: str
    amount: float

class SaveMissionSuccessMissionPendingBoundsBudget(TypedDict):
    total: float
    currency: str
    accounting_mode: NotRequired[Literal["gross_commitment", "verified_net_cost"]]
    per_seller_max_pct: NotRequired[float]
    reallocation_threshold: float
    '\n    An amount in `budget.currency`, not a percentage. 0 means every reallocation needs approval; `total` means unlimited.\n    '
    allocations: NotRequired[dict[str, SaveMissionSuccessMissionPendingBoundsBudgetAllocationsValue]]
    periods: NotRequired[list[SaveMissionSuccessMissionPendingBoundsBudgetPeriodsItem]]

SaveMissionSuccessMissionPendingBoundsChannelsAllowedItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionPendingBoundsChannelsMixTargetsValue(TypedDict):
    min_pct: NotRequired[float]
    max_pct: NotRequired[float]

SaveMissionSuccessMissionPendingBoundsChannelsRequiredItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionPendingBoundsChannels(TypedDict):
    required: NotRequired[list[SaveMissionSuccessMissionPendingBoundsChannelsRequiredItem]]
    allowed: NotRequired[list[SaveMissionSuccessMissionPendingBoundsChannelsAllowedItem]]
    mix_targets: NotRequired[dict[str, SaveMissionSuccessMissionPendingBoundsChannelsMixTargetsValue]]

class SaveMissionSuccessMissionPendingBoundsFlight(TypedDict):
    start: str
    end: str

class SaveMissionSuccessMissionPendingBoundsLimits(TypedDict):
    maxActionsPerDay: int
    '\n    Autonomous actions allowed per day.\n    '
    iuBudget: float | None
    '\n    The Mission\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

SaveMissionSuccessMissionPendingBoundsLinesItemMatchChannelsItem: TypeAlias = Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]

class SaveMissionSuccessMissionPendingBoundsLinesItemMatchContentCategoriesItem(TypedDict):
    taxonomy: str
    '\n    Taxonomy\n    '
    id: str
    '\n    Category id\n    '

class SaveMissionSuccessMissionPendingBoundsLinesItemMatch(TypedDict):
    channels: NotRequired[list[SaveMissionSuccessMissionPendingBoundsLinesItemMatchChannelsItem]]
    '\n    Channels\n    '
    property_types: NotRequired[list[str]]
    '\n    Property types\n    '
    device_types: NotRequired[list[str]]
    '\n    Device types\n    '
    content_categories: NotRequired[list[SaveMissionSuccessMissionPendingBoundsLinesItemMatchContentCategoriesItem]]
    '\n    Content categories\n    '
    sellers: NotRequired[list[str]]
    '\n    Seller agent URLs\n    '
    geo: NotRequired[dict[str, JsonValue]]
    '\n    Geo\n    '
    audience: NotRequired[list[dict[str, JsonValue]]]
    '\n    Audience\n    '

SaveMissionSuccessMissionPendingBoundsLinesItemMaxAmount: TypeAlias = float

SaveMissionSuccessMissionPendingBoundsLinesItemMaxPct: TypeAlias = float

SaveMissionSuccessMissionPendingBoundsLinesItemMinAmount: TypeAlias = float

SaveMissionSuccessMissionPendingBoundsLinesItemMinPct: TypeAlias = float

SaveMissionSuccessMissionPendingBoundsLinesItemPeriodCapMaxAmount: TypeAlias = float

class SaveMissionSuccessMissionPendingBoundsLinesItemPeriodCap(TypedDict):
    max_amount: SaveMissionSuccessMissionPendingBoundsLinesItemPeriodCapMaxAmount
    '\n    Most per period.\n    '
    period: Literal["day", "week", "month"]
    '\n    Calendar period.\n    '

class SaveMissionSuccessMissionPendingBoundsLinesItem(TypedDict):
    line_id: NotRequired[str]
    '\n    Omit on a new line; the answer returns its id.\n    '
    name: str
    '\n    The line\'s name.\n    '
    min_pct: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemMinPct]
    '\n    At least this percentage of the plan\'s total.\n    '
    max_pct: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemMaxPct]
    '\n    At most this percentage of the plan\'s total.\n    '
    min_amount: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemMinAmount]
    '\n    At least this amount, in the plan\'s currency.\n    '
    max_amount: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemMaxAmount]
    '\n    At most this amount, in the plan\'s currency.\n    '
    period_cap: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemPeriodCap]
    '\n    At most this amount each day, week or month, in the plan\'s currency.\n    '
    match: NotRequired[SaveMissionSuccessMissionPendingBoundsLinesItemMatch]
    '\n    What belongs in this line: channels, property types, device types, content, sellers, geo or audience, as AdCP plan lines define. See https://docs.apostra.com/v3/projects#plan-lines\n    '

SaveMissionSuccessMissionPendingBoundsTargetsMediaBuyIdsItem: TypeAlias = str

class SaveMissionSuccessMissionPendingBoundsTargets(TypedDict):
    mediaBuyIds: list[SaveMissionSuccessMissionPendingBoundsTargetsMediaBuyIdsItem]
    '\n    Attached media buys the lead may change. A buy added later is a wider revision.\n    '

class SaveMissionSuccessMissionPendingBounds(TypedDict):
    flight: SaveMissionSuccessMissionPendingBoundsFlight
    channels: NotRequired[SaveMissionSuccessMissionPendingBoundsChannels]
    countries: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    policy_ids: NotRequired[list[str]]
    policy_categories: NotRequired[list[str]]
    approved_sellers: NotRequired[list[str] | None]
    human_review_required: NotRequired[bool]
    budget: SaveMissionSuccessMissionPendingBoundsBudget
    autonomousActions: list[Literal["move_budget", "change_pacing", "pause_or_resume_media_buy", "assign_approved_creative", "post_message", "save_memory", "save_library_draft", "open_draft_pull_request", "comment_on_issue", "post_in_team_channel"]]
    '\n    The actions the lead may take without asking. The first four change a media buy. The six no-spend actions (post_message, save_memory, save_library_draft, open_draft_pull_request, comment_on_issue, post_in_team_channel) are only for an internal Apostra function account, except save_library_draft alone, which an account whose organization has repeating Mission runs turned on may hold with an end date at most 92 days out. A revision that holds one holds no media-buy action, a budget of 0 and no target buys.\n    '
    limits: SaveMissionSuccessMissionPendingBoundsLimits
    '\n    Daily action count and IU caps.\n    '
    targets: SaveMissionSuccessMissionPendingBoundsTargets
    '\n    The media buys autonomous actions may change.\n    '
    lines: NotRequired[list[SaveMissionSuccessMissionPendingBoundsLinesItem]]
    '\n    How the plan splits its budget, in AdCP\'s plan-line shape (adcontextprotocol/adcp#9538). Send a new line without line_id and the answer returns the id it was given; send an existing line with its line_id. A line left out of the list is retired, and its id is never reused. Omit lines to leave the plan\'s lines as they are. A narrower set saves at once; a new line, a higher ceiling or a changed match waits for an administrator\'s approval, as any wider limit does.\n    '
    revision: int
    approval: SaveMissionSuccessMissionPendingBoundsApprovalValue | None

class SaveMissionSuccessMissionPlanValueNextValue(TypedDict):
    title: str
    '\n    The step\'s title, written by a person or the Prime.\n    '
    dueAt: str | None
    '\n    The date it is planned for, as a calendar date; null when undated.\n    '
    isOverdue: bool
    '\n    Whether its date has passed.\n    '

class SaveMissionSuccessMissionPlanValue(TypedDict):
    stepsDone: int
    '\n    Plan steps that were done.\n    '
    stepsTotal: int
    '\n    Plan steps in the plan: those done and those still open.\n    '
    next: SaveMissionSuccessMissionPlanValueNextValue | None
    '\n    The next open step: soonest date first, undated last, then the one made first. Null when no step is open.\n    '

class SaveMissionSuccessMissionProgressGoalValue(TypedDict):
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
    '\n    How the Mission is pacing now, from the pacing index and the account\'s pacing bands.\n    '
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

class SaveMissionSuccessMissionProgress(TypedDict):
    goal: SaveMissionSuccessMissionProgressGoalValue | None
    goalWithheld: Literal["no_delivery_goal", "mixed_units", "buy_not_judgeable", "fx_rate_unavailable", "currency_unavailable", "unavailable"] | None
    '\n    Why goal is null: no buy has a delivery goal (no_delivery_goal), the buys use different units (mixed_units), a buy has no goal that can be judged (buy_not_judgeable), a daily rate is missing (fx_rate_unavailable), a currency is missing (currency_unavailable) or delivery could not be read (unavailable). Null when goal is set.\n    '
    judge: None
    '\n    The Mission judge\'s verdict on the objective and each wave. Not built yet.\n    '

class SaveMissionSuccessMissionSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    id: str
    '\n    The advertiser id; equals the Mission\'s advertiserId.\n    '
    name: str | None
    '\n    The advertiser\'s name, read-only. Null when you cannot read the advertiser.\n    '

class SaveMissionSuccessMissionSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    key: str
    '\n    The desk\'s product-map key, such as commercial/france.\n    '
    name: str
    '\n    The desk\'s name, read-only.\n    '

class SaveMissionSuccessMissionSpendDataThrough(TypedDict):
    earliest: str | None
    latest: str | None

class SaveMissionSuccessMissionSpendValue(TypedDict):
    total: float | None
    '\n    Delivered gross spend over the counted buys, in `currency`. Null when withheld (see reason), never a partial sum.\n    '
    currency: str
    '\n    The budget currency of the Mission\'s current bounds revision.\n    '
    reason: Literal["fx_rate_unavailable", "currency_unavailable"] | None
    '\n    Why total is null: no daily rate to convert a day (fx_rate_unavailable) or a buy whose delivery has no currency (currency_unavailable). Null when total is a number.\n    '
    dataThrough: SaveMissionSuccessMissionSpendDataThrough
    '\n    The earliest and latest last-held reporting day across the counted buys. Null parts when no counted buy holds delivery.\n    '
    mediaBuysIncluded: int
    '\n    Counted media buys: attached ones plus those under attached campaigns that you can read.\n    '
    mediaBuysOmitted: int
    '\n    Media buys left out of the total because you cannot read them.\n    '

SaveMissionSuccessMissionUsedHereAudiencesItemsItemId: TypeAlias = str

class SaveMissionSuccessMissionUsedHereAudiencesItemsItem(TypedDict):
    id: SaveMissionSuccessMissionUsedHereAudiencesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessMissionUsedHereAudiences(TypedDict):
    items: list[SaveMissionSuccessMissionUsedHereAudiencesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Mission uses.\n    '

SaveMissionSuccessMissionUsedHereCatalogsItemsItemId: TypeAlias = str

class SaveMissionSuccessMissionUsedHereCatalogsItemsItem(TypedDict):
    id: SaveMissionSuccessMissionUsedHereCatalogsItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessMissionUsedHereCatalogs(TypedDict):
    items: list[SaveMissionSuccessMissionUsedHereCatalogsItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Mission uses.\n    '

SaveMissionSuccessMissionUsedHereCreativesItemsItemId: TypeAlias = str

class SaveMissionSuccessMissionUsedHereCreativesItemsItem(TypedDict):
    id: SaveMissionSuccessMissionUsedHereCreativesItemsItemId
    '\n    The id its own read returns.\n    '
    name: str | None
    '\n    Its own name; null when it cannot be resolved.\n    '

class SaveMissionSuccessMissionUsedHereCreatives(TypedDict):
    items: list[SaveMissionSuccessMissionUsedHereCreativesItemsItem]
    '\n    At most 50, the most recently changed first. Fewer than `total` means the list was cut.\n    '
    total: int
    '\n    How many the Mission uses.\n    '

class SaveMissionSuccessMissionUsedHere(TypedDict):
    creatives: SaveMissionSuccessMissionUsedHereCreatives
    audiences: SaveMissionSuccessMissionUsedHereAudiences
    catalogs: SaveMissionSuccessMissionUsedHereCatalogs

class SaveMissionSuccessMissionViewerCan(TypedDict):
    approve: bool
    '\n    You hold the role the limits approval checks on this account.\n    '
    archive: bool
    restore: bool

class SaveMissionSuccessMission(TypedDict):
    id: str
    name: str
    createdByUserId: str | None
    createdBy: SaveMissionSuccessMissionCreatedByValue | None
    advertiserId: str | None
    advertiser: SaveMissionSuccessMissionAdvertiserValue | None
    space: SaveMissionSuccessMissionSpaceKindAdvertiser | SaveMissionSuccessMissionSpaceKindDesk | None
    parentMission: SaveMissionSuccessMissionParentMissionValue | None
    sessionId: str
    sourceSessionId: str | None
    objectives: str
    language: Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None
    lead: SaveMissionSuccessMissionLead
    attachments: list[SaveMissionSuccessMissionAttachmentsItemKindCampaign | SaveMissionSuccessMissionAttachmentsItemKindMediaBuy | SaveMissionSuccessMissionAttachmentsItemKindRfp | SaveMissionSuccessMissionAttachmentsItemKindMaterial | SaveMissionSuccessMissionAttachmentsItemKindConnection | SaveMissionSuccessMissionAttachmentsItemKindExchange | SaveMissionSuccessMissionAttachmentsItemKindCreative | SaveMissionSuccessMissionAttachmentsItemKindAudience | SaveMissionSuccessMissionAttachmentsItemKindCatalog | SaveMissionSuccessMissionAttachmentsItemKindCreativeCollection]
    usedHere: NotRequired[SaveMissionSuccessMissionUsedHere]
    plan: NotRequired[SaveMissionSuccessMissionPlanValue | None]
    lineOptions: NotRequired[list[SaveMissionSuccessMissionLineOptionsItem]]
    '\n    The Prime\'s shortlist of off-the-shelf options per plan line; an empty list when the Mission has none. Absent when it could not be read: read the Mission again.\n    '
    estimate: NotRequired[SaveMissionSuccessMissionEstimate | None]
    bounds: SaveMissionSuccessMissionBounds | None
    pendingBounds: SaveMissionSuccessMissionPendingBounds | None
    state: Literal["draft", "active", "paused", "archived"]
    pausedReason: Literal["stopped_by_person", "stopped_by_agent", "account_stopped", "approver_lost_authority", "write_outcome_unknown", "flight_ended", "unarchived"] | None
    archivedAt: str | None
    archivedByUserId: str | None
    progress: SaveMissionSuccessMissionProgress
    spend: SaveMissionSuccessMissionSpendValue | None
    iuUse: SaveMissionSuccessMissionIuUseValue | None
    autonomy: SaveMissionSuccessMissionAutonomy
    attention: list[SaveMissionSuccessMissionAttentionItem]
    stateMark: Literal["needs_you", "awaiting_approval", "draft", "paused"] | None
    viewerCan: SaveMissionSuccessMissionViewerCan
    viewerFollows: bool
    url: str
    parentProject: SaveMissionSuccessMissionParentProjectValue | None
    '\n    Deprecated: use parentMission.\n    '

class SaveMissionSuccessObjectAdvertiserValue(TypedDict):
    id: str
    '\n    The advertiser id; equals the Mission\'s advertiserId.\n    '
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

SaveMissionSuccessObjectAttachmentsItemPlanLineId: TypeAlias = str | None

SaveMissionSuccessObjectAttachmentsItemRelation: TypeAlias = Literal["subject", "request", "response", "evidence", "outcome"]

class SaveMissionSuccessObjectAttachmentsItemKindAudience(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["audience"]

class SaveMissionSuccessObjectAttachmentsItemKindCampaign(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["campaign"]
    status: Literal["DRAFT", "ACTIVE", "PAUSED", "ENDING", "COMPLETED", "CANCELED", "ARCHIVED"] | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners
    planLineId: SaveMissionSuccessObjectAttachmentsItemPlanLineId
    flight: SaveMissionSuccessObjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessObjectAttachmentsItemPaceVerdict
    '\n    How it is pacing now, the same verdict `get_delivery` returns on its delivery goal. Null when it cannot be judged, for a paused media buy and for a campaign whose media buys are all paused.\n    '

class SaveMissionSuccessObjectAttachmentsItemKindCatalog(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["catalog"]

class SaveMissionSuccessObjectAttachmentsItemKindConnection(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["connection"]

class SaveMissionSuccessObjectAttachmentsItemKindCreative(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["creative"]

class SaveMissionSuccessObjectAttachmentsItemKindCreativeCollection(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["creative_collection"]

class SaveMissionSuccessObjectAttachmentsItemKindExchange(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["exchange"]

class SaveMissionSuccessObjectAttachmentsItemKindMaterial(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["material"]

class SaveMissionSuccessObjectAttachmentsItemKindMediaBuy(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["media_buy"]
    phase: Literal["draft", "pendingApproval", "inputRequired", "active", "completed", "canceled", "failed", "rejected"] | None
    isPaused: bool | None
    campaign: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyCampaignValue | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners
    planLineId: SaveMissionSuccessObjectAttachmentsItemPlanLineId
    flight: SaveMissionSuccessObjectAttachmentsItemFlight
    paceVerdict: SaveMissionSuccessObjectAttachmentsItemPaceVerdict
    '\n    How its delivery goal is pacing, on the account\'s pacing bands: the `get_delivery` verdict, the goal-pacing detail. Null when it cannot be judged, for a paused buy, and for a buy sold by the drop, where `state` replaces it.\n    '
    state: Literal["on_plan", "at_risk", "problem"] | None
    '\n    Set only for a buy sold by the drop (an episode, post or issue on a date), judged on its drops from what you can see. `problem`: a drop is missed. `at_risk`: a drop needs attention, or its impressions goal is behind. Null for every other buy, for a paused or draft buy, and when it cannot be judged.\n    '
    installments: SaveMissionSuccessObjectAttachmentsItemKindMediaBuyInstallmentsValue | None
    '\n    Dated drops inside each package\'s flight, in AdCP\'s installment shape, from the seller\'s last product answer. Null if unreadable.\n    '

class SaveMissionSuccessObjectAttachmentsItemKindRfp(TypedDict):
    id: SaveMissionSuccessObjectAttachmentsItemId
    '\n    The id the read of that kind returns: a campaign id, buyer media buy id, RFP id, connection id, creative id, audience id, catalog id or creative collection id.\n    '
    name: SaveMissionSuccessObjectAttachmentsItemName
    relation: SaveMissionSuccessObjectAttachmentsItemRelation
    kind: Literal["rfp"]
    status: Literal["draft", "open", "closed"] | None
    partners: SaveMissionSuccessObjectAttachmentsItemPartners
    planLineId: SaveMissionSuccessObjectAttachmentsItemPlanLineId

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
    '\n    The Mission\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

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
    '\n    The person\'s user id; equals the Mission\'s createdByUserId.\n    '
    name: str | None
    '\n    The person\'s name, read-only. Null when no name is recorded for them.\n    '

class SaveMissionSuccessObjectIuUseValue(TypedDict):
    usedIus: float
    '\n    IUs the Prime has caused to be charged for this Mission over its life.\n    '
    capIus: float | None
    '\n    The Mission\'s cap over its whole life in IUs, or null when it has none.\n    '
    monthlyUsedIus: float
    '\n    IUs the Prime has caused to be charged for this Mission in the current billing cycle.\n    '
    monthlyCapIus: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, or null when it has none.\n    '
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

class SaveMissionSuccessObjectLineOptionsItemOptionsItemFit(TypedDict):
    untrusted: Literal[True]
    source: Literal["apostra"]
    text: str

class SaveMissionSuccessObjectLineOptionsItemOptionsItemProductsItem(TypedDict):
    productId: str
    '\n    Qualified ID returned by discovery. Pass it unchanged.\n    '
    inventorySourceId: NotRequired[str]
    '\n    Returned inventory source ID. Pass unchanged when present to keep modular products unambiguous.\n    '
    salesAgentId: NotRequired[str]
    '\n    Returned sales agent ID. Pass unchanged when present to preserve the selected seller route.\n    '
    pricingOptionId: NotRequired[str]
    '\n    Returned Product pricing option ID. Pass unchanged when present.\n    '

class SaveMissionSuccessObjectLineOptionsItemOptionsItemSellerName(TypedDict):
    untrusted: Literal[True]
    source: Literal["seller"]
    text: str

class SaveMissionSuccessObjectLineOptionsItemOptionsItem(TypedDict):
    sellerAccountId: str
    sellerName: NotRequired[SaveMissionSuccessObjectLineOptionsItemOptionsItemSellerName]
    '\n    Read only: the seller\'s display name, as seller-written untrusted text. Absent when it could not be read.\n    '
    products: list[SaveMissionSuccessObjectLineOptionsItemOptionsItemProductsItem]
    budget: float | None
    fit: SaveMissionSuccessObjectLineOptionsItemOptionsItemFit

class SaveMissionSuccessObjectLineOptionsItem(TypedDict):
    planLineId: str
    featured: int
    sellersConsidered: int
    options: list[SaveMissionSuccessObjectLineOptionsItemOptionsItem]

class SaveMissionSuccessObjectParentMissionValue(TypedDict):
    id: str
    name: str
    accountId: int
    url: str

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
    '\n    The Mission\'s cap in IUs, or null for the account\'s spending cap alone.\n    '
    monthlyIuBudget: float | None
    '\n    The Mission\'s cap in IUs for each billing cycle, beside `iuBudget`, which is its cap over its whole life. Null for no monthly limit.\n    '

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
    '\n    How the Mission is pacing now, from the pacing index and the account\'s pacing bands.\n    '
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
    '\n    The Mission judge\'s verdict on the objective and each wave. Not built yet.\n    '

class SaveMissionSuccessObjectSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    id: str
    '\n    The advertiser id; equals the Mission\'s advertiserId.\n    '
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
    '\n    The budget currency of the Mission\'s current bounds revision.\n    '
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
    '\n    How many the Mission uses.\n    '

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
    '\n    How many the Mission uses.\n    '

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
    '\n    How many the Mission uses.\n    '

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
    parentMission: SaveMissionSuccessObjectParentMissionValue | None
    sessionId: str
    sourceSessionId: str | None
    objectives: str
    language: Literal["en", "de", "fr", "es", "pt", "it", "nl", "sv", "pl", "ja", "ko", "zh", "ar", "hi", "tr"] | None
    lead: SaveMissionSuccessObjectLead
    attachments: list[SaveMissionSuccessObjectAttachmentsItemKindCampaign | SaveMissionSuccessObjectAttachmentsItemKindMediaBuy | SaveMissionSuccessObjectAttachmentsItemKindRfp | SaveMissionSuccessObjectAttachmentsItemKindMaterial | SaveMissionSuccessObjectAttachmentsItemKindConnection | SaveMissionSuccessObjectAttachmentsItemKindExchange | SaveMissionSuccessObjectAttachmentsItemKindCreative | SaveMissionSuccessObjectAttachmentsItemKindAudience | SaveMissionSuccessObjectAttachmentsItemKindCatalog | SaveMissionSuccessObjectAttachmentsItemKindCreativeCollection]
    usedHere: NotRequired[SaveMissionSuccessObjectUsedHere]
    plan: NotRequired[SaveMissionSuccessObjectPlanValue | None]
    lineOptions: NotRequired[list[SaveMissionSuccessObjectLineOptionsItem]]
    '\n    The Prime\'s shortlist of off-the-shelf options per plan line; an empty list when the Mission has none. Absent when it could not be read: read the Mission again.\n    '
    estimate: NotRequired[SaveMissionSuccessMissionEstimate | None]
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
    parentProject: SaveMissionSuccessObjectParentProjectValue | None
    '\n    Deprecated: use parentMission.\n    '

SaveMissionSuccessProject: TypeAlias = SaveMissionSuccessMission

SaveMissionSuccessProjectAdvertiserValue: TypeAlias = SaveMissionSuccessMissionAdvertiserValue

SaveMissionSuccessProjectAttachmentsItemFlightValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemFlightValue

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem

SaveMissionSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent

SaveMissionSuccessProjectAttachmentsItemKindAudience: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindAudience

SaveMissionSuccessProjectAttachmentsItemKindCampaign: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCampaign

SaveMissionSuccessProjectAttachmentsItemKindCatalog: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCatalog

SaveMissionSuccessProjectAttachmentsItemKindConnection: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindConnection

SaveMissionSuccessProjectAttachmentsItemKindCreative: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCreative

SaveMissionSuccessProjectAttachmentsItemKindExchange: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindExchange

SaveMissionSuccessProjectAttachmentsItemKindMaterial: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMaterial

SaveMissionSuccessProjectAttachmentsItemKindMediaBuy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuy

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyCampaignValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyCampaignValue

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItem

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation

SaveMissionSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsValue

SaveMissionSuccessProjectAttachmentsItemKindRfp: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindRfp

SaveMissionSuccessProjectAttachmentsItemPartnersItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemPartnersItem

SaveMissionSuccessProjectAttentionItem: TypeAlias = SaveMissionSuccessMissionAttentionItem

SaveMissionSuccessProjectAutonomy: TypeAlias = SaveMissionSuccessMissionAutonomy

SaveMissionSuccessProjectAutonomyQuality: TypeAlias = SaveMissionSuccessMissionAutonomyQuality

SaveMissionSuccessProjectBounds: TypeAlias = SaveMissionSuccessMissionBounds

SaveMissionSuccessProjectBoundsApprovalValue: TypeAlias = SaveMissionSuccessMissionBoundsApprovalValue

SaveMissionSuccessProjectBoundsBudget: TypeAlias = SaveMissionSuccessMissionBoundsBudget

SaveMissionSuccessProjectBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessMissionBoundsBudgetAllocationsValue

SaveMissionSuccessProjectBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessMissionBoundsBudgetPeriodsItem

SaveMissionSuccessProjectBoundsChannels: TypeAlias = SaveMissionSuccessMissionBoundsChannels

SaveMissionSuccessProjectBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessMissionBoundsChannelsMixTargetsValue

SaveMissionSuccessProjectBoundsFlight: TypeAlias = SaveMissionSuccessMissionBoundsFlight

SaveMissionSuccessProjectBoundsLimits: TypeAlias = SaveMissionSuccessMissionBoundsLimits

SaveMissionSuccessProjectBoundsLinesItem: TypeAlias = SaveMissionSuccessMissionBoundsLinesItem

SaveMissionSuccessProjectBoundsLinesItemMatch: TypeAlias = SaveMissionSuccessMissionBoundsLinesItemMatch

SaveMissionSuccessProjectBoundsLinesItemMatchContentCategoriesItem: TypeAlias = SaveMissionSuccessMissionBoundsLinesItemMatchContentCategoriesItem

SaveMissionSuccessProjectBoundsLinesItemPeriodCap: TypeAlias = SaveMissionSuccessMissionBoundsLinesItemPeriodCap

SaveMissionSuccessProjectBoundsTargets: TypeAlias = SaveMissionSuccessMissionBoundsTargets

SaveMissionSuccessProjectCreatedByValue: TypeAlias = SaveMissionSuccessMissionCreatedByValue

SaveMissionSuccessProjectIuUseValue: TypeAlias = SaveMissionSuccessMissionIuUseValue

SaveMissionSuccessProjectLead: TypeAlias = SaveMissionSuccessMissionLead

SaveMissionSuccessProjectParentProjectValue: TypeAlias = SaveMissionSuccessMissionParentMissionValue

SaveMissionSuccessProjectPendingBounds: TypeAlias = SaveMissionSuccessMissionPendingBounds

SaveMissionSuccessProjectPendingBoundsApprovalValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsApprovalValue

SaveMissionSuccessProjectPendingBoundsBudget: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudget

SaveMissionSuccessProjectPendingBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudgetAllocationsValue

SaveMissionSuccessProjectPendingBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudgetPeriodsItem

SaveMissionSuccessProjectPendingBoundsChannels: TypeAlias = SaveMissionSuccessMissionPendingBoundsChannels

SaveMissionSuccessProjectPendingBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsChannelsMixTargetsValue

SaveMissionSuccessProjectPendingBoundsFlight: TypeAlias = SaveMissionSuccessMissionPendingBoundsFlight

SaveMissionSuccessProjectPendingBoundsLimits: TypeAlias = SaveMissionSuccessMissionPendingBoundsLimits

SaveMissionSuccessProjectPendingBoundsLinesItem: TypeAlias = SaveMissionSuccessMissionPendingBoundsLinesItem

SaveMissionSuccessProjectPendingBoundsLinesItemMatch: TypeAlias = SaveMissionSuccessMissionPendingBoundsLinesItemMatch

SaveMissionSuccessProjectPendingBoundsLinesItemMatchContentCategoriesItem: TypeAlias = SaveMissionSuccessMissionPendingBoundsLinesItemMatchContentCategoriesItem

SaveMissionSuccessProjectPendingBoundsLinesItemPeriodCap: TypeAlias = SaveMissionSuccessMissionPendingBoundsLinesItemPeriodCap

SaveMissionSuccessProjectPendingBoundsTargets: TypeAlias = SaveMissionSuccessMissionPendingBoundsTargets

SaveMissionSuccessProjectPlanValue: TypeAlias = SaveMissionSuccessMissionPlanValue

SaveMissionSuccessProjectPlanValueNextValue: TypeAlias = SaveMissionSuccessMissionPlanValueNextValue

SaveMissionSuccessProjectProgress: TypeAlias = SaveMissionSuccessMissionProgress

SaveMissionSuccessProjectProgressGoalValue: TypeAlias = SaveMissionSuccessMissionProgressGoalValue

SaveMissionSuccessProjectSpaceKindAdvertiser: TypeAlias = SaveMissionSuccessMissionSpaceKindAdvertiser

SaveMissionSuccessProjectSpaceKindDesk: TypeAlias = SaveMissionSuccessMissionSpaceKindDesk

SaveMissionSuccessProjectSpendDataThrough: TypeAlias = SaveMissionSuccessMissionSpendDataThrough

SaveMissionSuccessProjectSpendValue: TypeAlias = SaveMissionSuccessMissionSpendValue

SaveMissionSuccessProjectUsedHere: TypeAlias = SaveMissionSuccessMissionUsedHere

SaveMissionSuccessProjectUsedHereAudiences: TypeAlias = SaveMissionSuccessMissionUsedHereAudiences

SaveMissionSuccessProjectUsedHereAudiencesItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereAudiencesItemsItem

SaveMissionSuccessProjectUsedHereCatalogs: TypeAlias = SaveMissionSuccessMissionUsedHereCatalogs

SaveMissionSuccessProjectUsedHereCatalogsItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereCatalogsItemsItem

SaveMissionSuccessProjectUsedHereCreatives: TypeAlias = SaveMissionSuccessMissionUsedHereCreatives

SaveMissionSuccessProjectUsedHereCreativesItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereCreativesItemsItem

SaveMissionSuccessProjectViewerCan: TypeAlias = SaveMissionSuccessMissionViewerCan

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
    mission: SaveMissionSuccessMission

class SaveMissionResultActionPreview(TypedDict):
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    action: Literal["preview"]
    change: Literal["stop", "resume"]
    outcome: Literal["would_save", "would_request_approval", "unchanged"]
    mission: SaveMissionSuccessMission

class SaveMissionResultKindMission(TypedDict):
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    kind: Literal["mission"]
    object: SaveMissionSuccessObject
    canvas: NotRequired[SaveMissionResultKindMissionCanvas]

SaveMissionResult: TypeAlias = "SaveMissionResultKindMission | SaveMissionResultActionApprovalRequired | SaveMissionResultActionPreview"

SaveMissionResultKindProject: TypeAlias = SaveMissionResultKindMission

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
    eventTypes: list[Literal["creative.rejected", "creative.changes_requested", "creative.sync_failed", "media_buy.stuck", "media_buy.forward_failed", "media_buy.source_rejected", "media_buy.spend_conflict_paused", "campaign.unhealthy", "proposals.received", "pull_request.changed", "media_buy.delivery_stale"]]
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
    '\n    The workspace file (a .py file of at most 256 KB) the function runs: in its Mission’s workspace, or the account’s when it has no Mission. One over 5,000 lines fails Apostra’s review. Required to propose.\n    '
    workspaceRevision: NotRequired[int]
    '\n    The file revision it pins. A function never follows a newer revision. Required to propose.\n    '
    trigger: NotRequired[SavePrimeFunctionInputTriggerKindSchedule | SavePrimeFunctionInputTriggerKindEvent | SavePrimeFunctionInputTriggerKindWebhook]
    '\n    What starts a run: {kind:"schedule", schedule} with {kind:"cron", expression, timezone}, {kind:"every", intervalMinutes} (15 or more) or {kind:"at", runAt}; {kind:"event", eventTypes} (1 to 10 exact event names); or {kind:"webhook"}. Required to propose.\n    '
    advertiserId: NotRequired[str]
    '\n    The one advertiser it runs for. Or send advertiserIds.\n    '
    advertiserIds: NotRequired[list[str]]
    '\n    An account-level function’s advertisers, 1 to 20. Or send advertiserId.\n    '
    missionId: NotRequired[str]
    '\n    The Mission it works for and posts in, required to propose except on a seat binding: that advertiser’s, or an account-level Mission holding every named advertiser. Work across a whole advertiser goes in a standing Mission for it.\n    '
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
    projectId: NotRequired[str]
    '\n    Deprecated: use missionId.\n    '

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
    eventTypes: list[Literal["creative.rejected", "creative.changes_requested", "creative.sync_failed", "media_buy.stuck", "media_buy.forward_failed", "media_buy.source_rejected", "media_buy.spend_conflict_paused", "campaign.unhealthy", "proposals.received", "pull_request.changed", "media_buy.delivery_stale"]]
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
    missionId: str | None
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
    projectId: str | None
    '\n    Deprecated: use missionId.\n    '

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

class SaveProjectInputLineOptionsItemOptionsItemProductsItem(TypedDict):
    productId: str
    '\n    Qualified ID returned by discovery. Pass it unchanged.\n    '
    inventorySourceId: NotRequired[str]
    '\n    Returned inventory source ID. Pass unchanged when present to keep modular products unambiguous.\n    '
    salesAgentId: NotRequired[str]
    '\n    Returned sales agent ID. Pass unchanged when present to preserve the selected seller route.\n    '
    pricingOptionId: NotRequired[str]
    '\n    Returned Product pricing option ID. Pass unchanged when present.\n    '
    productQueryId: str
    '\n    The `productQueryId` of the search that returned this product, the id `save_media_buy` takes. It is checked when you save: that search must list this product for this option\'s seller. A read returns no search id, so search again before you save a shortlist you read back.\n    '

class SaveProjectInputLineOptionsItemOptionsItem(TypedDict):
    sellerAccountId: SaveMissionRequestLineOptionsItemOptionsItemSellerAccountId
    '\n    The seller\'s Account id, as `search` returns it.\n    '
    products: list[SaveProjectInputLineOptionsItemOptionsItemProductsItem]
    '\n    The products to pick at this seller, named as `save_media_buy` names a product, so the pick goes into a buy unchanged, with the `productQueryId` of the search that returned each one. Each pick must come from a search of this option\'s seller and is checked when you save. At most 10 products per option, each id at most 512 characters (a pricing option id at most 180).\n    '
    budget: NotRequired[float]
    '\n    What you would spend on this option, in the plan\'s currency. Omit it if you wouldn\'t size it yet.\n    '
    fit: str
    '\n    One short summary of why this option fits the line, up to 300 characters.\n    '

class SaveProjectInputLineOptionsItem(TypedDict):
    planLineId: str
    '\n    A line of this Mission that is still in its plan, by its `planLineId`.\n    '
    featured: int
    '\n    How many of the options, from the first, the line shows without being opened.\n    '
    sellersConsidered: int
    '\n    How many sellers you judged to match this line. It can\'t be fewer than the distinct sellers in `options`.\n    '
    options: list[SaveProjectInputLineOptionsItemOptionsItem]
    '\n    Your picks, best first; the order is kept. At most 20 options per line and 100 across the Mission, counting the options kept for sellers you are not shown right now. An empty list clears the options you are shown.\n    '

class SaveProjectInputPlanStepsItemRepeat(TypedDict):
    on: list[Literal["mon", "tue", "wed", "thu", "fri", "sat", "sun"]]
    '\n    The weekdays it comes back on; dueAt is on one of them.\n    '
    until: NotRequired[str]
    '\n    The last date, or omit it for none.\n    '

class SaveProjectInputPlanStepsItemWaitingOn(TypedDict):
    party: Literal["person", "partner", "agent"]
    '\n    person: a person on the Mission. partner: the sellers. agent: the Prime.\n    '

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
    size: NotRequired[Literal["micro", "small", "medium", "large"]]
    '\n    The size of the task the step is, set by whoever proposes the plan, so the Mission can show its estimated IUs. A step with no size is left out of the estimate and counted as unsized.\n    '
    repeat: NotRequired[SaveProjectInputPlanStepsItemRepeat]
    '\n    Makes the step a weekly routine: it comes back on these weekdays, starting on dueAt.\n    '

class SaveProjectInputSpaceKindAdvertiser(TypedDict):
    kind: Literal["advertiser"]
    '\n    The Mission is for an advertiser.\n    '
    id: SaveMissionRequestSpaceId
    '\n    The advertiser; the same as sending advertiserId.\n    '

class SaveProjectInputSpaceKindDesk(TypedDict):
    kind: Literal["desk"]
    '\n    The Mission works a desk of one of Apostra\'s own accounts.\n    '
    key: str
    '\n    The desk\'s product-map key, such as commercial/france. Only in one of Apostra\'s own accounts, and set by a staff member\'s approval.\n    '

SaveProjectRequestAttach: TypeAlias = SaveMissionRequestAttach

SaveProjectRequestAttachmentsItem: TypeAlias = SaveMissionRequestAttachmentsItem

SaveProjectResultActionApprovalRequired: TypeAlias = SaveMissionResultActionApprovalRequired

SaveProjectResultActionApprovalRequiredApproversItem: TypeAlias = SaveMissionResultActionApprovalRequiredApproversItem

SaveProjectResultActionPreview: TypeAlias = SaveMissionResultActionPreview

class SaveProjectResultKindMissionCanvasVersion(TypedDict):
    version: int
    state: Literal["draft", "accepted", "declined", "superseded"]
    basedOnVersion: int | None
    sha256: str
    sizeBytes: int
    updatedAt: str

class SaveProjectResultKindMissionCanvas(TypedDict):
    action: Literal["saved", "draft_saved", "accepted", "declined", "unchanged", "would_save"]
    version: SaveProjectResultKindMissionCanvasVersion

class SaveProjectResultKindMission(TypedDict):
    deprecated: NotRequired[SaveMissionSuccessDeprecated]
    '\n    True when the call used an old name of this tool.\n    '
    replacement: NotRequired[SaveMissionSuccessReplacement]
    '\n    The tool that replaces the old name called.\n    '
    kind: Literal["mission"]
    object: SaveMissionSuccessObject
    canvas: NotRequired[SaveProjectResultKindMissionCanvas]

SaveProjectResult: TypeAlias = "SaveProjectResultKindMission | SaveProjectResultActionApprovalRequired | SaveProjectResultActionPreview"

SaveProjectResultKindProject: TypeAlias = SaveMissionResultKindMission

SaveProjectResultKindProjectCanvas: TypeAlias = SaveMissionResultKindMissionCanvas

SaveProjectResultKindProjectCanvasVersion: TypeAlias = SaveMissionResultKindMissionCanvasVersion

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

SaveProjectSuccessProject: TypeAlias = SaveMissionSuccessMission

SaveProjectSuccessProjectAdvertiserValue: TypeAlias = SaveMissionSuccessMissionAdvertiserValue

SaveProjectSuccessProjectAttachmentsItemFlightValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemFlightValue

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceAiTool

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceC2pa

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDeclaredBy

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosure

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceVerificationItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationPostsItemProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceAiTool

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceC2pa

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDeclaredBy

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosure

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceDisclosureJurisdictionsItemRenderGuidance

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceEmbeddedProvenanceItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceVerificationItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItem

SaveProjectSuccessProjectAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent: TypeAlias = SaveMissionSuccessMissionAttachmentsItemInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogoProvenanceWatermarksItemVerifyAgent

SaveProjectSuccessProjectAttachmentsItemKindAudience: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindAudience

SaveProjectSuccessProjectAttachmentsItemKindCampaign: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCampaign

SaveProjectSuccessProjectAttachmentsItemKindCatalog: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCatalog

SaveProjectSuccessProjectAttachmentsItemKindConnection: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindConnection

SaveProjectSuccessProjectAttachmentsItemKindCreative: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindCreative

SaveProjectSuccessProjectAttachmentsItemKindExchange: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindExchange

SaveProjectSuccessProjectAttachmentsItemKindMaterial: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMaterial

SaveProjectSuccessProjectAttachmentsItemKindMediaBuy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuy

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyCampaignValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyCampaignValue

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItem

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallment

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemInstallmentCollectionRef

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationEvidence

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItem

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemIdentityRef

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationPostsItemReferenceAuthorization

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationValue

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedBy

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverride

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideColors

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByBrandKitOverrideLogo

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsItemsItemPublicationVerifiedByDataSubjectContestation

SaveProjectSuccessProjectAttachmentsItemKindMediaBuyInstallmentsValue: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindMediaBuyInstallmentsValue

SaveProjectSuccessProjectAttachmentsItemKindRfp: TypeAlias = SaveMissionSuccessMissionAttachmentsItemKindRfp

SaveProjectSuccessProjectAttachmentsItemPartnersItem: TypeAlias = SaveMissionSuccessMissionAttachmentsItemPartnersItem

SaveProjectSuccessProjectAttentionItem: TypeAlias = SaveMissionSuccessMissionAttentionItem

SaveProjectSuccessProjectAutonomy: TypeAlias = SaveMissionSuccessMissionAutonomy

SaveProjectSuccessProjectAutonomyQuality: TypeAlias = SaveMissionSuccessMissionAutonomyQuality

SaveProjectSuccessProjectBounds: TypeAlias = SaveMissionSuccessMissionBounds

SaveProjectSuccessProjectBoundsApprovalValue: TypeAlias = SaveMissionSuccessMissionBoundsApprovalValue

SaveProjectSuccessProjectBoundsBudget: TypeAlias = SaveMissionSuccessMissionBoundsBudget

SaveProjectSuccessProjectBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessMissionBoundsBudgetAllocationsValue

SaveProjectSuccessProjectBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessMissionBoundsBudgetPeriodsItem

SaveProjectSuccessProjectBoundsChannels: TypeAlias = SaveMissionSuccessMissionBoundsChannels

SaveProjectSuccessProjectBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessMissionBoundsChannelsMixTargetsValue

SaveProjectSuccessProjectBoundsFlight: TypeAlias = SaveMissionSuccessMissionBoundsFlight

SaveProjectSuccessProjectBoundsLimits: TypeAlias = SaveMissionSuccessMissionBoundsLimits

SaveProjectSuccessProjectBoundsTargets: TypeAlias = SaveMissionSuccessMissionBoundsTargets

SaveProjectSuccessProjectCreatedByValue: TypeAlias = SaveMissionSuccessMissionCreatedByValue

SaveProjectSuccessProjectIuUseValue: TypeAlias = SaveMissionSuccessMissionIuUseValue

SaveProjectSuccessProjectLead: TypeAlias = SaveMissionSuccessMissionLead

SaveProjectSuccessProjectParentProjectValue: TypeAlias = SaveMissionSuccessMissionParentMissionValue

SaveProjectSuccessProjectPendingBounds: TypeAlias = SaveMissionSuccessMissionPendingBounds

SaveProjectSuccessProjectPendingBoundsApprovalValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsApprovalValue

SaveProjectSuccessProjectPendingBoundsBudget: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudget

SaveProjectSuccessProjectPendingBoundsBudgetAllocationsValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudgetAllocationsValue

SaveProjectSuccessProjectPendingBoundsBudgetPeriodsItem: TypeAlias = SaveMissionSuccessMissionPendingBoundsBudgetPeriodsItem

SaveProjectSuccessProjectPendingBoundsChannels: TypeAlias = SaveMissionSuccessMissionPendingBoundsChannels

SaveProjectSuccessProjectPendingBoundsChannelsMixTargetsValue: TypeAlias = SaveMissionSuccessMissionPendingBoundsChannelsMixTargetsValue

SaveProjectSuccessProjectPendingBoundsFlight: TypeAlias = SaveMissionSuccessMissionPendingBoundsFlight

SaveProjectSuccessProjectPendingBoundsLimits: TypeAlias = SaveMissionSuccessMissionPendingBoundsLimits

SaveProjectSuccessProjectPendingBoundsTargets: TypeAlias = SaveMissionSuccessMissionPendingBoundsTargets

SaveProjectSuccessProjectPlanValue: TypeAlias = SaveMissionSuccessMissionPlanValue

SaveProjectSuccessProjectPlanValueNextValue: TypeAlias = SaveMissionSuccessMissionPlanValueNextValue

SaveProjectSuccessProjectProgress: TypeAlias = SaveMissionSuccessMissionProgress

SaveProjectSuccessProjectProgressGoalValue: TypeAlias = SaveMissionSuccessMissionProgressGoalValue

SaveProjectSuccessProjectSpendDataThrough: TypeAlias = SaveMissionSuccessMissionSpendDataThrough

SaveProjectSuccessProjectSpendValue: TypeAlias = SaveMissionSuccessMissionSpendValue

SaveProjectSuccessProjectUsedHere: TypeAlias = SaveMissionSuccessMissionUsedHere

SaveProjectSuccessProjectUsedHereAudiences: TypeAlias = SaveMissionSuccessMissionUsedHereAudiences

SaveProjectSuccessProjectUsedHereAudiencesItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereAudiencesItemsItem

SaveProjectSuccessProjectUsedHereCatalogs: TypeAlias = SaveMissionSuccessMissionUsedHereCatalogs

SaveProjectSuccessProjectUsedHereCatalogsItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereCatalogsItemsItem

SaveProjectSuccessProjectUsedHereCreatives: TypeAlias = SaveMissionSuccessMissionUsedHereCreatives

SaveProjectSuccessProjectUsedHereCreativesItemsItem: TypeAlias = SaveMissionSuccessMissionUsedHereCreativesItemsItem

SaveProjectSuccessProjectViewerCan: TypeAlias = SaveMissionSuccessMissionViewerCan
