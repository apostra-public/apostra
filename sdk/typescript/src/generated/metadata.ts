// Generated. Do not edit.
export const version = '0.37.0'
export const baseUrl = "https://api.apostra.com/api/v3"
export const m2mTokenUrl = "https://api.apostra.com/oauth2/token"
export const operations = {
  "confirm_payment_authority": {
    "path": "/tools/confirm_payment_authority",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Issue the hosted card-capture link for the token an approved request_payment_authority returned. Give the link to the cardholder; cards stay off MCP."
  },
  "decline_proposals": {
    "path": "/tools/decline_proposals",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Decline proposals and tell eligible sellers. Returns each local decision and seller answer. Give an AdCP reason and optional detail; never name a competitor or disclose confidential terms. Use unrecognized_terms when signed terms cannot be fully interpreted. Does not close the opportunity."
  },
  "downloadV3PublicDocumentRevision": {
    "path": "/documents/{documentId}/revisions/{revisionId}/download",
    "method": "GET",
    "body": false,
    "binary": true,
    "idempotencyKey": false,
    "parameters": [
      {
        "name": "documentId",
        "location": "path",
        "required": true
      },
      {
        "name": "revisionId",
        "location": "path",
        "required": true
      },
      {
        "name": "accountId",
        "location": "query",
        "required": false
      }
    ],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Download a public immutable document revision"
  },
  "generate_variants": {
    "path": "/tools/generate_variants",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Generate variants from a saved brief; use Creative Sessions for voice/audio, radio spots, and voiceovers. Send kind, scope, and variantAction; reuse actionKey only on retries. creativeId with instruction starts from a Library creative."
  },
  "get": {
    "path": "/tools/get",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Read one object by kind and id, or an account singleton without id. Never guess ids. Campaign reads return targetingOverlay to verify before proposals. include adds detail only for kinds that serve it."
  },
  "getV3PublicDocumentRevisionSections": {
    "path": "/documents/{documentId}/revisions/{revisionId}/sections",
    "method": "GET",
    "body": false,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [
      {
        "name": "documentId",
        "location": "path",
        "required": true
      },
      {
        "name": "revisionId",
        "location": "path",
        "required": true
      },
      {
        "name": "section",
        "location": "query",
        "required": false
      },
      {
        "name": "query",
        "location": "query",
        "required": false
      },
      {
        "name": "cursor",
        "location": "query",
        "required": false
      },
      {
        "name": "asOf",
        "location": "query",
        "required": false
      },
      {
        "name": "accountId",
        "location": "query",
        "required": false
      }
    ],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Read a bounded public immutable document revision"
  },
  "getV3PublicMutationReceipt": {
    "path": "/receipts/{receiptId}",
    "method": "GET",
    "body": false,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [
      {
        "name": "receiptId",
        "location": "path",
        "required": true
      },
      {
        "name": "accountId",
        "location": "query",
        "required": false
      }
    ],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Read the state of a V3 HTTP write receipt"
  },
  "get_delivery": {
    "path": "/tools/get_delivery",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Query seller delivery, stored or live buyer campaign delivery, or margin facts. live_ad_delivery: one campaign per ad per day. campaign_creative_delivery: stored per-creative daily rows and first delivery date. campaign_delivery: stored rows, totals, paging. Measurement excluded."
  },
  "get_rfp_performance": {
    "path": "/tools/get_rfp_performance",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Query grouped Seller RFP quality, efficiency, and commercial metrics with metric-specific availability and immutable pages. Defaults to live terminal turns; synthetic purposes are opt-in and excluded from commercial metrics. Use get for individual RFPs or turns."
  },
  "get_seller_reporting_receipts": {
    "path": "/tools/get_seller_reporting_receipts",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Show a seller what reporting we received for one buyer media buy, whether each receipt was accepted, and the current computed daily totals. Opens the Media Buy Timeline Glance."
  },
  "get_status": {
    "path": "/tools/get_status",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Current account, state, blockers, exact fixes, accounts to pick from. For seller demand, tells if readiness stops requests before source calls; read before diagnosing source health, empty responses, or demand. An Agents account adds each agent's stage, blocker, next call."
  },
  "log_event": {
    "path": "/tools/log_event",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Send up to 10,000 AdCP conversion events (log_event) to an event source the advertiser registered with save_event_source. Events must also pass the v2 rules: no raw email or phone in user_match, each event_type + event_id once per call. One invalid event refuses the whole call."
  },
  "open_advertisers_page": {
    "path": "/tools/open_advertisers_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Advertisers Page: every advertiser with campaign and draft counts and one next action each. Use it for \"show my advertisers\" or \"where do I start\". intent: \"add\" sets one up, prefilled with what was said; advertiserId opens one advertiser's page. For text use search(kind: \"advertiser\")."
  },
  "open_agent_activity_page": {
    "path": "/tools/open_agent_activity_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one agent’s Activity Page: the calls Apostra made to it, grouped into certification runs, with what was sent, what it returned and the error. Read-only."
  },
  "open_agent_page": {
    "path": "/tools/open_agent_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one agent owned by this Agents account."
  },
  "open_agent_sources_page": {
    "path": "/tools/open_agent_sources_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one agent’s Inventory sources Page: the inventory sources it powers and the health of each. Read-only."
  },
  "open_agent_test_and_certify_page": {
    "path": "/tools/open_agent_test_and_certify_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one agent’s Test & certify Page: its certification runs, newest first, with who started each, when it started and ended, how long it took, and what each use case found. Read-only."
  },
  "open_agent_webhooks_page": {
    "path": "/tools/open_agent_webhooks_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one agent’s Webhooks Page: its recent inbound webhook outcomes, each refusal with its reason. Read-only."
  },
  "open_agents_page": {
    "path": "/tools/open_agents_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open My agents for this Agents account: every agent, its status and what to do next."
  },
  "open_approvals": {
    "path": "/tools/open_approvals",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Approvals Page for reviews, assignments, routing, evidence, decisions, and forward recovery. Focus by exact media-buy identity or reviewRef; creativeId works only for one loaded version."
  },
  "open_brand_studio": {
    "path": "/tools/open_brand_studio",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open Brand Studio for an advertiser, or with brand for your own organization's brand: profile, Library sources, proof it is yours, where it's live and how it's doing. Set up or review a brand, or show a voice you propose (proposal). To answer one question, read get with kind: \"brand\" instead."
  },
  "open_buyer_agents_page": {
    "path": "/tools/open_buyer_agents_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Buyer agents Page: the agents a person claimed into this account, each with its client, claim date and active or revoked state, and Revoke for an administrator. The Page loads itself, so do not repeat the list. search(kind: \"buyer_agent\") reads the same list; save_buyer_agent revokes."
  },
  "open_buyer_rfp_page": {
    "path": "/tools/open_buyer_rfp_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open an RFP as a page. Open it after opening, closing or reading an RFP for a person. The page loads itself, so do not repeat what it shows."
  },
  "open_campaign_receipt": {
    "path": "/tools/open_campaign_receipt",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open Review & go live for one draft campaign: budget, flight, staged media buys and their budget split, why each buy is not live yet, and the readiness blockers. Use when a buyer asks if a draft is ready to launch. Refuses non-draft campaigns; launching stays a separate confirmed save_campaign."
  },
  "open_campaigns_page": {
    "path": "/tools/open_campaigns_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Campaigns Page: campaigns with status, flight, and budget; open one for its media buys and creatives. The Page self-fetches; do not list campaigns in prose. To set up an advertiser, use open_advertisers_page intent: \"add\" instead. A draft's go-live review is open_campaign_receipt."
  },
  "open_canvas_page": {
    "path": "/tools/open_canvas_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open a Mission's canvas. The page loads itself, so do not repeat what it shows."
  },
  "open_catalog_file_picker": {
    "path": "/tools/open_catalog_file_picker",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the catalog file picker: the buyer picks one file in a connected Drive or SharePoint folder and saves it as a catalog's source. They pick in the Task, so do not ask for connection or file ids. catalogId replaces that catalog's source; omit it for a new catalog."
  },
  "open_catalogs_page": {
    "path": "/tools/open_catalogs_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Catalogs page for one advertiser: its catalogs with their health, to connect, sync and review. The page loads itself, so do not repeat the list. catalogId opens that catalog. To make a catalog from a connected Drive or SharePoint file, use open_catalog_file_picker."
  },
  "open_creative_engines_page": {
    "path": "/tools/open_creative_engines_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the buyer Creative Engines Page. Optionally focus an engine, connection, or its secure setup control; the buyer starts setup in the Page, and this does not authorize a provider or start generation."
  },
  "open_creative_library": {
    "path": "/tools/open_creative_library",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open Creative Library. Use search for a plain object answer. The composer lens opens a draft by sessionId, or a creative collection by collectionId; with neither, it returns the choice for the person. save_creative_collection creates one. The composer does not need a Creative Engine."
  },
  "open_developer_home": {
    "path": "/tools/open_developer_home",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open My agents for this Agents account. Replaced by open_agents_page, which opens the same page."
  },
  "open_domains_page": {
    "path": "/tools/open_domains_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the organization’s Domains Page: the domains it claims, how each was proved, the accounts that use it and whether it is locked. An administrator claims, changes and proves the domain on the Page. Opening it changes nothing."
  },
  "open_media_buys_page": {
    "path": "/tools/open_media_buys_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Seller Media Buys Page. Optionally focus one account relationship or seller account mapping (not both) and its buys or creatives; the Page self-fetches."
  },
  "open_media_partners_page": {
    "path": "/tools/open_media_partners_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the buyer Media Partners Page. Optionally scope to an advertiser or seller; connectionAction \"connect\" opens that media partner at connection setup without mutating until the user confirms."
  },
  "open_mission_page": {
    "path": "/tools/open_mission_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open a Mission as a page. The page loads itself, so do not repeat what it shows."
  },
  "open_page": {
    "path": "/tools/open_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open a compatibility Page. Owners create or attach the Agent in source_diagnostics. External hosts may return text. Credentials and authority changes remain human ceremonies."
  },
  "open_pending_approvals": {
    "path": "/tools/open_pending_approvals",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the pending approvals Page: the requests waiting on this account for an administrator to approve or reject on our site, each linked to its approval page. The Page loads itself, so do not repeat the list. It approves nothing; search(kind: \"approval\") reads the same list."
  },
  "open_plan_and_billing": {
    "path": "/tools/open_plan_and_billing",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the organization's Plan & Billing Page: plan, Terms, payment terms, payment method, payer and payout details, invoices, and requests waiting for an administrator. Use it when the person wants to see or change any of these. To answer one question, read `get` with `kind: \"billing\"` instead."
  },
  "open_project_page": {
    "path": "/tools/open_project_page",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Deprecated: open_project_page is the former name of open_mission_page and runs the same operation. Use open_mission_page."
  },
  "open_proposal_pass": {
    "path": "/tools/open_proposal_pass",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open Proposal Pass on one exact immutable RFP turn. Supply the matching rfpId and turnId from save_rfp or get; the Page loads the private response itself."
  },
  "open_seller_dashboard": {
    "path": "/tools/open_seller_dashboard",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the Seller Dashboard Page: seller analytics, or the synthetic evaluation view of practice runs while this is an active demo Seller Account. The Page self-fetches."
  },
  "open_settings": {
    "path": "/tools/open_settings",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open one of the account’s settings. get_status lists which this account can open. Opening changes nothing."
  },
  "open_variant_gallery": {
    "path": "/tools/open_variant_gallery",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Show a saved Creative Session’s variants (find via search/get kind creative_session). Not for generating new variants."
  },
  "refine_proposals": {
    "path": "/tools/refine_proposals",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Record a refinement, revise a proposal, or finalize. A revise asks the seller for a fresh draft from its current catalogue (the old proposal and ask are hints; the old offer may be gone) and needs an idempotencyKey. Only finalize guarantees terms."
  },
  "refresh_inventory_source_health": {
    "path": "/tools/refresh_inventory_source_health",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Rechecks a managed ad-server connection or an external agent with no-spend get_products and catalog refresh. Returns checks, open findings, evidence and readiness; changes no source configuration, creates no media buy. scope picks another probe."
  },
  "request_buyer_child_account": {
    "path": "/tools/request_buyer_child_account",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Request a Buyer child under the selected Organization. Nothing is created until an Organization administrator approves it on our site; the result is approval_required with a link to show the person. Repeat with the same idempotencyKey and name for the outcome."
  },
  "request_payment_authority": {
    "path": "/tools/request_payment_authority",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Ask a billing administrator to approve a card setup; returns approval_required. Repeat with the same idempotencyKey: once approved, it returns a confirmation token for confirm_payment_authority."
  },
  "request_proposals": {
    "path": "/tools/request_proposals",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Request quotes/products. With a MediaBuy cap, only quotes confirming the exact cap are usable. sellerAccountIds fail closed; campaign-only lists use eligible subset. Broadcast needs confirmBroadcast:true."
  },
  "request_seller_reporting_update": {
    "path": "/tools/request_seller_reporting_update",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Requests a scheduler-run reporting refresh or a bounded replay for one seller media buy. It never polls a provider directly."
  },
  "review_buyer_child_account": {
    "path": "/tools/review_buyer_child_account",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Review a Buyer child under the selected Organization: name, role, capacity, plan coverage, operator, inherited access and other effects. Read-only; nothing is created. Show the review to the person, then call request_buyer_child_account."
  },
  "save_account": {
    "path": "/tools/save_account",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create a child Account (omit id), rename, archive or restore it (isArchived): recorded for website approval by an Organization administrator; repeat the idempotencyKey for the outcome. dryRun previews. settings.company, autonomyPaused, pacingBands and mediaPartnerLimit save at once."
  },
  "save_advertiser": {
    "path": "/tools/save_advertiser",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save advertiser/mappings. privateNotes: owning Buyer only. Create needs brandCountries+channels ([]=all); needs_input=ask; never recreate for currency. identityContract:confirmed-v1; preview resolveBrand; read advertiser.brandRef. Unknown brand: ask website, brandName; register unverified AAO entry."
  },
  "save_advertiser_access": {
    "path": "/tools/save_advertiser_access",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Ask to change an advertiser's client access. Needs approval. Ids: get advertiser_access."
  },
  "save_advertiser_grant": {
    "path": "/tools/save_advertiser_grant",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Invite another Organization to exact advertisers, accept/reject an invitation, or revoke a grant. Limited beta: eligible Organization, entitlement, server-side exposure, and direct human-admin authority are required."
  },
  "save_advertiser_instructions": {
    "path": "/tools/save_advertiser_instructions",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Seller-only CRM notes for an exact brand × operator pair. Buyers use save_advertiser.privateNotes; see /v3/manage-ads#private-advertiser-notes. Effective discounts, routing, access and trust are read-only."
  },
  "save_agent": {
    "path": "/tools/save_agent",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Register a Sales, Creative, Proposal or buyer Agent, or update an owned Agent: rename, certification buys, archive. To connect from a URL, send agentUrl with dryRun: true, show what was read, then send without dryRun (an owned agentId is never previewed). A connected agent is unverified as theirs."
  },
  "save_agent_record": {
    "path": "/tools/save_agent_record",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Correct, forget or restore a memory the account’s own agent keeps (search or get with kind agent_record reads them): recordId and expectedRevision with text, content or materialIds, or isArchived. Only that agent saves new memories, except a memory file (recordType file)."
  },
  "save_ask": {
    "path": "/tools/save_ask",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "File or update a typed ask in the Apostra Support workflow; returns askId. kind create files a new ask; kind update sends only id and requester. Supply is buyer inventory. Call immediately with type support when a person explicitly asks for a human; do not diagnose or ask yes/no first."
  },
  "save_audience": {
    "path": "/tools/save_audience",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Sync first-party CRM audiences for a buyer advertiser. Each audiences[] item may add, remove, or delete members. Returns an operationId; use get(kind: audience, advertiserId: \"...\") to read match status after it settles."
  },
  "save_billing": {
    "path": "/tools/save_billing",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Accept Terms, set seller payment terms, accept a plan, answer its offer, change renewal or payer details, manage media billing, remove a card, pay by invoice, or pay a failed payment now. Plan, payment terms, renewal and payment changes need administrator approval on our site. Cards stay off MCP."
  },
  "save_brand": {
    "path": "/tools/save_brand",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Change a brand's own record, one change per call. authority: host the brand's AdCP brand.json and agent, check its domain, or (not the owner) host a brand.json naming your organization as operator. profile: your organization's brand record. chatAgent: your preview of the brand's chat agent."
  },
  "save_brand_source": {
    "path": "/tools/save_brand_source",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Add or change one brand Library source. A person confirms its permitted uses before it is read."
  },
  "save_business_rules": {
    "path": "/tools/save_business_rules",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Write seller AI Business Rules. Policy writes need an account admin; use policies. Approval auto, longer account terms under auto, or no Creative Policy under creative auto, needs acknowledgeNoHumanReview."
  },
  "save_buyer_agent": {
    "path": "/tools/save_buyer_agent",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Deprecated for your own buyer agents; use save_agent in your Agents account. Create a buyer agent, or with id make one change: name, advertiser access, lifecycle state, or credential handoff."
  },
  "save_buyer_operator": {
    "path": "/tools/save_buyer_operator",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Save buyer commercial identity. Read get_status; use identityContract:confirmed-v1 for preview and confirmation. Guide: /v3/identity-setup."
  },
  "save_buyer_rfp": {
    "path": "/tools/save_buyer_rfp",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create a draft RFP (the buyer’s ask: flight, budget range for proposals, channels, geo, targeting, all optional), change a draft by rfpId, or copy one with duplicateFromRfpId. Each new RFP gets its own plan. status open asks eligible sellers: on a draft, or on a create to save and send in one call."
  },
  "save_campaign": {
    "path": "/tools/save_campaign",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create: advertiserId/name; flight/budget optional. Receipts and launch previews show local/UTC times in the applicable IANA timezone. desiredPhase: active previews; confirmLaunch: true launches. Cancellation is irreversible: desiredPhase: canceled cancels the campaign and every live media buy."
  },
  "save_catalog": {
    "path": "/tools/save_catalog",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create or replace a catalog: type and exactly one of url, non-empty items, or file (in a connected Drive or SharePoint folder) are required. If missing, ask the buyer before calling. Saves reread a url or file. To archive, send isArchived: true with identity only; type and sources are not needed."
  },
  "save_collection_list": {
    "path": "/tools/save_collection_list",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create, update, archive, or restore an advertiser's content include or exclude list (genres, content ratings). Search/get read saved lists."
  },
  "save_comment": {
    "path": "/tools/save_comment",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "clientRequestId",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Post a comment on a Mission plan step, when the person asks to. Anyone who can read the Mission can comment; get with include comments reads them. The Prime does not answer comments yet."
  },
  "save_connection": {
    "path": "/tools/save_connection",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Manage seller or creative-engine authorization, accounts and advertiser mappings. Seller-only: reporting, selection, billing, policy, activation. sellerAccountIds (up to 100) changes several at once; accountRequestsQueued counts requests that will send, none sent yet."
  },
  "save_coverage": {
    "path": "/tools/save_coverage",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Declare publisher domains and claimed properties. `domains` replaces the set; `add`, `remove`, `declareProperties`, `removeProperties`, `refresh` act on named items. Admin-only `inventoryMappings` save with their property edits, all or none; domain edits and `refresh` apply separately."
  },
  "save_creative": {
    "path": "/tools/save_creative",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save content you supply: advertiserId/campaignId, name, message, assets (landing_page_url, social, sourceAssetRef/sourceAssets). New media like radio spots: save_creative_session. One format selector: formatKind+formatParams or creativeFormatId+formatOptionRef. libraryRole: Campaign management only."
  },
  "save_creative_asset": {
    "path": "/tools/save_creative_asset",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Record the rights a person states for Library assets as AdCP rights entries, and what each asset is (kind). One statement can cover a declared set (assetIds); anyone pictured is their own asset. A save replaces an asset’s rights and only proposes them; confirm: true asks a person to confirm them."
  },
  "save_creative_collection": {
    "path": "/tools/save_creative_collection",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Manage collections. Create with one owner and name: campaignId or advertiserId. Only advertiser mutations of an existing collection need expectedUpdatedAt; campaign writes and creates do not. isArchived archives or restores advertiser collections."
  },
  "save_creative_session": {
    "path": "/tools/save_creative_session",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save a Creative Session for image, video, or voice/audio (including radio spots) from a brief: its draft, composer slots (updateDraft), selected output, approval, or finalisation. It never generates; generate_variants does. Library: destination library, or a composer draft with finalizeToLibrary."
  },
  "save_dimension": {
    "path": "/tools/save_dimension",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create a dimension, or update an existing dimension by its id. Tags is built in and open. Labels belong only to objects in appliesTo."
  },
  "save_directed_campaign_subscription": {
    "path": "/tools/save_directed_campaign_subscription",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Import native campaigns from Spotify Ads Manager or other platforms, including future-start campaigns, as read-only mirrors. Confirm ongoing sync first. No provider changes. /v3/import-existing-campaigns."
  },
  "save_event_source": {
    "path": "/tools/save_event_source",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create, change, archive, or restore up to 50 advertiser conversion event sources (pixels, server feeds). Each entry is keyed by eventSourceId and succeeds or fails alone. Setup is not proof events flow: check health with get, then use eventSourceId in an optimization goal."
  },
  "save_integration": {
    "path": "/tools/save_integration",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:admin"
        ]
      }
    ],
    "summary": "Set which advertisers an account tool server acts for and what each of its tools may do, or remove it. Narrowing applies at once; widening waits for an administrator to approve it on our site. Adding a server, or changing its address or key, is only on our page."
  },
  "save_inventory_source": {
    "path": "/tools/save_inventory_source",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create or update a seller's inventory source (`id` changes, none adds). Add a sales agent with only `agentId`, never its address, or an ad server with only `adServer`; each opens a form. `id` with `agentId` binds an owned agent; `name` with `feedSource` creates a modular source. No credentials."
  },
  "save_lesson": {
    "path": "/tools/save_lesson",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Manage seller lessons in a seller account; send the accountId of that account. propose requires lesson; approve and retire require lessonId; preview requires lessonId and brief. Preserve seller words from a private Session note and ask if kind or scope is unclear."
  },
  "save_library_request": {
    "path": "/tools/save_library_request",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Open a Library request or close it with Material."
  },
  "save_material": {
    "path": "/tools/save_material",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save Library docs. Discard is permanent: ask the user to confirm and wait for a separate yes before calling. For many, confirm once and call per Draft. Seller: preview, delete, undo or include imported documents. Delete purges it after 30 days. https://docs.apostra.com/v3/delete-from-apostra"
  },
  "save_media_buy": {
    "path": "/tools/save_media_buy",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "idempotencyKey",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create DRAFT buy; no spend until confirmed. seller_optimized=declared shared budget; fixed=per-package; ask if unclear. Shared: omit product budgets. Pause/resume: mediaBuyId + isPaused. Proposal: flight + total budget; omit products. channelGroupId: required if grouped; invalid ungrouped/updates."
  },
  "save_media_kit": {
    "path": "/tools/save_media_kit",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Deprecated compatibility tool (\"listing\" is the modern term). It writes only the legacy businessProfile and does not update the canonical buyer-visible listing. New clients must read with `get({ kind: \"seller\", include: [\"listing\"] })` and write with `save_seller`."
  },
  "save_mission": {
    "path": "/tools/save_mission",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Create a campaign management account Mission (omit id), sending any bounds and planSteps in that one call; or with id one change: details, attach/detach, parentMissionId, bounds, autonomyPaused (stop), isArchived, follow, canvas, canvasDraft. Wider bounds return approval_required."
  },
  "save_notification_config": {
    "path": "/tools/save_notification_config",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Turn a notice on or off for yourself (notificationPreference), or create or update a notification subscription. Omit subscriptionId to create; managed subscriptions permit only mutable fields. Use save_integration for credentials when needed. removePushDeviceId removes one of your own push devices."
  },
  "save_playbook": {
    "path": "/tools/save_playbook",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Write selling guidance. `active` turns Playbook prose and its optional seller note into proposed Lessons; the active Playbook is unchanged. `pricing` replaces facts. `discounts` sets or removes brand/operator rules. `limits` sets what your proposal agent may offer. Halves never roll back each other."
  },
  "save_prime_function": {
    "path": "/tools/save_prime_function",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Propose, pause or resume a Prime function: a workspace .py file revision that runs on a schedule, an event or a webhook, read-only. The account’s own agent proposes, in a turn a person started; Apostra reviews the code (findings on get), then an administrator approves it on our site."
  },
  "save_project": {
    "path": "/tools/save_project",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Deprecated: save_project is the former name of save_mission and runs the same operation. Use save_mission."
  },
  "save_property_list": {
    "path": "/tools/save_property_list",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create, update, archive, restore, or AAO-check an advertiser property list. Check uses identifiers without saving. Search/get read saved lists."
  },
  "save_rfp": {
    "path": "/tools/save_rfp",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "clientRequestId",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save an RFP: create it from an origin, revise it with a new request, endorse or unendorse its response, or attach an imported response. A turn’s feedback, release, proposal files and outcome use save_rfp_turn."
  },
  "save_rfp_turn": {
    "path": "/tools/save_rfp_turn",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "bodyKeyField": "clientRequestId",
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Change one RFP turn: release it, request or cancel a proposal file, append feedback, record its outcome, or decline or retry an unanswered request. One of these per call; revise, endorse and attach a response with save_rfp."
  },
  "save_seller": {
    "path": "/tools/save_seller",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Save Seller identity, capabilities, buyer-visible listing (mediaKit is a deprecated alias), one Distribution change, an admission, the intake hold, demo, or use-case stances. Send useCases in its own save_seller call. Apostra eligibility and Market Maker entitlements are read-only here."
  },
  "save_session": {
    "path": "/tools/save_session",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Buyer Session: change participants, or steer a run as the signed-in person: run (runId, message or stop), clientRequestId. Staff: report your own harness run to a Mission (report, clientRequestId). Seller Session: private note (action record_note, note, clientRequestId). Never messages a customer."
  },
  "save_signal": {
    "path": "/tools/save_signal",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create, replace, or archive a signal. draft.kind is managed (with sourceId) or catalog (without); managed writes need a complete draft; read before updates. dryRun checks a new managed draft and saves nothing."
  },
  "save_wholesale_product": {
    "path": "/tools/save_wholesale_product",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Create, change, or delete a product buyers can buy. Create: omit `id`; send an AdCP `product` and `execution`. Change: pass `id` and only the fields to change. `active` = buyable, `archived` = off the market and reversible, `delete` is not."
  },
  "save_work_item": {
    "path": "/tools/save_work_item",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Decide a creative or media-buy approval, overrule a spend conflict, complete a follow-up, resolve a failed GAM order, or ask to reassign a review (an administrator approves on our site). Buyer: kind plan_step saves a Mission plan. Repeats preserve evidence."
  },
  "save_workspace_file": {
    "path": "/tools/save_workspace_file",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Restore, archive or unarchive a file the account’s agent keeps in a workspace (search or get with kind workspace_file reads them): id and expectedRevision with restoreRevision, or with isArchived. It never takes content."
  },
  "search": {
    "path": "/tools/search",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Find objects in this account, or answer questions from the docs. Pass kind to list one object type, query to match text, or both. Before a multi-step task, search kind skill for a workflow. Reread a docs hit with its document (and revision, for agreements) before you cite it."
  },
  "start_certification_run": {
    "path": "/tools/start_certification_run",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:write"
        ]
      }
    ],
    "summary": "Starts a live certification run now for an agent you own or a source of yours bound to it. It places small test buys through the source, once an hour per source. A refusal names the time the next run is allowed, or why Apostra could not read the agent."
  },
  "test_creative_macros": {
    "path": "/tools/test_creative_macros",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": false,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Dry-runs one tracker URL through exact raw input, canonical AdCP compilation, recipient translation, and deterministic synthetic substitution. Use it before preview or trafficking; unresolved required macros fail closed."
  },
  "upload_creative_asset": {
    "path": "/tools/upload_creative_asset",
    "method": "POST",
    "body": true,
    "binary": false,
    "idempotencyKey": true,
    "parameters": [],
    "security": [
      {
        "apiKeyAuth": []
      },
      {
        "m2mOAuth": [
          "interchange:read"
        ]
      }
    ],
    "summary": "Open the embedded upload Task for an advertiser; returns accepted MIME types and byte limits by type. No Task? An MCP agent can call prepare_creative_asset_upload, PUT the bytes, then call finalize_creative_asset_upload. fallback_url is the web page for a person."
  }
} as const
export type OperationId = keyof typeof operations
