# -*- coding: utf-8 -*-
"""Templates Part 2: Categories 6 to 10 (Templates 21 to 37)."""

CATEGORIES_PART2 = [
    {
        "id": 6,
        "name": "Complaints About Photographs",
        "description": "Grounded, empathetic, non-defensive responses when a client is unhappy with editing, angles, or missed moments.",
        "templates": [
            {
                "num": "21",
                "title": "First Response to a Client Who Is Unhappy With Their Gallery",
                "situation": "A client emails feeling disappointed after viewing their wedding gallery for the first time.",
                "when_to_use": "Send promptly to acknowledge their feelings without immediately admitting fault or promising a full re-edit.",
                "subject": "Re: Your wedding gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for reaching out and sharing honestly how you're feeling. I know how much these photographs mean to you, "
                    "and I always want to take your feedback seriously.\n\n"
                    "So I can understand exactly what feels off, could you share a few specific image numbers and tell me what you're "
                    "noticing (for example, brightness, warmth, cropping, or a particular moment)? Once I have those details, "
                    "I'll review them carefully and get back to you by [Response Date] with next steps.\n\n"
                    "Thank you for your patience,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Take a pause before replying if the email feels harsh. Asking for specific image numbers turns vague frustration into actionable facts."
            },
            {
                "num": "22",
                "title": "Responding to Complaints About Your Editing Color or Tone",
                "situation": "A client says the photos look 'too warm,' 'too cool,' or 'too moody' compared to what they imagined.",
                "when_to_use": "Send after reviewing the specific photos they flagged.",
                "subject": "Re: Color & tone feedback on your gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for pointing out those specific images — I took a close look at them on a calibrated monitor.\n\n"
                    "The overall edit matches the style shown in my portfolio and agreed upon in [Contract Clause], though lighting "
                    "conditions at [Venue / Time of Day] naturally influence color temperature slightly. That said, I'm happy to make "
                    "a one-time subtle adjustment to [describe adjustment, e.g., cool the warmth slightly / brighten shadows] on "
                    "[specific image count or hero images] as a courtesy.\n\n"
                    "Please confirm if you'd like me to go ahead with that tweak, and I'll share the updated previews by [Date].\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Always view flagged images on a calibrated screen before deciding whether the client's phone screen/night-shift mode is causing the color shift."
            },
            {
                "num": "23",
                "title": "Addressing a Missed Moment or Missing Photo Complaint",
                "situation": "A client asks why a specific guest, decor item, or candid moment isn't in their gallery.",
                "when_to_use": "Send after thoroughly checking your backup drives and culled archive.",
                "subject": "Re: Checking for [specific moment / guest] in your gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for asking about [specific moment / guest]. I went back through my full archive from your wedding day "
                    "to double-check every frame captured during that part of the schedule.\n\n"
                    "[Option A — If found:] Good news — I found [Number] additional frame(s) showing [moment/guest]. I've edited them "
                    "and added them to your gallery here: [Gallery Link].\n\n"
                    "[Option B — If not captured:] Unfortunately, I wasn't able to locate a usable frame of [specific moment] in my archive. "
                    "While I always work to capture as much of the day as possible, live wedding timelines move quickly and I can't guarantee "
                    "every individual moment. I truly understand how disappointing it is when a favorite memory isn't pictured.\n\n"
                    "Please let me know if there's anything else I can check for you.\n\n"
                    "Kind regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Be honest and delete the unused option ([Option A] or [Option B]) before sending. Never invent excuses."
            },
            {
                "num": "24",
                "title": "Setting a Boundary on Repeated Complaint / Self-Image Emails",
                "situation": "A client is deeply critical of their own appearance in candid photos and keeps asking for endless body/face edits.",
                "when_to_use": "Send when compassion is needed alongside a clear limit on unpaid retouching.",
                "subject": "Re: Retouching notes for your wedding gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "It's completely normal to be extra critical of photos of yourself — we're always our own toughest judges, "
                    "and I genuinely hear you.\n\n"
                    "My editing approach focuses on natural, authentic portraits rather than heavy body or facial alteration, "
                    "which is also why advanced retouching falls outside my standard wedding package. I'm happy to share a small "
                    "curated list of your most flattering portraits from the day so you can focus on those favorites first.\n\n"
                    "If you'd still like specialized retouching on a select few images, I can refer you to a professional retoucher "
                    "or quote [Rate per image] for up to [Max Number] photos. Let me know what feels best to you.\n\n"
                    "All the best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Keep this deeply kind yet firm so you don't get drawn into an endless cycle of unpaid pixel-level edits."
            },
        ],
    },
    {
        "id": 7,
        "name": "Cancellation and Postponement",
        "description": "Clear, compassionate, contract-aligned responses for cancellations, date changes, and force majeure situations.",
        "templates": [
            {
                "num": "25",
                "title": "Responding to a Wedding Cancellation Inquiry",
                "situation": "A client reaches out saying they need to cancel their wedding photography booking.",
                "when_to_use": "Send promptly once you have reviewed your signed agreement's cancellation and retainer clauses.",
                "subject": "Re: Cancellation of your [Wedding Date] wedding coverage",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm sorry to hear you're having to cancel your plans — I know this can't be an easy decision.\n\n"
                    "Under [Contract Clause] of our signed agreement dated [Contract Date], your booking payment/retainer of "
                    "[Retainer Amount] is treated according to our agreed cancellation terms [insert exact wording from your signed "
                    "agreement regarding retainers, deposits, and any remaining balance, subject to applicable local consumer law].\n\n"
                    "To finalize the cancellation for our records, please reply confirming that you'd like to formally release [Wedding Date]. "
                    "I'll then send a brief written confirmation summarizing next steps.\n\n"
                    "Wishing you both all the best moving forward.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check your signed agreement, actual payment terms, and applicable local consumer laws before sending. Do not state that a retainer or deposit is automatically non-refundable unless your contract and local law support it."
            },
            {
                "num": "26",
                "title": "Handling a Postponement Request When You Are Available",
                "situation": "A couple needs to move their wedding to a new date and your calendar is open on that new date.",
                "when_to_use": "Send after double-checking availability on the requested new date.",
                "subject": "Re: Moving your wedding date to [New Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for letting me know about your plans to postpone! Good news — I'm currently available on [New Date] "
                    "and would love to keep celebrating with you.\n\n"
                    "According to [Contract Clause] of our agreement, [state your actual transfer policy, e.g., your retainer of Amount "
                    "can be applied toward the new date / a postponement fee of Amount applies if moved within X months]. "
                    "I'll hold [New Date] tentatively until [Hold Deadline Date].\n\n"
                    "To make it official, please confirm you'd like to proceed and I'll send over a short date-change addendum "
                    "for both of you to sign.\n\n"
                    "Warmly,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Always get the new date signed in a written addendum — never rely on a casual email thread alone."
            },
            {
                "num": "27",
                "title": "Handling a Postponement Request When You Are Already Booked",
                "situation": "A couple moves their wedding to a date when you are already committed to another wedding.",
                "when_to_use": "Send gently once you confirm you cannot cover the new date.",
                "subject": "Re: Availability for your new date ([New Date])",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for sending over your new date — I'm so sorry you're having to juggle wedding logistics!\n\n"
                    "Unfortunately, I'm already booked on [New Date] and won't be able to photograph your wedding personally. "
                    "If you have any flexibility around nearby dates (such as [Optional Alternative Dates]), I'd be glad to check those for you.\n\n"
                    "Otherwise, per [Contract Clause] of our agreement, we would treat this as a date cancellation [state exact contract "
                    "terms regarding retainers/refunds]. I'm also happy to share a short list of trusted wedding photographers whose "
                    "style is similar to mine if that would help make your search easier.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Offering 2–3 vetted photographer referrals provides real goodwill during a stressful rebooking process."
            },
            {
                "num": "28",
                "title": "Formal Cancellation Confirmation Email",
                "situation": "A client has confirmed cancellation and you need clean written closure documenting the released date.",
                "when_to_use": "Send after the client confirms they wish to cancel and any final accounting is completed.",
                "subject": "Confirmation: Cancellation of [Wedding Date] booking",
                "body": (
                    "Hi [Client Name],\n\n"
                    "This email confirms that your wedding photography booking for [Wedding Date] at [Venue] has been formally canceled "
                    "as of [Cancellation Date], per your written request.\n\n"
                    "Summary of account:\n"
                    "• Retainer retained per [Contract Clause]: [Retainer Amount]\n"
                    "• Remaining balance / refund issued (if applicable): [Amount / None]\n"
                    "• Status of [Wedding Date]: Released from my calendar\n\n"
                    "No further payments are owed under this agreement. Please keep this email for your records, and I truly wish you "
                    "all the best ahead.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Always save a copy of this confirmation email alongside the signed contract in your client folder."
            },
        ],
    },
    {
        "id": 8,
        "name": "Refund Requests",
        "description": "Measured, professional responses to full or partial refund demands without escalating into legal threats.",
        "templates": [
            {
                "num": "29",
                "title": "Declining a Non-Refundable Retainer Refund Request",
                "situation": "A client cancels and asks for their booking retainer back despite your signed agreement stating it is non-refundable.",
                "when_to_use": "Send only after confirming your signed contract and local consumer laws support retaining the fee.",
                "subject": "Re: Request for retainer refund",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I understand how frustrating it is to face unexpected changes and expenses, and I appreciate you reaching out.\n\n"
                    "When [Wedding Date] was booked, the [Retainer Amount] booking payment was set aside to reserve that date on my calendar. "
                    "How cancellations and refunds are handled depends on [Contract Clause] of our agreement signed on [Contract Date] "
                    "[insert your exact contractual terms here] and any applicable local consumer requirements.\n\n"
                    "Based on those terms, I'm not able to refund [Retainer Amount] in this situation. "
                    "[Optional — only if you choose to offer it: If your plans change in the future, I'm happy to discuss applying a credit "
                    "of [Amount] toward a portrait or family session within [Timeframe].]\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Verify your exact signed agreement, payment terms, and local consumer protection laws before declining a refund. Avoid presenting non-refundable terms as automatically enforceable everywhere."
            },
            {
                "num": "30",
                "title": "Responding to a Partial Refund Demand After Gallery Delivery",
                "situation": "A client receives their full wedding gallery and demands a partial refund due to dissatisfaction.",
                "when_to_use": "Send after reviewing their specific complaints and checking your contract's remedy/dispute clause.",
                "subject": "Re: Your request regarding your wedding gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for sharing your concerns regarding your delivered gallery. I take the quality of my work and your "
                    "experience seriously, and I've reviewed both our signed agreement and the specific details you raised.\n\n"
                    "The contracted scope — [Hours] of coverage on [Wedding Date] and delivery of [Number] edited images — was "
                    "delivered in line with [Contract Clause]. Based on the circumstances and our agreement, I'm not able to offer "
                    "a partial refund at this stage, though I do want to look closely at any practical way to address your feedback.\n\n"
                    "As a next step, I'm happy to [offer a concrete remedy, e.g., review up to X specific edits / walk through your "
                    "feedback on a brief call]. Please let me know which option you'd prefer.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Review your signed agreement, the specific circumstances, and local consumer laws before responding. Refund obligations vary by jurisdiction; if a formal legal claim is raised, consult a qualified attorney."
            },
            {
                "num": "31",
                "title": "Offering a Goodwill Partial Refund or Credit (To Resolve a Legitimate Mistake)",
                "situation": "Something genuinely went wrong on your end (e.g., severe delay or equipment issue affecting part of the day) and you choose to offer a partial refund.",
                "when_to_use": "Send when you want to take calm ownership and bring clean closure.",
                "subject": "Resolution update regarding your wedding photography",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for your patience while I looked closely into [brief factual description of issue]. "
                    "I take full responsibility for falling short of my usual standard on this specific point, and I'm truly sorry "
                    "for the frustration it caused.\n\n"
                    "I have initiated a [partial refund of Amount / studio credit of Amount] back to your original payment method. "
                    "Depending on your bank or card issuer, it should appear within [Timeframe, e.g., 5–7 business days].\n\n"
                    "Please let me know if you have any questions once it comes through or if there's anything else I can assist with.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Process legitimate refunds transparently without conditioning them on the client signing away rights or agreeing to a particular statement. Save confirmation of the refund for your records."
            },
        ],
    },
    {
        "id": 9,
        "name": "Delayed Client Responses",
        "description": "Gentle, deadline-oriented follow-ups when unresponsive clients stall timelines, questionnaires, or album approvals.",
        "templates": [
            {
                "num": "32",
                "title": "Chasing a Missing Pre-Wedding Questionnaire or Timeline",
                "situation": "The wedding is approaching quickly and the couple still hasn't returned their photography questionnaire or family photo list.",
                "when_to_use": "Send 2–3 weeks before the wedding date when deadlines are slipping.",
                "subject": "Quick check-in: Wedding questionnaire for [Wedding Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "We're getting so close to your wedding day! I'm finalizing my prep schedule and realized I haven't received your "
                    "wedding questionnaire yet.\n\n"
                    "Having your timeline, venue contacts, and family formal list in hand ahead of time helps the day run effortlessly "
                    "for you. Could you please take 10 minutes to complete it by [Deadline Date] using this link?\n"
                    "[Questionnaire Link]\n\n"
                    "If you're still waiting on a final detail from your planner or venue, just fill in what you have and we can update "
                    "the rest together.\n\n"
                    "Thank you,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Reassure them that partial answers are better than radio silence — that often unblocks stalled couples immediately."
            },
            {
                "num": "33",
                "title": "Following Up on Stalled Album Design Approvals",
                "situation": "You sent a wedding album proof weeks ago and haven't heard back, holding up print production.",
                "when_to_use": "Send 14–21 days after sending an album proof without a response.",
                "subject": "Still holding your album proof — ready when you are!",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I hope you've been doing well! I'm checking in on the wedding album proof I sent over on [Sent Date]. "
                    "I know life gets busy after the wedding, so no rush — I just didn't want the link to slip through the cracks.\n\n"
                    "You can view and leave any feedback right here:\n"
                    "[Album Proof Link]\n\n"
                    "Please note that print lab pricing and turnaround times are based on when the design is approved, "
                    "so if you're hoping to receive your album by [Holiday / Target Date], approving by [Deadline Date] will keep "
                    "everything on schedule.\n\n"
                    "Kind regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check your album lab's current holiday cutoff dates or price changes before referencing them."
            },
            {
                "num": "34",
                "title": "Closing the Loop With an Unresponsive Lead or Past Client",
                "situation": "A client has gone silent after multiple follow-ups and you need to close out your pending task cleanly.",
                "when_to_use": "Send as a final polite touchpoint before archiving a thread.",
                "subject": "Checking in one last time — [Topic]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I know how full inboxes get, so I'm sending one final check-in regarding [topic, e.g., your wedding album / "
                    "inquiry for Wedding Date / contract signature].\n\n"
                    "I'll go ahead and close out this reminder on my end for now so I'm not cluttering your inbox. "
                    "Whenever you're ready to pick things back up, simply reply to this email and I'll be happy to help "
                    "(pending current availability / pricing at that time).\n\n"
                    "Wishing you all the best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "The 'closing out my file' framing consistently gets more replies than another 'just bumping this up!' email."
            },
        ],
    },
    {
        "id": 10,
        "name": "Additional Hours and Overtime",
        "description": "Clear communication before, during, and after the wedding when timelines run late or coverage needs extending.",
        "templates": [
            {
                "num": "35",
                "title": "Informing a Client About Overtime Rate Before the Wedding",
                "situation": "While reviewing the timeline, you see it runs longer than the hours booked in their package.",
                "when_to_use": "Send 2–4 weeks before the wedding when spotting a coverage gap.",
                "subject": "Timeline check: Coverage hours for [Wedding Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for sending over your updated timeline! It's shaping up to be such a wonderful day.\n\n"
                    "I noticed your current schedule runs from [Start Time] to [End Time], which is [Total Hours] hours — "
                    "[Extra Hours] hour(s) longer than the [Booked Hours] hours included in [Package Name].\n\n"
                    "We have two easy options:\n"
                    "1. Add [Extra Hours] hour(s) of coverage now at [Overtime Rate per hour] so nothing at the end of the night is missed.\n"
                    "2. Adjust the start or end time slightly so everything fits comfortably inside your existing [Booked Hours]-hour window.\n\n"
                    "Let me know which option feels right for you, and I'll update your timeline accordingly!\n\n"
                    "Thanks so much,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Catching a coverage gap before the wedding prevents awkward conversations on the dance floor."
            },
            {
                "num": "36",
                "title": "Following Up With an Overtime Invoice After the Wedding Day",
                "situation": "The couple asked you to stay late on the wedding night (approved per contract) and now you are billing the extra hour(s).",
                "when_to_use": "Send within a few days of the wedding while the request is fresh in everyone's mind.",
                "subject": "Invoice for additional wedding day coverage — [Wedding Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you again for letting me be part of such an unforgettable celebration on [Wedding Date] — "
                    "the energy on the dance floor was incredible!\n\n"
                    "As confirmed with you on the evening of the wedding, I stayed an extra [Extra Hours] hour(s) past our "
                    "scheduled [Scheduled End Time] end time to capture [brief highlight, e.g., the final speeches / sparkler exit]. "
                    "Per [Contract Clause], additional coverage is billed at [Overtime Rate] per hour.\n\n"
                    "Here is the link for Invoice #[Invoice Number] ([Total Amount], due [Due Date]):\n"
                    "[Payment Link]\n\n"
                    "I can't wait to share your sneak peeks very soon!\n\n"
                    "Talk soon,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Always get verbal/text confirmation from the couple or planner before staying into billable overtime."
            },
            {
                "num": "37",
                "title": "Responding to a Client Who Disputes an Overtime Charge",
                "situation": "A client questions why they received an overtime invoice after the wedding.",
                "when_to_use": "Send calmly with factual timestamps and contract references.",
                "subject": "Re: Overtime invoice #[Invoice Number]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thanks for reaching out — I'm happy to clarify the invoice!\n\n"
                    "Your contracted coverage window for [Wedding Date] was [Start Time] to [Scheduled End Time] ([Booked Hours] hours). "
                    "Because [timeline item, e.g., dinner / speeches / exit] ran later than planned, [you / your planner] asked me to "
                    "remain until [Actual End Time] to capture those moments — which added [Extra Hours] hour(s) of coverage.\n\n"
                    "Per [Contract Clause], overtime is billed at [Overtime Rate] per hour. I'm glad I was able to stay and capture "
                    "the rest of the celebration for you! Please let me know if you have any other questions about the invoice:\n"
                    "[Payment Link]\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Keep records of camera timestamps and day-of text approvals so your facts are indisputable."
            },
        ],
    },
]
