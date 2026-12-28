# -*- coding: utf-8 -*-
"""Templates Part 3: Categories 11 to 15 (Templates 38 to 53)."""

CATEGORIES_PART3 = [
    {
        "id": 11,
        "name": "Album and Print Disagreements",
        "description": "Handling color-calibration disputes, third-party lab quality issues, and post-approval album changes.",
        "templates": [
            {
                "num": "38",
                "title": "Explaining Why Third-Party Prints Look Different From Your Gallery",
                "situation": "A client printed photos at a consumer drugstore or budget online lab and complains that the colors look dark, orange, or washed out.",
                "when_to_use": "Send when a client blames your editing for a cheap print lab's color cast.",
                "subject": "Re: Print colors from [Third-Party Lab]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for letting me know — I know how disappointing it is when prints don't look like the images on your screen!\n\n"
                    "All of your wedding photos are edited on a color-calibrated professional monitor. Unfortunately, many consumer "
                    "print labs apply automatic 'auto-correct' filters and use lower-grade paper/inks that can shift skin tones, "
                    "darks, and contrast unpredictably.\n\n"
                    "If you'd like results that stay closer to the gallery look, ordering through my professional lab inside your gallery "
                    "([Gallery Link]) is designed to reproduce the images consistently — though minor variations can still occur "
                    "across papers, inks, and screens. I can also share a couple of consumer labs that let you turn off auto-color correction.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Avoid mocking the lab they chose. Educate gently and position your pro lab as the easiest fix."
            },
            {
                "num": "39",
                "title": "Setting Limits on Excessive Album Revision Rounds",
                "situation": "A client keeps requesting endless layout swaps beyond the revision rounds included in your album package.",
                "when_to_use": "Send before starting an extra revision round so fees are approved upfront.",
                "subject": "Re: Additional album design revisions",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm glad we're getting your wedding album closer to exactly how you envision it! I wanted to share a quick note "
                    "that your package includes [Included Rounds] rounds of revisions, which we've now completed.\n\n"
                    "I'm very happy to keep refining the layout for you! Any additional revision rounds are billed at [Revision Fee] "
                    "per round so I can dedicate the extra design time needed. Before I start these next swaps, could you confirm "
                    "you're comfortable with that fee and send your complete list of changes in one message?\n\n"
                    "All my best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check your album contract/guide to confirm the exact number of included revision rounds before quoting a fee."
            },
            {
                "num": "40",
                "title": "Responding to a Request to Change an Album After Print Approval",
                "situation": "A client approved their album proof, it has already been sent to the print lab, and now they want to swap photos.",
                "when_to_use": "Send immediately after checking whether your print lab can still halt production.",
                "subject": "Re: Album change request — Order #[Order Number]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for reaching out right away! I checked with my print lab immediately after receiving your note.\n\n"
                    "[Option A — If already in production:] Because the album entered production on [Production Date] following your "
                    "written approval on [Approval Date], the lab is no longer able to cancel or modify the file. If you'd like to "
                    "order a revised copy, I can request their reprint quote for you.\n\n"
                    "[Option B — If caught in time:] Good news — the order hasn't printed yet, so I've paused it temporarily. "
                    "Updating the layout will incur a [Change Fee, if applicable] and shift your estimated delivery window to [New Date]. "
                    "Please confirm you'd like me to proceed!\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Delete whichever option ([Option A] or [Option B]) doesn't apply before sending."
            },
        ],
    },
    {
        "id": 12,
        "name": "Guest Behaviour and Interference",
        "description": "Tactful ways to address unplugged ceremonies, intrusive guests, and stepping-into-the-aisle concerns.",
        "templates": [
            {
                "num": "41",
                "title": "Encouraging an Unplugged Ceremony Before the Wedding",
                "situation": "You want to proactively recommend an unplugged ceremony to avoid guests blocking key moments with phones or tablets.",
                "when_to_use": "Send during pre-wedding planning when finalizing the ceremony timeline.",
                "subject": "A quick tip for your ceremony photos!",
                "body": (
                    "Hi [Client Name],\n\n"
                    "As we put the finishing touches on your ceremony timeline, I wanted to share a quick suggestion that makes a "
                    "huge difference in wedding photos: having your officiant make a brief 'unplugged ceremony' announcement right "
                    "before the processional.\n\n"
                    "When guests tuck phones and cameras away for those 20 minutes, everyone stays fully present — and your photos "
                    "feature smiling faces instead of glowing screens blocking the aisle or your first kiss.\n\n"
                    "Totally up to you, of course! If you'd like a short one-sentence script your officiant can read, let me know "
                    "and I'll gladly send one over.\n\n"
                    "Warmly,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Frame it around guest presence and cleaner photos — never complain about past weddings."
            },
            {
                "num": "42",
                "title": "Addressing a Guest Who Blocked Key Ceremony Shots",
                "situation": "After the wedding, a client asks why a phone, iPad, or guest camera appears in key ceremony photos.",
                "when_to_use": "Send calmly when explaining why a shot was obstructed without sounding bitter toward their loved ones.",
                "subject": "Re: Ceremony photos from [Wedding Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I completely understand why you're asking about [specific shot, e.g., the processional / first kiss]! "
                    "I reviewed my frames from that moment, and unfortunately a guest stepped into the aisle with a [phone/camera] "
                    "just as it happened, which partially blocked my direct line of sight.\n\n"
                    "I moved quickly to grab the cleanest alternative angle possible, and I've included the best frame from that "
                    "sequence in your gallery. If you'd like, I can also share an honest quote for whether [minor object removal] "
                    "is cleanly possible on that specific image.\n\n"
                    "Take care,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Keep the tone matter-of-fact. Never insult the couple's guest, even if they were genuinely disruptive."
            },
            {
                "num": "43",
                "title": "Setting Boundaries Around a Guest Acting as an 'Amateur Second Shooter'",
                "situation": "A couple mentions a relative or friend plans to bring a DSLR camera and shoot alongside you all day.",
                "when_to_use": "Send before the wedding to protect your workflow and the couple's primary photos.",
                "subject": "Quick coordination note about family cameras on [Wedding Date]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thanks for letting me know that [Guest Name] enjoys photography and plans to bring their camera!\n\n"
                    "I love welcoming enthusiastic guests, and I also want to keep your primary coverage clear and distraction-free. "
                    "During the ceremony processional, vows, first kiss, and posed portraits, could you ask [Guest Name] to keep the "
                    "aisle and my immediate line of sight clear — for example, remaining seated during the ceremony and stepping aside "
                    "during directed portraits so flashes or extra cameras don't pull your attention in two directions?\n\n"
                    "A quick friendly heads-up before the wedding helps everyone feel comfortable on the day. Thank you!\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check whether your contract includes an exclusivity / 'sole photographer' clause before citing it."
            },
        ],
    },
    {
        "id": 13,
        "name": "Contract and Policy Boundaries",
        "description": "Firm, calm scripts for unsigned agreements, third-party payer boundaries, and policy exceptions.",
        "templates": [
            {
                "num": "44",
                "title": "Requiring a Signed Contract Before Holding a Date",
                "situation": "An inquiry says 'We're definitely booking you!' and asks you to hold their date without signing or paying the retainer.",
                "when_to_use": "Send politely whenever someone wants a verbal hold while other inquiries could arrive.",
                "subject": "How to officially lock in [Wedding Date]!",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm so excited to hear you'd like to move forward for [Wedding Date]! I can't wait to celebrate with you both.\n\n"
                    "To keep things fair for all inquiring couples, dates are only officially reserved once both the signed agreement "
                    "and booking retainer ([Retainer Amount]) are received. Until those are complete, [Wedding Date] remains open "
                    "on my calendar.\n\n"
                    "You can review, sign, and submit your retainer right here in just a couple of minutes:\n"
                    "[Booking Link]\n\n"
                    "Let me know if you have any questions while looking it over!\n\n"
                    "Best regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Never take a wedding date off your calendar on a verbal promise alone."
            },
            {
                "num": "45",
                "title": "Communicating Through the Couple When a Parent Pays the Invoice",
                "situation": "A parent or relative is paying for the wedding and begins making demands or requesting changes without the couple's approval.",
                "when_to_use": "Send diplomatically to keep the couple as your primary decision-maker.",
                "subject": "Re: Updates for [Couple's Names]'s wedding",
                "body": (
                    "Hi [Parent / Payer Name],\n\n"
                    "Thank you so much for your note and for your generosity in supporting [Couple's Names]'s wedding day!\n\n"
                    "Because our signed agreement is directly with [Couple's Names], I coordinate all creative decisions, timeline "
                    "changes, and gallery delivery directly with them so nothing gets miscommunicated or overlooked. "
                    "I've copied [Couple's Names] here so we can review your request together and confirm how they'd like to proceed.\n\n"
                    "With thanks,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Always check who signed the contract — your client is the signatory, even when someone else wrote the check."
            },
            {
                "num": "46",
                "title": "Holding Firm on a Contract Clause a Client Asks to Remove",
                "situation": "Before signing, a prospective client asks to delete a standard clause (such as copyright, model release, or liability limits).",
                "when_to_use": "Send calmly — distinguishing between clauses you can modify (like a privacy/model release) and core protections you keep.",
                "subject": "Re: Question about [Contract Clause] in our agreement",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for reading the agreement carefully and asking about [Contract Clause]! I'm always glad when couples "
                    "take the time to understand every section.\n\n"
                    "[Option A — Core clause you cannot remove:] Under my studio's agreement and policies, I'm not able to remove "
                    "[Contract Clause], as it keeps expectations clear for both sides.\n\n"
                    "[Option B — Flexible clause, e.g., portfolio privacy:] I completely understand valuing your privacy! While I keep "
                    "the core agreement intact, I'm happy to add a simple note confirming I won't share your photos publicly on social media "
                    "or my website without your permission.\n\n"
                    "Let me know if you have any other questions before signing.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Delete the unused option. If a client requests substantial legal rewrites, consult an attorney before agreeing."
            },
        ],
    },
    {
        "id": 14,
        "name": "Delivery Delays and Misunderstandings",
        "description": "Proactive, transparent updates when your editing queue falls behind or clients ask 'Are they ready yet?' too early.",
        "templates": [
            {
                "num": "47",
                "title": "Proactively Notifying a Client That Their Gallery Will Be Late",
                "situation": "Due to illness, family emergency, or peak-season backlog, you won't hit your quoted gallery delivery date.",
                "when_to_use": "Send BEFORE the promised delivery date passes — proactive transparency builds far more trust than waiting.",
                "subject": "Quick update on your wedding gallery timeline",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I know how eagerly you've been waiting to see your full wedding gallery, and I wanted to reach out ahead of "
                    "[Original Delivery Date] with an honest update.\n\n"
                    "Due to [brief, honest reason — e.g., an unexpected delay in my editing queue / a short illness this week], "
                    "I'll need a little extra time to finish editing your photos with the care they deserve. My updated delivery date "
                    "is now [New Delivery Date].\n\n"
                    "I truly appreciate your patience while I wrap up these final touches. As a small thank-you, I'm attaching/sharing "
                    "[optional: a few extra sneak peeks here: Sneak Peek Link].\n\n"
                    "Thank you,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Give a realistic new date you are confident you can beat — never miss a second promised date."
            },
            {
                "num": "48",
                "title": "Responding to 'Are Our Photos Ready Yet?' Before the Delivery Window",
                "situation": "A client emails asking for their photos days or weeks before your contracted turnaround window is up.",
                "when_to_use": "Send warmly to reassure them without feeling pressured to rush editing.",
                "subject": "Re: Status of your wedding gallery!",
                "body": (
                    "Hi [Client Name],\n\n"
                    "It makes me so happy how excited you are to see everything! Your wedding was such a joy to photograph.\n\n"
                    "Your gallery is safely backed up and moving right along in my editing queue. As outlined in our agreement, "
                    "my standard turnaround time is [Delivery Window], putting your estimated delivery around [Delivery Date].\n\n"
                    "I'll email you the very moment your gallery goes live so you're the first to know! Thanks so much for your patience "
                    "in the meantime.\n\n"
                    "Kind regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Never apologize for taking the exact amount of time agreed to in your contract."
            },
            {
                "num": "49",
                "title": "Clarifying a Misunderstanding Over Sneak Peeks vs. Full Gallery",
                "situation": "A client mistakes the teaser/sneak peek link for their full wedding gallery and worries photos are missing.",
                "when_to_use": "Send immediately to calm unnecessary panic.",
                "subject": "Re: Your sneak peek link (full gallery is still coming!)",
                "body": (
                    "Hi [Client Name],\n\n"
                    "No worries at all — I'm glad you checked in! The link you received is just your **sneak peek** collection "
                    "([Sneak Peek Count] highlights), not your complete wedding gallery.\n\n"
                    "The rest of your images — approximately [Estimated Full Count] photos in total — are still being carefully "
                    "edited and will be delivered by [Full Delivery Date]. I'll send a separate email with the full gallery link "
                    "as soon as everything is ready!\n\n"
                    "All the best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Consider adding '(Sneak Peek Only)' to the subject line of future teaser emails to prevent this mix-up."
            },
        ],
    },
    {
        "id": 15,
        "name": "Difficult Conversations After the Wedding",
        "description": "Long-tail boundaries for expired galleries, credit/tagging issues, negative reviews, and parting ways gracefully.",
        "templates": [
            {
                "num": "50",
                "title": "Responding to a Request to Re-Open an Expired Gallery",
                "situation": "A client contacts you months or years later asking for their wedding gallery after the expiration date.",
                "when_to_use": "Send after checking whether you still retain their edited files in your archive.",
                "subject": "Re: Re-opening your wedding gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "So lovely to hear from you! I checked my archive and [Option A — found your edited gallery safely stored / "
                    "Option B — confirmed that the files are no longer stored online].\n\n"
                    "[If Option A:] Because the gallery expired on [Expiration Date], reactivating and re-hosting it requires pulling "
                    "files from offline backup storage. I can re-open your gallery for [Duration, e.g., 30 days] for a [Reactivation Fee] "
                    "archival fee. Just let me know if you'd like me to send the invoice and get it back online for you!\n\n"
                    "[If Option B:] Per [Contract Clause], galleries are archived for [Retention Period]. Unfortunately, I'm no longer "
                    "able to retrieve those files after that window.\n\n"
                    "Warmly,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Verify your contract's gallery expiration and archival retention terms before quoting a fee or confirming deletion."
            },
            {
                "num": "51",
                "title": "Asking for Photo Credit — or Requesting Unfiltered Images",
                "situation": "A client, vendor, or publication posts your images without credit (Option A) or applies heavy filters while tagging your studio (Option B).",
                "when_to_use": "Send privately via email or DM — choose only the option that matches your situation.",
                "subject": "Quick note about your recent wedding photo post",
                "body": (
                    "[OPTION A — Requesting Photo Credit]\n"
                    "Hi [Name],\n\n"
                    "It made my day seeing you share photos from [Couple's Names]'s wedding! Would you mind adding a quick photo credit "
                    "(@[Your Handle] or [Your Business Name]) in the caption when you have a moment? I really appreciate it!\n\n"
                    "Thanks so much,\n[Your Name]\n\n"
                    "— — —\n\n"
                    "[OPTION B — Requesting Original Unfiltered Images]\n"
                    "Hi [Name],\n\n"
                    "Thank you for sharing images from [Couple's Names]'s wedding! Because added filters change the finished look of my "
                    "work, I'd really appreciate it if you could share the original edited files without extra filters whenever my studio "
                    "is tagged or credited.\n\n"
                    "Thank you for understanding,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Copy only Option A or Option B (never both together). Remove the option label before sending."
            },
            {
                "num": "52",
                "title": "Responding Calmly to a Negative Online Review",
                "situation": "A client posts a critical public review on Google, The Knot, or WeddingWire.",
                "when_to_use": "Pause, review the situation carefully, and respond publicly once you are calm and objective.",
                "subject": "N/A — Public review response",
                "body": (
                    "Thank you for sharing your feedback. We're sorry to hear that parts of your experience didn't match what you were "
                    "hoping for. Our studio values clear communication and aims to handle every wedding with care.\n\n"
                    "To respect client privacy, we don't discuss specific account details in public reviews. We'd welcome the chance "
                    "to speak with you directly at [Studio Email / Contact Method] so we can review your concerns one-on-one.\n\n"
                    "— [Your Name], [Studio Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Public responses are visible to prospective clients. Never share private details, argue, admit liability, or make promises publicly. Pause and review the situation before replying."
            },
            {
                "num": "53",
                "title": "Gracefully Parting Ways With a Difficult Client After Delivery",
                "situation": "All contracted deliverables are complete, yet a client keeps sending combative emails or unrealistic demands.",
                "when_to_use": "Send to establish calm, final professional closure once all contractual obligations are fulfilled.",
                "subject": "Final update on your [Wedding Date] photography account",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for your message. I want to confirm that all services and deliverables outlined in our signed agreement "
                    "dated [Contract Date] — including [Hours] of wedding coverage and your delivered gallery of [Number] edited images — "
                    "are now complete.\n\n"
                    "I understand we see a few things differently, and I respect your perspective. At this point, there are no further "
                    "changes or deliverables remaining under our agreement, so I am closing out this file on my end.\n\n"
                    "I truly wish you both happiness and all the best in this next chapter.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Keep this final email short, non-argumentative, and completely closed. Save all correspondence for your records."
            },
        ],
    },
]
