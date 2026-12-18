# Generated. Do not edit.
from __future__ import annotations

from typing import Literal, NotRequired, TypeAlias, TypedDict, Union
from ._models_03 import (
    JsonValue,
)

class SaveAgentInputOperatorKindEXISTING(TypedDict):
    kind: Literal["EXISTING"]
    '\n    Reuse a claimed provider operator.\n    '
    operatorUid: str
    '\n    Claimed provider operator ID to reuse.\n    '

class SaveAgentInputOperatorKindNEW(TypedDict):
    kind: Literal["NEW"]
    '\n    Create a provider operator.\n    '
    displayName: str
    '\n    Name for the new provider operator.\n    '

class SaveAgentInput(TypedDict):
    agentId: NotRequired[str]
    '\n    Agent ID. Seller: the Sales Agent to confirm. Developer: omit it to register an Agent, or send it to update that owned Agent.\n    '
    sourceId: NotRequired[str]
    '\n    Seller Source ID.\n    '
    productMode: NotRequired[Literal["WHOLESALE", "COMPOSING", "BOTH"]]
    '\n    Product mode.\n    '
    reason: NotRequired[str]
    '\n    Reason for change.\n    '
    kind: NotRequired[Literal["sales", "creative", "proposal"]]
    '\n    Agent kind to register: sales, creative or proposal.\n    '
    displayName: NotRequired[str]
    '\n    Agent name.\n    '
    certificationRequested: NotRequired[bool]
    '\n    Allow certification buys.\n    '
    isArchived: NotRequired[bool]
    '\n    Archive or restore.\n    '
    runCreativeConformance: NotRequired[Literal[True]]
    '\n    Run creative conformance.\n    '
    claim: NotRequired[Literal[True]]
    '\n    Claim a mapped Agent.\n    '
    operator: NotRequired[SaveAgentInputOperatorKindEXISTING | SaveAgentInputOperatorKindNEW]
    '\n    New Agent operator.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Registration key.\n    '
    agentUrl: NotRequired[str]
    '\n    Agent https URL.\n    '
    dryRun: NotRequired[bool]
    '\n    Read agentUrl and save nothing.\n    '
    salesMode: NotRequired[Literal["WHOLESALE", "COMPOSING", "BOTH"]]
    '\n    Sales Agent mode.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveAgentRecordInput(TypedDict):
    recordId: NotRequired[str]
    '\n    Record to correct, forget or restore. Omit only to save a new memory.\n    '
    expectedRevision: NotRequired[int]
    '\n    revision from the last read. Required with recordId; a stale one is refused.\n    '
    isArchived: NotRequired[bool]
    '\n    true forgets the record (it is kept and can be restored); false restores it. Send alone with recordId and expectedRevision.\n    '
    scope: NotRequired[Literal["account", "advertiser", "project", "person"]]
    '\n    Whose memory a new record joins: account, advertiser, Project, or the person the turn runs for.\n    '
    advertiserId: NotRequired[str]
    '\n    The advertiser of a new advertiser record: the one the turn is for.\n    '
    projectId: NotRequired[str]
    '\n    The Project of a new Project record: the one the turn is for.\n    '
    campaignId: NotRequired[str]
    '\n    One of that advertiser’s campaigns a new advertiser record concerns.\n    '
    recordType: NotRequired[Literal["fact", "event", "instruction", "file"]]
    '\n    fact (true until replaced), event (happened at a time), instruction (how a person wants the agent to work), or file: the one memory page of the account or of an advertiser (the goal, what was learned, how work is done there, what was tried), with no topic. Save the whole page again to change it; never put one person’s own memory in it.\n    '
    topic: NotRequired[str]
    '\n    Short key a new fact or instruction is about, such as cpm-ceiling. A newer record on the same topic replaces the older one.\n    '
    occurredAt: NotRequired[str]
    '\n    When a new event happened. Events only.\n    '
    text: NotRequired[str]
    '\n    The memory in words, at most 1,000 characters (a file 4,000). Required for a new record.\n    '
    content: NotRequired[dict[str, JsonValue] | None]
    '\n    Structured detail as one JSON object of at most 256 KB, such as measurement rows. null clears it on a correction.\n    '
    materialIds: NotRequired[list[str]]
    '\n    Library materials the record cites, at most 20. Citing grants no access.\n    '
    reason: NotRequired[str]
    '\n    Why the agent saved a new record.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveAgentRecordSuccessAgentRecord(TypedDict):
    id: str
    scope: Literal["account", "advertiser", "project", "person"]
    advertiserId: str | None
    projectId: str | None
    campaignId: str | None
    userId: str | None
    recordType: Literal["fact", "event", "instruction", "file"]
    topic: str | None
    occurredAt: str | None
    text: str
    content: NotRequired[JsonValue]
    materialIds: list[str]
    revision: int
    isArchived: bool
    supersedesRecordId: str | None
    supersededByRecordId: str | None
    unattended: bool
    askedByUserId: str | None
    writtenByAgentId: str | None
    lastEditedByUserId: str | None
    sourceAdvertiserIds: list[str]
    createdAt: str
    updatedAt: str

SaveAgentRecordSuccessSaveAgentRecordAction: TypeAlias = Literal["created", "unchanged", "archived_by_person", "revised", "archived", "restored"]

class SaveAgentRecordResult(TypedDict):
    action: SaveAgentRecordSuccessSaveAgentRecordAction
    agentRecord: SaveAgentRecordSuccessAgentRecord

SaveAgentRequestSaveAgentDeveloperCreateInput: TypeAlias = SaveAgentInput

SaveAgentRequestSaveAgentDeveloperCreateInputOperatorKindEXISTING: TypeAlias = SaveAgentInputOperatorKindEXISTING

SaveAgentRequestSaveAgentDeveloperCreateInputOperatorKindNEW: TypeAlias = SaveAgentInputOperatorKindNEW

SaveAgentRequestSaveAgentDeveloperUpdateInput: TypeAlias = SaveAgentInput

SaveAgentRequestSaveAgentSellerSaveInput: TypeAlias = SaveAgentInput

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectConnection(TypedDict):
    state: Literal["connected"]
    revision: str | None

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectNotReadYetValue(TypedDict):
    reason: Literal["authentication_required"]

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectReadingValue(TypedDict):
    agentUrl: str | None
    transport: Literal["mcp"] | None
    protocols: list[str]
    adcpVersions: list[str]
    buyingModes: list[str]
    alsoDeclares: list[str]
    brandJsonUrl: str | None

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectTestStart(TypedDict):
    taskCall: str
    assistantCall: str

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectTest(TypedDict):
    profile: Literal["endpoint-brief", "creative-conformance"]
    state: Literal["passed", "failed", "timed_out", "not_started"]
    reason: NotRequired[Literal["rate_limited", "unavailable"]]
    finding: NotRequired[str]
    start: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectTestStart]

class SaveAgentResultKindAgentWithObjectDisplayNameObjectClaimAgentsItem(TypedDict):
    agentId: str
    displayName: str

class SaveAgentResultKindAgentWithObjectDisplayNameObjectClaim(TypedDict):
    operatorName: str
    alreadyClaimed: bool
    agentCount: int
    agents: list[SaveAgentResultKindAgentWithObjectDisplayNameObjectClaimAgentsItem]

class SaveAgentResultKindAgentWithObjectDisplayNameObjectCreativeConformanceFailedStepsItem(TypedDict):
    id: str
    title: str
    error: str | None

class SaveAgentResultKindAgentWithObjectDisplayNameObjectCreativeConformance(TypedDict):
    runId: str
    outcome: Literal["passed", "failed"]
    stepsRun: int
    failedSteps: list[SaveAgentResultKindAgentWithObjectDisplayNameObjectCreativeConformanceFailedStepsItem]

class SaveAgentResultKindAgentWithObjectDisplayNameObject(TypedDict):
    agentId: str
    displayName: str
    certificationRequested: NotRequired[bool]
    isArchived: NotRequired[bool]
    creativeConformance: NotRequired[SaveAgentResultKindAgentWithObjectDisplayNameObjectCreativeConformance]
    claim: NotRequired[SaveAgentResultKindAgentWithObjectDisplayNameObjectClaim]

class SaveAgentResultKindAgentWithObjectDisplayName(TypedDict):
    kind: Literal["agent"]
    outcome: Literal["developer_updated"]
    object: SaveAgentResultKindAgentWithObjectDisplayNameObject

class SaveAgentResultKindAgentWithObjectProductModeAndObjectScopeObject(TypedDict):
    agentId: str
    productMode: Literal["WHOLESALE", "COMPOSING", "BOTH"]
    scope: Literal["agent", "seller_binding"]
    bindingId: NotRequired[str]

class SaveAgentResultKindAgentWithObjectProductModeAndObjectScope(TypedDict):
    kind: Literal["agent"]
    outcome: Literal["seller_saved"]
    object: SaveAgentResultKindAgentWithObjectProductModeAndObjectScopeObject

class SaveAgentResultKindBuyerAgentObject(TypedDict):
    principalId: str
    displayName: str
    lifecycleState: Literal["active"]

class SaveAgentResultKindBuyerAgent(TypedDict):
    kind: Literal["buyer_agent"]
    outcome: Literal["developer_created"]
    object: SaveAgentResultKindBuyerAgentObject

SaveAgentSuccessObjectInferredAlternativeKindsItem: TypeAlias = Literal["sales", "creative", "proposal", "buyer"]

SaveAgentSuccessObjectInferredKind: TypeAlias = Literal["sales", "creative", "proposal", "buyer"]

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectInferredValue(TypedDict):
    kind: SaveAgentSuccessObjectInferredKind | None
    kindReason: Literal["declared_protocol", "declared_buyer_specialism", "brand_json_buying_agent"] | None
    alternativeKinds: list[SaveAgentSuccessObjectInferredAlternativeKindsItem]
    salesMode: Literal["WHOLESALE", "COMPOSING", "BOTH"] | None
    salesModeProvenance: Literal["AGENT_DECLARED", "OWNER_CONFIRMED"] | None
    displayName: str
    displayNameSource: Literal["agent", "host", "developer"]

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObject(TypedDict):
    agentId: str
    displayName: str
    role: Literal["SALES", "CREATIVE", "PROPOSAL"]
    href: str
    created: bool
    stage: NotRequired[Literal["built", "connected", "tested", "certified", "listed"]]
    reading: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectReadingValue | None]
    inferred: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectInferredValue | None]
    connection: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectConnection]
    test: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectTest]
    endpointControl: NotRequired[Literal["unverified", "verified"]]
    notReadYet: NotRequired[SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObjectNotReadYetValue | None]

class SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRole(TypedDict):
    kind: Literal["agent"]
    outcome: Literal["developer_created"]
    object: SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRoleObject

SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferredAlternativeKindsItem: TypeAlias = Literal["sales", "creative", "proposal", "buyer"]

SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferredKind: TypeAlias = Literal["sales", "creative", "proposal", "buyer"]

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferred(TypedDict):
    kind: SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferredKind | None
    kindReason: Literal["declared_protocol", "declared_buyer_specialism", "brand_json_buying_agent"] | None
    alternativeKinds: list[SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferredAlternativeKindsItem]
    salesMode: Literal["WHOLESALE", "COMPOSING", "BOTH"] | None
    salesModeProvenance: Literal["AGENT_DECLARED", "OWNER_CONFIRMED"] | None
    displayName: str
    displayNameSource: Literal["agent", "host", "developer"]

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectNotReadYet(TypedDict):
    reason: Literal["authentication_required"]

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectReading(TypedDict):
    agentUrl: str | None
    transport: Literal["mcp"] | None
    protocols: list[str]
    adcpVersions: list[str]
    buyingModes: list[str]
    alsoDeclares: list[str]
    brandJsonUrl: str | None

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectWaitingAgentsItem(TypedDict):
    agentId: str
    displayName: str

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObject(TypedDict):
    reading: SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectReading
    inferred: SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectInferred
    needs: list[Literal["kind", "salesMode"]]
    waitingAgents: list[SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectWaitingAgentsItem]
    notReadYet: NotRequired[SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObjectNotReadYet]

class SaveAgentSuccessSaveAgentDeveloperPreviewedOutput(TypedDict):
    kind: Literal["agent"]
    outcome: Literal["developer_previewed"]
    object: SaveAgentSuccessSaveAgentDeveloperPreviewedOutputObject

SaveAgentResult: TypeAlias = "SaveAgentResultKindAgentWithObjectProductModeAndObjectScope | SaveAgentSuccessSaveAgentDeveloperPreviewedOutput | SaveAgentResultKindAgentWithObjectCreatedAndObjectDisplayNameAndObjectHrefAndObjectRole | SaveAgentResultKindBuyerAgent | SaveAgentResultKindAgentWithObjectDisplayName"

class SaveAskInputKindCreate(TypedDict):
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]
    kind: Literal["create"]
    '\n    File a new ask.\n    '
    type: NotRequired[Literal["support", "product", "supply", "integration", "commercial"]]
    '\n    Omit if unsure; we route it.\n    '
    title: NotRequired[str]
    '\n    What is needed or blocked.\n    '
    detail: NotRequired[str]
    '\n    Context and expected outcome.\n    '
    blocks: NotRequired[str]
    '\n    Omit when unknown.\n    '
    blocksCustomerGoLive: NotRequired[bool]
    '\n    True only when this issue prevents the client from going live.\n    '
    relatedOutcomeIdentifier: NotRequired[str]
    '\n    Known related customer Outcome identifier, if distinct.\n    '
    desiredSupply: NotRequired[str]
    '\n    Supply only: inventory or outcome needed.\n    '
    severity: NotRequired[Literal["low", "medium", "high", "urgent"]]
    '\n    high = one customer blocked. urgent = outage, several customers, or data risk.\n    '
    subject: NotRequired[str]
    '\n    Supply domain or integration vendor. Not for support, product or commercial.\n    '
    channel: NotRequired[str]
    '\n    Supply only: the inventory channel.\n    '
    countries: NotRequired[list[str]]
    '\n    Supply only: ISO alpha-2 codes of countries to buy in.\n    '

class SaveAskInputKindUpdateRequester(TypedDict):
    state: NotRequired[Literal["confirmed_resolved", "accepted", "still_blocked", "withdrawn"]]
    '\n    Your answer. Send this, priority, or both.\n    '
    priority: NotRequired[Literal["low", "medium", "high", "urgent"]]
    '\n    How urgent this ask is for you.\n    '
    note: NotRequired[str]
    '\n    Optional update context.\n    '

class SaveAskInputKindUpdate(TypedDict):
    expectedAccountId: NotRequired[int | str]
    accountId: NotRequired[int | str]
    kind: Literal["update"]
    '\n    Update your answer on an existing ask.\n    '
    id: str
    '\n    askId from a prior save_ask response.\n    '
    requester: SaveAskInputKindUpdateRequester
    '\n    Requester track for an existing ask.\n    '

SaveAskInput: TypeAlias = "SaveAskInputKindCreate | SaveAskInputKindUpdate"

SaveAskInputSeverityLowAndMediumAndHighAndUrgent: TypeAlias = SaveAskInputKindCreate

SaveAskInputSeverityLowAndMediumAndHighAndUrgentWithChannelAndSubject: TypeAlias = SaveAskInputKindCreate

SaveAskInputTypeCommercial: TypeAlias = SaveAskInputKindCreate

SaveAskInputTypeIntegration: TypeAlias = SaveAskInputKindCreate

SaveAskInputTypeProduct: TypeAlias = SaveAskInputKindCreate

SaveAskInputTypeSupply: TypeAlias = SaveAskInputKindCreate

SaveAskInputTypeSupport: TypeAlias = SaveAskInputKindCreate

SaveAskInputWithIdAndRequesterAndRequesterState: TypeAlias = SaveAskInputKindUpdate

SaveAskInputWithIdAndRequesterAndRequesterStateRequester: TypeAlias = SaveAskInputKindUpdateRequester

class SaveAskResultTypeSupportAndProductAndSupplyAndIntegrationAndCommercial(TypedDict):
    askId: str
    outcome: Literal["requester_updated"]
    type: Literal["support", "product", "supply", "integration", "commercial"]
    filed: Literal[False]
    updated: Literal[True]
    requesterState: NotRequired[Literal["confirmed_resolved", "accepted", "still_blocked", "withdrawn"]]
    requesterPriority: NotRequired[Literal["low", "medium", "high", "urgent"]]

class SaveAskResultValue(TypedDict):
    outcome: Literal["filing_refused"]
    type: Literal["product", "supply", "integration"]
    filed: Literal[False]

SaveAskSuccessAskId: TypeAlias = str | None

class SaveAskResultTypeIntegration(TypedDict):
    askId: NotRequired[SaveAskSuccessAskId]
    outcome: Literal["integration_filed"]
    type: Literal["integration"]
    filed: Literal[True]

class SaveAskResultTypeProduct(TypedDict):
    askId: NotRequired[SaveAskSuccessAskId]
    outcome: Literal["product_state"]
    type: Literal["product"]
    filed: bool
    created: bool
    state: str

class SaveAskResultTypeSupply(TypedDict):
    askId: NotRequired[SaveAskSuccessAskId]
    outcome: Literal["supply_registry"]
    type: Literal["supply"]
    filed: Literal[True]
    created: bool
    registryStatus: Literal["found", "missing", "unavailable"]

class SaveAskResultTypeSupportAndCommercialWithEscalationUid(TypedDict):
    askId: NotRequired[SaveAskSuccessAskId]
    outcome: Literal["filed_escalation"]
    type: Literal["support", "commercial"]
    filed: Literal[True]
    escalationUid: str

class SaveAskResultTypeSupportAndCommercialWithWarning(TypedDict):
    askId: NotRequired[SaveAskSuccessAskId]
    outcome: Literal["suppressed_test_mode"]
    type: Literal["support", "commercial"]
    filed: Literal[False]
    warning: Literal["suppressed in test mode"]

SaveAskResult: TypeAlias = "SaveAskResultTypeSupportAndCommercialWithEscalationUid | SaveAskResultTypeSupportAndCommercialWithWarning | SaveAskResultTypeProduct | SaveAskResultTypeSupply | SaveAskResultTypeIntegration | SaveAskResultTypeSupportAndProductAndSupplyAndIntegrationAndCommercial | SaveAskResultValue"

class SaveAudienceRequestAudienceSourceVendor(TypedDict):
    domain: str
    '\n    Partner domain, e.g. snowflake.com.\n    '
    brand_id: NotRequired[str]
    '\n    Partner brand.\n    '

class SaveAudienceRequestAudienceSourceReferenceKindDataset(TypedDict):
    kind: Literal["dataset"]
    '\n    Shared table.\n    '
    locator: str
    '\n    The table\'s vendor path; not a URL.\n    '
    access_expires_at: NotRequired[str]
    '\n    When the share ends.\n    '
    vendor: SaveAudienceRequestAudienceSourceVendor

class SaveAudienceRequestAudienceSourceReferenceKindPlatformSegment(TypedDict):
    kind: Literal["platform_segment"]
    '\n    Distributed segment.\n    '
    segment_ref: str
    '\n    The segment\'s vendor id; not a URL.\n    '
    vendor: SaveAudienceRequestAudienceSourceVendor

SaveAudienceRequestAudienceSourceReference: TypeAlias = "SaveAudienceRequestAudienceSourceReferenceKindDataset | SaveAudienceRequestAudienceSourceReferenceKindPlatformSegment"

class SaveAudienceRequestAudienceSellerAccountRequest(TypedDict):
    accountId: str
    '\n    accounts[].id from get(kind:\'connection\').\n    '
    platformId: NotRequired[str]
    '\n    The seller\'s audience ID on that account; checked at sync.\n    '
    source: NotRequired[SaveAudienceRequestAudienceSourceReference]
    unmap: NotRequired[Literal[True]]
    '\n    True unmaps; deletes the audience if we created it.\n    '

SaveAudienceRequestSaveAudienceMemberExternalId: TypeAlias = str

class SaveAudienceRequestSaveAudienceMemberUidsItem(TypedDict):
    type: Literal["rampid", "rampid_derived", "id5", "uid2", "euid", "pairid", "maid", "hashed_email", "publisher_first_party", "world_id_nullifier", "other"]
    '\n    Platform user ID type, e.g. uid2, rampid, or maid.\n    '
    value: str
    '\n    The user ID.\n    '

class SaveAudienceRequestSaveAudienceMember(TypedDict):
    external_id: SaveAudienceRequestSaveAudienceMemberExternalId
    '\n    Audience-scoped identifier for this member. Must not contain raw PII.\n    '
    hashed_email: NotRequired[str]
    '\n    SHA-256 of lowercase, trimmed email (64-char lowercase hex).\n    '
    hashed_phone: NotRequired[str]
    '\n    SHA-256 of E.164 phone number (64-char lowercase hex).\n    '
    uids: NotRequired[list[SaveAudienceRequestSaveAudienceMemberUidsItem]]
    '\n    Platform user IDs for this member.\n    '

SaveAudienceRequestSaveAudienceRemovedMemberExternalId: TypeAlias = str

class SaveAudienceRequestSaveAudienceRemovedMember(TypedDict):
    external_id: SaveAudienceRequestSaveAudienceRemovedMemberExternalId
    '\n    external_id of the member to remove.\n    '

class SaveAudienceInputAudiencesItem(TypedDict):
    audienceId: str
    '\n    Buyer\'s identifier for this audience. Used in targeting.\n    '
    name: NotRequired[str]
    '\n    Human-readable audience name.\n    '
    add: NotRequired[list[SaveAudienceRequestSaveAudienceMember]]
    '\n    Members to add to this audience.\n    '
    remove: NotRequired[list[SaveAudienceRequestSaveAudienceRemovedMember]]
    '\n    Members to remove from this audience by external_id.\n    '
    delete: NotRequired[bool]
    '\n    When true, delete this audience entirely.\n    '
    consentBasis: NotRequired[Literal["consent", "legitimate_interest", "contract", "legal_obligation"]]
    '\n    GDPR lawful basis for processing.\n    '
    sellerAccounts: NotRequired[list[SaveAudienceRequestAudienceSellerAccountRequest]]
    '\n    Map an existing audience to the audience already on each seller account, or bind it to a partner source there; unlisted accounts are kept.\n    '

class SaveAudienceInput(TypedDict):
    advertiserId: float | str
    '\n    Numeric advertiser ID (positive integer, e.g. 42 or "42").\n    '
    audiences: list[SaveAudienceInputAudiencesItem]
    '\n    Audiences to sync. At least one required; at most 200 sellerAccounts in total.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveAudienceResult(TypedDict):
    action: Literal["synced"]
    operationId: str | None
    '\n    Member sync operation; null when every entry only mapped seller accounts.\n    '
    advertiserId: int
    audienceCount: int

class SaveBillingInputTerms(TypedDict):
    accepted: Literal[True]
    '\n    Explicitly accept the named Terms version.\n    '
    acceptedVersion: str
    '\n    Terms version shown in Plan & Billing.\n    '
    standardPlanElection: NotRequired[str]
    '\n    The offer from the billing read\'s next action. Required while Standard applies.\n    '

SaveBillingRequestSaveBillingMediaBillingAttachEntityId: TypeAlias = int

class SaveBillingRequestSaveBillingMediaBillingAttach(TypedDict):
    entityId: SaveBillingRequestSaveBillingMediaBillingAttachEntityId
    '\n    Entity to attach.\n    '
    advertiserId: NotRequired[str]
    '\n    Advertiser to attach it to.\n    '
    accountId: NotRequired[int]
    '\n    A child account of the organization.\n    '

SaveBillingRequestSaveBillingMediaBillingDetachAttachmentId: TypeAlias = int

class SaveBillingRequestSaveBillingMediaBillingDetach(TypedDict):
    attachmentId: SaveBillingRequestSaveBillingMediaBillingDetachAttachmentId
    '\n    Attachment to remove.\n    '

class SaveBillingRequestSaveBillingMediaBillingEntityAddress(TypedDict):
    street: str
    '\n    Street, one line.\n    '
    city: str
    '\n    City.\n    '
    postal_code: str
    '\n    Postal code.\n    '
    region: NotRequired[str]
    '\n    State or region.\n    '
    country: str
    '\n    ISO 3166-1 alpha-2 code.\n    '

class SaveBillingRequestSaveBillingMediaBillingEntityContactsItem(TypedDict):
    role: Literal["billing"]
    '\n    Always billing.\n    '
    email: str
    '\n    Invoice email.\n    '

SaveBillingRequestSaveBillingMediaBillingEntityId: TypeAlias = int

class SaveBillingRequestSaveBillingMediaBillingEntity(TypedDict):
    id: NotRequired[SaveBillingRequestSaveBillingMediaBillingEntityId]
    '\n    Entity to update. Omit to create one.\n    '
    legal_name: str
    '\n    Legal name on the invoice.\n    '
    tax_id: NotRequired[str]
    '\n    Tax ID, as entered.\n    '
    address: SaveBillingRequestSaveBillingMediaBillingEntityAddress
    '\n    Postal address.\n    '
    contacts: list[SaveBillingRequestSaveBillingMediaBillingEntityContactsItem]
    '\n    Invoice emails, each as a billing contact.\n    '
    currency: str
    '\n    ISO 4217 currency code\n    '
    isPrimary: NotRequired[bool]
    '\n    Make this the primary entity. The first entity is always primary.\n    '

SaveBillingRequestSaveBillingMediaBillingRemoveEntityId: TypeAlias = int

class SaveBillingRequestSaveBillingMediaBilling(TypedDict):
    entity: NotRequired[SaveBillingRequestSaveBillingMediaBillingEntity]
    '\n    Create an entity, or update the one named by id. Send the whole entity.\n    '
    removeEntityId: NotRequired[SaveBillingRequestSaveBillingMediaBillingRemoveEntityId]
    '\n    Remove an entity that has no attachments.\n    '
    attach: NotRequired[SaveBillingRequestSaveBillingMediaBillingAttach]
    '\n    Attach an entity to an advertiser or a child account. Each takes one.\n    '
    detach: NotRequired[SaveBillingRequestSaveBillingMediaBillingDetach]
    '\n    Remove an attachment.\n    '

SaveBillingRequestSaveBillingOfferResponseOfferVersion: TypeAlias = str

SaveBillingRequestSaveBillingOfferResponsePlanId: TypeAlias = str

class SaveBillingRequestSaveBillingOfferResponse(TypedDict):
    offerVersion: SaveBillingRequestSaveBillingOfferResponseOfferVersion
    '\n    offerVersion the person was shown.\n    '
    outcome: Literal["DECLINED", "DEFERRED"]
    '\n    Declined, or decide later.\n    '
    planId: NotRequired[SaveBillingRequestSaveBillingOfferResponsePlanId]
    '\n    planId of the plan the person was considering, when one was, as the billing read lists it.\n    '
    idempotencyKey: str
    '\n    Stable key; repeat it to retry.\n    '

class SaveBillingRequestSaveBillingPayer(TypedDict):
    contactName: NotRequired[str | None]
    '\n    Billing contact / payer name\n    '
    email: NotRequired[list[str] | None]
    '\n    Email addresses invoices are sent to\n    '
    ccEmails: NotRequired[list[str] | None]
    '\n    Email addresses CC’d on invoices\n    '
    phone: NotRequired[str | None]
    '\n    Billing phone number\n    '
    address: NotRequired[str | None]
    '\n    Billing street address, line 1\n    '
    address2: NotRequired[str | None]
    '\n    Billing street address, line 2\n    '
    city: NotRequired[str | None]
    '\n    Billing city\n    '
    region: NotRequired[str | None]
    '\n    Billing state/province/region\n    '
    postalCode: NotRequired[str | None]
    '\n    Billing postal/ZIP code\n    '
    countryAlpha2: NotRequired[str | None]
    '\n    Billing country (ISO 3166-1 alpha-2)\n    '
    taxId: NotRequired[str | None]
    '\n    Tax/VAT identifier shown on invoices\n    '
    idempotencyKey: NotRequired[str]
    '\n    Accepted for compatibility and ignored; the write sets values, so repeating it changes nothing further.\n    '

class SaveBillingRequestSaveBillingPaymentMethod(TypedDict):
    remove: NotRequired[str]
    '\n    Id of the saved card to remove.\n    '
    invoice: NotRequired[Literal[True]]
    '\n    Pay fees by invoice instead of a card.\n    '

SaveBillingRequestSaveBillingPlanOfferVersion: TypeAlias = str

SaveBillingRequestSaveBillingPlanPlanId: TypeAlias = str

class SaveBillingRequestSaveBillingPlan(TypedDict):
    offerVersion: SaveBillingRequestSaveBillingPlanOfferVersion
    '\n    offerVersion the person was shown.\n    '
    planId: SaveBillingRequestSaveBillingPlanPlanId
    '\n    planId of the plan to accept, as the billing read lists it under plan.offer.plans.\n    '
    paymentOptionKey: NotRequired[str]
    '\n    Server optionKey of the chosen payment option; required when the offer lists payment options. Never a price.\n    '
    idempotencyKey: str
    '\n    Stable key; repeat it with the same plan to read the approval outcome.\n    '

class SaveBillingRequestSaveBillingPrimeSpendingCap(TypedDict):
    monthlyIus: int | None
    '\n    IUs per billing cycle; 0 = none; null resets.\n    '

class SaveBillingRequestSaveBillingRenewal(TypedDict):
    renewalVersion: str
    '\n    Renewal version the person was shown.\n    '
    action: Literal["CANCEL_AT_TERM", "REINSTATE_AUTO_RENEWAL"]
    '\n    One of the renewal allowedActions.\n    '
    reason: str
    '\n    Administrator reason, recorded in audit history.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Optional key; repeat it to read the outcome. Without one, repeating the same call reads it.\n    '

class SaveBillingInput(TypedDict):
    terms: NotRequired[SaveBillingInputTerms]
    '\n    Accept Terms.\n    '
    paymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90"]]
    '\n    Terms to ask sellers for: net_15, net_30, net_45, net_60, or net_90. By default sellers approve net_60 or shorter without review. Send only the term the buyer chose; never recommend one. Returns approval_required. Send alone.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Key for paymentTerms (optional), paymentMethod and payNow (required); repeat it to read the outcome. A rejected, expired or failed approval needs a new key.\n    '
    plan: NotRequired[SaveBillingRequestSaveBillingPlan]
    '\n    Accept or switch plans; returns approval_required or plan_accepted. Send alone.\n    '
    offerResponse: NotRequired[SaveBillingRequestSaveBillingOfferResponse]
    '\n    Decline the offer or decide later. Send alone.\n    '
    renewal: NotRequired[SaveBillingRequestSaveBillingRenewal]
    '\n    Change the renewal; returns approval_required. Send alone.\n    '
    payer: NotRequired[SaveBillingRequestSaveBillingPayer]
    '\n    Change the payer details printed on invoices; saves now. Omitted fields stay, null clears one. Send alone.\n    '
    mediaBilling: NotRequired[SaveBillingRequestSaveBillingMediaBilling]
    '\n    Create, update or remove a media billing entity, or attach or detach one; saves now. One change per call. Send alone.\n    '
    primeSpendingCap: NotRequired[SaveBillingRequestSaveBillingPrimeSpendingCap]
    '\n    Set the Prime\'s spending cap; saves now. Send alone.\n    '
    paymentMethod: NotRequired[SaveBillingRequestSaveBillingPaymentMethod]
    '\n    Remove a saved card, or pay by invoice (one, not both); returns approval_required. Needs idempotencyKey. Send alone.\n    '
    payNow: NotRequired[Literal[True]]
    '\n    Charge the saved card now for the open failed payment; returns approval_required, and the payment provider reports the result later. Needs idempotencyKey. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBillingRequestSaveBillingPaymentAuthorityInput: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingPaymentAuthorityInputPaymentAuthorityActionConfirm: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingPaymentAuthorityInputPaymentAuthorityActionRequest: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingPaymentAuthorityInputPaymentAuthorityActionStatus: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingPaymentTermsInput: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingTermsInput: TypeAlias = SaveBillingInput

SaveBillingRequestSaveBillingTermsInputTerms: TypeAlias = SaveBillingInput

class SaveBillingResultActionBillingSavedTermsAcceptedFalse(TypedDict):
    accepted: Literal[False]
    governedByExistingContract: Literal[True]

class SaveBillingResultActionBillingSavedTermsAcceptedTrue(TypedDict):
    accepted: Literal[True]
    acceptedVersion: str

class SaveBillingResultActionMediaBillingSavedMediaBillingAttachmentsItem(TypedDict):
    id: int
    entityId: int
    advertiserId: NotRequired[str]
    accountId: NotRequired[int]

class SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItemAddress(TypedDict):
    street: str
    city: str
    postal_code: str
    region: NotRequired[str]
    country: str

class SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItemContactsItem(TypedDict):
    role: Literal["billing", "legal", "creative", "general"]
    email: NotRequired[str]

class SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItem(TypedDict):
    legal_name: str
    tax_id: NotRequired[str]
    address: NotRequired[SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItemAddress]
    contacts: NotRequired[list[SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItemContactsItem]]
    id: int
    currency: str
    isPrimary: bool
    '\n    The primary entity catches whatever has no attachment.\n    '

class SaveBillingResultActionMediaBillingSavedMediaBilling(TypedDict):
    visibility: Literal["visible", "redacted"]
    '\n    `redacted` for an organization-scoped service token: `redactedFields` are left out of every entity.\n    '
    redactedFields: list[str]
    entities: list[SaveBillingResultActionMediaBillingSavedMediaBillingEntitiesItem]
    attachments: list[SaveBillingResultActionMediaBillingSavedMediaBillingAttachmentsItem]

class SaveBillingResultActionMediaBillingSavedSaved(TypedDict):
    entityId: NotRequired[int]
    attachmentId: NotRequired[int]

class SaveBillingResultActionMediaBillingSavedUnavailableIncludesItem(TypedDict):
    include: str
    reason: str

class SaveBillingResultActionMediaBillingSaved(TypedDict):
    action: Literal["media_billing_saved"]
    saved: SaveBillingResultActionMediaBillingSavedSaved
    '\n    The entity or attachment the change was made to.\n    '
    mediaBilling: NotRequired[SaveBillingResultActionMediaBillingSavedMediaBilling]
    '\n    The updated entities and attachments. Left out, with an unavailableIncludes entry, when the read after the write fails.\n    '
    unavailableIncludes: NotRequired[list[SaveBillingResultActionMediaBillingSavedUnavailableIncludesItem]]

class SaveBillingResultActionOfferResponseRecordedOfferResponse(TypedDict):
    eventId: str
    outcome: Literal["DECLINED", "DEFERRED"]

class SaveBillingResultActionOfferResponseRecorded(TypedDict):
    action: Literal["offer_response_recorded"]
    offerResponse: SaveBillingResultActionOfferResponseRecordedOfferResponse

class SaveBillingResultActionPayByInvoiceChosenPaymentMethod(TypedDict):
    invoice: Literal[True]

class SaveBillingResultActionPayByInvoiceChosen(TypedDict):
    action: Literal["pay_by_invoice_chosen"]
    paymentMethod: SaveBillingResultActionPayByInvoiceChosenPaymentMethod

class SaveBillingResultActionPayNowStartedPayNow(TypedDict):
    status: Literal["processing"]

class SaveBillingResultActionPayNowStarted(TypedDict):
    action: Literal["pay_now_started"]
    payNow: SaveBillingResultActionPayNowStartedPayNow

class SaveBillingResultActionPayerSavedPayer(TypedDict):
    contactName: str | None
    '\n    Billing contact / payer name\n    '
    email: list[str]
    '\n    Email addresses invoices are sent to\n    '
    ccEmails: list[str]
    '\n    Email addresses CC’d on invoices\n    '
    phone: str | None
    '\n    Billing phone number\n    '
    address: str | None
    '\n    Billing street address, line 1\n    '
    address2: str | None
    '\n    Billing street address, line 2\n    '
    city: str | None
    '\n    Billing city\n    '
    region: str | None
    '\n    Billing state/province/region\n    '
    postalCode: str | None
    '\n    Billing postal/ZIP code\n    '
    countryAlpha2: str | None
    '\n    Billing country (ISO 3166-1 alpha-2)\n    '
    taxId: str | None
    '\n    Tax/VAT identifier shown on invoices\n    '
    complete: bool
    '\n    Whether the organization has what an invoice needs: a payer name, a street address and a country. The same rule as the `BILLING_DETAILS` gap in buyer readiness. Computed from the stored details even when the fields below are redacted.\n    '
    missing: list[Literal["contactName", "address", "countryAlpha2"]]
    '\n    The payer fields an invoice still needs, from `contactName`, `address` and `countryAlpha2`, in that order. Empty when `complete` is true. Computed from the stored details by the same rule as `complete`, even when the fields below are redacted.\n    '
    visibility: Literal["visible", "redacted"]
    '\n    `redacted` for an organization-scoped service token: the fields in `redactedFields` are `null` (the email lists are empty) so a caller can tell "not allowed" from "empty".\n    '
    redactedFields: list[str]

class SaveBillingResultActionPayerSaved(TypedDict):
    action: Literal["payer_saved"]
    payer: SaveBillingResultActionPayerSavedPayer

class SaveBillingResultActionPaymentMethodRemovedPaymentMethod(TypedDict):
    id: str
    removed: Literal[True]

class SaveBillingResultActionPaymentMethodRemoved(TypedDict):
    action: Literal["payment_method_removed"]
    paymentMethod: SaveBillingResultActionPaymentMethodRemovedPaymentMethod

class SaveBillingResultActionPlanAcceptedPlan(TypedDict):
    bindingId: str
    planId: str
    planName: str
    paymentOptionKey: str | None
    takesEffect: Literal["now", "at_term_end"]
    termStart: str
    termEnd: str

class SaveBillingResultActionPlanAccepted(TypedDict):
    action: Literal["plan_accepted"]
    plan: SaveBillingResultActionPlanAcceptedPlan

class SaveBillingResultActionPrimeSpendingCapSavedPrimeSpendingCap(TypedDict):
    monthlyIus: int
    isDefault: bool
    usedIus: float
    cycleStart: str
    cycleEnd: str

class SaveBillingResultActionPrimeSpendingCapSaved(TypedDict):
    action: Literal["prime_spending_cap_saved"]
    primeSpendingCap: SaveBillingResultActionPrimeSpendingCapSavedPrimeSpendingCap

class SaveBillingResultActionRenewalChangedRenewal(TypedDict):
    instructionId: str
    instruction: Literal["CANCEL_AT_TERM", "REINSTATE_AUTO_RENEWAL"]
    effectiveAt: str
    changeCutoffAt: str

class SaveBillingResultActionRenewalChanged(TypedDict):
    action: Literal["renewal_changed"]
    renewal: SaveBillingResultActionRenewalChangedRenewal

class SaveBillingResultActionTermsAcceptedPlanValue(TypedDict):
    bindingId: str
    planId: str
    planName: str
    paymentOptionKey: str | None
    takesEffect: Literal["now", "at_term_end"]
    termStart: str
    termEnd: str

class SaveBillingResultActionTermsAcceptedTerms(TypedDict):
    accepted: Literal[True]
    acceptedVersion: str

class SaveBillingResultActionTermsAccepted(TypedDict):
    action: Literal["terms_accepted"]
    terms: SaveBillingResultActionTermsAcceptedTerms
    plan: SaveBillingResultActionTermsAcceptedPlanValue | None

class SaveBillingResultActionTermsNotRequiredTerms(TypedDict):
    accepted: Literal[False]
    governedByExistingContract: Literal[True]

class SaveBillingResultActionTermsNotRequired(TypedDict):
    action: Literal["terms_not_required"]
    terms: SaveBillingResultActionTermsNotRequiredTerms

class SaveBillingSuccessAgentApproval(TypedDict):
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

class SaveBillingSuccessCaptureLinkIssuedResult(TypedDict):
    method: Literal["capture_link"]
    '\n    How the payment authority is captured. `capture_link` (the only value today): a hosted link for the org\'s human cardholder to open. Future methods (e.g. an agent-held payment token) will be additive values — switch on this field rather than assuming it.\n    '
    url: NotRequired[str]
    '\n    The capture link. Hand this to your organization\'s cardholder — opening it does not require an Apostra session; the link itself is the authorization. Only present when the link is freshly issued, not on status polls.\n    '
    status: Literal["pending", "opened", "verified", "expired"]
    '\n    `pending`: issued, not yet opened. `opened`: the hosted page exchanged the token at least once. `verified`: the card-rail webhook confirmed a payment method for this link. `expired`: the TTL elapsed before verification — terminal, never re-armed.\n    '
    expiresAt: str

class SaveBillingResultActionHumanActionRequired(TypedDict):
    paymentAuthority: SaveBillingSuccessCaptureLinkIssuedResult
    action: Literal["human_action_required"]

class SaveBillingResultActionPaymentAuthorityExpired(TypedDict):
    paymentAuthority: SaveBillingSuccessCaptureLinkIssuedResult
    action: Literal["payment_authority_expired"]

class SaveBillingResultActionPaymentAuthorityOpened(TypedDict):
    paymentAuthority: SaveBillingSuccessCaptureLinkIssuedResult
    action: Literal["payment_authority_opened"]

class SaveBillingResultActionPaymentAuthorityPending(TypedDict):
    paymentAuthority: SaveBillingSuccessCaptureLinkIssuedResult
    action: Literal["payment_authority_pending"]

class SaveBillingResultActionPaymentAuthorityVerified(TypedDict):
    paymentAuthority: SaveBillingSuccessCaptureLinkIssuedResult
    action: Literal["payment_authority_verified"]

SaveBillingSuccessPaymentTerms: TypeAlias = Literal["net_15", "net_30", "net_45", "net_60", "net_90"]

class SaveBillingResultActionBillingSaved(TypedDict):
    action: Literal["billing_saved"]
    terms: SaveBillingResultActionBillingSavedTermsAcceptedTrue | SaveBillingResultActionBillingSavedTermsAcceptedFalse
    paymentTerms: SaveBillingSuccessPaymentTerms
    paymentTermsChosen: Literal[True]

class SaveBillingResultActionPaymentTermsSaved(TypedDict):
    action: Literal["payment_terms_saved"]
    paymentTerms: SaveBillingSuccessPaymentTerms
    paymentTermsChosen: Literal[True]

class SaveBillingSuccessPendingConfirmationResult(TypedDict):
    status: Literal["pending_confirmation"]
    confirmationToken: str
    '\n    Single-use, short-lived token. Call `confirm_payment_authority` with this token to issue the capture link.\n    '
    summary: str
    expiresAt: str
    '\n    When the confirmation token expires. Request again after this if it lapses.\n    '

class SaveBillingResultActionConfirmationRequired(TypedDict):
    paymentAuthority: SaveBillingSuccessPendingConfirmationResult
    action: Literal["confirmation_required"]

class SaveBillingSuccessSaveBillingApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SaveBillingSuccessSaveBillingApprovalRequired(TypedDict):
    action: Literal["approval_required"]
    message: str
    approval: SaveBillingSuccessAgentApproval
    approvers: NotRequired[list[SaveBillingSuccessSaveBillingApprovalRequiredApproversItem]]
    '\n    The account\'s direct administrators who can approve, when the caller cannot (Apostra staff, or an agent or service token acting with no person present). email is null when no person is behind the call. Absent when the caller can approve; never empty.\n    '
    idempotencyKey: NotRequired[str]
    '\n    The key this request is recorded under. Repeat the call with it to read the approval without recording a new one.\n    '

SaveBillingResult: TypeAlias = "SaveBillingResultActionTermsAccepted | SaveBillingResultActionTermsNotRequired | SaveBillingResultActionPaymentTermsSaved | SaveBillingResultActionBillingSaved | SaveBillingResultActionConfirmationRequired | SaveBillingResultActionHumanActionRequired | SaveBillingResultActionPaymentAuthorityPending | SaveBillingResultActionPaymentAuthorityOpened | SaveBillingResultActionPaymentAuthorityVerified | SaveBillingResultActionPaymentAuthorityExpired | SaveBillingResultActionPlanAccepted | SaveBillingSuccessSaveBillingApprovalRequired | SaveBillingResultActionOfferResponseRecorded | SaveBillingResultActionRenewalChanged | SaveBillingResultActionPayerSaved | SaveBillingResultActionMediaBillingSaved | SaveBillingResultActionPrimeSpendingCapSaved | SaveBillingResultActionPaymentMethodRemoved | SaveBillingResultActionPayNowStarted | SaveBillingResultActionPayByInvoiceChosen"

SaveBillingSuccessAgentApprovalRequired: TypeAlias = SaveBillingSuccessSaveBillingApprovalRequired

class SaveBrandInputAuthority(TypedDict):
    hosting: NotRequired[bool]
    '\n    true hosts the brand\'s AdCP brand.json and brand agent: the owner\'s record, or else your drafted file naming your organization as operator. false stops, once the brand\'s domain no longer points to it.\n    '
    checkRequested: NotRequired[Literal[True]]
    '\n    Check what the brand\'s domain says now, and whether the brand Library is open.\n    '
    draft: NotRequired[Literal[True]]
    '\n    Not the owner: draft a brand.json from the brand profile naming your organization\'s verified domain as operator. Show it to the person before hosting.\n    '
    advertiserId: NotRequired[str]
    '\n    With draft: whose brand profile to draft from, when several advertisers name the brand.\n    '

class SaveBrandInputChatAgent(TypedDict):
    state: Literal["off", "preview", "live"]
    '\n    preview: your own preview, grounded in advertiserId. off: end your own preview at once. live is not available yet.\n    '
    advertiserId: NotRequired[str]
    '\n    With preview: your advertiser of this brand whose profile and catalogs ground the agent.\n    '

class SaveBrandRequestAdvertiserAssetRule(TypedDict):
    role: NotRequired[Literal["product", "logo", "background", "reference", "copy", "audio", "video"]]
    '\n    Asset role. Give this or assetId.\n    '
    assetId: NotRequired[str]
    '\n    Library asset. Give this or role.\n    '
    use: Literal["unaltered", "adaptable"]
    '\n    unaltered: exactly as uploaded. adaptable: may be transformed.\n    '
    note: NotRequired[str]
    '\n    Why, for example "never cropped".\n    '

SaveBrandRequestAdvertiserBrandProfilePendingDifferenceScalar: TypeAlias = str | float | bool | None

class SaveBrandRequestAdvertiserBrandProfilePendingDifferenceObjectEntry(TypedDict):
    key: str
    '\n    Field name in a flat pending-difference value.\n    '
    value: SaveBrandRequestAdvertiserBrandProfilePendingDifferenceScalar
    '\n    Scalar value for that field.\n    '

SaveBrandRequestAdvertiserBrandProfilePendingDifferenceValue: TypeAlias = "SaveBrandRequestAdvertiserBrandProfilePendingDifferenceScalar | list[SaveBrandRequestAdvertiserBrandProfilePendingDifferenceScalar] | list[SaveBrandRequestAdvertiserBrandProfilePendingDifferenceObjectEntry]"

class SaveBrandInputProfilePendingDifferencesItem(TypedDict):
    field: str
    '\n    Different profile field.\n    '
    stated: SaveBrandRequestAdvertiserBrandProfilePendingDifferenceValue
    '\n    Advertiser value.\n    '
    published: SaveBrandRequestAdvertiserBrandProfilePendingDifferenceValue
    '\n    Published value.\n    '
    truncated: NotRequired[bool]
    '\n    Whether either value was shortened to fit the saved size limit.\n    '
    originalBytes: NotRequired[int]
    '\n    Combined byte size of the values before they were shortened.\n    '

class SaveBrandRequestAdvertiserBrandProfileStatedAsset(TypedDict):
    asset_id: str
    '\n    The Library image (its creative_asset id).\n    '
    tags: list[Literal["key_image", "product"]]
    '\n    The roles a person states: key_image, product. product is kept as the Library asset’s confirmed kind.\n    '

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitColors(TypedDict):
    primary: NotRequired[str]
    secondary: NotRequired[str]
    accent: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceAiTool(TypedDict):
    name: str
    version: NotRequired[str]
    provider: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceC2pa(TypedDict):
    manifest_url: str

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDeclaredBy(TypedDict):
    agent_url: NotRequired[str]
    role: Literal["creator", "advertiser", "agency", "platform", "tool"]

SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt: TypeAlias = dict[str, JsonValue]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItemRenderGuidance(TypedDict):
    persistence: NotRequired[Literal["continuous", "initial", "flexible"]]
    min_duration_ms: NotRequired[int]
    positions: NotRequired[list[Literal["prominent", "footer", "audio", "subtitle", "overlay", "end_card", "pre_roll", "companion"]]]
    ext: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItemRenderGuidanceExt]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItem(TypedDict):
    country: str
    region: NotRequired[str]
    regulation: str
    label_text: NotRequired[str]
    render_guidance: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItemRenderGuidance]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosure(TypedDict):
    required: bool
    jurisdictions: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosureJurisdictionsItem]]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceEmbeddedProvenanceItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceEmbeddedProvenanceItem(TypedDict):
    method: Literal["manifest_wrapper", "provenance_markers"]
    standard: NotRequired[str]
    provider: str
    verify_agent: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceEmbeddedProvenanceItemVerifyAgent]
    embedded_at: NotRequired[str]

SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceExt: TypeAlias = dict[str, JsonValue]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceVerificationItem(TypedDict):
    verified_by: str
    verified_time: NotRequired[str]
    result: Literal["authentic", "ai_generated", "ai_modified", "inconclusive"]
    confidence: NotRequired[float]
    details_url: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceWatermarksItemVerifyAgent(TypedDict):
    agent_url: str
    feature_id: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceWatermarksItem(TypedDict):
    media_type: Literal["audio", "image", "video", "text"]
    provider: str
    verify_agent: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceWatermarksItemVerifyAgent]
    c2pa_action: NotRequired[Literal["c2pa.watermarked.bound", "c2pa.watermarked.unbound"]]
    embedded_at: NotRequired[str]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenance(TypedDict):
    digital_source_type: NotRequired[Literal["digital_capture", "digital_creation", "trained_algorithmic_media", "composite_with_trained_algorithmic_media", "algorithmic_media", "composite_capture", "composite_synthetic", "human_edits", "data_driven_media"]]
    synthetic_depiction: NotRequired[bool]
    ai_tool: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceAiTool]
    human_oversight: NotRequired[Literal["none", "prompt_only", "selected", "edited", "directed"]]
    declared_by: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDeclaredBy]
    declared_at: NotRequired[str]
    created_time: NotRequired[str]
    c2pa: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceC2pa]
    embedded_provenance: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceEmbeddedProvenanceItem]]
    watermarks: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceWatermarksItem]]
    disclosure: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceDisclosure]
    verification: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceVerificationItem]]
    ext: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenanceExt]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogo(TypedDict):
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
    provenance: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogoProvenance]

class SaveBrandRequestAdvertiserBrandProfileStatedBrandKit(TypedDict):
    logo: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitLogo]
    colors: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKitColors]
    voice: NotRequired[str]
    tagline: NotRequired[str]

SaveBrandRequestAdvertiserBrandProfileStatedDisclaimersItemText: TypeAlias = str

class SaveBrandRequestAdvertiserBrandProfileStatedDisclaimersItem(TypedDict):
    text: SaveBrandRequestAdvertiserBrandProfileStatedDisclaimersItemText
    '\n    Disclaimer text.\n    '
    context: NotRequired[str]
    '\n    Disclaimer context.\n    '
    required: NotRequired[bool]
    '\n    Required disclaimer.\n    '

SaveBrandRequestAdvertiserBrandProfileStatedLogoBackground: TypeAlias = Literal["dark-bg", "light-bg", "transparent-bg"]

SaveBrandRequestAdvertiserBrandProfileStatedLogoUsage: TypeAlias = str

class SaveBrandRequestAdvertiserBrandProfileStatedLogo(TypedDict):
    variant: NotRequired[Literal["primary", "secondary", "icon", "wordmark", "full-lockup"]]
    '\n    AdCP logo variant.\n    '
    background: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedLogoBackground]
    '\n    Backgrounds the logo is made for.\n    '
    orientation: NotRequired[Literal["square", "horizontal", "vertical", "stacked"]]
    '\n    Logo orientation.\n    '
    usage: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedLogoUsage]
    '\n    When to use this logo.\n    '
    id: str
    '\n    The Library image (its creative_asset id).\n    '

SaveBrandRequestAdvertiserBrandProfileStatedMarkBackground: TypeAlias = Literal["dark-bg", "light-bg", "transparent-bg"]

SaveBrandRequestAdvertiserBrandProfileStatedMarkHeight: TypeAlias = int

SaveBrandRequestAdvertiserBrandProfileStatedMarkUsage: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedMarkWidth: TypeAlias = int

class SaveBrandRequestAdvertiserBrandProfileStatedMark(TypedDict):
    url: str
    '\n    The mark\'s https address.\n    '
    width: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedMarkWidth]
    '\n    Width in pixels; Apostra saves the measured width.\n    '
    height: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedMarkHeight]
    '\n    Height in pixels, equal to width.\n    '
    variant: Literal["icon"]
    '\n    Always icon.\n    '
    orientation: NotRequired[Literal["square"]]
    '\n    Always square.\n    '
    background: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedMarkBackground]
    '\n    Backgrounds the mark is made for.\n    '
    usage: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedMarkUsage]
    '\n    When to use this mark.\n    '

class SaveBrandRequestAdvertiserBrandProfileStatedPagesItem(TypedDict):
    platform: str
    '\n    Page platform.\n    '
    url: NotRequired[str]
    '\n    Page URL.\n    '
    handle: NotRequired[str]
    '\n    Page handle.\n    '
    name: NotRequired[str]
    '\n    Page name.\n    '

SaveBrandRequestAdvertiserBrandProfileStatedRejectedAttributesItem: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedRejectedDisclaimersItem: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedRejectedDontsItem: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedRejectedDosItem: TypeAlias = str

class SaveBrandRequestAdvertiserBrandProfileStatedRejected(TypedDict):
    attributes: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedRejectedAttributesItem]]
    '\n    Rejected attributes.\n    '
    dos: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedRejectedDosItem]]
    '\n    Rejected dos.\n    '
    donts: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedRejectedDontsItem]]
    '\n    Rejected donts.\n    '
    disclaimers: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedRejectedDisclaimersItem]]
    '\n    Rejected disclaimer texts.\n    '

class SaveBrandRequestAdvertiserBrandProfileStatedStatedAbsence(TypedDict):
    kit: NotRequired[bool]
    '\n    No brand kit.\n    '
    voice: NotRequired[bool]
    '\n    No voice rules.\n    '
    disclaimers: NotRequired[bool]
    '\n    No disclaimers.\n    '

SaveBrandRequestAdvertiserBrandProfileStatedVoiceAttributesItem: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedVoiceDontsItem: TypeAlias = str

SaveBrandRequestAdvertiserBrandProfileStatedVoiceDosItem: TypeAlias = str

class SaveBrandRequestAdvertiserBrandProfileStatedVoice(TypedDict):
    attributes: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedVoiceAttributesItem]]
    '\n    Voice attributes.\n    '
    dos: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedVoiceDosItem]]
    '\n    Voice rules to follow.\n    '
    donts: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedVoiceDontsItem]]
    '\n    Voice rules to avoid.\n    '

class SaveBrandRequestBrandAvatarImage(TypedDict):
    url: str
    '\n    An image in Apostra\'s public brand image storage, under your own account\'s avatar path. The save checks it.\n    '

class SaveBrandRequestBrandAvatarMotion(TypedDict):
    kind: Literal["figure_loops"]
    '\n    A figure the app draws from loops it ships, one per state.\n    '
    set: str
    '\n    Which set of loops the app draws: lowercase letters, digits and hyphens.\n    '

class SaveBrandRequestBrandAvatarSettingsExpressions(TypedDict):
    neutral: NotRequired[SaveBrandRequestBrandAvatarImage]
    '\n    The resting expression. Required unless the avatar has a motion.\n    '
    thinking: NotRequired[SaveBrandRequestBrandAvatarImage]
    '\n    While a turn is running.\n    '
    pleased: NotRequired[SaveBrandRequestBrandAvatarImage]
    '\n    When something lands well.\n    '
    concerned: NotRequired[SaveBrandRequestBrandAvatarImage]
    '\n    When there is a problem to report.\n    '

class SaveBrandRequestBrandAvatarSettingsVoice(TypedDict):
    provider: Literal["google"]
    '\n    Google Cloud Text-to-Speech.\n    '
    voice_id: Literal["Achernar", "Achird", "Algenib", "Algieba", "Alnilam", "Aoede", "Autonoe", "Callirrhoe", "Charon", "Despina", "Enceladus", "Erinome", "Fenrir", "Gacrux", "Iapetus", "Kore", "Laomedeia", "Leda", "Orus", "Puck", "Pulcherrima", "Rasalgethi", "Sadachbia", "Sadaltager", "Schedar", "Sulafat", "Umbriel", "Vindemiatrix", "Zephyr", "Zubenelgenubi"]
    '\n    A voice from the allowed list.\n    '

class SaveBrandRequestBrandAvatarSettings(TypedDict):
    origin: Literal["generated", "uploaded"]
    '\n    Drawn by Apostra from a description or an image, or the image uploaded as it is.\n    '
    motion: NotRequired[SaveBrandRequestBrandAvatarMotion]
    '\n    A moving figure the app draws in place of stills. With a motion, the stills are optional.\n    '
    expressions: NotRequired[SaveBrandRequestBrandAvatarSettingsExpressions]
    '\n    The avatar in each expression. Neutral is required unless the avatar has a motion; an uploaded image used as it is carries neutral alone.\n    '
    voice: NotRequired[SaveBrandRequestBrandAvatarSettingsVoice]
    '\n    The avatar\'s own spoken voice. With none, Talk mode\'s default voice is used.\n    '

class SaveBrandRequestBrandAvatar(TypedDict):
    provider: Literal["apostra"]
    '\n    Apostra holds it.\n    '
    avatar_id: str
    '\n    The avatar set, which fixes where its images are stored.\n    '
    settings: SaveBrandRequestBrandAvatarSettings

class SaveBrandRequestAdvertiserBrandProfileStated(TypedDict):
    brandKit: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedBrandKit]
    '\n    AdCP-validated brand-kit details.\n    '
    industry: NotRequired[Literal["automotive", "automotive.electric_vehicles", "automotive.parts_accessories", "automotive.luxury", "beauty_cosmetics", "beauty_cosmetics.skincare", "beauty_cosmetics.fragrance", "beauty_cosmetics.haircare", "cannabis", "cpg", "cpg.personal_care", "cpg.household", "dating", "education", "education.higher_education", "education.online_learning", "education.k12", "energy_utilities", "energy_utilities.renewable", "fashion_apparel", "fashion_apparel.luxury", "fashion_apparel.sportswear", "finance", "finance.banking", "finance.insurance", "finance.investment", "finance.cryptocurrency", "food_beverage", "food_beverage.alcohol", "food_beverage.restaurants", "food_beverage.packaged_goods", "gambling_betting", "gambling_betting.sports_betting", "gambling_betting.casino", "gaming", "gaming.mobile", "gaming.console_pc", "gaming.esports", "government_nonprofit", "government_nonprofit.political", "government_nonprofit.charity", "healthcare", "healthcare.pharmaceutical", "healthcare.medical_devices", "healthcare.wellness", "home_garden", "home_garden.furniture", "home_garden.home_improvement", "media_entertainment", "media_entertainment.podcasts", "media_entertainment.music", "media_entertainment.film_tv", "media_entertainment.publishing", "media_entertainment.live_events", "pets", "professional_services", "professional_services.legal", "professional_services.consulting", "real_estate", "real_estate.residential", "real_estate.commercial", "recruitment_hr", "retail", "retail.ecommerce", "retail.department_stores", "sports_fitness", "sports_fitness.equipment", "sports_fitness.teams_leagues", "technology", "technology.software", "technology.hardware", "technology.ai_ml", "telecom", "telecom.mobile_carriers", "telecom.internet_providers", "transportation_logistics", "travel_hospitality", "travel_hospitality.airlines", "travel_hospitality.hotels", "travel_hospitality.cruise", "travel_hospitality.tourism"]]
    '\n    Advertiser-stated override of its canonical AdCP industry code, read ahead of the industry classified from the brand\'s published brand.json.\n    '
    voice: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedVoice]
    '\n    Voice guidance.\n    '
    assetRules: NotRequired[list[SaveBrandRequestAdvertiserAssetRule]]
    '\n    How generation may treat each kind of asset. An asset rule beats a role rule, then the default (product and logo: unaltered).\n    '
    bannedTerms: NotRequired[list[str]]
    '\n    Banned copy terms.\n    '
    disclaimers: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedDisclaimersItem]]
    '\n    Copy disclaimers.\n    '
    rejected: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedRejected]
    '\n    Inferred entries to leave out. Published entries stay; a rejected value no inferred entry matches changes nothing.\n    '
    pages: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedPagesItem]]
    '\n    Official pages.\n    '
    avatar: NotRequired[SaveBrandRequestBrandAvatar]
    '\n    The brand\'s avatar in four expressions, with the avatar\'s own voice. Saved on the brand record with save_brand; null clears the whole stated layer.\n    '
    logos: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedLogo | SaveBrandRequestAdvertiserBrandProfileStatedMark]]
    '\n    The brand\'s logos: Library images by id, and at most one square mark by url with variant icon. The first Library logo that is not a mark is the kit\'s logo.\n    '
    assets: NotRequired[list[SaveBrandRequestAdvertiserBrandProfileStatedAsset]]
    '\n    The brand\'s key images and products, as Library images named by asset_id.\n    '
    statedAbsence: NotRequired[SaveBrandRequestAdvertiserBrandProfileStatedStatedAbsence]
    '\n    Confirmed absences.\n    '

class SaveBrandInputProfile(TypedDict):
    stated: NotRequired[SaveBrandRequestAdvertiserBrandProfileStated | None]
    '\n    The brand\'s stated profile: brand kit, voice, banned terms, disclaimers, imagery rules. Replaces the one stated before; null clears it.\n    '
    pendingDifferences: NotRequired[list[SaveBrandInputProfilePendingDifferencesItem]]
    '\n    Values waiting for a person to accept or dismiss: the whole list, after one is accepted or dismissed. Most differ from the brand\'s published values; others lost when two saved values for a field were merged, and then `published` is the value that lost.\n    '
    expectedRevision: NotRequired[int]
    '\n    The revision you read. The save is refused if the record changed since.\n    '

class SaveBrandInput(TypedDict):
    brand: str
    '\n    The brand\'s id: its domain, or domain/brand_id for one of several brands on a domain.\n    '
    authority: NotRequired[SaveBrandInputAuthority]
    '\n    Send alone. Make Apostra able to serve the brand\'s AdCP record. The brand makes it authoritative by pointing its own brand.json there.\n    '
    chatAgent: NotRequired[SaveBrandInputChatAgent]
    '\n    Send alone. Turn the brand\'s own chat agent on in preview for your account, or off. Read it back with get include chatAgent.\n    '
    profile: NotRequired[SaveBrandInputProfile]
    '\n    Send alone. Save your organization\'s brand record for this brand; the brand\'s published values win. Anyone who can edit an advertiser on the brand may save it, except with a service token. Your own domain\'s record is saved from your organization\'s own account, and only while no other organization has proved that domain. Values you state for a domain your organization has proved apply to every other organization\'s advertisers on that brand, except operators your brand.json names, which keep their own record. Every organization with such an advertiser can read them. Every other record is private to your organization.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveBrandResultAuthorityHostingPublish(TypedDict):
    authoritativeLocation: str
    brandAgent: str

class SaveBrandResultAuthorityHostingValue(TypedDict):
    enabled: bool
    documentUrl: str
    agentUrl: str
    publish: SaveBrandResultAuthorityHostingPublish

class SaveBrandResultAuthorityOperatorFileStateDraftAndPublishedCheck(TypedDict):
    state: Literal["apostra_document", "apostra_agent", "apostra_listed", "own_record", "no_brand_json", "unreachable"] | None
    pointsHere: bool
    checkedAt: str | None
    detail: str | None

class SaveBrandResultAuthorityOperatorFileStateDraftAndPublishedPublish(TypedDict):
    authoritativeLocation: str

class SaveBrandResultAuthorityOperatorFileValue(TypedDict):
    state: Literal["draft", "published"]
    documentUrl: str
    operatorDomain: str
    draft: dict[str, JsonValue]
    publish: SaveBrandResultAuthorityOperatorFileStateDraftAndPublishedPublish
    check: SaveBrandResultAuthorityOperatorFileStateDraftAndPublishedCheck

class SaveBrandResultAuthority(TypedDict):
    state: Literal["apostra_document", "apostra_agent", "apostra_listed", "own_record", "no_brand_json", "unreachable"] | None
    authoritative: bool
    via: Literal["domain"] | None
    checkedAt: str | None
    checkDetail: str | None
    hosting: SaveBrandResultAuthorityHostingValue | None
    operatorFile: SaveBrandResultAuthorityOperatorFileValue | None

class SaveBrandResultChatAgentPreviewStatePreviewGroundingCountsValue(TypedDict):
    voiceRules: int
    bannedTerms: int
    disclaimers: int
    pages: int
    products: int

class SaveBrandResultChatAgentPreviewStatePreviewGroundingLeftOutItem(TypedDict):
    source: Literal["stated_profile", "brand_json", "product_catalog", "offering_catalog", "facts", "library"]
    reason: str

class SaveBrandResultChatAgentPreviewStatePreviewGrounding(TypedDict):
    revision: int
    digest: str | None
    counts: SaveBrandResultChatAgentPreviewStatePreviewGroundingCountsValue | None
    leftOut: list[SaveBrandResultChatAgentPreviewStatePreviewGroundingLeftOutItem]

class SaveBrandResultChatAgentPreviewValue(TypedDict):
    state: Literal["preview"]
    address: str
    advertiserId: str
    grounding: SaveBrandResultChatAgentPreviewStatePreviewGrounding
    paused: None

class SaveBrandResultChatAgent(TypedDict):
    live: None
    preview: SaveBrandResultChatAgentPreviewValue | None
    allowedActions: list[Literal["off", "preview", "live"]]

class SaveBrandResultProfile(TypedDict):
    claim: Literal["proved_owner", "operator", "unclaimed", "organisation_private", "superseded"]
    revision: int
    updatedAt: str

class SaveBrandResult(TypedDict):
    action: Literal["hosting_on", "hosting_off", "authority_checked", "drafted", "profile_saved", "chat_agent_preview", "chat_agent_off"]
    brand: str
    access: NotRequired[Literal["owner", "operator", "public"]]
    authority: NotRequired[SaveBrandResultAuthority]
    profile: NotRequired[SaveBrandResultProfile]
    chatAgent: NotRequired[SaveBrandResultChatAgent]
    nextStep: str

SaveBrandSourceRequestPeopleItemName: TypeAlias = str

SaveBrandSourceRequestPeopleItemRole: TypeAlias = str

class SaveBrandSourceInputPeopleItem(TypedDict):
    name: SaveBrandSourceRequestPeopleItemName
    role: SaveBrandSourceRequestPeopleItemRole

SaveBrandSourceRequestPersonAgreementsItemName: TypeAlias = str

SaveBrandSourceRequestPersonAgreementsItemRole: TypeAlias = str

class SaveBrandSourceInputPersonAgreementsItem(TypedDict):
    name: SaveBrandSourceRequestPersonAgreementsItemName
    role: SaveBrandSourceRequestPersonAgreementsItemRole
    scope: Literal["demo", "ongoing"]
    '\n    Whether the agreement covers a demo or ongoing use.\n    '
    date: str
    '\n    Date the person gave their agreement, in YYYY-MM-DD format.\n    '

class SaveBrandSourceInput(TypedDict):
    idempotencyKey: NotRequired[str]
    '\n    Unique key for this change; reuse it to retry the same request.\n    '
    id: NotRequired[str]
    '\n    Source id when changing an existing source; omit when adding one.\n    '
    brand: NotRequired[str]
    '\n    Brand id for a new source.\n    '
    provider: NotRequired[Literal["website", "rss", "youtube_channel", "apple_podcasts"]]
    '\n    Source type for a new source. Apple Podcasts show links resolve to RSS feeds.\n    '
    url: NotRequired[str]
    '\n    HTTPS address of the new source.\n    '
    name: NotRequired[str]
    '\n    Optional name for a new source.\n    '
    people: NotRequired[list[SaveBrandSourceInputPeopleItem]]
    '\n    People named in the new source whose agreements are needed.\n    '
    uses: NotRequired[list[Literal["agent_context", "creative_generation", "fact_proposals", "surface_publish"]]]
    '\n    Proposed permitted uses, for a new source or a change to an existing one.\n    '
    personAgreements: NotRequired[list[SaveBrandSourceInputPersonAgreementsItem]]
    '\n    Agreements recorded for named people; confirmation is required.\n    '
    isArchived: NotRequired[bool]
    '\n    Archive an existing source, or restore it with false.\n    '
    isPaused: NotRequired[bool]
    '\n    Pause an existing source, or resume it with false.\n    '
    refreshRequested: NotRequired[Literal[True]]
    '\n    Request a refresh of an existing source.\n    '
    acceptSuggestion: NotRequired[Literal[True]]
    '\n    Accept a suggested source and propose its uses.\n    '
    dismissSuggestion: NotRequired[Literal[True]]
    '\n    Dismiss a suggested source.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveBrandSourceResultActionSavedSourceLibraryHeldBy(TypedDict):
    accountId: int
    name: str

class SaveBrandSourceResultActionSavedSourceRightsPeopleItem(TypedDict):
    name: str
    role: str

class SaveBrandSourceResultActionSavedSourceSyncValue(TypedDict):
    state: Literal["syncing", "synced", "failed"]
    lastSyncedAt: str | None
    failureCode: Literal["youtube_channel_id_required", "source_unreachable", "robots_unavailable", "robots_disallowed"] | None
    lastOutcome: NotRequired[Literal["partial"]]
    attentionDetail: NotRequired[str]

class SaveBrandSourceResultActionSavedSourceTranscriptionValue(TypedDict):
    blockedReason: Literal["reconfirm_required"] | None

class SaveBrandSourceSuccessAgentApproval(TypedDict):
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

class SaveBrandSourceSuccessAgentApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SaveBrandSourceSuccessAgentApprovalRequired(TypedDict):
    action: Literal["approval_required"]
    message: str
    approval: SaveBrandSourceSuccessAgentApproval
    approvers: NotRequired[list[SaveBrandSourceSuccessAgentApprovalRequiredApproversItem]]
    '\n    The account\'s direct administrators who can approve, when the caller cannot (Apostra staff, or an agent or service token acting with no person present). email is null when no person is behind the call. Absent when the caller can approve; never empty.\n    '

class SaveBrandSourceSuccessBrandSourceAgreementRecorder(TypedDict):
    principalKind: Literal["human", "buyer_agent"]
    userName: str | None

class SaveBrandSourceResultActionSavedSourceRightsPersonAgreementsItem(TypedDict):
    name: str
    role: str
    scope: Literal["demo", "ongoing"]
    date: str
    recordedBy: SaveBrandSourceSuccessBrandSourceAgreementRecorder

class SaveBrandSourceSuccessBrandSourceConfirmer(TypedDict):
    principalKind: Literal["human"]
    userName: str | None

class SaveBrandSourceResultActionSavedSourceRights(TypedDict):
    uses: list[Literal["agent_context", "creative_generation", "fact_proposals", "surface_publish"]]
    confirmedBy: SaveBrandSourceSuccessBrandSourceConfirmer | None
    confirmedAt: str | None
    people: list[SaveBrandSourceResultActionSavedSourceRightsPeopleItem]
    personAgreements: list[SaveBrandSourceResultActionSavedSourceRightsPersonAgreementsItem]

class SaveBrandSourceResultActionSavedSource(TypedDict):
    id: str
    brand: str
    provider: Literal["website", "rss", "youtube_channel"]
    url: str
    name: str | None
    origin: Literal["suggested", "person", "agent"]
    evidence: list[str]
    state: Literal["suggested", "pending_confirmation", "active", "held", "paused", "archived"]
    rights: SaveBrandSourceResultActionSavedSourceRights
    libraryHeldBy: SaveBrandSourceResultActionSavedSourceLibraryHeldBy
    sync: SaveBrandSourceResultActionSavedSourceSyncValue | None
    transcription: SaveBrandSourceResultActionSavedSourceTranscriptionValue | None
    links: list[JsonValue]

class SaveBrandSourceResultValue(TypedDict):
    action: Literal["saved"]
    source: SaveBrandSourceResultActionSavedSource

SaveBrandSourceResult: TypeAlias = "SaveBrandSourceResultValue | SaveBrandSourceSuccessAgentApprovalRequired"

SaveBrandSourceSuccessSourceRightsConfirmedBy: TypeAlias = SaveBrandSourceSuccessBrandSourceConfirmer

SaveBrandSourceSuccessSourceRightsPersonAgreementsItemRecordedBy: TypeAlias = SaveBrandSourceSuccessBrandSourceAgreementRecorder

class SaveBusinessRulesInputAccountApprovalOperatorsItemOperatorUnit(TypedDict):
    id: str
    '\n    Unit id.\n    '

class SaveBusinessRulesInputAccountApprovalOperatorsItem(TypedDict):
    operator: str
    '\n    Operator domain.\n    '
    operator_unit: NotRequired[SaveBusinessRulesInputAccountApprovalOperatorsItemOperatorUnit]
    '\n    AdCP operator unit.\n    '
    admission: NotRequired[Literal["accept", "review", "reject"] | None]
    '\n    null: operator row, else accountApproval.\n    '
    accountScope: NotRequired[Literal["operator", "operator_brand"]]
    '\n    Default operator.\n    '

class SaveBusinessRulesInputMaterialCandidate(TypedDict):
    sourceMaterialId: str
    '\n    Source Material id returned by get(material).\n    '
    sourceRevision: int
    '\n    Exact immutable Material source revision reviewed.\n    '
    candidateId: str
    '\n    Stable candidate id returned by get(material).\n    '
    advertiserRef: NotRequired[str]
    '\n    Required exact advertiser scope for advertiser-confidential Material.\n    '

class SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting(TypedDict):
    kind: Literal["MEDIA_BUY", "CREATIVE_REVIEW"]
    '\n    Which reviews this routes.\n    '
    primaryUserIds: NotRequired[list[str]]
    '\n    Users who review first. Ids from the read.\n    '
    fallbackUserIds: NotRequired[list[str]]
    '\n    Users it escalates to.\n    '
    primaryRoleKeys: NotRequired[list[Literal["ADMIN", "PREMIUM", "BASIC"]]]
    '\n    Roles who review first.\n    '
    fallbackRoleKeys: NotRequired[list[Literal["ADMIN", "PREMIUM", "BASIC"]]]
    '\n    Roles it escalates to.\n    '
    primaryChannels: list[Literal["in_app", "email", "slack"]]
    '\n    Include in_app.\n    '
    fallbackChannels: list[Literal["in_app", "email", "slack"]]
    '\n    Include in_app.\n    '
    reminderAfterMinutes: int
    '\n    Minutes before a reminder.\n    '
    escalateAfterMinutes: int
    '\n    After reminderAfterMinutes.\n    '
    expectedVersion: NotRequired[int | None]
    '\n    The policy version you read; null if none. Refused if it moved on.\n    '

class SaveBusinessRulesRequestSaveBusinessRulesPolicy(TypedDict):
    content: NotRequired[str]
    '\n    Compatibility input for already-sectioned Markdown. Prefer the two explicit policy fields.\n    '
    briefAcceptancePolicy: NotRequired[str]
    '\n    Brief rules for discovery and manual-buy screening. Always pair with creativePolicy; empty clears.\n    '
    creativePolicy: NotRequired[str]
    '\n    Submitted-creative rules. Always pair with briefAcceptancePolicy; empty clears.\n    '
    notes: NotRequired[str]
    '\n    Why this version was written. Version history only.\n    '

class SaveBusinessRulesRequestSaveBusinessRulesPolicyChange(TypedDict):
    text: NotRequired[str]
    '\n    Text for a new version of this policy.\n    '
    notes: NotRequired[str]
    '\n    Why this version was written. Only with text.\n    '
    publish: NotRequired[bool]
    '\n    true, the default, makes text live; false saves it as the draft.\n    '
    publishVersion: NotRequired[int]
    '\n    Make this existing version live. Not with text.\n    '
    expectedDraftVersion: NotRequired[int | None]
    '\n    Required with publish false or publishVersion: the current draft, or null for none.\n    '
    turnOff: NotRequired[bool]
    '\n    true makes no version live. Alone.\n    '

class SaveBusinessRulesRequestSaveBusinessRulesPolicies(TypedDict):
    briefAcceptance: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicyChange]
    '\n    Brief rules for discovery and manual-buy screening.\n    '
    creativePolicy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicyChange]
    '\n    Submitted-creative rules.\n    '

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountApproval(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: Literal["auto", "manual"]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsGuaranteedOverForecastAdvertisingPolicyDisclosureWithAccountApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountApproval

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsGuaranteedOverForecastAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: list[Literal["brief_acceptance", "creative_policy"]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsGuaranteedOverForecastAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalGuaranteedOverForecastAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: Literal["auto", "manual"]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsGuaranteedOverForecastAdvertisingPolicyDisclosureWithCreativeApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAdvertisingPolicyDisclosureWithCreativeApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalGuaranteedOverForecastAdvertisingPolicyDisclosureWithCreativeApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: Literal["auto", "manual", "ai_assisted"]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsGuaranteedOverForecastAdvertisingPolicyDisclosureWithMediaBuyApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalAdvertisingPolicyDisclosureWithMediaBuyApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval

SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalGuaranteedOverForecastAdvertisingPolicyDisclosureWithMediaBuyApproval: TypeAlias = SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval

class SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithRfpResponseApproval(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: Literal["auto", "manual", "ai_assisted"]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveBusinessRulesInputWithPolicies(TypedDict):
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policy: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicy]
    '\n    Both policies in one write. Prefer policies.\n    '
    policies: SaveBusinessRulesRequestSaveBusinessRulesPolicies
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveBusinessRulesInputWithPolicy(TypedDict):
    policy: SaveBusinessRulesRequestSaveBusinessRulesPolicy
    '\n    Both policies in one write. Prefer policies.\n    '
    materialCandidate: NotRequired[SaveBusinessRulesInputMaterialCandidate]
    '\n    Exact get(material) provenance; include only to confirm that candidate.\n    '
    policies: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesPolicies]
    '\n    Change each policy on its own: publish text, save a draft, or make a version live.\n    '
    creativeApproval: NotRequired[Literal["auto", "manual"]]
    '\n    auto approves creatives with no review; manual queues them.\n    '
    mediaBuyApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    auto skips review; ai_assisted queues unless clearly within policy; manual queues every buy.\n    '
    rfpResponseApproval: NotRequired[Literal["auto", "manual", "ai_assisted"]]
    '\n    How the agent answers buyer RFPs: auto sends what it answers; ai_assisted sends only within your AI Business Rules; manual has a person send every answer.\n    '
    accountApproval: NotRequired[Literal["auto", "manual"]]
    '\n    New buyer accounts: auto accepts those within accountMaxAutoAcceptPaymentTerms; manual queues every one for review.\n    '
    accountMaxAutoAcceptPaymentTerms: NotRequired[Literal["net_15", "net_30", "net_45", "net_60", "net_90", "prepay"]]
    '\n    Longest payment terms accountApproval auto accepts without review; prepay is shortest. Default net_60.\n    '
    accountApprovalOperators: NotRequired[list[SaveBusinessRulesInputAccountApprovalOperatorsItem]]
    '\n    Per-operator rows, each replacing its operator\'s row; a default row is removed. accept/review apply only to a verified operator, reject to any claim.\n    '
    acknowledgeNoHumanReview: NotRequired[bool]
    '\n    Required to move any approval to auto, media buys from manual to ai_assisted, to lengthen accountMaxAutoAcceptPaymentTerms under account auto, to accept an operator that accountApproval would review, or to leave Creative Policy empty or off under creative auto. Confirms nobody will review those.\n    '
    advertisingPolicyDisclosure: NotRequired[list[Literal["brief_acceptance", "creative_policy"]]]
    '\n    Policy sections to show buyers on the listing. Empty hides them. Rejection reasons may still quote the rule a creative broke.\n    '
    approvalRouting: NotRequired[SaveBusinessRulesRequestSaveBusinessRulesApprovalRouting]
    '\n    Who reviews one kind of approval. Waits for an administrator to approve on our site. Send alone.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBusinessRulesInput: TypeAlias = "SaveBusinessRulesInputWithPolicy | SaveBusinessRulesInputWithPolicies | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithCreativeApproval | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithMediaBuyApproval | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithRfpResponseApproval | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountApproval | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAccountMaxAutoAcceptPaymentTerms | SaveBusinessRulesInputWithCreativeApprovalMediaBuyApprovalRfpResponseApprovalAccountApprovalAccountMaxAutoAcceptPaymentTermsAdvertisingPolicyDisclosureWithAdvertisingPolicyDisclosure"

class SaveBusinessRulesSuccessSaveBusinessRulesPolicyChangeResult(TypedDict):
    action: Literal["published", "draft_saved", "draft_published", "reactivated", "turned_off", "unchanged"]
    version: float | None
    replacedVersion: float | None

class SaveBusinessRulesSuccessSaveBusinessRulesSuccessApprovalRequiredApproval(TypedDict):
    id: str
    kind: str
    state: str
    url: str
    expiresAt: str

class SaveBusinessRulesSuccessSaveBusinessRulesSuccessApprovalRequired(TypedDict):
    outcome: Literal["approval_required"]
    action: Literal["approval_required"]
    message: str
    approval: SaveBusinessRulesSuccessSaveBusinessRulesSuccessApprovalRequiredApproval
    idempotencyKey: NotRequired[str]

SaveBusinessRulesSuccessSaveBusinessRulesSuccessSavedBusinessRules: TypeAlias = dict[str, JsonValue]

class SaveBusinessRulesSuccessSaveBusinessRulesSuccessSavedPolicyChanges(TypedDict):
    briefAcceptance: NotRequired[SaveBusinessRulesSuccessSaveBusinessRulesPolicyChangeResult]
    creativePolicy: NotRequired[SaveBusinessRulesSuccessSaveBusinessRulesPolicyChangeResult]

class SaveBusinessRulesSuccessSaveBusinessRulesSuccessSaved(TypedDict):
    outcome: Literal["saved"]
    businessRules: SaveBusinessRulesSuccessSaveBusinessRulesSuccessSavedBusinessRules
    createdVersion: NotRequired[float]
    replacedVersion: NotRequired[float | None]
    policyChanges: NotRequired[SaveBusinessRulesSuccessSaveBusinessRulesSuccessSavedPolicyChanges]

SaveBusinessRulesSuccessSellerSaveCandidateReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveBusinessRulesSuccessSellerSaveCandidateReplayed(TypedDict):
    outcome: Literal["candidate_replayed"]
    action: Literal["unchanged"]
    idempotentReplay: Literal[True]
    materialReceipt: SaveBusinessRulesSuccessSellerSaveCandidateReplayedMaterialReceipt

SaveBusinessRulesSuccessSellerSaveReplayedMaterialReceipt: TypeAlias = dict[str, JsonValue]

class SaveBusinessRulesSuccessSellerSaveReplayed(TypedDict):
    outcome: Literal["save_replayed"]
    action: Literal["unchanged"]
    destinationSaveReplayed: Literal[False]
    materialReceipt: SaveBusinessRulesSuccessSellerSaveReplayedMaterialReceipt

SaveBusinessRulesResult: TypeAlias = "SaveBusinessRulesSuccessSaveBusinessRulesSuccessSaved | SaveBusinessRulesSuccessSaveBusinessRulesSuccessApprovalRequired | SaveBusinessRulesSuccessSellerSaveCandidateReplayed | SaveBusinessRulesSuccessSellerSaveReplayed"

class SaveBuyerAgentInputAccessAdvertisersItem(TypedDict):
    advertiserId: str
    '\n    Advertiser ID receiving this exact role.\n    '
    role: Literal["READ", "READ_WRITE"]
    '\n    READ or READ_WRITE access for this advertiser.\n    '

class SaveBuyerAgentInputAccess(TypedDict):
    expectedAccessRevision: int
    '\n    Access revision returned by the most recent read.\n    '
    advertisers: list[SaveBuyerAgentInputAccessAdvertisersItem]
    '\n    Complete replacement list of advertiser grants.\n    '

class SaveBuyerAgentInput(TypedDict):
    id: NotRequired[str]
    '\n    Existing agent ID.\n    '
    displayName: NotRequired[str]
    '\n    Name for creation or rename.\n    '
    kind: NotRequired[Literal["external", "hosted"]]
    '\n    external (default), or hosted: an orchestrator Apostra runs. hosted needs idempotencyKey.\n    '
    idempotencyKey: NotRequired[str]
    '\n    New UUID for a hosted create; a retry returns the same agent.\n    '
    access: NotRequired[SaveBuyerAgentInputAccess]
    '\n    Replace exact grants.\n    '
    lifecycleState: NotRequired[Literal["active", "suspended", "retired"]]
    '\n    Desired state: active resumes, suspended pauses, retired is permanent.\n    '
    expectedLifecycleState: NotRequired[Literal["active", "suspended"]]
    '\n    Current state this change requires; sent with lifecycleState.\n    '
    confirmationText: NotRequired[str]
    '\n    Exact current display name; required to suspend or retire.\n    '
    credentialHandoff: NotRequired[Literal[True]]
    '\n    Prepare credential setup.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBuyerAgentInputKindExternalAndHosted: TypeAlias = Literal["external", "hosted"]

SaveBuyerAgentInputOperationCredentialHandoff: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationLifecycle: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationLifecycleLifecycleActionResume: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationLifecycleLifecycleActionRetire: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationLifecycleLifecycleActionSuspend: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationUpdateAccess: TypeAlias = SaveBuyerAgentInput

SaveBuyerAgentInputOperationUpdateAccessAccess: TypeAlias = SaveBuyerAgentInputAccess

SaveBuyerAgentInputOperationUpdateAccessAccessAdvertisersItem: TypeAlias = SaveBuyerAgentInputAccessAdvertisersItem

SaveBuyerAgentInputOperationUpdateDisplayName: TypeAlias = SaveBuyerAgentInput

class SaveBuyerAgentSuccessBuyerAgentAdvertiserDelegatedBy(TypedDict):
    organizationName: str

class SaveBuyerAgentSuccessBuyerAgentAdvertiser(TypedDict):
    advertiserId: str
    name: str
    role: Literal["READ", "READ_WRITE"]
    delegatedBy: NotRequired[SaveBuyerAgentSuccessBuyerAgentAdvertiserDelegatedBy]

class SaveBuyerAgentSuccessBuyerAgentCredentialAdministrationHandleTypeApiKey(TypedDict):
    type: Literal["api_key"]
    serviceTokenId: str

class SaveBuyerAgentSuccessBuyerAgentCredentialAdministrationHandleTypeWorkosM2m(TypedDict):
    type: Literal["workos_m2m"]
    subject: str

class SaveBuyerAgentSuccessBuyerAgentCredential(TypedDict):
    credentialRef: str
    credentialType: Literal["workos_m2m", "api_key", "domain_rfc9421", "runtime_token"]
    bindingState: Literal["active", "retired"]
    administrationHandle: SaveBuyerAgentSuccessBuyerAgentCredentialAdministrationHandleTypeWorkosM2m | SaveBuyerAgentSuccessBuyerAgentCredentialAdministrationHandleTypeApiKey | None
    boundAt: str
    lastVerifiedAt: str
    retiredAt: str | None

SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationAcceptedVerificationProfiles: TypeAlias = list[Literal["native_commit", "manifest_checksums", "canonical_digest"]]

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternDatasetShareRecipient(TypedDict):
    identity: str
    cloud: NotRequired[Literal["aws", "azure", "gcp"]]
    region: NotRequired[str]

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationProvider(TypedDict):
    domain: str

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternDatasetShare(TypedDict):
    pattern: Literal["dataset_share"]
    destination_id: str
    operator_id: NotRequired[str]
    active: bool
    provider: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationProvider
    transport: str
    access_mode: str
    recipient: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternDatasetShareRecipient
    accepted_verification_profiles: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationAcceptedVerificationProfiles

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternFileTransfer(TypedDict):
    pattern: Literal["file_transfer"]
    destination_id: str
    operator_id: NotRequired[str]
    active: bool
    provider: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationProvider
    transport: str
    location: str
    accepted_formats: list[Literal["jsonl", "csv", "parquet", "avro", "orc"]]
    accepted_verification_profiles: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationAcceptedVerificationProfiles

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternWarehouseMaterialization(TypedDict):
    pattern: Literal["warehouse_materialization"]
    destination_id: str
    operator_id: NotRequired[str]
    active: bool
    provider: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationProvider
    transport: str
    location: str
    accepted_verification_profiles: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationAcceptedVerificationProfiles

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemBuyerReason(TypedDict):
    code: str
    message: str

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemDetails(TypedDict):
    pass

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemIssuesItemDiscriminatorItem(TypedDict):
    property_name: str
    value: str | float | bool | None

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemIssuesItem(TypedDict):
    pointer: str
    message: str
    keyword: str
    schemaPath: NotRequired[str]
    schema_id: NotRequired[str]
    discriminator: NotRequired[list[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemIssuesItemDiscriminatorItem]]

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItem(TypedDict):
    code: str
    message: str
    buyer_reason: NotRequired[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemBuyerReason]
    field: NotRequired[str]
    suggestion: NotRequired[str]
    retry_after: NotRequired[float]
    issues: NotRequired[list[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemIssuesItem]]
    details: NotRequired[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItemDetails]
    recovery: NotRequired[Literal["transient", "correctable", "terminal"]]
    mutation_outcome: NotRequired[str]
    source: NotRequired[Literal["producer", "sdk"]]
    sdk_id: NotRequired[str]

class SaveBuyerAgentSuccessBuyerAgentNotificationDestinationSetup(TypedDict):
    action: Literal["grant_access", "accept_share", "prove_control", "contact_support"]
    setup_url: NotRequired[str]
    expires_at: NotRequired[str]

class SaveBuyerAgentSuccessBuyerAgentNotificationDestination(TypedDict):
    destination_id: str
    destination_ref: str
    prior_destination_refs: NotRequired[list[str]]
    state: Literal["validating", "ready", "action_required", "inactive", "rejected"]
    configuration: SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternFileTransfer | SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternWarehouseMaterialization | SaveBuyerAgentSuccessBuyerAgentNotificationDestinationConfigurationPatternDatasetShare
    setup: NotRequired[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationSetup]
    issues: NotRequired[list[SaveBuyerAgentSuccessBuyerAgentNotificationDestinationIssuesItem]]
    storefront_id: int

class SaveBuyerAgentSuccessBuyerAgentNotificationSubscription(TypedDict):
    subscriber_id: str
    url: str
    event_types: list[Literal["scheduled", "final", "delayed", "adjusted", "window_update", "impairment", "creative.status_changed", "creative.assignment_changed", "indicators.changed", "creative.purged", "creative.staged_update_changed", "account.status_changed", "account.change_recorded", "product.created", "product.updated", "product.priced", "product.removed", "signal.created", "signal.updated", "signal.priced", "signal.removed", "wholesale_feed.bulk_change", "collection_card.updated", "collection_card.removed", "collection_catalog.bulk_change", "capabilities.changed", "reporting.delivery_ready", "reporting.status_changed", "reporting.ledger_changed", "principal.changed", "proposal.created", "account_request.changed", "proposal.offered"]]
    all_authorized_accounts: NotRequired[bool]
    include_future_event_types: NotRequired[bool]
    active: NotRequired[bool]
    storefront_id: int
    proof_state: Literal["pending", "verified", "failed", "stale"]

class SaveBuyerAgentSuccessBuyerAgentNounAccess(TypedDict):
    accessRevision: int
    advertisers: list[SaveBuyerAgentSuccessBuyerAgentAdvertiser]
    advertiserCount: int
    advertisersTruncated: bool

class SaveBuyerAgentSuccessBuyerAgentNounCredentialHandoff(TypedDict):
    reference: str
    principalId: str
    expiresAt: str
    verificationState: Literal["pending", "issuing", "credential_active", "invalidated", "expired", "reconciliation_required"]
    ceremonyPath: str

class SaveBuyerAgentSuccessBuyerAgentNounNotificationsValue(TypedDict):
    subscriptions: list[SaveBuyerAgentSuccessBuyerAgentNotificationSubscription]
    subscriptionCount: int
    subscriptionsTruncated: bool
    destinations: list[SaveBuyerAgentSuccessBuyerAgentNotificationDestination]
    destinationCount: int
    destinationsTruncated: bool
    contextsTruncated: NotRequired[bool]

class SaveBuyerAgentSuccessBuyerAgentNounRegistrationRevokedByKindAccountAdmin(TypedDict):
    kind: Literal["account_admin"]
    name: str | None

class SaveBuyerAgentSuccessBuyerAgentNounRegistrationRevokedByKindApostraStaff(TypedDict):
    kind: Literal["apostra_staff"]

class SaveBuyerAgentSuccessBuyerAgentNounRegistration(TypedDict):
    accountId: int
    claimedAt: str | None
    revokedAt: str | None
    revokedBy: SaveBuyerAgentSuccessBuyerAgentNounRegistrationRevokedByKindAccountAdmin | SaveBuyerAgentSuccessBuyerAgentNounRegistrationRevokedByKindApostraStaff | None
    accessScope: Literal["account"]

class SaveBuyerAgentSuccessBuyerAgentNoun(TypedDict):
    principalId: str
    principalKind: Literal["buyer_agent", "registered_agent"]
    displayName: str
    lifecycleState: Literal["active", "suspended", "retired"]
    registeredAt: str
    accountId: NotRequired[int | None]
    hosting: NotRequired[Literal["on_demand", "always_on"] | None]
    credentialHandoff: NotRequired[SaveBuyerAgentSuccessBuyerAgentNounCredentialHandoff]
    credentials: list[SaveBuyerAgentSuccessBuyerAgentCredential]
    credentialCount: int
    credentialsTruncated: bool
    activeCredentialCount: int
    access: SaveBuyerAgentSuccessBuyerAgentNounAccess
    notifications: SaveBuyerAgentSuccessBuyerAgentNounNotificationsValue | None
    registration: NotRequired[SaveBuyerAgentSuccessBuyerAgentNounRegistration]

class SaveBuyerAgentResult(TypedDict):
    kind: Literal["buyer_agent"]
    object: SaveBuyerAgentSuccessBuyerAgentNoun

class SaveBuyerOperatorInputOperatorUnit(TypedDict):
    id: str
    '\n    Stable unit ID.\n    '

class SaveBuyerOperatorInput(TypedDict):
    operatorDomain: str
    '\n    Corporate domain of the organization operating this buyer account.\n    '
    operator_unit: NotRequired[SaveBuyerOperatorInputOperatorUnit]
    '\n    Short seller-visible code for this account, for example rce. Optional: the saved code stays, or one is generated from the account name. Never default, global or primary.\n    '
    identityContract: NotRequired[Literal["confirmed-v1"]]
    '\n    Opt in to identity preview and confirmation. Guide: /v3/identity-setup.\n    '
    sellerHistoryCoop: NotRequired[bool]
    '\n    Join (true) or leave (false) the seller-history co-op, the data co-op of Terms of Service section 6.3; needs preview and confirmation. Resend the saved identity to change only this. Guide: /v2/concepts/seller-history-co-op.\n    '
    preview: NotRequired[bool]
    '\n    Preview this identity change without saving.\n    '
    confirmationToken: NotRequired[str]
    '\n    Token from the preview, supplied only after the human confirms the exact change.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveBuyerOperatorResultPreviewSellerHistoryCoop(TypedDict):
    before: bool
    after: bool
    summary: str
    readFirst: str

class SaveBuyerOperatorResultReceipt(TypedDict):
    resourceType: Literal["buyer_account_identity"]
    resourceId: str
    confirmedAt: str
    auditLogId: NotRequired[str]

class SaveBuyerOperatorSuccessOperatorIdentityOperatorUnit(TypedDict):
    id: str
    name: NotRequired[str]

class SaveBuyerOperatorResultOperatorIdentity(TypedDict):
    id: int
    operatorDomain: str
    lockedAt: str | None
    verified: bool
    source: Literal["user_confirmed"]
    confirmedAt: str
    operator_unit: SaveBuyerOperatorSuccessOperatorIdentityOperatorUnit | None
    sellerHistoryCoop: bool

class SaveBuyerOperatorSuccessPreviewAfterOperatorUnit(TypedDict):
    id: str
    name: NotRequired[str]

class SaveBuyerOperatorResultPreviewAfter(TypedDict):
    operatorDomain: str
    operator_unit: SaveBuyerOperatorSuccessPreviewAfterOperatorUnit

class SaveBuyerOperatorResultPreview(TypedDict):
    before: JsonValue
    after: SaveBuyerOperatorResultPreviewAfter
    requiresConfirmation: bool
    confirmationToken: str
    domainProofWillReset: bool
    sellerHistoryCoop: NotRequired[SaveBuyerOperatorResultPreviewSellerHistoryCoop]

class SaveBuyerOperatorResult(TypedDict):
    action: Literal["preview", "saved", "unchanged"]
    identityContract: NotRequired[Literal["confirmed-v1"]]
    '\n    Opt in to identity preview and confirmation. Guide: /v3/identity-setup.\n    '
    accessChanged: Literal[False]
    operatorIdentity: NotRequired[SaveBuyerOperatorResultOperatorIdentity]
    preview: NotRequired[SaveBuyerOperatorResultPreview]
    receipt: NotRequired[SaveBuyerOperatorResultReceipt]
    docs: str

class SaveBuyerRfpInputAnswer(TypedDict):
    questionId: str
    '\n    The question to answer, from sellers[].question.questionId.\n    '
    text: str
    '\n    Your answer, sent to that seller only. Up to 2,000 characters.\n    '

class SaveBuyerRfpInputTargetingOverlayAgeRestriction(TypedDict):
    min: int
    '\n    Minimum age.\n    '
    verification_required: NotRequired[bool]
    '\n    Require age verification.\n    '
    accepted_methods: NotRequired[list[Literal["facial_age_estimation", "id_document", "digital_id", "credit_card", "world_id"]]]
    '\n    Accepted age-verification methods.\n    '

class SaveBuyerRfpInputTargetingOverlayDaypartTargetsItem(TypedDict):
    days: list[Literal["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]]
    '\n    Weekdays in this window.\n    '
    start_hour: NotRequired[int]
    '\n    Start hour.\n    '
    end_hour: NotRequired[int]
    '\n    End hour.\n    '
    start_time: NotRequired[str]
    '\n    Targeting value.\n    '
    end_time: NotRequired[str]
    '\n    Targeting value.\n    '
    timezone: NotRequired[Literal["inventory_local"] | JsonValue]
    '\n    IANA timezone.\n    '
    label: NotRequired[str]
    '\n    Optional display label.\n    '

class SaveBuyerRfpInputTargetingOverlayDemographicsGender(TypedDict):
    values: list[Literal["female", "male", "non_binary"]]
    '\n    Values in this system.\n    '
    include_unknown: bool
    '\n    Include unknown ages.\n    '

class SaveBuyerRfpInputTargetingOverlayGeoProximityItemGeometry(TypedDict):
    type: Literal["Polygon", "MultiPolygon"]
    '\n    Geometry type.\n    '
    coordinates: list[JsonValue]
    '\n    Geometry coordinates.\n    '

class SaveBuyerRfpInputTargetingOverlayGeoProximityItemRadius(TypedDict):
    value: float
    '\n    Value.\n    '
    unit: Literal["km", "mi", "m"]
    '\n    Unit.\n    '

class SaveBuyerRfpInputTargetingOverlayGeoProximityItemTravelTime(TypedDict):
    value: float
    '\n    Value.\n    '
    unit: Literal["min", "hr"]
    '\n    Unit.\n    '

class SaveBuyerRfpInputTargetingOverlayGeoProximityItem(TypedDict):
    lat: NotRequired[float]
    '\n    Latitude.\n    '
    lng: NotRequired[float]
    '\n    Longitude.\n    '
    label: NotRequired[str]
    '\n    Optional display label.\n    '
    travel_time: NotRequired[SaveBuyerRfpInputTargetingOverlayGeoProximityItemTravelTime]
    '\n    Maximum travel time.\n    '
    transport_mode: NotRequired[Literal["walking", "cycling", "driving", "public_transport"]]
    '\n    Travel mode.\n    '
    radius: NotRequired[SaveBuyerRfpInputTargetingOverlayGeoProximityItemRadius]
    '\n    Radius.\n    '
    geometry: NotRequired[SaveBuyerRfpInputTargetingOverlayGeoProximityItemGeometry]
    '\n    Geographic boundary.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveBuyerRfpInputWindow(TypedDict):
    responseDeadline: NotRequired[str]
    '\n    When responses are due: one hour to 30 days from opening. Omit it to keep the RFP open until you close it.\n    '

SaveBuyerRfpRequestBuyerRfpBudgetRangeMax: TypeAlias = float

SaveBuyerRfpRequestBuyerRfpBudgetRangeMin: TypeAlias = float

class SaveBuyerRfpRequestBuyerRfpBudgetRange(TypedDict):
    min: NotRequired[SaveBuyerRfpRequestBuyerRfpBudgetRangeMin]
    '\n    Smallest proposal the buyer wants, in `currency`.\n    '
    max: NotRequired[SaveBuyerRfpRequestBuyerRfpBudgetRangeMax]
    '\n    Largest proposal the buyer wants, in `currency`.\n    '
    currency: str
    '\n    ISO 4217 currency code, upper case.\n    '

class SaveBuyerRfpRequestBuyerRfpFlight(TypedDict):
    start: str
    '\n    First day of the flight the ask is for, YYYY-MM-DD.\n    '
    end: str
    '\n    Last day of the flight, YYYY-MM-DD, on or after `start`.\n    '

class SaveBuyerRfpRequestBuyerRfpGeo(TypedDict):
    countries: NotRequired[list[str]]
    '\n    ISO 3166-1 alpha-2 country codes, upper case.\n    '
    regions: NotRequired[list[str]]
    '\n    ISO 3166-2 subdivision codes, such as US-CA.\n    '

SaveBuyerRfpRequestBuyerRfpTotalBudgetAmount: TypeAlias = float

class SaveBuyerRfpRequestBuyerRfpTotalBudget(TypedDict):
    amount: SaveBuyerRfpRequestBuyerRfpTotalBudgetAmount
    '\n    The total, in `currency`.\n    '
    currency: str
    '\n    ISO 4217 currency code, upper case.\n    '

SaveBuyerRfpRequestTargetingOverlayBrowser: TypeAlias = list[Literal["chrome", "safari", "firefox", "edge", "opera", "samsung_internet", "android_webview", "other", "unknown"]]

SaveBuyerRfpRequestTargetingOverlayBrowserExclude: TypeAlias = list[Literal["chrome", "safari", "firefox", "edge", "opera", "samsung_internet", "android_webview", "other", "unknown"]]

SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedBases: TypeAlias = list[Literal["verified", "declared", "inferred"]]

SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods: TypeAlias = list[Literal["facial_age_estimation", "id_document", "digital_id", "credit_card", "world_id"]]

SaveBuyerRfpRequestTargetingOverlayDemographicsAgeIncludeUnknown: TypeAlias = bool

SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMax: TypeAlias = int

class SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindMaximum(TypedDict):
    kind: Literal["maximum"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    max: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMax
    '\n    Maximum age.\n    '
    include_unknown: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMin: TypeAlias = int

class SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindMinimum(TypedDict):
    kind: Literal["minimum"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    min: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMin
    '\n    Minimum age.\n    '
    include_unknown: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

class SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindRange(TypedDict):
    kind: Literal["range"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    min: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMin
    '\n    Minimum age.\n    '
    max: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeMax
    '\n    Maximum age.\n    '
    include_unknown: SaveBuyerRfpRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveBuyerRfpRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

class SaveBuyerRfpInputTargetingOverlayDemographics(TypedDict):
    age: NotRequired[SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindMinimum | SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindMaximum | SaveBuyerRfpInputTargetingOverlayDemographicsAgeKindRange]
    '\n    Age range.\n    '
    gender: NotRequired[SaveBuyerRfpInputTargetingOverlayDemographicsGender]
    '\n    Targeting value.\n    '

SaveBuyerRfpRequestTargetingOverlayDevicePlatform: TypeAlias = list[Literal["ios", "android", "windows", "macos", "linux", "chromeos", "tvos", "tizen", "webos", "fire_os", "roku_os", "unknown"]]

SaveBuyerRfpRequestTargetingOverlayDevicePlatformExclude: TypeAlias = list[Literal["ios", "android", "windows", "macos", "linux", "chromeos", "tvos", "tizen", "webos", "fire_os", "roku_os", "unknown"]]

SaveBuyerRfpRequestTargetingOverlayDeviceType: TypeAlias = list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]

SaveBuyerRfpRequestTargetingOverlayDeviceTypeExclude: TypeAlias = list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]

class SaveBuyerRfpRequestTargetingOverlayGeoMetrosExcludeItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoMetrosExclude: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoMetrosExcludeItem]"

class SaveBuyerRfpRequestTargetingOverlayGeoMetrosItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoMetros: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoMetrosItem]"

class SaveBuyerRfpRequestTargetingOverlayGeoPlacesExcludeItemWithSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPlacesExcludeItemWithoutSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoPlacesExclude: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoPlacesExcludeItemWithoutSystem | SaveBuyerRfpRequestTargetingOverlayGeoPlacesExcludeItemWithSystem]"

class SaveBuyerRfpRequestTargetingOverlayGeoPlacesItemWithSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPlacesItemWithoutSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoPlaces: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoPlacesItemWithoutSystem | SaveBuyerRfpRequestTargetingOverlayGeoPlacesItemWithSystem]"

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExclude: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExcludeItemWithSystemValues]"

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '

class SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

SaveBuyerRfpRequestTargetingOverlayGeoPostalAreas: TypeAlias = "list[SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryUS | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryGB | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryCA | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryFR | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryAU | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryBR | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryIN | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemCountryZA | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom | SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasItemWithSystemValues]"

class SaveBuyerRfpInputTargetingOverlayValue(TypedDict):
    geo_countries: NotRequired[list[str]]
    '\n    Country codes.\n    '
    geo_countries_exclude: NotRequired[list[str]]
    '\n    Country codes.\n    '
    geo_regions: NotRequired[list[str]]
    '\n    Subdivision codes.\n    '
    geo_regions_exclude: NotRequired[list[str]]
    '\n    Subdivision codes.\n    '
    geo_metros: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoMetros]
    geo_metros_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoMetrosExclude]
    geo_postal_areas: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoPostalAreas]
    geo_postal_areas_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoPostalAreasExclude]
    geo_places: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoPlaces]
    geo_places_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayGeoPlacesExclude]
    geo_proximity: NotRequired[list[SaveBuyerRfpInputTargetingOverlayGeoProximityItem]]
    '\n    Location and radius groups.\n    '
    language: NotRequired[list[str]]
    '\n    Language codes to include.\n    '
    device_type: NotRequired[SaveBuyerRfpRequestTargetingOverlayDeviceType]
    device_type_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayDeviceTypeExclude]
    device_platform: NotRequired[SaveBuyerRfpRequestTargetingOverlayDevicePlatform]
    device_platform_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayDevicePlatformExclude]
    browser: NotRequired[SaveBuyerRfpRequestTargetingOverlayBrowser]
    browser_exclude: NotRequired[SaveBuyerRfpRequestTargetingOverlayBrowserExclude]
    demographics: NotRequired[SaveBuyerRfpInputTargetingOverlayDemographics]
    '\n    Demographic criteria.\n    '
    daypart_targets: NotRequired[list[SaveBuyerRfpInputTargetingOverlayDaypartTargetsItem]]
    '\n    Delivery windows.\n    '
    age_restriction: NotRequired[SaveBuyerRfpInputTargetingOverlayAgeRestriction]
    '\n    Minimum audience age.\n    '
    geo_value_labels: NotRequired[dict[str, str]]
    '\n    Names by code; ignored on save.\n    '

class SaveBuyerRfpInput(TypedDict):
    advertiserId: NotRequired[str]
    '\n    Owning advertiser. Required to create; refused otherwise.\n    '
    rfpId: NotRequired[str]
    '\n    RFP to change (drafts only), open or close. Omit to create or copy.\n    '
    duplicateFromRfpId: NotRequired[str]
    '\n    Copy this RFP into a new draft in a new plan. Takes only name and idempotencyKey besides.\n    '
    expectedRevision: NotRequired[int]
    '\n    revision from the last read. Required with rfpId; a stale one is refused.\n    '
    status: NotRequired[Literal["open", "closed"]]
    '\n    Open this draft and send its brief to eligible sellers.\n    '
    sellerIds: NotRequired[list[int]]
    '\n    Seller Account ids that narrow the accepted, eligible Media Partners asked.\n    '
    window: NotRequired[SaveBuyerRfpInputWindow]
    '\n    Response window for the opened RFP.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Retry key. Required to create or copy, refused on an update.\n    '
    name: NotRequired[str]
    '\n    RFP name. Required to create; names a copy.\n    '
    brief: NotRequired[str | None]
    '\n    What the buyer wants. null clears it on an update.\n    '
    flight: NotRequired[SaveBuyerRfpRequestBuyerRfpFlight | None]
    '\n    When to run (AdCP date range), not how long the RFP stays open. null clears.\n    '
    budgetRange: NotRequired[SaveBuyerRfpRequestBuyerRfpBudgetRange | None]
    '\n    Size of proposal wanted back (AdCP budget range), not a pot. null clears.\n    '
    totalBudget: NotRequired[SaveBuyerRfpRequestBuyerRfpTotalBudget | None]
    '\n    Your private total, never sent to sellers. Without budgetRange, opening sends the band suggested from it. null clears.\n    '
    channels: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]] | None]
    '\n    AdCP media channels. null clears.\n    '
    geo: NotRequired[SaveBuyerRfpRequestBuyerRfpGeo | None]
    '\n    ISO country and region codes, never names. null clears.\n    '
    targetingOverlay: NotRequired[SaveBuyerRfpInputTargetingOverlayValue | None]
    '\n    AdCP targeting overlay sent to sellers, as save_campaign takes it: language, devices, demographics, metros, postal areas, excludes. Countries and regions go in geo. A save replaces it; null clears.\n    '
    answer: NotRequired[SaveBuyerRfpInputAnswer]
    '\n    Answer one seller\'s open question on this RFP. Send with rfpId only.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

SaveBuyerRfpSuccessBuyerRfpBudgetRangeMax: TypeAlias = float

SaveBuyerRfpSuccessBuyerRfpBudgetRangeMin: TypeAlias = float

class SaveBuyerRfpSuccessBuyerRfpBudgetRange(TypedDict):
    min: NotRequired[SaveBuyerRfpSuccessBuyerRfpBudgetRangeMin]
    '\n    Smallest proposal the buyer wants, in `currency`.\n    '
    max: NotRequired[SaveBuyerRfpSuccessBuyerRfpBudgetRangeMax]
    '\n    Largest proposal the buyer wants, in `currency`.\n    '
    currency: str
    '\n    ISO 4217 currency code, upper case.\n    '

class SaveBuyerRfpSuccessBuyerRfpBudgetSuggestionValue(TypedDict):
    budgetRange: SaveBuyerRfpSuccessBuyerRfpBudgetRange

class SaveBuyerRfpSuccessBuyerRfpFlight(TypedDict):
    start: str
    '\n    First day of the flight the ask is for, YYYY-MM-DD.\n    '
    end: str
    '\n    Last day of the flight, YYYY-MM-DD, on or after `start`.\n    '

class SaveBuyerRfpSuccessBuyerRfpGeo(TypedDict):
    countries: NotRequired[list[str]]
    '\n    ISO 3166-1 alpha-2 country codes, upper case.\n    '
    regions: NotRequired[list[str]]
    '\n    ISO 3166-2 subdivision codes, such as US-CA.\n    '

class SaveBuyerRfpSuccessBuyerRfpSellerCounts(TypedDict):
    asked: int
    waiting: int
    replied: int
    accepted: int
    closed: int
    notSent: int
    declined: int
    notAsked: int

class SaveBuyerRfpSuccessBuyerRfpSellerQuestionAnswerValue(TypedDict):
    text: str
    answeredAt: str
    delivery: Literal["sending", "sent", "not_told"]
    deliveryReason: str | None

class SaveBuyerRfpSuccessBuyerRfpSellerQuestion(TypedDict):
    questionId: str
    text: str
    '\n    Seller text.\n    '
    askedAt: str
    open: bool
    answer: SaveBuyerRfpSuccessBuyerRfpSellerQuestionAnswerValue | None

class SaveBuyerRfpSuccessBuyerRfpSellersItemCloseNoticeValue(TypedDict):
    status: Literal["sent", "not_told", "unconfirmed"]
    reason: str | None

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeProductsItemSellerAccountId: TypeAlias = int

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeSellerAccountId: TypeAlias = int

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedInclusionPropertyList(TypedDict):
    filterSupported: bool
    receiptMatchedCount: NotRequired[int]
    receiptUnmatchedCount: NotRequired[int]
    sellerReportedNoMatch: NotRequired[bool]
    incomplete: NotRequired[bool]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindFailed(TypedDict):
    kind: Literal["failed"]
    reasonCode: Literal["timeout", "transport", "protocol"]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindLocalRefusal(TypedDict):
    kind: Literal["local_refusal"]
    code: str
    message: str
    suggestion: NotRequired[str]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoInventoryForRequest(TypedDict):
    kind: Literal["no_inventory_for_request"]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoMatchingProducts(TypedDict):
    kind: Literal["no_matching_products"]
    reason: NotRequired[str]
    suggestions: NotRequired[list[str]]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindReturnedProducts(TypedDict):
    kind: Literal["returned_products"]
    productCount: int

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindSkipped(TypedDict):
    kind: Literal["skipped"]
    reasonCode: Literal["coverage", "auth", "eligibility", "advertiser_activation", "account_pending", "account_needs_attention", "round_predates_account_rule"]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemDemographicTargetingCursorsItem(TypedDict):
    pagePath: list[str]
    cursor: str
    itemsTotal: NotRequired[float]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemOverlaySupportCursorsItem(TypedDict):
    pagePath: list[str]
    cursor: str
    itemsTotal: NotRequired[float]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemResolvedAgeTargeting(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
    include_unknown: bool

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedPropertyCoverageItem(TypedDict):
    domain: str
    productCount: int

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedInclusionPropertyList: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedInclusionPropertyList

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindFailed: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindFailed

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindLocalRefusal: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindLocalRefusal

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindNoInventoryForRequest: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoInventoryForRequest

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindNoMatchingProducts: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoMatchingProducts

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindReturnedProducts: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindReturnedProducts

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedOutcomeKindSkipped: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindSkipped

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedProductsItemDemographicTargetingCursorsItem: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemDemographicTargetingCursorsItem

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedProductsItemOverlaySupportCursorsItem: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemOverlaySupportCursorsItem

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedProductsItemResolvedAgeTargeting: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemResolvedAgeTargeting

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedPropertyCoverageItem: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedPropertyCoverageItem

class SaveBuyerRfpSuccessBuyerRfpSellersItemProposalsItem(TypedDict):
    proposalId: str
    parentProposalId: str | None
    '\n    The proposal a revise answered; null for an original.\n    '
    createdAt: str

SaveBuyerRfpSuccessBuyerRfpSellersItemSellerAccountId: TypeAlias = int

SaveBuyerRfpSuccessBuyerRfpTotalBudgetAmount: TypeAlias = float

class SaveBuyerRfpSuccessBuyerRfpTotalBudget(TypedDict):
    amount: SaveBuyerRfpSuccessBuyerRfpTotalBudgetAmount
    '\n    The total, in `currency`.\n    '
    currency: str
    '\n    ISO 4217 currency code, upper case.\n    '

class SaveBuyerRfpSuccessBuyerRfpWindow(TypedDict):
    openedAt: str
    responseDeadline: str | None
    closedAt: str | None
    closedBy: Literal["buyer", "window"] | None

SaveBuyerRfpSuccessDroppedOptimizationGoalCode: TypeAlias = Literal["goal_kind_not_declared", "metric_not_declared", "target_kind_not_declared", "reach_unit_not_declared", "view_duration_not_declared", "viewability_standard_not_declared", "vendor_metric_not_declared", "over_max_optimization_goals"]

class SaveBuyerRfpSuccessExpectedGoalPerformance(TypedDict):
    basis: Literal["viewable_rate", "viewable_per_impression", "completion_rate"]
    low: float
    mid: float
    high: float
    required: float
    verdict: Literal["likely", "possible", "unlikely"]

class SaveBuyerRfpSuccessProposalGoalCoverageUncoveredItem(TypedDict):
    priority: float
    code: SaveBuyerRfpSuccessDroppedOptimizationGoalCode

class SaveBuyerRfpSuccessProposalGoalCoverage(TypedDict):
    coversPrimaryGoal: bool
    uncovered: list[SaveBuyerRfpSuccessProposalGoalCoverageUncoveredItem]
    expected: NotRequired[SaveBuyerRfpSuccessExpectedGoalPerformance]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItem(TypedDict):
    productId: str
    name: str
    description: NotRequired[str]
    sellerAccountId: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeProductsItemSellerAccountId]
    '\n    The seller Account id: the Account that owns this seller. Send it as sellerAccountId.\n    '
    salesAgentId: str
    inventorySourceId: NotRequired[str]
    deliveryType: NotRequired[Literal["guaranteed", "non_guaranteed"]]
    inventoryType: NotRequired[Literal["premium", "run_of_site", "targeted_package"]]
    pricingOptions: NotRequired[list[JsonValue]]
    formatKinds: NotRequired[list[str]]
    validUntil: NotRequired[str]
    detailsTruncated: NotRequired[bool]
    overlaySupportUnavailable: NotRequired[bool]
    overlaySupportUnavailableReason: NotRequired[str]
    overlaySupportCursorDescriptorsOmitted: NotRequired[float]
    overlaySupportCursor: NotRequired[str]
    capabilityDescriptorCursor: NotRequired[str]
    capabilityDescriptorCount: NotRequired[float]
    overlaySupportCursors: NotRequired[list[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemOverlaySupportCursorsItem]]
    demographicTargetingUnavailable: NotRequired[bool]
    demographicTargetingUnavailableReason: NotRequired[str]
    demographicTargetingCursorDescriptorsOmitted: NotRequired[float]
    demographicTargetingCursor: NotRequired[str]
    demographicTargetingCursors: NotRequired[list[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemDemographicTargetingCursorsItem]]
    demographicTargetingExecutable: NotRequired[Literal[False]]
    demographicTargetingExecutionBlocker: NotRequired[str]
    overlaySupport: NotRequired[JsonValue]
    demographicTargeting: NotRequired[JsonValue]
    resolvedAgeTargeting: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItemResolvedAgeTargeting]
    goalCoverage: NotRequired[SaveBuyerRfpSuccessProposalGoalCoverage]

SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedProductsItem: TypeAlias = SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItem

class SaveBuyerRfpSuccessProposalRequestSellerErrorBuyerReason(TypedDict):
    code: str
    message: str

class SaveBuyerRfpSuccessProposalRequestSellerError(TypedDict):
    code: str
    message: str
    recovery: NotRequired[Literal["transient", "correctable", "terminal"]]
    field: NotRequired[str]
    buyer_reason: NotRequired[SaveBuyerRfpSuccessProposalRequestSellerErrorBuyerReason]
    seller_explanation: NotRequired[str]

class SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeValue(TypedDict):
    sellerAccountId: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeSellerAccountId]
    '\n    The seller Account id: the Account that owns this seller. Send it as sellerAccountId.\n    '
    sellerName: NotRequired[str]
    status: Literal["quoted", "products", "failed", "skipped"]
    proposalIds: NotRequired[list[str]]
    productQueryId: NotRequired[str]
    products: NotRequired[list[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedProductsItem]]
    productError: NotRequired[SaveBuyerRfpSuccessProposalRequestSellerError]
    error: NotRequired[SaveBuyerRfpSuccessProposalRequestSellerError]
    proposalIdsTruncated: NotRequired[bool]
    outcome: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindReturnedProducts | SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoMatchingProducts | SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindNoInventoryForRequest | SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindSkipped | SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindFailed | SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedOutcomeKindLocalRefusal]
    propertyCoverage: NotRequired[list[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedPropertyCoverageItem]]
    propertyCoverageTotal: NotRequired[int]
    propertyCoverageTruncated: NotRequired[bool]
    filterResult: NotRequired[Literal["no_matching_products", "filtered_out", "partial"]]
    channelExcludedProductCount: NotRequired[int]
    inclusionPropertyList: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeStatusQuotedAndProductsAndFailedAndSkippedInclusionPropertyList]

class SaveBuyerRfpSuccessBuyerRfpSellersItem(TypedDict):
    sellerAccountId: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellersItemSellerAccountId]
    '\n    The seller Account id: the Account that owns this seller. Send it as sellerAccountId.\n    '
    name: str
    status: Literal["open", "closed"] | None
    '\n    The seller’s AdCP opportunity status; null when left out.\n    '
    closeReason: str | None
    responseDeadline: str | None
    leftOutReason: Literal["wholesale_only"] | None
    outcome: SaveBuyerRfpSuccessBuyerRfpSellersItemOutcomeValue | None
    '\n    The round result; its status describes the seller’s answer, not the opportunity.\n    '
    question: SaveBuyerRfpSuccessBuyerRfpSellerQuestion | None
    '\n    Latest seller question; answer with save_buyer_rfp answer.\n    '
    stage: Literal["waiting", "replied", "accepted", "closed", "not_sent", "declined"] | None
    '\n    waiting, replied, accepted (bought from), closed, not_sent (never sent the brief), or declined (the seller refused the RFP). Null if left out.\n    '
    updatedAt: str
    '\n    When this seller last moved.\n    '
    closeNotice: SaveBuyerRfpSuccessBuyerRfpSellersItemCloseNoticeValue | None
    '\n    Whether the seller was told the RFP closed. Null until then.\n    '
    sessionId: str | None
    '\n    Your exchange Session with this seller. Null if none you can read.\n    '
    proposals: list[SaveBuyerRfpSuccessBuyerRfpSellersItemProposalsItem]
    '\n    This seller’s proposals on the RFP as one thread, oldest first.\n    '
    proposalsTruncated: bool
    '\n    True when the seller has more proposals than listed.\n    '
    availableActions: list[Literal["revise"]]
    '\n    What you can do with this seller now. revise: refine_proposals revise will try it; the seller may still decline.\n    '

class SaveBuyerRfpSuccessBuyerRfp(TypedDict):
    rfpId: str
    planId: str
    advertiserId: str
    name: str
    brief: str | None
    status: Literal["draft", "open", "closed"]
    revision: int
    flight: SaveBuyerRfpSuccessBuyerRfpFlight | None
    budgetRange: SaveBuyerRfpSuccessBuyerRfpBudgetRange | None
    channels: list[str] | None
    geo: SaveBuyerRfpSuccessBuyerRfpGeo | None
    targetingOverlay: dict[str, JsonValue] | None
    '\n    AdCP targeting overlay as saved, with geo_value_labels. Null when none.\n    '
    window: SaveBuyerRfpSuccessBuyerRfpWindow | None
    duplicatedFromRfpId: str | None
    briefAsks: list[str] | None
    '\n    The specific asks quoted from the brief, in brief order, which each proposal is checked against. Empty when the brief makes no specific asks; null until the RFP is open and the brief is read, and when the check is off.\n    '
    createdAt: str
    updatedAt: str
    sellers: NotRequired[list[SaveBuyerRfpSuccessBuyerRfpSellersItem]]
    sellersNextAfter: NotRequired[str]
    totalBudget: SaveBuyerRfpSuccessBuyerRfpTotalBudget | None
    budgetSuggestion: NotRequired[SaveBuyerRfpSuccessBuyerRfpBudgetSuggestionValue | None]
    '\n    The band suggested from totalBudget: the total over the sellers asked, half to double each share. Null without a total or sellers.\n    '
    sellerCounts: NotRequired[SaveBuyerRfpSuccessBuyerRfpSellerCounts | None]
    '\n    All sellers counted by stage. Null before opening.\n    '

SaveBuyerRfpSuccessSaveBuyerRfpAction: TypeAlias = Literal["created", "duplicated", "updated", "opened", "closed", "answered"]

class SaveBuyerRfpResult(TypedDict):
    action: SaveBuyerRfpSuccessSaveBuyerRfpAction
    buyerRfp: SaveBuyerRfpSuccessBuyerRfp
    replayed: bool

class SaveCampaignInputAudienceConfig(TypedDict):
    targetAudienceIds: NotRequired[list[str]]
    '\n    Audience IDs to target. Can be empty when deleteMissing is true to remove all targeted audiences.\n    '
    suppressAudienceIds: NotRequired[list[str]]
    '\n    Audience IDs to suppress. Empty with deleteMissing: true clears suppressions.\n    '
    deleteMissing: NotRequired[bool]
    '\n    When true, replace each list. Otherwise, supplied IDs are added.\n    '

class SaveCampaignInputAutonomy(TypedDict):
    inventorySelection: NotRequired[Literal["manual", "propose", "automatic"]]
    '\n    manual: human-driven; propose: agent drafts, waits for approval; automatic: agent acts.\n    '
    rebriefing: NotRequired[Literal["manual", "propose", "automatic"]]
    '\n    How the brief is updated: manual (human), propose (agent drafts), automatic (agent applies).\n    '

class SaveCampaignInputBiddingKindCostPerCostPer(TypedDict):
    amount: float
    '\n    Cost per primary-goal result.\n    '
    strength: Literal["cap", "target"]
    '\n    cap or target.\n    '

class SaveCampaignInputBiddingKindCostPer(TypedDict):
    kind: Literal["cost_per"]
    '\n    Apply a cost-per-result control.\n    '
    cost_per: SaveCampaignInputBiddingKindCostPerCostPer
    '\n    Average cost control.\n    '

class SaveCampaignInputBiddingKindRoasRoas(TypedDict):
    value: float
    '\n    Return per unit spent.\n    '
    strength: Literal["floor", "target"]
    '\n    floor or target.\n    '

class SaveCampaignInputBiddingKindRoas(TypedDict):
    kind: Literal["roas"]
    '\n    Apply a return-on-ad-spend control.\n    '
    roas: SaveCampaignInputBiddingKindRoasRoas
    '\n    Return on ad spend control.\n    '

class SaveCampaignInputBudgetPeriodsItem(TypedDict):
    budget_period_id: NotRequired[str]
    '\n    Omit on a new period.\n    '
    start: str
    '\n    Inclusive.\n    '
    end: str
    '\n    Exclusive.\n    '
    amount: float
    '\n    Most to commit in the period. 0 stops it.\n    '

class SaveCampaignInputBudget(TypedDict):
    total: float
    '\n    Total budget in the campaign currency; 0 for $0 media only.\n    '
    currency: str
    '\n    ISO 4217 currency code.\n    '
    dailyCap: NotRequired[float]
    '\n    Daily spend cap.\n    '
    pacing: NotRequired[Literal["even", "asap", "front_loaded"]]
    '\n    Delivery pacing strategy.\n    '
    periods: NotRequired[list[SaveCampaignInputBudgetPeriodsItem]]
    '\n    Windows inside the flight splitting the budget by time. Amounts total at most total. Send every existing period; none can be removed. Omit to keep.\n    '

class SaveCampaignInputChannelGroupsItemKindCustomInventory(TypedDict):
    channels: NotRequired[list[Literal["display", "olv", "social", "search", "ctv", "linear_tv", "radio", "streaming_audio", "podcast", "dooh", "ooh", "print", "cinema", "email", "gaming", "retail_media", "influencer", "affiliate", "product_placement", "sponsored_intelligence"]]]
    '\n    AdCP media channels to include.\n    '
    property_types: NotRequired[list[Literal["website", "mobile_app", "ctv_app", "desktop_app", "dooh", "podcast", "radio", "linear_tv", "streaming_audio", "ai_assistant"]]]
    '\n    AdCP property types to include.\n    '
    device_type: NotRequired[list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]]
    '\n    AdCP device types to include.\n    '
    format_kinds: NotRequired[list[Literal["image", "html5", "display_tag", "image_carousel", "video_hosted", "video_vast", "audio_hosted", "audio_vast", "audio_daast", "sponsored_placement", "native_in_feed", "responsive_creative", "agent_placement", "seller_rendered_stateful_display", "coordinated_placements", "custom"]]]
    '\n    AdCP format kinds to include.\n    '

class SaveCampaignInputFlightValue(TypedDict):
    startAt: str
    '\n    ISO 8601 date or datetime. A date-only start means 00:00:00 in flight.timezone or the advertiser timezone. Prefer a naive local datetime with flight.timezone (for example, 2026-10-01T09:00:00) and let the server resolve the IANA timezone. An offset-bearing value remains accepted and is normalized to UTC. A start up to five minutes before server time is accepted for caller-server clock skew; anything earlier is refused.\n    '
    endAt: str
    '\n    ISO 8601 date or datetime. A date-only end means 23:59:59 in flight.timezone or the advertiser timezone. Prefer a naive local datetime with flight.timezone; the server resolves it before storage. Must be after startAt.\n    '
    timezone: NotRequired[str]
    '\n    Optional IANA timezone used to resolve naive startAt and endAt values (for example, Australia/Sydney). With offset-bearing datetimes, it must match the offset at each exact instant. This input is never stored.\n    '

class SaveCampaignInputFrequencyCapLevelMediaBuyConfigWindow(TypedDict):
    interval: int
    '\n    Positive whole-number window length.\n    '
    unit: Literal["seconds", "minutes", "hours", "days", "campaign"]
    '\n    Window unit.\n    '

class SaveCampaignInputFrequencyCapLevelMediaBuyConfig(TypedDict):
    maxImpressions: int
    '\n    Maximum impressions allowed in the window.\n    '
    per: Literal["individuals", "households", "devices", "accounts", "cookies", "custom"]
    '\n    Reach unit counted by the seller.\n    '
    window: SaveCampaignInputFrequencyCapLevelMediaBuyConfigWindow
    '\n    Counting window for the cap.\n    '

class SaveCampaignInputFrequencyCapValue(TypedDict):
    level: Literal["mediaBuy"]
    '\n    Counter scope. Only mediaBuy is available.\n    '
    config: SaveCampaignInputFrequencyCapLevelMediaBuyConfig
    '\n    Seller-enforced AdCP 3.2 cap configuration.\n    '

class SaveCampaignInputOperatorFeesItem(TypedDict):
    kind: NotRequired[Literal["operator_fee"]]
    '\n    AdCP adjustment kind. Optional; a read entry can be sent back.\n    '
    name: str
    '\n    The kind of fee. Always `operator_fee`.\n    '
    rate: float
    '\n    Decimal share of the campaign\'s gross budget: 0.02 for 2%.\n    '
    beneficiary: NotRequired[str]
    '\n    Account id of the operator organisation; must be the account\'s parent organisation, the default.\n    '

class SaveCampaignInputTargetingOverlayAgeRestriction(TypedDict):
    min: int
    '\n    Minimum age.\n    '
    verification_required: NotRequired[bool]
    '\n    Require age verification.\n    '
    accepted_methods: NotRequired[list[Literal["facial_age_estimation", "id_document", "digital_id", "credit_card", "world_id"]]]
    '\n    Accepted age-verification methods.\n    '

class SaveCampaignInputTargetingOverlayDaypartTargetsItem(TypedDict):
    days: list[Literal["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]]
    '\n    Weekdays in this window.\n    '
    start_hour: NotRequired[int]
    '\n    Start hour.\n    '
    end_hour: NotRequired[int]
    '\n    End hour.\n    '
    start_time: NotRequired[str]
    '\n    Targeting value.\n    '
    end_time: NotRequired[str]
    '\n    Targeting value.\n    '
    timezone: NotRequired[Literal["inventory_local"] | JsonValue]
    '\n    IANA timezone.\n    '
    label: NotRequired[str]
    '\n    Optional display label.\n    '

class SaveCampaignInputTargetingOverlayDemographicsGender(TypedDict):
    values: list[Literal["female", "male", "non_binary"]]
    '\n    Values in this system.\n    '
    include_unknown: bool
    '\n    Include unknown ages.\n    '

class SaveCampaignInputTargetingOverlayGeoProximityItemGeometry(TypedDict):
    type: Literal["Polygon", "MultiPolygon"]
    '\n    Geometry type.\n    '
    coordinates: list[JsonValue]
    '\n    Geometry coordinates.\n    '

class SaveCampaignInputTargetingOverlayGeoProximityItemRadius(TypedDict):
    value: float
    '\n    Value.\n    '
    unit: Literal["km", "mi", "m"]
    '\n    Unit.\n    '

class SaveCampaignInputTargetingOverlayGeoProximityItemTravelTime(TypedDict):
    value: float
    '\n    Value.\n    '
    unit: Literal["min", "hr"]
    '\n    Unit.\n    '

class SaveCampaignInputTargetingOverlayGeoProximityItem(TypedDict):
    lat: NotRequired[float]
    '\n    Latitude.\n    '
    lng: NotRequired[float]
    '\n    Longitude.\n    '
    label: NotRequired[str]
    '\n    Optional display label.\n    '
    travel_time: NotRequired[SaveCampaignInputTargetingOverlayGeoProximityItemTravelTime]
    '\n    Maximum travel time.\n    '
    transport_mode: NotRequired[Literal["walking", "cycling", "driving", "public_transport"]]
    '\n    Travel mode.\n    '
    radius: NotRequired[SaveCampaignInputTargetingOverlayGeoProximityItemRadius]
    '\n    Radius.\n    '
    geometry: NotRequired[SaveCampaignInputTargetingOverlayGeoProximityItemGeometry]
    '\n    Geographic boundary.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveCampaignInputTrackingMacroAdditionsItem(TypedDict):
    paramKey: str
    '\n    Query parameter key, for example utm_campaign.\n    '
    value: str | None
    '\n    Literal text, AdCP universal macros such as {CACHEBUSTER}, or Apostra extension macros, which AdCP does not define: CAMPAIGN_ID, TRACKING_TAG_ID, DATA_SET_ID, TACTIC_ID, SALES_AGENT_ID, ATTRIBUTION_TRACKING_ID. null suppresses the inherited key.\n    '

class SaveCampaignRequestCampaignEventGoalCostPerTarget(TypedDict):
    kind: Literal["cost_per"]
    '\n    Target kind.\n    '
    value: float
    '\n    Target value.\n    '

class SaveCampaignRequestCampaignEventGoalMaximizeValueTarget(TypedDict):
    kind: Literal["maximize_value"]
    '\n    Target kind.\n    '

class SaveCampaignRequestCampaignEventGoalPerAdSpendTarget(TypedDict):
    kind: Literal["per_ad_spend"]
    '\n    Target kind.\n    '
    value: float
    '\n    Target value.\n    '

class SaveCampaignRequestCampaignGoalDuration(TypedDict):
    interval: int
    '\n    Interval count.\n    '
    unit: Literal["minutes", "hours", "days", "campaign"]
    '\n    Interval unit.\n    '

class SaveCampaignRequestCampaignGoalAttributionWindow(TypedDict):
    post_click: SaveCampaignRequestCampaignGoalDuration
    '\n    Click-through window.\n    '
    post_view: NotRequired[SaveCampaignRequestCampaignGoalDuration]
    '\n    View-through window.\n    '

class SaveCampaignRequestCampaignGoalEventSource(TypedDict):
    event_source_id: str
    '\n    Configured event source.\n    '
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    '\n    Event to count.\n    '
    custom_event_name: NotRequired[str]
    '\n    Required when event_type is custom.\n    '
    value_field: NotRequired[str]
    '\n    custom_data field holding the value.\n    '
    value_factor: NotRequired[float]
    '\n    Multiplier for value_field.\n    '

class SaveCampaignRequestCampaignEventGoal(TypedDict):
    kind: Literal["event"]
    '\n    Goal kind.\n    '
    priority: NotRequired[int]
    '\n    1 = highest; omitted uses array order.\n    '
    event_sources: list[SaveCampaignRequestCampaignGoalEventSource]
    '\n    Up to 10 event sources.\n    '
    target: NotRequired[SaveCampaignRequestCampaignEventGoalCostPerTarget | SaveCampaignRequestCampaignEventGoalPerAdSpendTarget | SaveCampaignRequestCampaignEventGoalMaximizeValueTarget]
    '\n    Omit to maximize conversions.\n    '
    attribution_window: NotRequired[SaveCampaignRequestCampaignGoalAttributionWindow]
    '\n    Omit for the seller default.\n    '

class SaveCampaignRequestCampaignGoalVendor(TypedDict):
    domain: str
    '\n    Vendor\'s brand.json domain.\n    '
    brand_id: NotRequired[str]
    '\n    Brand within the domain.\n    '

class SaveCampaignRequestCampaignMetricGoalCostPerTarget(TypedDict):
    kind: Literal["cost_per"]
    '\n    Target kind.\n    '
    value: float
    '\n    Target value.\n    '

class SaveCampaignRequestCampaignMetricGoalThresholdRateTarget(TypedDict):
    kind: Literal["threshold_rate"]
    '\n    Target kind.\n    '
    value: float
    '\n    Target value.\n    '

class SaveCampaignRequestCampaignMetricGoal(TypedDict):
    kind: Literal["metric"]
    '\n    Goal kind.\n    '
    standard: NotRequired[Literal["mrc", "groupm"]]
    '\n    Viewability standard for this goal.\n    '
    view_duration_seconds: NotRequired[float]
    '\n    Min seconds for completed_views.\n    '
    priority: NotRequired[int]
    '\n    1 = highest; omitted uses array order.\n    '
    metric: Literal["clicks", "views", "completed_views", "viewed_seconds", "viewable_rate", "attention_seconds", "attention_score", "engagements", "follows", "saves", "profile_visits", "reach"]
    '\n    Seller-tracked metric.\n    '
    target: NotRequired[SaveCampaignRequestCampaignMetricGoalCostPerTarget | SaveCampaignRequestCampaignMetricGoalThresholdRateTarget]
    '\n    Omit to maximize the metric.\n    '

class SaveCampaignRequestCampaignTestDesignGeoArmGeoMetrosItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '

SaveCampaignRequestCampaignTestDesignGeoArmGeoMetros: TypeAlias = "list[SaveCampaignRequestCampaignTestDesignGeoArmGeoMetrosItem]"

class SaveCampaignRequestCampaignTestDesignGeoArmGeoPlacesItemWithSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveCampaignRequestCampaignTestDesignGeoArmGeoPlacesItemWithoutSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

SaveCampaignRequestCampaignTestDesignGeoArmGeoPlaces: TypeAlias = "list[SaveCampaignRequestCampaignTestDesignGeoArmGeoPlacesItemWithoutSystem | SaveCampaignRequestCampaignTestDesignGeoArmGeoPlacesItemWithSystem]"

class SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlz(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "zip", "zip_plus_four", "outward", "full", "fsa", "plz", "code_postal", "postcode", "cep", "pin", "custom", "us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreasItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreas: TypeAlias = "list[SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlz | SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreasItemWithSystemValues]"

class SaveCampaignRequestCampaignTestDesignGeoArm(TypedDict):
    geo_countries: NotRequired[list[str]]
    '\n    Country codes.\n    '
    geo_regions: NotRequired[list[str]]
    '\n    Subdivision codes.\n    '
    geo_metros: NotRequired[SaveCampaignRequestCampaignTestDesignGeoArmGeoMetros]
    geo_postal_areas: NotRequired[SaveCampaignRequestCampaignTestDesignGeoArmGeoPostalAreas]
    geo_places: NotRequired[SaveCampaignRequestCampaignTestDesignGeoArmGeoPlaces]

class SaveCampaignRequestCampaignTestDesignOutcome(TypedDict):
    event_source_id: str
    '\n    Configured event source.\n    '
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    '\n    Event to count.\n    '
    custom_event_name: NotRequired[str]
    '\n    Required when event_type is custom.\n    '

class SaveCampaignRequestCampaignTestDesignKindAudienceHoldout(TypedDict):
    kind: Literal["audience_holdout"]
    '\n    Hold an audience out; added to suppressed audiences.\n    '
    outcome: SaveCampaignRequestCampaignTestDesignOutcome
    holdoutAudienceId: str
    '\n    Audience id of the holdout.\n    '

class SaveCampaignRequestCampaignTestDesignKindGeoSplit(TypedDict):
    kind: Literal["geo_split"]
    '\n    Treatment becomes the geo targeting; control is excluded.\n    '
    outcome: SaveCampaignRequestCampaignTestDesignOutcome
    treatment: SaveCampaignRequestCampaignTestDesignGeoArm
    '\n    Areas that get the campaign: one geo field.\n    '
    control: SaveCampaignRequestCampaignTestDesignGeoArm
    '\n    Areas held out: same geo field, disjoint.\n    '

class SaveCampaignRequestCampaignTestDesignKindPrePost(TypedDict):
    kind: Literal["pre_post"]
    '\n    Flight vs an equal baseline before it. Writes nothing.\n    '
    outcome: SaveCampaignRequestCampaignTestDesignOutcome

SaveCampaignRequestCampaignTestDesign: TypeAlias = "SaveCampaignRequestCampaignTestDesignKindPrePost | SaveCampaignRequestCampaignTestDesignKindAudienceHoldout | SaveCampaignRequestCampaignTestDesignKindGeoSplit"

class SaveCampaignRequestCampaignVendorMetricGoal(TypedDict):
    kind: Literal["vendor_metric"]
    '\n    Goal kind.\n    '
    metric_id: str
    '\n    Vendor\'s metric id.\n    '
    priority: NotRequired[int]
    '\n    1 = highest; omitted uses array order.\n    '
    vendor: SaveCampaignRequestCampaignGoalVendor
    '\n    Measurement vendor that counts the metric.\n    '
    target: NotRequired[SaveCampaignRequestCampaignMetricGoalThresholdRateTarget]
    '\n    Minimum rate; omit to maximize. A cost goes in bidding.\n    '

SaveCampaignRequestChannelGroupsItemChannelGroupId: TypeAlias = str

SaveCampaignRequestChannelGroupsItemName: TypeAlias = str

class SaveCampaignInputChannelGroupsItemKindCustom(TypedDict):
    channelGroupId: SaveCampaignRequestChannelGroupsItemChannelGroupId
    name: NotRequired[SaveCampaignRequestChannelGroupsItemName]
    '\n    Buyer-facing label. Presets supply a default when omitted.\n    '
    kind: Literal["custom"]
    '\n    Supply custom AdCP inventory dimensions.\n    '
    inventory: SaveCampaignInputChannelGroupsItemKindCustomInventory
    '\n    Custom AdCP inventory dimensions. Values within a dimension are OR; populated dimensions are AND.\n    '

class SaveCampaignInputChannelGroupsItemKindPreset(TypedDict):
    channelGroupId: SaveCampaignRequestChannelGroupsItemChannelGroupId
    name: NotRequired[SaveCampaignRequestChannelGroupsItemName]
    '\n    Buyer-facing label. Presets supply a default when omitted.\n    '
    kind: Literal["preset"]
    '\n    Use a versioned inventory preset.\n    '
    presetId: Literal["display", "olv", "mobile_web_display", "mobile_web_olv", "ctv"]
    '\n    Versioned channel group preset to expand into AdCP inventory dimensions.\n    '
    presetVersion: NotRequired[int]
    '\n    Expected preset version. Omit to use the current version; a mismatch is rejected.\n    '

class SaveCampaignRequestLabelWriteEntry(TypedDict):
    dimension: str
    '\n    Key of a dimension, such as audience or vertical.\n    '
    values: list[str]
    '\n    Value slugs; [] clears.\n    '

SaveCampaignRequestTargetingOverlayBrowser: TypeAlias = list[Literal["chrome", "safari", "firefox", "edge", "opera", "samsung_internet", "android_webview", "other", "unknown"]]

SaveCampaignRequestTargetingOverlayBrowserExclude: TypeAlias = list[Literal["chrome", "safari", "firefox", "edge", "opera", "samsung_internet", "android_webview", "other", "unknown"]]

SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedBases: TypeAlias = list[Literal["verified", "declared", "inferred"]]

SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods: TypeAlias = list[Literal["facial_age_estimation", "id_document", "digital_id", "credit_card", "world_id"]]

SaveCampaignRequestTargetingOverlayDemographicsAgeIncludeUnknown: TypeAlias = bool

SaveCampaignRequestTargetingOverlayDemographicsAgeMax: TypeAlias = int

class SaveCampaignInputTargetingOverlayDemographicsAgeKindMaximum(TypedDict):
    kind: Literal["maximum"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    max: SaveCampaignRequestTargetingOverlayDemographicsAgeMax
    '\n    Maximum age.\n    '
    include_unknown: SaveCampaignRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

SaveCampaignRequestTargetingOverlayDemographicsAgeMin: TypeAlias = int

class SaveCampaignInputTargetingOverlayDemographicsAgeKindMinimum(TypedDict):
    kind: Literal["minimum"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    min: SaveCampaignRequestTargetingOverlayDemographicsAgeMin
    '\n    Minimum age.\n    '
    include_unknown: SaveCampaignRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

class SaveCampaignInputTargetingOverlayDemographicsAgeKindRange(TypedDict):
    kind: Literal["range"]
    '\n    range=min+max, minimum=min, maximum=max.\n    '
    min: SaveCampaignRequestTargetingOverlayDemographicsAgeMin
    '\n    Minimum age.\n    '
    max: SaveCampaignRequestTargetingOverlayDemographicsAgeMax
    '\n    Maximum age.\n    '
    include_unknown: SaveCampaignRequestTargetingOverlayDemographicsAgeIncludeUnknown
    '\n    Include unknown ages.\n    '
    accepted_bases: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedBases]
    '\n    Accepted age-data bases.\n    '
    accepted_verification_methods: NotRequired[SaveCampaignRequestTargetingOverlayDemographicsAgeAcceptedVerificationMethods]
    '\n    Methods.\n    '

class SaveCampaignInputTargetingOverlayDemographics(TypedDict):
    age: NotRequired[SaveCampaignInputTargetingOverlayDemographicsAgeKindMinimum | SaveCampaignInputTargetingOverlayDemographicsAgeKindMaximum | SaveCampaignInputTargetingOverlayDemographicsAgeKindRange]
    '\n    Age range.\n    '
    gender: NotRequired[SaveCampaignInputTargetingOverlayDemographicsGender]
    '\n    Targeting value.\n    '

SaveCampaignRequestTargetingOverlayDevicePlatform: TypeAlias = list[Literal["ios", "android", "windows", "macos", "linux", "chromeos", "tvos", "tizen", "webos", "fire_os", "roku_os", "unknown"]]

SaveCampaignRequestTargetingOverlayDevicePlatformExclude: TypeAlias = list[Literal["ios", "android", "windows", "macos", "linux", "chromeos", "tvos", "tizen", "webos", "fire_os", "roku_os", "unknown"]]

SaveCampaignRequestTargetingOverlayDeviceType: TypeAlias = list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]

SaveCampaignRequestTargetingOverlayDeviceTypeExclude: TypeAlias = list[Literal["desktop", "mobile", "tablet", "ctv", "dooh", "unknown"]]

class SaveCampaignRequestTargetingOverlayGeoMetrosExcludeItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '

SaveCampaignRequestTargetingOverlayGeoMetrosExclude: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoMetrosExcludeItem]"

class SaveCampaignRequestTargetingOverlayGeoMetrosItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '

SaveCampaignRequestTargetingOverlayGeoMetros: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoMetrosItem]"

class SaveCampaignRequestTargetingOverlayGeoPlacesExcludeItemWithSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveCampaignRequestTargetingOverlayGeoPlacesExcludeItemWithoutSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

SaveCampaignRequestTargetingOverlayGeoPlacesExclude: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoPlacesExcludeItemWithoutSystem | SaveCampaignRequestTargetingOverlayGeoPlacesExcludeItemWithSystem]"

class SaveCampaignRequestTargetingOverlayGeoPlacesItemWithSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

class SaveCampaignRequestTargetingOverlayGeoPlacesItemWithoutSystem(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Code system.\n    '
    system_version: NotRequired[str]
    '\n    Identifier-system version.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Place category.\n    '
    values: list[str]
    '\n    Values in this system.\n    '
    value_labels: NotRequired[dict[str, str]]
    '\n    Labels by value ID.\n    '
    ext: NotRequired[dict[str, JsonValue]]
    '\n    AdCP extension values.\n    '

SaveCampaignRequestTargetingOverlayGeoPlaces: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoPlacesItemWithoutSystem | SaveCampaignRequestTargetingOverlayGeoPlacesItemWithSystem]"

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

SaveCampaignRequestTargetingOverlayGeoPostalAreasExclude: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryUS | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryGB | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryCA | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryDEAndCHAndAT | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryFR | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryAU | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryBR | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryIN | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemCountryZA | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemSystemPostalCodeAndCustom | SaveCampaignRequestTargetingOverlayGeoPostalAreasExcludeItemWithSystemValues]"

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryAU(TypedDict):
    country: Literal["AU"]
    '\n    Country code.\n    '
    system: Literal["postcode"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryBR(TypedDict):
    country: Literal["BR"]
    '\n    Country code.\n    '
    system: Literal["cep"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryCA(TypedDict):
    country: Literal["CA"]
    '\n    Country code.\n    '
    system: Literal["full", "fsa"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT(TypedDict):
    country: Literal["DE", "CH", "AT"]
    '\n    Country code.\n    '
    system: Literal["plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryFR(TypedDict):
    country: Literal["FR"]
    '\n    Country code.\n    '
    system: Literal["code_postal"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryGB(TypedDict):
    country: Literal["GB"]
    '\n    Country code.\n    '
    system: Literal["outward", "full"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryIN(TypedDict):
    country: Literal["IN"]
    '\n    Country code.\n    '
    system: Literal["pin"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryUS(TypedDict):
    country: Literal["US"]
    '\n    Country code.\n    '
    system: Literal["zip", "zip_plus_four"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryZA(TypedDict):
    country: Literal["ZA"]
    '\n    Country code.\n    '
    system: Literal["postal_code"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom(TypedDict):
    country: str
    '\n    Country code.\n    '
    system: Literal["postal_code", "custom"]
    '\n    Code system.\n    '

class SaveCampaignRequestTargetingOverlayGeoPostalAreasItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Code system.\n    '
    values: list[str]
    '\n    Values in this system.\n    '

SaveCampaignRequestTargetingOverlayGeoPostalAreas: TypeAlias = "list[SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryUS | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryGB | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryCA | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryDEAndCHAndAT | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryFR | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryAU | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryBR | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryIN | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemCountryZA | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlzSaveCampaignRequestTargetingOverlayGeoPostalAreasItemSystemPostalCodeAndCustom | SaveCampaignRequestTargetingOverlayGeoPostalAreasItemWithSystemValues]"

class SaveCampaignInputTargetingOverlayValue(TypedDict):
    geo_countries: NotRequired[list[str]]
    '\n    Country codes.\n    '
    geo_countries_exclude: NotRequired[list[str]]
    '\n    Country codes.\n    '
    geo_regions: NotRequired[list[str]]
    '\n    Subdivision codes.\n    '
    geo_regions_exclude: NotRequired[list[str]]
    '\n    Subdivision codes.\n    '
    geo_metros: NotRequired[SaveCampaignRequestTargetingOverlayGeoMetros]
    geo_metros_exclude: NotRequired[SaveCampaignRequestTargetingOverlayGeoMetrosExclude]
    geo_postal_areas: NotRequired[SaveCampaignRequestTargetingOverlayGeoPostalAreas]
    geo_postal_areas_exclude: NotRequired[SaveCampaignRequestTargetingOverlayGeoPostalAreasExclude]
    geo_places: NotRequired[SaveCampaignRequestTargetingOverlayGeoPlaces]
    geo_places_exclude: NotRequired[SaveCampaignRequestTargetingOverlayGeoPlacesExclude]
    geo_proximity: NotRequired[list[SaveCampaignInputTargetingOverlayGeoProximityItem]]
    '\n    Location and radius groups.\n    '
    language: NotRequired[list[str]]
    '\n    Language codes to include.\n    '
    device_type: NotRequired[SaveCampaignRequestTargetingOverlayDeviceType]
    device_type_exclude: NotRequired[SaveCampaignRequestTargetingOverlayDeviceTypeExclude]
    device_platform: NotRequired[SaveCampaignRequestTargetingOverlayDevicePlatform]
    device_platform_exclude: NotRequired[SaveCampaignRequestTargetingOverlayDevicePlatformExclude]
    browser: NotRequired[SaveCampaignRequestTargetingOverlayBrowser]
    browser_exclude: NotRequired[SaveCampaignRequestTargetingOverlayBrowserExclude]
    demographics: NotRequired[SaveCampaignInputTargetingOverlayDemographics]
    '\n    Demographic criteria.\n    '
    daypart_targets: NotRequired[list[SaveCampaignInputTargetingOverlayDaypartTargetsItem]]
    '\n    Delivery windows.\n    '
    age_restriction: NotRequired[SaveCampaignInputTargetingOverlayAgeRestriction]
    '\n    Minimum audience age.\n    '
    geo_value_labels: NotRequired[dict[str, str]]
    '\n    Names by code; ignored on save.\n    '

SaveCampaignRequestTrackingOverridesItemTrackerId: TypeAlias = str

class SaveCampaignInputTrackingOverridesItem(TypedDict):
    trackerId: SaveCampaignRequestTrackingOverridesItemTrackerId
    '\n    Stable ID of an inherited advertiser tracker.\n    '
    enabled: bool
    '\n    Desired enabled state for the inherited tracker.\n    '

SaveCampaignRequestTrackingTrackersItemTrackerId: TypeAlias = str

class SaveCampaignInputTrackingTrackersItem(TypedDict):
    trackerId: NotRequired[SaveCampaignRequestTrackingTrackersItemTrackerId]
    '\n    Stable tracker ID returned by a prior read. Omit when creating.\n    '
    name: str
    '\n    Human-readable tracker name.\n    '
    vendorName: NotRequired[str]
    '\n    Measurement or tracking vendor name.\n    '
    url: NotRequired[str]
    '\n    Raw vendor URL. Required on create; omit with trackerId on update to keep the stored URL.\n    '
    trackerType: Literal["impression", "click", "custom"]
    '\n    Event that causes this tracker to fire.\n    '
    customEventName: NotRequired[str]
    '\n    Required when trackerType is custom.\n    '
    enabled: NotRequired[bool]
    '\n    Whether this tracker is enabled at its owning scope.\n    '
    gvlVendorId: NotRequired[int]
    '\n    IAB GVL vendor ID for TCF consent macro scoping (e.g. 550 for HappyDemics).\n    '
    sourceDialect: NotRequired[Literal["adcp", "happydemics", "gam", "vast", "custom"]]
    '\n    Declare only when trusted context identifies the dialect; otherwise omit for exact-origin detection.\n    '

class SaveCampaignInputTracking(TypedDict):
    expectedRevision: NotRequired[int]
    '\n    Last-read campaignRevision. Rejects concurrent tracking updates.\n    '
    trackers: NotRequired[list[SaveCampaignInputTrackingTrackersItem]]
    '\n    Complete desired campaign-local tracker list.\n    '
    overrides: NotRequired[list[SaveCampaignInputTrackingOverridesItem]]
    '\n    Enable or disable inherited advertiser trackers by stable tracker ID.\n    '
    macroAdditions: NotRequired[list[SaveCampaignInputTrackingMacroAdditionsItem]]
    '\n    Campaign URL parameters. Same keys override advertiser values; null suppresses inheritance.\n    '
    autoUtm: NotRequired[bool]
    '\n    Whether Apostra adds its own UTM tags (utm_source, utm_medium, utm_campaign, utm_content) to this campaign\'s click URLs. Default true. false turns all four off and leaves the parameters you set alone.\n    '

class SaveCampaignInput(TypedDict):
    sponsoredBuyerCustomerId: NotRequired[str]
    '\n    Server-issued self-serve buyer child scope from the Campaigns Page launch.\n    '
    campaignId: NotRequired[str]
    '\n    ID of the campaign to update. Omit to create a new one.\n    '
    advertiserId: NotRequired[str]
    '\n    Campaign advertiser. Required for create unless the Campaigns Page workspace selects one.\n    '
    name: NotRequired[str]
    '\n    Campaign name.\n    '
    expectedRevision: NotRequired[int]
    '\n    Revision from last get. Required to cancel; re-read and retry after a conflict.\n    '
    brief: NotRequired[str | None]
    '\n    Campaign brief: goal, audience, and promoted item. Null clears it; omit to leave it unchanged.\n    '
    briefConfirmed: NotRequired[bool]
    '\n    Send with brief, true once the buyer has seen that exact text and agreed to it.\n    '
    flight: NotRequired[SaveCampaignInputFlightValue | None]
    '\n    Flight window. Null clears it; omit to leave it unchanged.\n    '
    budget: NotRequired[SaveCampaignInputBudget]
    '\n    Campaign budget.\n    '
    operatorFees: NotRequired[list[SaveCampaignInputOperatorFeesItem]]
    '\n    Operator\'s fee on the campaign, AdCP adjustment fields: [{name: \'operator_fee\', rate: 0.02}] is 2% of gross budget, up to 0.49. [] clears. Only the operator organisation, when enabled; needs a budget. New media buys lock it.\n    '
    frequencyCap: NotRequired[SaveCampaignInputFrequencyCapValue | None]
    '\n    Per-seller AdCP 3.2 MediaBuy cap. Put a cap the buyer\'s brief asks for here. Null clears it: tell the buyer first. Draft only. Other levels are unavailable.\n    '
    confirmLaunch: NotRequired[bool]
    '\n    Use with desiredPhase: active. Omit = preview what will launch. true = execute.\n    '
    sellerAccountIds: NotRequired[list[int]]
    '\n    Seller Account ids, not seller object ids or platform IDs, which are different numbers. Unknown or inaccessible sellers are rejected and never omitted.\n    '
    creativeIds: NotRequired[list[str]]
    '\n    All creatives on this campaign; replaces membership, a missing id detaches. Omit to keep.\n    '
    autonomy: NotRequired[SaveCampaignInputAutonomy]
    '\n    Autonomy settings, persisted per campaign. Set one or both dimensions; omitted are unchanged.\n    '
    desiredPhase: NotRequired[Literal["active", "canceled"]]
    '\n    active: launch (with isPaused: true, paused). canceled: irreversible; cancels campaign and every live media buy. Guaranteed committed buys need operator approval and keep delivering until approved. To stop one buy, use save_media_buy with isCanceled: true; pause it with isPaused: true.\n    '
    isPaused: NotRequired[bool]
    '\n    true to pause; false to reactivate (active campaigns). With desiredPhase: active, true launches paused.\n    '
    isArchived: NotRequired[bool]
    '\n    true archives; false restores an archived campaign with its preserved phase (send alone).\n    '
    optimizationGoals: NotRequired[list[SaveCampaignRequestCampaignEventGoal | SaveCampaignRequestCampaignMetricGoal | SaveCampaignRequestCampaignVendorMetricGoal] | None]
    '\n    Only when the buyer states a goal. Never infer from name or brief. Cost or return targets go in bidding. null clears.\n    '
    bidding: NotRequired[SaveCampaignInputBiddingKindCostPer | SaveCampaignInputBiddingKindRoas | None]
    '\n    AdCP bidding for the primary goal: one of cost_per or roas. null clears.\n    '
    catalogId: NotRequired[str | None]
    '\n    Advertiser catalog to bind to this campaign. Null clears the binding; omit to leave it unchanged.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Required. Dedupes creates only; updates rely on expectedRevision.\n    '
    tracking: NotRequired[SaveCampaignInputTracking]
    '\n    Campaign trackers, advertiser overrides, and creative URL parameters.\n    '
    targetingOverlay: NotRequired[SaveCampaignInputTargetingOverlayValue | None]
    '\n    AdCP campaign targeting overlay.\n    '
    channelGroups: NotRequired[list[SaveCampaignInputChannelGroupsItemKindPreset | SaveCampaignInputChannelGroupsItemKindCustom] | None]
    '\n    Inventory execution groups. Use a preset or custom AdCP dimensions; null removes all groups.\n    '
    audienceConfig: NotRequired[SaveCampaignInputAudienceConfig]
    '\n    Audiences. deleteMissing: true replaces each list. A seller must take mapped audiences to launch.\n    '
    testDesign: NotRequired[Union[SaveCampaignRequestCampaignTestDesign, None]]
    '\n    Test design; null clears. Needs preview then confirmationToken; locked once a buy leaves draft.\n    '
    preview: NotRequired[bool]
    '\n    With testDesign: show the exact change; saves nothing. Returns confirmationToken.\n    '
    confirmationToken: NotRequired[str]
    '\n    With testDesign: token from preview, sent after the human confirms.\n    '
    labels: NotRequired[list[SaveCampaignRequestLabelWriteEntry]]
    '\n    Replace labels per dimension; empty values clears.\n    '
    campaignPropertyListId: NotRequired[str | None]
    '\n    Campaign\'s own advertiser-owned include list; narrows the advertiser\'s. Null clears only this.\n    '
    campaignPropertyListExcludeId: NotRequired[str | None]
    '\n    Campaign\'s own advertiser-owned exclude list; adds to the advertiser\'s. Null clears only this.\n    '
    propertyListId: NotRequired[str | None]
    '\n    Deprecated; use campaignPropertyListId. Null is refused.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveCampaignResultActionApprovalRequiredApproversItem(TypedDict):
    name: str | None
    email: str | None

class SaveCampaignResultActionArchived(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["archived"]
    campaignId: str

class SaveCampaignResultActionCreatedNextStepStatusNeedsInputNeedsItem(TypedDict):
    what: Literal["market", "seller_choice"]
    tool: Literal["save_campaign", "request_proposals"]

class SaveCampaignResultActionCreatedNextStepStatusNeedsInput(TypedDict):
    status: Literal["needs_input"]
    needs: list[SaveCampaignResultActionCreatedNextStepStatusNeedsInputNeedsItem]
    leadsTo: Literal["request_proposals", "save_buyer_rfp"]

class SaveCampaignResultActionCreatedNextStepStatusReadyToolSaveBuyerRfp(TypedDict):
    status: Literal["ready"]
    tool: Literal["save_buyer_rfp"]

class SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevisionArguments(TypedDict):
    campaignId: str
    expectedCampaignRevision: float

class SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevision(TypedDict):
    status: Literal["ready"]
    tool: Literal["request_proposals"]
    arguments: SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevisionArguments

SaveCampaignResultActionCreatedNextStepStatusReady: TypeAlias = SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevision

SaveCampaignResultActionCreatedNextStepStatusReadyArguments: TypeAlias = SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevisionArguments

class SaveCampaignResultActionCreatedNextStepStatusWholesaleCatalogue(TypedDict):
    status: Literal["wholesale_catalogue"]
    tool: Literal["search"]
    leadsTo: Literal["save_media_buy"]

class SaveCampaignResultActionCreatedReadbackRequired(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["created_readback_required"]
    campaignId: str
    partialWrite: NotRequired[Literal[True]]
    priorSteps: NotRequired[list[str]]

class SaveCampaignResultActionPauseRequestedMediaBuysItemOutcomePauseRequested(TypedDict):
    mediaBuyId: str
    outcome: Literal["pause_requested"]
    pauseRequestedAt: NotRequired[str]
    byHand: NotRequired[Literal[True]]

class SaveCampaignResultActionPauseRequestedMediaBuysItemOutcomePaused(TypedDict):
    mediaBuyId: str
    outcome: Literal["paused"]

class SaveCampaignResultActionPauseRequestedPendingChange(TypedDict):
    status: Literal["PAUSED"]
    pendingAt: Literal["salesagent"]
    pauseRequestedAt: NotRequired[str]

class SaveCampaignResultActionPendingApproval(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["pending_approval"]
    campaignId: str
    proposalCount: int
    skippedTransitions: NotRequired[list[str]]

class SaveCampaignResultActionPendingConfirmationCampaign(TypedDict):
    campaignId: str
    name: str
    phase: str
    revision: float

class SaveCampaignResultActionPendingConfirmationLaunchBlockersItem(TypedDict):
    code: str
    message: str

class SaveCampaignResultActionPendingConfirmationLaunchMediaBuysItemSellerName(TypedDict):
    untrusted: Literal[True]
    source: Literal["seller"]
    text: str

class SaveCampaignResultActionPendingConfirmationNextStepArguments(TypedDict):
    campaignId: str
    desiredPhase: Literal["active"]
    isPaused: NotRequired[Literal[True]]
    confirmLaunch: Literal[True]
    expectedRevision: float
    idempotencyKey: str

class SaveCampaignResultActionPendingConfirmationNextStep(TypedDict):
    tool: Literal["save_campaign"]
    arguments: SaveCampaignResultActionPendingConfirmationNextStepArguments
    message: NotRequired[str]

class SaveCampaignResultActionRestoredReadbackRequired(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["restored_readback_required"]
    campaignId: str
    partialWrite: NotRequired[Literal[True]]
    priorSteps: NotRequired[list[str]]

class SaveCampaignResultActionResumeRequestedMediaBuysItemOutcomeResumeRequested(TypedDict):
    mediaBuyId: str
    outcome: Literal["resume_requested"]
    byHand: NotRequired[Literal[True]]

class SaveCampaignResultActionResumeRequestedMediaBuysItemOutcomeResumed(TypedDict):
    mediaBuyId: str
    outcome: Literal["resumed"]

class SaveCampaignResultActionResumeRequestedPendingChange(TypedDict):
    status: Literal["ACTIVE"]
    pendingAt: Literal["salesagent"]

class SaveCampaignResultActionTestDesignPreviewChangesSuppressAudienceIds(TypedDict):
    before: list[str]
    after: list[str]

class SaveCampaignResultActionTestDesignPreviewChangesTargetingOverlay(TypedDict):
    before: dict[str, JsonValue]
    after: dict[str, JsonValue]

class SaveCampaignResultActionTestDesignPreviewChanges(TypedDict):
    targetingOverlay: SaveCampaignResultActionTestDesignPreviewChangesTargetingOverlay
    suppressAudienceIds: NotRequired[SaveCampaignResultActionTestDesignPreviewChangesSuppressAudienceIds]

class SaveCampaignResultActionTestDesignPreviewSellersLeftOutItemSellerNameValue(TypedDict):
    untrusted: Literal[True]
    source: Literal["seller"]
    text: str

class SaveCampaignResultActionTestDesignPreviewSellersLeftOutItem(TypedDict):
    sellerAccountId: int
    sellerName: SaveCampaignResultActionTestDesignPreviewSellersLeftOutItemSellerNameValue | None
    needs: list[str]
    reason: str

class SaveCampaignResultActionTestDesignPreview(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["test_design_preview"]
    campaignId: str
    revision: int
    testDesign: JsonValue | None
    replaces: JsonValue | None
    changes: SaveCampaignResultActionTestDesignPreviewChanges
    proposalsPredateDesign: int
    sellersLeftOut: list[SaveCampaignResultActionTestDesignPreviewSellersLeftOutItem]
    sellersOmitted: int
    confirmationToken: str
    requiresConfirmation: Literal[True]
    docs: str

class SaveCampaignSuccessAgentApproval(TypedDict):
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

class SaveCampaignResultActionApprovalRequired(TypedDict):
    action: Literal["approval_required"]
    message: str
    approval: SaveCampaignSuccessAgentApproval
    approvers: NotRequired[list[SaveCampaignResultActionApprovalRequiredApproversItem]]
    '\n    The account\'s direct administrators who can approve, when the caller cannot (Apostra staff, or an agent or service token acting with no person present). email is null when no person is behind the call. Absent when the caller can approve; never empty.\n    '
    serverTime: NotRequired[str]

class SaveCampaignSuccessCampaignLaunchClickMacroLoss(TypedDict):
    creativeId: str
    macro: str
    '\n    The macro name, without braces.\n    '
    paramKey: NotRequired[str]
    '\n    The click parameter the macro is in; absent when it is in the landing page URL.\n    '
    source: Literal["landing_page", "creative", "campaign", "advertiser"]
    '\n    Where to edit it.\n    '
    reason: Literal["not_fillable", "seller_does_not_fill"]
    '\n    not_fillable: nothing fills this macro. seller_does_not_fill: this buy\'s seller does not fill it.\n    '

class SaveCampaignSuccessCampaignTestDesignAppliedGeoExclude(TypedDict):
    field: Literal["geo_countries_exclude", "geo_regions_exclude", "geo_metros_exclude", "geo_postal_areas_exclude", "geo_places_exclude"]
    added: list[JsonValue]
    present: list[JsonValue]

class SaveCampaignSuccessCampaignTestDesignAppliedHoldout(TypedDict):
    audienceId: str
    addedByDesign: bool

class SaveCampaignSuccessCampaignTestDesignApplied(TypedDict):
    geoExclude: NotRequired[SaveCampaignSuccessCampaignTestDesignAppliedGeoExclude]
    replacedGeo: NotRequired[dict[str, list[JsonValue]]]
    otherGeoExclude: NotRequired[dict[str, list[JsonValue]]]
    holdout: NotRequired[SaveCampaignSuccessCampaignTestDesignAppliedHoldout]

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoMetrosItemValueLabels(TypedDict):
    pass

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoMetrosItem(TypedDict):
    system: Literal["nielsen_dma", "uk_itl1", "uk_itl2", "eurostat_nuts2", "custom"]
    '\n    Metro area classification system (e.g., \'nielsen_dma\', \'uk_itl2\')\n    '
    values: list[str]
    '\n    Metro codes within the system (e.g., [\'501\', \'602\'] for Nielsen DMAs)\n    '
    value_labels: NotRequired[SaveCampaignSuccessCampaignTestDesignGeoArmGeoMetrosItemValueLabels]
    '\n    Optional human-readable diagnostic labels keyed by codes present in values (e.g., { "501": "New York" }). Extra keys are a conformance error. Labels are non-authoritative and MUST NOT be used to resolve or apply targeting.\n    '

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemExt(TypedDict):
    pass

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemValueLabels(TypedDict):
    pass

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemWithSystem(TypedDict):
    country: str
    '\n    ISO 3166-1 alpha-2 country code containing the place.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"]
    system_version: NotRequired[str]
    '\n    Optional exact catalog version from the seller\'s declared supported_versions. When omitted, the seller applies catalog.current_version and MUST echo that version on persisted package state.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Canonical place classification. Registered tokens have protocol-defined meanings. Catalog-specific classifications without a registered mapping MUST use an absolute HTTPS URI controlled by the vocabulary owner; consumers compare URI types as exact opaque strings.\n    '
    values: list[str]
    '\n    Stable place identifiers in the declared system. Display names are not valid targeting values.\n    '
    value_labels: NotRequired[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemValueLabels]
    '\n    Optional human-readable diagnostic labels keyed by identifiers present in values. Extra keys are a conformance error. Labels are non-authoritative and MUST NOT be used to resolve or apply targeting.\n    '
    ext: NotRequired[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemExt]
    '\n    Extension object for optional parameters under an owner-controlled namespace (e.g., ext.gam, ext.roku). The reserved ext.adcp namespace is maintained by the AdCP Working Group and is limited to its documented bindings. Used for custom capabilities, partner-specific configuration, and features being proposed for standardization. Namespace support does not imply support for undocumented future bindings.\n    '

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemWithoutSystem(TypedDict):
    country: str
    '\n    ISO 3166-1 alpha-2 country code containing the place.\n    '
    system: Literal["geonames", "google_ads", "microsoft_ads"] | str
    '\n    Collision-safe identifier namespace for geographic places. Registered tokens have protocol-defined semantics. Unregistered systems MUST use an absolute HTTPS URI controlled by the catalog owner; consumers compare URI systems as exact opaque strings.\n    '
    system_version: NotRequired[str]
    '\n    Optional exact catalog version from the seller\'s declared supported_versions. When omitted, the seller applies catalog.current_version and MUST echo that version on persisted package state.\n    '
    place_type: Literal["airport", "borough", "city", "city_region", "commune", "county", "district", "municipality", "neighborhood", "post_town", "prefecture", "province", "quarter", "state", "territory", "ward"] | str
    '\n    Canonical place classification. Registered tokens have protocol-defined meanings. Catalog-specific classifications without a registered mapping MUST use an absolute HTTPS URI controlled by the vocabulary owner; consumers compare URI types as exact opaque strings.\n    '
    values: list[str]
    '\n    Stable place identifiers in the declared system. Display names are not valid targeting values.\n    '
    value_labels: NotRequired[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemValueLabels]
    '\n    Optional human-readable diagnostic labels keyed by identifiers present in values. Extra keys are a conformance error. Labels are non-authoritative and MUST NOT be used to resolve or apply targeting.\n    '
    ext: NotRequired[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemExt]
    '\n    Extension object for optional parameters under an owner-controlled namespace (e.g., ext.gam, ext.roku). The reserved ext.adcp namespace is maintained by the AdCP Working Group and is limited to its documented bindings. Used for custom capabilities, partner-specific configuration, and features being proposed for standardization. Namespace support does not imply support for undocumented future bindings.\n    '

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlz(TypedDict):
    country: str
    '\n    ISO 3166-1 alpha-2 country code.\n    '
    system: Literal["postal_code", "zip", "zip_plus_four", "outward", "full", "fsa", "plz", "code_postal", "postcode", "cep", "pin", "custom", "us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Country-local postal code system.\n    '
    values: list[str]
    '\n    Postal codes within the country and system.\n    '

class SaveCampaignSuccessCampaignTestDesignGeoArmGeoPostalAreasItemWithSystemValues(TypedDict):
    system: Literal["us_zip", "us_zip_plus_four", "gb_outward", "gb_full", "ca_fsa", "ca_full", "de_plz", "fr_code_postal", "au_postcode", "ch_plz", "at_plz"]
    '\n    Deprecated country-fused postal code system (e.g., \'us_zip\', \'gb_outward\'). Prefer country + postal-system.\n    '
    values: list[str]
    '\n    Postal codes within the legacy system.\n    '

class SaveCampaignSuccessCampaignTestDesignGeoArm(TypedDict):
    geo_countries: NotRequired[list[str]]
    '\n    Restrict delivery to specific countries. ISO 3166-1 alpha-2 codes (e.g., \'US\', \'GB\', \'DE\').\n    '
    geo_regions: NotRequired[list[str]]
    '\n    Restrict delivery to exact canonical ISO 3166-2 subdivisions (states, provinces, regions, departments, or other subdivision categories). Unknown identifiers are invalid. At create or update, sellers MUST reject unsupported identifiers and MUST NOT silently widen, drop, or partially apply the list. During get_products, a seller may instead return a sparse, buyer-reviewable targeting_resolution modification for a valid but unsupported requested outcome. Exact internal translation preserves accepted identifiers in package readback.\n    '
    geo_metros: NotRequired[list[SaveCampaignSuccessCampaignTestDesignGeoArmGeoMetrosItem]]
    '\n    Restrict delivery to specific metro areas. Each entry specifies the classification system and target values. Seller must declare supported systems in get_adcp_capabilities.\n    '
    geo_postal_areas: NotRequired[list[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPostalAreasItemSystemPostalCodeAndZipAndZipPlusFourAndOutwardAndFullAndFsaAndPlzAndCodePostalAndPostcodeAndCepAndPinAndCustomAndUsZipAndUsZipPlusFourAndGbOutwardAndGbFullAndCaFsaAndCaFullAndDePlzAndFrCodePostalAndAuPostcodeAndChPlzAndAtPlz | SaveCampaignSuccessCampaignTestDesignGeoArmGeoPostalAreasItemWithSystemValues]]
    '\n    Restrict delivery to specific postal areas. Prefer the native country + postal system form. The deprecated legacy country-fused postal-system tokens remain accepted for compatibility. Seller must declare supported systems in get_adcp_capabilities.\n    '
    geo_places: NotRequired[list[SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemWithoutSystem | SaveCampaignSuccessCampaignTestDesignGeoArmGeoPlacesItemWithSystem]]
    '\n    Restrict delivery to catalog-backed named places. Values MUST be stable identifiers in the declared system, not display names. Sellers must declare supported systems, countries, and place types in get_adcp_capabilities and reject unsupported entries rather than silently dropping them.\n    '

class SaveCampaignSuccessCampaignTestDesignOutcome(TypedDict):
    event_source_id: str
    '\n    Configured event source.\n    '
    event_type: Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]
    '\n    Event to count.\n    '
    custom_event_name: NotRequired[str]
    '\n    Required when event_type is custom.\n    '

class SaveCampaignSuccessCampaignTestDesignReadKindAudienceHoldout(TypedDict):
    kind: Literal["audience_holdout"]
    '\n    Hold an audience out; added to suppressed audiences.\n    '
    outcome: SaveCampaignSuccessCampaignTestDesignOutcome
    holdoutAudienceId: str
    '\n    Audience id of the holdout.\n    '
    applied: SaveCampaignSuccessCampaignTestDesignApplied

class SaveCampaignSuccessCampaignTestDesignReadKindGeoSplit(TypedDict):
    kind: Literal["geo_split"]
    '\n    Treatment becomes the geo targeting; control is excluded.\n    '
    outcome: SaveCampaignSuccessCampaignTestDesignOutcome
    treatment: SaveCampaignSuccessCampaignTestDesignGeoArm
    '\n    Areas that get the campaign: one geo field.\n    '
    control: SaveCampaignSuccessCampaignTestDesignGeoArm
    '\n    Areas held out: same geo field, disjoint.\n    '
    applied: SaveCampaignSuccessCampaignTestDesignApplied

class SaveCampaignSuccessCampaignTestDesignReadKindPrePost(TypedDict):
    kind: Literal["pre_post"]
    '\n    Flight vs an equal baseline before it. Writes nothing.\n    '
    outcome: SaveCampaignSuccessCampaignTestDesignOutcome
    applied: SaveCampaignSuccessCampaignTestDesignApplied

SaveCampaignSuccessCampaignTestDesignRead: TypeAlias = "SaveCampaignSuccessCampaignTestDesignReadKindPrePost | SaveCampaignSuccessCampaignTestDesignReadKindAudienceHoldout | SaveCampaignSuccessCampaignTestDesignReadKindGeoSplit"

class SaveCampaignSuccessCampaign(TypedDict):
    campaignId: str
    advertiserId: str | None
    name: str
    phase: Literal["draft", "active", "ending", "completed", "canceled"]
    revision: int
    updatedAt: str
    targetingOverlay: NotRequired[dict[str, JsonValue]]
    '\n    AdCP TargetingOverlay (campaign subset); same shape as the save_campaign targetingOverlay input.\n    '
    testDesign: NotRequired[SaveCampaignSuccessCampaignTestDesignRead]

class SaveCampaignSuccessCreativeResync(TypedDict):
    creativeCount: int
    sellerCount: int

SaveCampaignSuccessDeprecationNotice: TypeAlias = str

SaveCampaignSuccessDroppedOptimizationGoalCode: TypeAlias = Literal["goal_kind_not_declared", "metric_not_declared", "target_kind_not_declared", "reach_unit_not_declared", "view_duration_not_declared", "viewability_standard_not_declared", "vendor_metric_not_declared", "over_max_optimization_goals"]

class SaveCampaignSuccessExecutionErrorsItem(TypedDict):
    mediaBuyId: str
    salesAgentId: str
    code: NotRequired[str]
    recovery: NotRequired[Literal["transient", "correctable", "terminal"]]
    safeMessage: NotRequired[str]
    sellerExplanation: NotRequired[str]

SaveCampaignSuccessExecutionWarningsItemDroppedItemAppliedPacing: TypeAlias = Literal["even", "asap", "front_loaded"]

SaveCampaignSuccessExecutionWarningsItemDroppedItemRequestedPacing: TypeAlias = Literal["even", "asap", "front_loaded"]

class SaveCampaignSuccessExecutionWarningsItemTypeCreativesDroppedDroppedItem(TypedDict):
    creativeId: str
    formatId: str
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypeCreativesDropped(TypedDict):
    type: Literal["creatives_dropped"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypeCreativesDroppedDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNarrowedDroppedItem(TypedDict):
    productId: str
    buyerRef: str
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNarrowed(TypedDict):
    type: Literal["demographics_narrowed"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNarrowedDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNotAppliedDroppedItem(TypedDict):
    productId: str
    buyerRef: str
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNotApplied(TypedDict):
    type: Literal["demographics_not_applied"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNotAppliedDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypeFrequencyCapNotApplied(TypedDict):
    type: Literal["frequency_cap_not_applied"]
    mediaBuyId: str
    messages: list[str]

class SaveCampaignSuccessExecutionWarningsItemTypeOptimizationGoalsDroppedDroppedItem(TypedDict):
    productId: str
    buyerRef: str
    goal: dict[str, JsonValue]
    code: SaveCampaignSuccessDroppedOptimizationGoalCode
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypeOptimizationGoalsDropped(TypedDict):
    type: Literal["optimization_goals_dropped"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypeOptimizationGoalsDroppedDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypePacingNotAppliedDroppedItem(TypedDict):
    productId: str
    buyerRef: str
    requestedPacing: SaveCampaignSuccessExecutionWarningsItemDroppedItemRequestedPacing
    appliedPacing: SaveCampaignSuccessExecutionWarningsItemDroppedItemAppliedPacing
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypePacingNotApplied(TypedDict):
    type: Literal["pacing_not_applied"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypePacingNotAppliedDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypePackagesUndeliverableDroppedItem(TypedDict):
    productId: str
    buyerRef: str
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypePackagesUndeliverable(TypedDict):
    type: Literal["packages_undeliverable"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypePackagesUndeliverableDroppedItem]

class SaveCampaignSuccessExecutionWarningsItemTypeStaleDraft(TypedDict):
    type: Literal["stale_draft"]
    mediaBuyIds: list[str]
    hint: str

class SaveCampaignSuccessExecutionWarningsItemTypeTrackersNotSentDroppedItem(TypedDict):
    trackerId: str
    trackerName: str
    reason: str

class SaveCampaignSuccessExecutionWarningsItemTypeTrackersNotSent(TypedDict):
    type: Literal["trackers_not_sent"]
    mediaBuyId: str
    dropped: list[SaveCampaignSuccessExecutionWarningsItemTypeTrackersNotSentDroppedItem]

class SaveCampaignSuccessExecution(TypedDict):
    mediaBuysExecuted: float
    mediaBuysAttempted: float
    mediaBuysSucceeded: float
    mediaBuysFailed: float
    noOp: bool
    errors: NotRequired[list[SaveCampaignSuccessExecutionErrorsItem]]
    warnings: NotRequired[list[SaveCampaignSuccessExecutionWarningsItemTypeCreativesDropped | SaveCampaignSuccessExecutionWarningsItemTypeOptimizationGoalsDropped | SaveCampaignSuccessExecutionWarningsItemTypePacingNotApplied | SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNotApplied | SaveCampaignSuccessExecutionWarningsItemTypeStaleDraft | SaveCampaignSuccessExecutionWarningsItemTypeDemographicsNarrowed | SaveCampaignSuccessExecutionWarningsItemTypePackagesUndeliverable | SaveCampaignSuccessExecutionWarningsItemTypeTrackersNotSent | SaveCampaignSuccessExecutionWarningsItemTypeFrequencyCapNotApplied]]

class SaveCampaignSuccessIuCostByActivityItem(TypedDict):
    activityCode: str
    displayName: str
    ius: float

class SaveCampaignSuccessIuCost(TypedDict):
    totalIus: float
    '\n    IUs this call starts in the current billing period, priced from the accepted Rate Card. It covers what the call starts, not later activity or later periods.\n    '
    byActivity: list[SaveCampaignSuccessIuCostByActivityItem]

class SaveCampaignSuccessLaunchBudgetsByCurrencyItem(TypedDict):
    total: float
    currency: str

class SaveCampaignSuccessLaunchCombinedBudget(TypedDict):
    total: float
    currency: str

class SaveCampaignSuccessLaunchMediaBuysItemBudget(TypedDict):
    total: float
    currency: str

class SaveCampaignResultActionPendingConfirmationLaunchMediaBuysItem(TypedDict):
    mediaBuyId: str
    name: str
    phase: Literal["draft", "pendingApproval", "active"]
    willStart: NotRequired[bool]
    budget: NotRequired[SaveCampaignSuccessLaunchMediaBuysItemBudget]
    sellerName: NotRequired[SaveCampaignResultActionPendingConfirmationLaunchMediaBuysItemSellerName]
    clickMacroLosses: NotRequired[list[SaveCampaignSuccessCampaignLaunchClickMacroLoss]]
    '\n    Click-URL macros that will not reach you filled. Launching is not blocked.\n    '
    clickMacroLossesTotal: NotRequired[int]
    clickMacroLossesTruncated: NotRequired[Literal[True]]
    clickMacroCheckUnavailableReason: NotRequired[Literal["seller_support_unknown", "check_failed"]]
    '\n    seller_support_unknown: the seller\'s declaration could not be read, so kept macros may not be filled. check_failed: nothing was checked.\n    '

class SaveCampaignResultActionPendingConfirmationLaunch(TypedDict):
    mediaBuyCount: int
    mediaBuys: list[SaveCampaignResultActionPendingConfirmationLaunchMediaBuysItem]
    mediaBuysTruncated: NotRequired[Literal[True]]
    combinedBudget: SaveCampaignSuccessLaunchCombinedBudget | None
    budgetsByCurrency: NotRequired[list[SaveCampaignSuccessLaunchBudgetsByCurrencyItem]]
    iuCost: NotRequired[SaveCampaignSuccessIuCost]
    '\n    IUs this launch starts in the current billing period, priced from the accepted Rate Card. totalIus 0 with no rows for a sandbox advertiser or a launch that starts nothing billable. Absent when the price could not be read.\n    '
    blockers: NotRequired[list[SaveCampaignResultActionPendingConfirmationLaunchBlockersItem]]

class SaveCampaignResultActionPendingConfirmation(TypedDict):
    serverTime: NotRequired[str]
    action: Literal["pending_confirmation"]
    campaign: SaveCampaignResultActionPendingConfirmationCampaign
    launch: SaveCampaignResultActionPendingConfirmationLaunch
    nextStep: SaveCampaignResultActionPendingConfirmationNextStep

SaveCampaignSuccessMediaBuysItemMediaBuyId: TypeAlias = str

class SaveCampaignSuccessMediaBuysItemOutcomeArchived(TypedDict):
    mediaBuyId: SaveCampaignSuccessMediaBuysItemMediaBuyId
    outcome: Literal["archived"]

class SaveCampaignSuccessMediaBuysItemOutcomeCancelPending(TypedDict):
    mediaBuyId: str
    outcome: Literal["cancel_pending"]

class SaveCampaignSuccessMediaBuysItemOutcomeCanceled(TypedDict):
    mediaBuyId: str
    outcome: Literal["canceled"]

class SaveCampaignSuccessMediaBuysItemOutcomeCompleted(TypedDict):
    mediaBuyId: SaveCampaignSuccessMediaBuysItemMediaBuyId
    outcome: Literal["completed"]

class SaveCampaignSuccessMediaBuysItemOutcomeFailed(TypedDict):
    mediaBuyId: SaveCampaignSuccessMediaBuysItemMediaBuyId
    outcome: Literal["failed"]

class SaveCampaignSuccessMediaBuysItemOutcomeRejected(TypedDict):
    mediaBuyId: SaveCampaignSuccessMediaBuysItemMediaBuyId
    outcome: Literal["rejected"]

class SaveCampaignSuccessMembership(TypedDict):
    creativeIds: list[str]
    attached: list[str]
    detached: list[str]

SaveCampaignSuccessPartialWrite: TypeAlias = bool

SaveCampaignSuccessPriorSteps: TypeAlias = list[str]

class SaveCampaignSuccessPropertyListPushPending(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '

class SaveCampaignSuccessSellerAdcpErrorSummary(TypedDict):
    code: NotRequired[str]
    recovery: NotRequired[Literal["transient", "correctable", "terminal"]]

class SaveCampaignSuccessMediaBuysItemOutcomeCancelFailed(TypedDict):
    mediaBuyId: str
    outcome: Literal["cancel_failed"]
    error: NotRequired[SaveCampaignSuccessSellerAdcpErrorSummary]

SaveCampaignSuccessMediaBuys: TypeAlias = "list[SaveCampaignSuccessMediaBuysItemOutcomeCanceled | SaveCampaignSuccessMediaBuysItemOutcomeCompleted | SaveCampaignSuccessMediaBuysItemOutcomeFailed | SaveCampaignSuccessMediaBuysItemOutcomeRejected | SaveCampaignSuccessMediaBuysItemOutcomeArchived | SaveCampaignSuccessMediaBuysItemOutcomeCancelPending | SaveCampaignSuccessMediaBuysItemOutcomeCancelFailed]"

SaveCampaignSuccessMediaBuysItemOutcomeCancelFailedError: TypeAlias = SaveCampaignSuccessSellerAdcpErrorSummary

SaveCampaignSuccessServerTime: TypeAlias = str

SaveCampaignSuccessSkippedSellerAccountIds: TypeAlias = list[int]

SaveCampaignSuccessTakenOver: TypeAlias = Literal[True]

class SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError(TypedDict):
    code: str
    message: str

SaveCampaignSuccessPropertyListPushActionRequiredOutcomePauseFailedPauseError: TypeAlias = SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError

SaveCampaignSuccessV3PropertyListPushActionRequiredReason: TypeAlias = Literal["list_update_not_applied", "list_not_enforceable"]

class SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailed(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '
    outcome: Literal["pause_failed"]
    '\n    The buy could not be paused. It may still be delivering without its property lists enforced.\n    '
    reason: SaveCampaignSuccessV3PropertyListPushActionRequiredReason
    pauseError: SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailedPauseError
    '\n    Why the pause failed\n    '

SaveCampaignSuccessPropertyListPushActionRequiredOutcomePauseFailed: TypeAlias = SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailed

class SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseRequested(TypedDict):
    mediaBuyId: str
    outcome: Literal["pause_requested"]
    '\n    The pause is unconfirmed; delivery may continue.\n    '
    reason: SaveCampaignSuccessV3PropertyListPushActionRequiredReason

class SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePaused(TypedDict):
    mediaBuyId: str
    '\n    The media buy affected\n    '
    outcome: Literal["paused"]
    '\n    The buy was paused. It stays paused until the buyer resumes it.\n    '
    reason: SaveCampaignSuccessV3PropertyListPushActionRequiredReason

SaveCampaignSuccessPropertyListPushActionRequiredOutcomePaused: TypeAlias = SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePaused

SaveCampaignSuccessV3PropertyListPushActionRequired: TypeAlias = "SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePaused | SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseFailed | SaveCampaignSuccessV3PropertyListPushActionRequiredOutcomePauseRequested"

class SaveCampaignSuccessCampaignPropertyListsCascade(TypedDict):
    totalMediaBuys: int
    updatedCount: int
    failedCount: int
    skippedCount: int
    sellerUpdatedCount: NotRequired[int]
    sellerFailedCount: NotRequired[int]
    enforcedByAnotherRouteCount: NotRequired[int]
    pausedCount: NotRequired[int]
    pauseFailedCount: NotRequired[int]
    actionRequired: NotRequired[list[SaveCampaignSuccessV3PropertyListPushActionRequired]]
    pendingCount: NotRequired[int]
    pendingSellerApproval: NotRequired[list[SaveCampaignSuccessPropertyListPushPending]]
    failedCampaignCount: NotRequired[int]

class SaveCampaignSuccessCampaignPropertyLists(TypedDict):
    campaignPropertyListId: str | None
    campaignPropertyListExcludeId: str | None
    cascade: SaveCampaignSuccessCampaignPropertyListsCascade

class SaveCampaignSuccessPropertyListAttachmentCascade(TypedDict):
    totalMediaBuys: int
    updatedCount: int
    failedCount: int
    skippedCount: int
    sellerUpdatedCount: NotRequired[int]
    sellerFailedCount: NotRequired[int]
    enforcedByAnotherRouteCount: NotRequired[int]
    pausedCount: NotRequired[int]
    pauseFailedCount: NotRequired[int]
    actionRequired: NotRequired[list[SaveCampaignSuccessV3PropertyListPushActionRequired]]
    pendingCount: NotRequired[int]
    pendingSellerApproval: NotRequired[list[SaveCampaignSuccessPropertyListPushPending]]
    failedCampaignCount: NotRequired[int]

class SaveCampaignSuccessPropertyListAttachment(TypedDict):
    propertyListId: str
    cascade: SaveCampaignSuccessPropertyListAttachmentCascade

class SaveCampaignSuccessPropertyListClearCascade(TypedDict):
    totalMediaBuys: int
    updatedCount: int
    failedCount: int
    skippedCount: int
    sellerUpdatedCount: NotRequired[int]
    sellerFailedCount: NotRequired[int]
    enforcedByAnotherRouteCount: NotRequired[int]
    pausedCount: NotRequired[int]
    pauseFailedCount: NotRequired[int]
    actionRequired: NotRequired[list[SaveCampaignSuccessV3PropertyListPushActionRequired]]
    pendingCount: NotRequired[int]
    pendingSellerApproval: NotRequired[list[SaveCampaignSuccessPropertyListPushPending]]
    failedCampaignCount: NotRequired[int]

class SaveCampaignSuccessPropertyListClear(TypedDict):
    cascade: SaveCampaignSuccessPropertyListClearCascade

SaveCampaignSuccessPropertyListPushActionRequired: TypeAlias = SaveCampaignSuccessV3PropertyListPushActionRequired

SaveCampaignSuccessPropertyListPushActionRequiredReason: TypeAlias = SaveCampaignSuccessV3PropertyListPushActionRequiredReason

SaveCampaignSuccessValue: TypeAlias = JsonValue

SaveCampaignSuccessWarnings: TypeAlias = list[str]

class SaveCampaignResultActionActivated(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["activated"]

class SaveCampaignResultActionCanceled(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["canceled"]

class SaveCampaignResultActionCancellationRequested(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["cancellation_requested"]

class SaveCampaignResultActionCreated(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["created"]
    nextStep: NotRequired[SaveCampaignResultActionCreatedNextStepStatusReadyWithArgumentsAndArgumentsCampaignIdAndArgumentsExpectedCampaignRevision | SaveCampaignResultActionCreatedNextStepStatusReadyToolSaveBuyerRfp | SaveCampaignResultActionCreatedNextStepStatusNeedsInput | SaveCampaignResultActionCreatedNextStepStatusWholesaleCatalogue]

class SaveCampaignResultActionPauseRequested(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: list[SaveCampaignResultActionPauseRequestedMediaBuysItemOutcomePaused | SaveCampaignResultActionPauseRequestedMediaBuysItemOutcomePauseRequested]
    action: Literal["pause_requested"]
    pendingChange: SaveCampaignResultActionPauseRequestedPendingChange

class SaveCampaignResultActionRestored(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["restored"]

class SaveCampaignResultActionResumeRequested(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: list[SaveCampaignResultActionResumeRequestedMediaBuysItemOutcomeResumed | SaveCampaignResultActionResumeRequestedMediaBuysItemOutcomeResumeRequested]
    action: Literal["resume_requested"]
    pendingChange: SaveCampaignResultActionResumeRequestedPendingChange

class SaveCampaignResultActionUpdated(TypedDict):
    serverTime: NotRequired[SaveCampaignSuccessServerTime]
    campaign: SaveCampaignSuccessCampaign
    partialWrite: NotRequired[SaveCampaignSuccessPartialWrite]
    priorSteps: NotRequired[SaveCampaignSuccessPriorSteps]
    takenOver: NotRequired[SaveCampaignSuccessTakenOver]
    '\n    Set when this write took over a synced campaign: now managed through Apostra, same ids.\n    '
    membership: NotRequired[SaveCampaignSuccessMembership]
    execution: NotRequired[SaveCampaignSuccessExecution]
    warnings: NotRequired[SaveCampaignSuccessWarnings]
    skippedSellerAccountIds: NotRequired[SaveCampaignSuccessSkippedSellerAccountIds]
    '\n    The seller Account ids of the sellers in the list. Send them as sellerAccountIds.\n    '
    propertyListAttachment: NotRequired[SaveCampaignSuccessPropertyListAttachment]
    propertyListClear: NotRequired[SaveCampaignSuccessPropertyListClear]
    campaignPropertyLists: NotRequired[SaveCampaignSuccessCampaignPropertyLists]
    creativeResync: NotRequired[SaveCampaignSuccessCreativeResync]
    deprecationNotice: NotRequired[SaveCampaignSuccessDeprecationNotice]
    mediaBuys: NotRequired[SaveCampaignSuccessMediaBuys]
    action: Literal["updated"]

SaveCampaignResult: TypeAlias = "SaveCampaignResultActionArchived | SaveCampaignResultActionCreatedReadbackRequired | SaveCampaignResultActionRestoredReadbackRequired | SaveCampaignResultActionCreated | SaveCampaignResultActionUpdated | SaveCampaignResultActionActivated | SaveCampaignResultActionRestored | SaveCampaignResultActionCanceled | SaveCampaignResultActionCancellationRequested | SaveCampaignResultActionPendingApproval | SaveCampaignResultActionPendingConfirmation | SaveCampaignResultActionApprovalRequired | SaveCampaignResultActionPauseRequested | SaveCampaignResultActionResumeRequested | SaveCampaignResultActionTestDesignPreview"

class SaveCatalogInputFeedFieldMappingsItem(TypedDict):
    feed_field: NotRequired[str]
    '\n    Feed field.\n    '
    catalog_field: NotRequired[str]
    '\n    Item field path.\n    '
    asset_group_id: NotRequired[str]
    '\n    Asset pool.\n    '
    value: NotRequired[JsonValue]
    '\n    Static value.\n    '
    transform: NotRequired[Literal["date", "divide", "boolean", "split"]]
    '\n    Transform.\n    '
    format: NotRequired[str]
    '\n    Input date format.\n    '
    timezone: NotRequired[str]
    '\n    Input timezone.\n    '
    by: NotRequired[float]
    '\n    Divisor, above zero.\n    '
    separator: NotRequired[str]
    '\n    Split separator.\n    '
    default: NotRequired[JsonValue]
    '\n    Fallback value.\n    '

class SaveCatalogInputFile(TypedDict):
    sourceId: str
    '\n    Connection ID from the Integrations page.\n    '
    itemId: str
    '\n    The provider\'s file ID in that connection.\n    '

class SaveCatalogInputItemAdditionsItemAssetsItem(TypedDict):
    assetId: str
    '\n    Library asset ID.\n    '
    role: NotRequired[Literal["main_image", "images_landscape", "images_vertical", "images_square", "video", "video_vertical", "video_horizontal", "finished_creative"]]
    '\n    AdCP asset group, or finished_creative.\n    '

class SaveCatalogInputItemAdditionsItem(TypedDict):
    itemId: str
    '\n    Catalog item key.\n    '
    set: NotRequired[dict[str, JsonValue]]
    '\n    Fields to add, each replacing the feed value.\n    '
    clear: NotRequired[list[str]]
    '\n    Added fields to stop adding.\n    '
    assets: NotRequired[list[SaveCatalogInputItemAdditionsItemAssetsItem]]
    '\n    All Library assets tied to the item.\n    '

class SaveCatalogInput(TypedDict):
    feedFieldMappings: NotRequired[list[SaveCatalogInputFeedFieldMappingsItem]]
    '\n    Feed field mappings.\n    '
    catalogId: str
    '\n    Buyer-assigned catalog ID. Saving it again replaces this catalog.\n    '
    advertiserId: str
    '\n    Advertiser that owns this catalog.\n    '
    name: NotRequired[str]
    '\n    Name.\n    '
    type: NotRequired[Literal["offering", "product", "inventory", "store", "promotion", "hotel", "flight", "job", "vehicle", "real_estate", "education", "destination", "app"]]
    '\n    Catalog type. Required when declaring a catalog.\n    '
    url: NotRequired[str]
    '\n    Public feed URL. A create/replace takes exactly one of url, items or file.\n    '
    feedFormat: NotRequired[Literal["google_merchant_center", "facebook_catalog", "shopify", "linkedin_jobs", "tiktok_shop", "pinterest_catalog", "openai_product_feed", "custom"]]
    '\n    Feed format.\n    '
    updateFrequency: NotRequired[Literal["realtime", "hourly", "daily", "weekly"]]
    '\n    Refresh cadence.\n    '
    items: NotRequired[list[dict[str, JsonValue]]]
    '\n    Non-empty AdCP items for the type. A create/replace takes exactly one of url, items or file.\n    '
    file: NotRequired[SaveCatalogInputFile]
    '\n    One CSV, JSON, XML, Excel or Google Sheets file in a Drive or SharePoint folder the account connected. A create/replace takes exactly one of url, items or file.\n    '
    ids: NotRequired[list[str]]
    '\n    Catalog item IDs.\n    '
    gtins: NotRequired[list[str]]
    '\n    Catalog item GTINs.\n    '
    tags: NotRequired[list[str]]
    '\n    Catalog item tags.\n    '
    category: NotRequired[str]
    '\n    Catalog item category.\n    '
    query: NotRequired[str]
    '\n    Catalog item search query.\n    '
    conversionEvents: NotRequired[list[Literal["page_view", "view_content", "select_content", "select_item", "search", "share", "add_to_cart", "remove_from_cart", "viewed_cart", "add_to_wishlist", "initiate_checkout", "add_payment_info", "purchase", "refund", "lead", "qualify_lead", "close_convert_lead", "disqualify_lead", "complete_registration", "subscribe", "follow", "content_view", "watch_milestone", "start_trial", "app_install", "app_launch", "contact", "schedule", "donate", "submit_application", "custom"]]]
    '\n    Conversion events.\n    '
    contentIdType: NotRequired[Literal["sku", "gtin", "offering_id", "job_id", "hotel_id", "flight_id", "vehicle_id", "listing_id", "store_id", "program_id", "destination_id", "app_id"]]
    '\n    Catalog item identifier.\n    '
    itemAdditions: NotRequired[list[SaveCatalogInputItemAdditionsItem]]
    '\n    Fields and Library assets to add to items; refreshes keep them. Send alone.\n    '
    isArchived: NotRequired[bool]
    '\n    Set true to archive this catalog. Omit to create or replace its declaration.\n    '
    isLive: NotRequired[Literal[True]]
    '\n    Make a Draft Live. Identity only. Needs approval.\n    '
    isDiscarded: NotRequired[Literal[True]]
    '\n    Discard a Draft. Identity only. Needs approval.\n    '
    idempotencyKey: NotRequired[str]
    '\n    Unique key for this one catalog save; replays return the original result.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveCatalogResultActionApprovalRequired(TypedDict):
    action: Literal["approval_required"]

class SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectFile(TypedDict):
    sourceId: str
    '\n    Connection ID from the Integrations page.\n    '
    itemId: str
    '\n    The provider\'s file ID in that connection.\n    '

class SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectLastChangeSummaryValue(TypedDict):
    added: int
    updated: int
    unchanged: int
    removed: int

class SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectTransformValue(TypedDict):
    name: str
    updatedAt: str

class SaveCatalogSuccessCatalogRefreshProblem(TypedDict):
    reason: Literal["file_source_needs_reconnect", "file_source_not_found", "file_not_found", "file_access_denied", "file_outside_source", "file_type_unsupported", "file_too_large", "items_invalid", "columns_missing", "feed_unreachable"]
    '\n    What stops the refresh.\n    '
    columns: NotRequired[list[str]]
    '\n    Missing column names; columns_missing only.\n    '

class SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObject(TypedDict):
    sourceType: Literal["inline", "url", "file"] | None
    '\n    Where the items come from: url when url is set, file when file is set.\n    '
    file: NotRequired[SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectFile]
    fileName: str | None
    '\n    The file\'s name at the last read; null for other sources.\n    '
    lastChangeSummary: SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectLastChangeSummaryValue | None
    '\n    Items in the latest version against the one before it.\n    '
    transform: SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObjectTransformValue | None
    '\n    The active transform, if any.\n    '
    refreshProblem: SaveCatalogSuccessCatalogRefreshProblem | None
    '\n    What stops the refresh; null if nothing does.\n    '

class SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeleted(TypedDict):
    action: Literal["created", "updated", "unchanged", "deleted"]
    object: SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeletedObject
    replayed: bool

SaveCatalogResult: TypeAlias = "SaveCatalogResultActionCreatedAndUpdatedAndUnchangedAndDeleted | SaveCatalogResultActionApprovalRequired"

class SaveConnectionInputAuthorization(TypedDict):
    mode: NotRequired[Literal["oauth", "bearer"]]
    '\n    Authorization mode.\n    '

class SaveConnectionInputBillingKindBillingParty(TypedDict):
    kind: Literal["billing_party"]
    '\n    Declare which party receives billing.\n    '
    requestedParty: Literal["agent", "operator"]
    '\n    Billing party.\n    '

class SaveConnectionInputBillingKindDirectBilling(TypedDict):
    kind: Literal["direct_billing"]
    '\n    Accept direct billing.\n    '
    directBillingAccepted: Literal[True]
    '\n    Accept direct billing.\n    '

class SaveConnectionInputFeaturePolicy(TypedDict):
    buyEnabled: NotRequired[bool]
    '\n    Whether this buyer account should buy through this integration.\n    '
    eventsEnabled: NotRequired[bool]
    '\n    Whether this integration should receive buyer event/CAPI signals.\n    '
    feedsEnabled: NotRequired[bool]
    '\n    Whether buyer audience and feed data should be shared with this integration.\n    '

class SaveConnectionInputTarget(TypedDict):
    kind: Literal["seller", "creative_engine"]
    '\n    Whether the target is a seller or a creative engine.\n    '
    sellerAccountId: NotRequired[int]
    '\n    For kind seller: the seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    engineAccountId: NotRequired[int]
    '\n    For kind creative_engine: the engine\'s Account id. Not the engine object\'s id, which is a different number.\n    '

SaveConnectionRequestAdvertiserActivationAdvertiserId: TypeAlias = str

SaveConnectionRequestAdvertiserActivationSellerAccountIdsItem: TypeAlias = int

SaveConnectionRequestAdvertiserActivationSellerAccountIds: TypeAlias = "list[SaveConnectionRequestAdvertiserActivationSellerAccountIdsItem]"

SaveConnectionRequestAdvertiserMappingAccountId: TypeAlias = str

SaveConnectionRequestAdvertiserMappingAdvertiserId: TypeAlias = str

SaveConnectionRequestAdvertiserMappingCampaignSyncAssignmentsItemAdvertiserId: TypeAlias = str

class SaveConnectionInputAdvertiserMappingCampaignSyncAssignmentsItem(TypedDict):
    campaignId: str
    '\n    Apostra campaign ID of a live mirrored campaign.\n    '
    advertiserId: SaveConnectionRequestAdvertiserMappingCampaignSyncAssignmentsItemAdvertiserId | None
    '\n    Advertiser with a live link to the account, or null to remove the assignment.\n    '

class SaveConnectionInputAdvertiserMappingCampaignSync(TypedDict):
    owner: NotRequired[bool]
    '\n    true: this advertiser owns the account synced campaigns; they move from the current owner. false is refused.\n    '
    claimPattern: NotRequired[str | None]
    '\n    Claim campaign names ignoring case. Without *, matches anywhere; with *, a whole-name glob. Send null to remove.\n    '
    namePrefix: NotRequired[str | None]
    '\n    Text put once at the start of the name of campaigns Apostra creates for this advertiser on this ad account. Send null to remove.\n    '
    assignments: NotRequired[list[SaveConnectionInputAdvertiserMappingCampaignSyncAssignmentsItem]]
    '\n    Explicit campaign assignments override name patterns.\n    '
    dryRun: NotRequired[bool]
    '\n    Preview routing without writing; returns at most 500 campaigns and marks truncation.\n    '

SaveConnectionRequestAdvertiserMappingLinkId: TypeAlias = str

class SaveConnectionInputAdvertiserMapping(TypedDict):
    accountId: NotRequired[SaveConnectionRequestAdvertiserMappingAccountId]
    '\n    accounts[].id from get(kind:\'connection\').\n    '
    advertiserId: SaveConnectionRequestAdvertiserMappingAdvertiserId
    '\n    Advertiser ID.\n    '
    state: Literal["mapped", "unmapped"]
    '\n    Mapping state.\n    '
    sourceId: NotRequired[str]
    '\n    Source ID hint.\n    '
    linkId: NotRequired[SaveConnectionRequestAdvertiserMappingLinkId]
    '\n    Mapping link ID.\n    '
    campaignSync: NotRequired[SaveConnectionInputAdvertiserMappingCampaignSync]
    '\n    With state mapped: change the owner, claims or assignments for this account. Admins only; use dryRun to preview.\n    '

SaveConnectionRequestBuyerAdvertiserStorefrontActivationPreferenceDecision: TypeAlias = Literal["DEFAULT", "ENABLED", "DISABLED"]

class SaveConnectionInputAdvertiserActivation(TypedDict):
    advertiserId: SaveConnectionRequestAdvertiserActivationAdvertiserId
    '\n    Advertiser ID.\n    '
    decision: SaveConnectionRequestBuyerAdvertiserStorefrontActivationPreferenceDecision
    '\n    DEFAULT inherits account selection.\n    '
    requestAccount: NotRequired[Literal[True]]
    '\n    Deprecated compatibility field. Accepted only with decision=ENABLED; it does not request a seller account while partner-managed account requests are unavailable.\n    '
    sellerAccountIds: NotRequired[SaveConnectionRequestAdvertiserActivationSellerAccountIds]
    '\n    Up to 100 sellers by Account id, instead of sellerAccountId. Each is answered alone.\n    '

SaveConnectionRequestBuyerStorefrontSelectionDecision: TypeAlias = Literal["DEFAULT", "ALWAYS_INCLUDE", "ALWAYS_EXCLUDE"]

SaveConnectionRequestConnectionId: TypeAlias = str

SaveConnectionRequestEnhancedReportingAccountId: TypeAlias = str

class SaveConnectionInputEnhancedReporting(TypedDict):
    accountId: SaveConnectionRequestEnhancedReportingAccountId
    '\n    Exact active connected account ID.\n    '
    enabled: bool
    '\n    Desired Enhanced Reporting state.\n    '

SaveConnectionRequestIdentitySelectionAccountId: TypeAlias = str

class SaveConnectionInputIdentitySelection(TypedDict):
    accountId: SaveConnectionRequestIdentitySelectionAccountId
    identityId: str | None
    '\n    TikTok identity to use, from list_storefront_connection_account_identities; null clears the selection.\n    '
    onlyShowAsAds: NotRequired[bool]
    '\n    Restrict the identity to ad use only; defaults to true.\n    '

SaveConnectionRequestOwnedLinkAdvertiserId: TypeAlias = str

class SaveConnectionInputOwnedLinkKindPageStateAbsent(TypedDict):
    state: Literal["absent"]
    '\n    Confirm that the advertiser has no Facebook Page.\n    '
    platform: Literal["meta"]
    '\n    The Meta provider.\n    '
    kind: Literal["page"]
    '\n    A Facebook Page.\n    '
    advertiserId: SaveConnectionRequestOwnedLinkAdvertiserId
    '\n    Mapped advertiser ID.\n    '

class SaveConnectionInputOwnedLinkKindPageStateLinked(TypedDict):
    state: Literal["linked"]
    '\n    Link the Facebook Page this names, if it is one the advertiser\'s Meta ad account can promote.\n    '
    platform: Literal["meta"]
    '\n    The Meta provider.\n    '
    kind: Literal["page"]
    '\n    A Facebook Page.\n    '
    advertiserId: SaveConnectionRequestOwnedLinkAdvertiserId
    '\n    Mapped advertiser ID.\n    '
    url: NotRequired[str]
    '\n    facebook.com Page link; give url or handle.\n    '
    handle: NotRequired[str]
    '\n    Page username; give url or handle.\n    '

class SaveConnectionInputOwnedLinkKindShowStateAbsent(TypedDict):
    state: Literal["absent"]
    '\n    Confirm that the advertiser has no Spotify show.\n    '
    platform: Literal["spotify"]
    '\n    The Spotify provider.\n    '
    kind: Literal["show"]
    '\n    A Spotify podcast show.\n    '
    advertiserId: SaveConnectionRequestOwnedLinkAdvertiserId
    '\n    Mapped advertiser ID.\n    '

class SaveConnectionInputOwnedLinkKindShowWithUrl(TypedDict):
    state: Literal["linked"]
    '\n    Link the supplied Spotify show.\n    '
    platform: Literal["spotify"]
    '\n    The Spotify provider.\n    '
    kind: Literal["show"]
    '\n    A Spotify podcast show.\n    '
    advertiserId: SaveConnectionRequestOwnedLinkAdvertiserId
    '\n    Mapped advertiser ID.\n    '
    url: str
    '\n    Spotify show link from open.spotify.com/show.\n    '

SaveConnectionRequestSelectedAccountId: TypeAlias = str

SaveConnectionRequestSelectionSellerAccountIdsItem: TypeAlias = int

SaveConnectionRequestSelectionSellerAccountIds: TypeAlias = "list[SaveConnectionRequestSelectionSellerAccountIdsItem]"

class SaveConnectionInputSelection(TypedDict):
    decision: SaveConnectionRequestBuyerStorefrontSelectionDecision | Literal["REMOVE"]
    '\n    Account decision. ALWAYS_INCLUDE turns the seller on for every advertiser that fits its markets and channels, never one that does not; for one advertiser use advertiserActivation. REMOVE (sellerAccountIds only): a seller you added goes to DEFAULT, one Apostra added to ALWAYS_EXCLUDE.\n    '
    sellerAccountIds: NotRequired[SaveConnectionRequestSelectionSellerAccountIds]
    '\n    Up to 100 sellers by Account id, instead of sellerAccountId. Each is answered alone.\n    '

SaveConnectionRequestSellerAccountId: TypeAlias = int

class SaveConnectionInput(TypedDict):
    target: NotRequired[SaveConnectionInputTarget]
    '\n    Service to authorize. Existing connections cannot change target.\n    '
    sellerAccountId: NotRequired[SaveConnectionRequestSellerAccountId]
    '\n    The seller\'s Account id. Not the seller object\'s id, which is a different number.\n    '
    connectionId: NotRequired[SaveConnectionRequestConnectionId]
    '\n    Connection ID.\n    '
    idempotencyKey: NotRequired[str]
    '\n    With sellerAccountIds: the same key and change replays the first answer.\n    '
    authorization: NotRequired[SaveConnectionInputAuthorization]
    '\n    Authorize target, sellerAccountId, or an existing connectionId.\n    '
    selection: NotRequired[SaveConnectionInputSelection]
    '\n    Seller selection; requires seller target or sellerAccountId.\n    '
    advertiserActivation: NotRequired[SaveConnectionInputAdvertiserActivation]
    '\n    Seller advertiser activation (limited rollout); requires seller target or sellerAccountId.\n    '
    billing: NotRequired[SaveConnectionInputBillingKindBillingParty | SaveConnectionInputBillingKindDirectBilling]
    '\n    Seller billing; requires seller target or sellerAccountId.\n    '
    featurePolicy: NotRequired[SaveConnectionInputFeaturePolicy]
    '\n    Seller buy/events/feeds policy; requires seller target or sellerAccountId.\n    '
    enhancedReporting: NotRequired[SaveConnectionInputEnhancedReporting]
    '\n    Set Enhanced Reporting for one account; requires connectionId.\n    '
    identitySelection: NotRequired[SaveConnectionInputIdentitySelection]
    '\n    Set/clear TikTok identity; needs connectionId.\n    '
    refreshAccounts: NotRequired[Literal[True]]
    '\n    Refresh provider accounts; requires connectionId.\n    '
    selectedAccountId: NotRequired[SaveConnectionRequestSelectedAccountId]
    '\n    Select a provider account; requires connectionId.\n    '
    advertiserMapping: NotRequired[SaveConnectionInputAdvertiserMapping]
    '\n    Map or unmap an advertiser; requires connectionId.\n    '
    ownedLink: NotRequired[SaveConnectionInputOwnedLinkKindShowWithUrl | SaveConnectionInputOwnedLinkKindShowStateAbsent | SaveConnectionInputOwnedLinkKindPageStateLinked | SaveConnectionInputOwnedLinkKindPageStateAbsent]
    '\n    Confirm a mapped advertiser\'s Spotify show or Facebook Page, or confirm it has none; requires connectionId and Creative Engines access.\n    '
    state: NotRequired[Literal["removed"]]
    '\n    Remove the connection; requires connectionId.\n    '
    expectedAccountId: NotRequired[int | str]
    '\n    Apostra accountId you are working in (from get_status). The write fails if the account has changed.\n    '
    accountId: NotRequired[int | str]
    '\n    Apostra accountId this call runs in, from get_status.\n    '

class SaveConnectionResultActionAuthorizationRequiredAuthorization(TypedDict):
    url: str
    mode: Literal["oauth", "bearer"]
    connectionId: str | None

class SaveConnectionResultActionCampaignSyncRoutingPreviewCampaignsItem(TypedDict):
    campaignId: str
    name: str
    currentAdvertiserId: str
    advertiserId: str
    reason: Literal["assignment", "claim_pattern", "owner"]
    conflict: NotRequired[list[str]]
    wouldMove: bool

class SaveConnectionSuccessMutationReceiptStateCommitted(TypedDict):
    state: Literal["committed"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateConflict(TypedDict):
    state: Literal["conflict"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateExpired(TypedDict):
    state: Literal["expired"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateFailed(TypedDict):
    state: Literal["failed"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateInFlight(TypedDict):
    state: Literal["in_flight"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateMissing(TypedDict):
    state: Literal["missing"]

class SaveConnectionSuccessMutationReceiptStateReconcileRequired(TypedDict):
    state: Literal["reconcile_required"]
    receiptId: str

class SaveConnectionSuccessMutationReceiptStateReplayed(TypedDict):
    state: Literal["replayed"]
    receiptId: str

SaveConnectionSuccessMutationReceipt: TypeAlias = "SaveConnectionSuccessMutationReceiptStateCommitted | SaveConnectionSuccessMutationReceiptStateReplayed | SaveConnectionSuccessMutationReceiptStateFailed | SaveConnectionSuccessMutationReceiptStateMissing | SaveConnectionSuccessMutationReceiptStateInFlight | SaveConnectionSuccessMutationReceiptStateReconcileRequired | SaveConnectionSuccessMutationReceiptStateExpired | SaveConnectionSuccessMutationReceiptStateConflict"

SaveConnectionSuccessObject: TypeAlias = dict[str, JsonValue] | None

class SaveConnectionResultActionAccountSelected(TypedDict):
    action: Literal["account_selected"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionAccountsRefreshed(TypedDict):
    action: Literal["accounts_refreshed"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionAdvertiserActivationUpdated(TypedDict):
    action: Literal["advertiser_activation_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionAdvertiserMapped(TypedDict):
    action: Literal["advertiser_mapped"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionAdvertiserUnmapped(TypedDict):
    action: Literal["advertiser_unmapped"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionAuthorizationRequired(TypedDict):
    action: Literal["authorization_required"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]
    authorization: SaveConnectionResultActionAuthorizationRequiredAuthorization

class SaveConnectionResultActionBillingUpdated(TypedDict):
    action: Literal["billing_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionCampaignSyncRoutingPreview(TypedDict):
    action: Literal["campaign_sync_routing_preview"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]
    campaigns: list[SaveConnectionResultActionCampaignSyncRoutingPreviewCampaignsItem]
    total: int
    wouldMoveCount: int
    truncated: bool

class SaveConnectionResultActionCampaignSyncRoutingUpdated(TypedDict):
    action: Literal["campaign_sync_routing_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionDirectBillingAccepted(TypedDict):
    action: Literal["direct_billing_accepted"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionEnhancedReportingUpdated(TypedDict):
    action: Literal["enhanced_reporting_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionFeaturePolicyUpdated(TypedDict):
    action: Literal["feature_policy_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionIdentitySelectionUpdated(TypedDict):
    action: Literal["identity_selection_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionOwnedLinkUpdated(TypedDict):
    action: Literal["owned_link_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionRemoved(TypedDict):
    action: Literal["removed"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionResultActionSelectionUpdated(TypedDict):
    action: Literal["selection_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]

class SaveConnectionSuccessPreviousOwner(TypedDict):
    advertiserId: str
    advertiserName: str

class SaveConnectionResultActionCampaignSyncOwnerUnchanged(TypedDict):
    action: Literal["campaign_sync_owner_unchanged"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]
    previousOwner: SaveConnectionSuccessPreviousOwner

class SaveConnectionResultActionCampaignSyncOwnerUpdated(TypedDict):
    action: Literal["campaign_sync_owner_updated"]
    object: SaveConnectionSuccessObject
    mutationReceipt: NotRequired[SaveConnectionSuccessMutationReceipt]
    previousOwner: SaveConnectionSuccessPreviousOwner

class SaveConnectionSuccessSaveConnectionBulkEntryError(TypedDict):
    code: str
    message: str
    recovery: NotRequired[Literal["transient", "correctable", "terminal"]]

class SaveConnectionSuccessSaveConnectionBulkEntry(TypedDict):
    sellerAccountId: int
    action: Literal["applied", "unchanged", "failed"]
    '\n    unchanged: already in place, or REMOVE had nothing to remove.\n    '
    decision: str | None
    '\n    The decision now stored; for REMOVE, the one it resolved to. Null if failed.\n    '
    accountRequestsQueued: int
    '\n    Account requests that will send for this seller; none sent yet.\n    '
    errors: NotRequired[list[SaveConnectionSuccessSaveConnectionBulkEntryError]]

class SaveConnectionResultActionBulkUpdated(TypedDict):
    action: Literal["bulk_updated"]
    change: Literal["selection", "advertiserActivation"]
    replayed: bool
    sellers: list[SaveConnectionSuccessSaveConnectionBulkEntry]
    '\n    One entry per requested seller, in request order.\n    '
    accountRequestsQueued: int
    '\n    Account requests that will send for all sellers; none sent yet. Progress: activation.accountReadiness on each seller.\n    '

SaveConnectionResult: TypeAlias = "SaveConnectionResultActionAuthorizationRequired | SaveConnectionResultActionSelectionUpdated | SaveConnectionResultActionAdvertiserActivationUpdated | SaveConnectionResultActionBillingUpdated | SaveConnectionResultActionDirectBillingAccepted | SaveConnectionResultActionFeaturePolicyUpdated | SaveConnectionResultActionEnhancedReportingUpdated | SaveConnectionResultActionIdentitySelectionUpdated | SaveConnectionResultActionAccountsRefreshed | SaveConnectionResultActionAccountSelected | SaveConnectionResultActionAdvertiserMapped | SaveConnectionResultActionAdvertiserUnmapped | SaveConnectionResultActionCampaignSyncOwnerUpdated | SaveConnectionResultActionCampaignSyncOwnerUnchanged | SaveConnectionResultActionCampaignSyncRoutingUpdated | SaveConnectionResultActionCampaignSyncRoutingPreview | SaveConnectionResultActionOwnedLinkUpdated | SaveConnectionResultActionRemoved | SaveConnectionResultActionBulkUpdated"
