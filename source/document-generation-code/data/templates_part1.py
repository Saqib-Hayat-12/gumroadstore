# -*- coding: utf-8 -*-
"""Templates Part 1: Categories 1 to 5 (Templates 01 to 20)."""

CATEGORIES_PART1 = [
    {
        "id": 1,
        "name": "Late Payments and Overdue Invoices",
        "description": "Calm, structured reminders to recover overdue balances without awkwardness or damaged goodwill.",
        "templates": [
            {
                "num": "01",
                "title": "Friendly First Reminder (1–3 Days Past Due)",
                "situation": "A client has missed a scheduled payment due date by a few days, likely due to an oversight during wedding planning.",
                "when_to_use": "Send 1 to 3 business days after the due date listed on your invoice.",
                "subject": "Quick reminder: Invoice #[Invoice Number] for your [Wedding Date] wedding",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I hope wedding planning is going smoothly this week! I'm reaching out with a quick note that "
                    "Invoice #[Invoice Number] for [Amount], originally due on [Due Date], is still showing as open on our end.\n\n"
                    "Things get busy fast leading up to a wedding, so I wanted to make sure the reminder didn't get buried in your inbox. "
                    "You can view and settle the balance directly here:\n"
                    "[Payment Link]\n\n"
                    "If you've already submitted payment in the last day or two, please feel free to disregard this email and let me know "
                    "so I can match it to your account. Thank you!\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": "Warm Alternative",
                "alt_body": (
                    "Hi [Client Name], just a gentle nudge on Invoice #[Invoice Number] ([Amount], due [Due Date]) as we get closer to "
                    "[Wedding Date]. Here's the direct link whenever you have a spare minute: [Payment Link]. Let me know if you have any "
                    "questions or need me to resend anything!"
                ),
                "note": "Keep this first reminder light and assume good intent. Verify your payment processor hasn't already received a pending bank transfer before sending."
            },
            {
                "num": "02",
                "title": "Second Overdue Notice (7 Days Past Due)",
                "situation": "The first friendly reminder went unanswered and the invoice is now one week overdue.",
                "when_to_use": "Send 7 days after the original due date if payment still has not cleared.",
                "subject": "Follow-up: Invoice #[Invoice Number] — past due",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm following up on my note from [First Reminder Date] regarding Invoice #[Invoice Number] for [Amount], "
                    "which was due on [Due Date]. As of today, the balance remains unpaid.\n\n"
                    "To keep your booking and upcoming planning schedule on track, please complete payment by [New Payment Date] "
                    "using the link below:\n"
                    "[Payment Link]\n\n"
                    "If there is an issue with the payment link or you'd like to discuss an update regarding this invoice, "
                    "please reply directly so we can sort it out right away.\n\n"
                    "Best regards,\n[Your Name]"
                ),
                "alt_label": "Firm Alternative",
                "alt_body": (
                    "Hi [Client Name], Invoice #[Invoice Number] ([Amount]) is now seven days past due. Please note that under "
                    "[Contract Clause] of our agreement, timely payment is required to keep your scheduled milestones active. "
                    "Please submit payment by [New Payment Date] here: [Payment Link], or reply today to confirm when payment will be sent."
                ),
                "note": "Double-check whether your contract specifies a grace period or late fee before mentioning any consequences."
            },
            {
                "num": "03",
                "title": "Final Notice Before Late Fee or Work Pause",
                "situation": "Multiple reminders have been sent and the invoice is significantly overdue.",
                "when_to_use": "Send only after checking your signed contract for exact late-fee or work-pause terms.",
                "subject": "Action required: Overdue Invoice #[Invoice Number] ([Amount])",
                "body": (
                    "Hi [Client Name],\n\n"
                    "This is a final reminder regarding Invoice #[Invoice Number] in the amount of [Amount], which was due on [Due Date]. "
                    "I have not yet received payment or a reply to my previous messages sent on [Previous Reminder Dates].\n\n"
                    "Per [Contract Clause] of our signed agreement, [state exact contract consequence, e.g., a late fee of Amount applies / "
                    "editing or gallery delivery will remain paused] if the balance is not settled by [Final Deadline Date].\n\n"
                    "You can complete the payment here:\n"
                    "[Payment Link]\n\n"
                    "If something unexpected has come up, please reply before [Final Deadline Date] so we can address it together.\n\n"
                    "Sincerely,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Do not threaten late fees or pausing services unless those terms are explicitly written in your signed agreement. If unsure, verify your contract first."
            },
            {
                "num": "04",
                "title": "Pausing Pre-Wedding Work or Gallery Delivery Due to Non-Payment",
                "situation": "The final deadline has passed and you need to formally notify the client that work or delivery is on hold.",
                "when_to_use": "Send immediately after your stated final deadline passes, provided your contract permits pausing work.",
                "subject": "Update on your [Wedding Date] account — action needed",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Because Invoice #[Invoice Number] for [Amount] (due [Due Date]) remains unpaid, I am temporarily placing "
                    "[specific item, e.g., final gallery delivery / album design / timeline preparation] on hold in accordance with "
                    "[Contract Clause] of our agreement.\n\n"
                    "As soon as the balance is cleared, I will immediately resume [specific item] and confirm your updated timeline. "
                    "You can make payment here:\n"
                    "[Payment Link]\n\n"
                    "I appreciate your prompt attention to this and look forward to moving forward once the account is settled.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Keep this email completely factual and emotion-free. Never withhold items in a way that violates your contract or local consumer laws."
            },
            {
                "num": "05",
                "title": "Responding to a Request to Delay the Final Payment",
                "situation": "A client emails before the due date asking to pay after the wedding or in a later installment.",
                "when_to_use": "Use when you want to either politely decline the delay or set clear written conditions for an exception.",
                "subject": "Re: Payment schedule for Invoice #[Invoice Number]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for letting me know ahead of time — I appreciate you reaching out rather than leaving it to the last minute.\n\n"
                    "Because my schedule and production workflow are built around the payment terms outlined in [Contract Clause] of our agreement, "
                    "I'm unable to move the final balance past [Wedding Date / Due Date]. Keeping the invoice settled before the wedding ensures "
                    "both of us can focus entirely on enjoying your day.\n\n"
                    "Please let me know if splitting the remaining [Amount] into [Number] payments between now and [Due Date] would make things easier. "
                    "Otherwise, you can settle the balance here:\n"
                    "[Payment Link]\n\n"
                    "Warmly,\n[Your Name]"
                ),
                "alt_label": "Firm Alternative (No Installments)",
                "alt_body": (
                    "Hi [Client Name], thank you for reaching out. Unfortunately, I'm not able to defer payment past [Due Date]. "
                    "Our agreement ([Contract Clause]) requires the full balance to be settled prior to [Milestone]. Please complete payment "
                    "here by [Due Date]: [Payment Link]."
                ),
                "note": "Only offer split installments if you are genuinely willing to track them and confirm the adjusted dates in writing."
            },
        ],
    },
    {
        "id": 2,
        "name": "Discounts and Price Negotiations",
        "description": "Confident ways to hold your pricing, handle budget gaps, and respond to family or friend discount requests.",
        "templates": [
            {
                "num": "06",
                "title": "Declining a General Discount Request",
                "situation": "An inquiring or prospective client asks directly if you can lower your package price or offer a discount.",
                "when_to_use": "Send when you want to hold your pricing firmly while keeping the door open warmly.",
                "subject": "Re: [Wedding Date] wedding photography pricing",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you so much for your note and for considering me to photograph your wedding at [Venue]! "
                    "I'm really excited about the vision you shared.\n\n"
                    "My rates are fixed across all couples so that every wedding receives the same level of preparation, coverage, "
                    "and editing care — so I'm not able to offer a discount on [Package Name].\n\n"
                    "That said, if you're working within a specific budget of [Target Budget, if shared], I'd be happy to look at "
                    "adjusting the scope of coverage — such as fewer hours or removing [optional add-on] — to find a package that fits comfortably. "
                    "Let me know if you'd like me to send over that option!\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": "Firm Alternative",
                "alt_body": (
                    "Hi [Client Name], thank you for asking. My pricing reflects the full scope of time, equipment, and post-production "
                    "included in [Package Name], so my rates are non-negotiable. If you decide [Package Name] is a fit, I'd love to send "
                    "the booking link whenever you're ready."
                ),
                "note": "Avoid justifying your price with personal expenses. Keep the focus on value, consistency, and adjusting scope instead of lowering rates."
            },
            {
                "num": "07",
                "title": "Responding to 'Another Photographer Is Cheaper'",
                "situation": "A couple compares your quote to a lower-priced photographer and hints you should match it.",
                "when_to_use": "Send when a lead tries to use a competitor's quote as leverage.",
                "subject": "Re: Your wedding photography quote",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for being upfront with me — choosing a wedding photographer is a big decision, and comparing options "
                    "is completely natural.\n\n"
                    "Every photographer structures their experience, coverage, backup systems, and editing style differently, "
                    "so I don't price-match other quotes. My pricing reflects the specific approach and service I provide in [Package Name].\n\n"
                    "If the other photographer's work and style feel like the right fit for you, I truly wish you both an amazing wedding day! "
                    "If you'd like to move forward with me for [Wedding Date], just let me know and I'll be glad to send over the agreement.\n\n"
                    "All the best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Never speak negatively about another photographer's work or pricing. Staying gracious builds trust and protects your reputation."
            },
            {
                "num": "08",
                "title": "Responding to a 'Friends and Family' Discount Request",
                "situation": "A friend, acquaintance, or referral asks for a heavily discounted rate because of a personal connection.",
                "when_to_use": "Send when you need to protect your business rates without straining a personal relationship.",
                "subject": "Re: Photographing your wedding on [Wedding Date]!",
                "body": (
                    "Hi [Client Name],\n\n"
                    "It means so much that you thought of me for your wedding! I'd love to be part of celebrating with you.\n\n"
                    "Because wedding photography is my business and every weekend date takes significant preparation and editing time, "
                    "I keep my standard rates consistent for everyone — [optional: though I do offer a small [X]% courtesy / complimentary "
                    "[small perk] for close friends and family].\n\n"
                    "There is zero pressure at all if you'd rather go another direction or hire someone else so I can simply attend as a guest. "
                    "Either way, I'm so happy for you both!\n\n"
                    "Thank you,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Only include the optional bracketed courtesy if you actually intend to offer it. Make sure your rates stay sustainable."
            },
            {
                "num": "09",
                "title": "Declining a Request to Bundle Free Extras to 'Justify the Price'",
                "situation": "A client accepts the price number but asks you to throw in a free engagement shoot, album, or extra hour.",
                "when_to_use": "Use when a client tries to negotiate through free add-ons instead of a cash discount.",
                "subject": "Re: [Package Name] inclusions",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm so glad to hear you're excited about [Package Name]! I wanted to clarify that [Requested Add-On] is priced "
                    "separately at [Add-On Price] because it involves dedicated time, preparation, and editing outside of the base package.\n\n"
                    "I keep my packages priced transparently so every couple only pays for what they actually want. "
                    "If you'd like to include [Requested Add-On], I'm happy to add it to your proposal now — or you can always add it "
                    "later once your plans are finalized.\n\n"
                    "Let me know how you'd like to proceed!\n\n"
                    "Kind regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Offering to let them add the item later preserves flexibility without discounting your work upfront."
            },
        ],
    },
    {
        "id": 3,
        "name": "Requests for Free Extra Work",
        "description": "Polite, clear boundaries when clients ask for unquoted edits, rush turnarounds, or extra coverage at no charge.",
        "templates": [
            {
                "num": "10",
                "title": "Declining Free Heavy Photoshop or Retouching Requests",
                "situation": "A client asks you to remove backgrounds, slim bodies, swap heads, or perform extensive retouching on multiple photos for free.",
                "when_to_use": "Send when requests go beyond your standard color-grading and light blemish retouching.",
                "subject": "Re: Editing requests for your wedding gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for sending over those photo notes! My standard wedding editing covers color, exposure, cropping, "
                    "and natural-looking adjustments across your gallery.\n\n"
                    "Detailed retouching such as [specific request, e.g., object removal / head swaps / advanced retouching] "
                    "requires specialized editing time outside of the included package. I'm happy to complete those edits at "
                    "[Rate, e.g., $XX per image / $XX per hour].\n\n"
                    "If you'd like to move forward, just confirm which image numbers you'd like included and I'll send a quick quote "
                    "and timeline before getting started.\n\n"
                    "Thanks so much,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Define clearly what 'standard editing' includes according to your own contract and workflow."
            },
            {
                "num": "11",
                "title": "Charging for a Free Rush Delivery Request",
                "situation": "A client asks for their full gallery weeks ahead of your quoted turnaround time without paying a rush fee.",
                "when_to_use": "Use when you either want to offer a paid rush option or decline the early deadline politely.",
                "subject": "Re: Gallery delivery timeline",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I know how exciting it is to relive the day, and I can't wait to share your full gallery with you! "
                    "Because each wedding is edited carefully in the order it was photographed, my standard delivery window is "
                    "[Standard Delivery Window, e.g., X weeks], which puts your gallery around [Delivery Date].\n\n"
                    "If you need the full gallery prioritized earlier, I do offer an expedited editing option for [Rush Fee] "
                    "with delivery by [Expedited Date] (subject to current schedule availability). Alternatively, I'm happy to keep "
                    "your place in the standard queue at no extra cost.\n\n"
                    "Let me know which option works best for you!\n\n"
                    "Talk soon,\n[Your Name]"
                ),
                "alt_label": "When Rush Editing Isn't Available",
                "alt_body": (
                    "Hi [Client Name], I completely understand how eager you are to see everything! Right now my editing queue is full, "
                    "so I'm not able to speed up the full gallery ahead of [Delivery Date]. I'll be sure to send it over the moment it's ready."
                ),
                "note": "Never promise a rush date you cannot comfortably hit during peak wedding season."
            },
            {
                "num": "12",
                "title": "Declining a Free Rehearsal Dinner or Brunch Add-On",
                "situation": "A client casually asks if you can 'pop by' the rehearsal dinner or farewell brunch for free.",
                "when_to_use": "Send promptly so expectations don't solidify around unpaid extra days.",
                "subject": "Re: [Rehearsal Dinner / Farewell Brunch] coverage",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Your [rehearsal dinner / farewell brunch] sounds like it's going to be so much fun!\n\n"
                    "Because coverage for separate events requires dedicated travel, gear prep, shooting, and editing time outside of "
                    "your wedding day package, it isn't included in [Package Name]. If you'd like me to photograph it, I'd be happy to add "
                    "[Hours] of coverage for [Add-On Price], which includes [Number] edited images.\n\n"
                    "Just let me know if you'd like me to check my availability and send over an addendum for that event!\n\n"
                    "All my best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check your calendar before offering the add-on so you don't accidentally commit to a date you've already booked."
            },
            {
                "num": "13",
                "title": "Handling Extra Requests for 'Just a Few More' Unlisted Edits",
                "situation": "After gallery delivery, a client repeatedly asks for additional alternate edits (black-and-white versions, crops, filter tweaks) beyond what was agreed.",
                "when_to_use": "Use when small courtesy tweaks are turning into ongoing unpaid labor.",
                "subject": "Re: Additional gallery edit requests",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm glad you're enjoying your wedding gallery! I'm happy to help with a couple of small adjustments as a courtesy, "
                    "and I wanted to note that additional custom edits — such as [specific requests] — fall outside our standard package.\n\n"
                    "For any further custom variations beyond this round, I charge [Rate] to cover the extra editing and export time. "
                    "Please send over your complete final list so I can confirm any applicable cost before making the changes.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Asking for one 'complete final list' prevents endless drip-fed revision emails."
            },
        ],
    },
    {
        "id": 4,
        "name": "Raw Image Requests",
        "description": "Clear, respectful explanations for declining RAW/unretouched files or quoting a buyout if you offer one.",
        "templates": [
            {
                "num": "14",
                "title": "Politely Declining a Request for All RAW Files",
                "situation": "A client asks for the unedited RAW files from their wedding, often because they want to edit them themselves or see every single click.",
                "when_to_use": "Send when your policy is not to release RAW files under any circumstances.",
                "subject": "Re: Request for RAW wedding files",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for reaching out! I completely understand being curious about everything from your wedding day.\n\n"
                    "As part of my studio policy ([Contract Clause]), I don't release unedited RAW files. RAW files are unfinished "
                    "digital negatives that don't reflect the color, lighting, or quality standards of my finished work — and delivering "
                    "only curated, fully edited images ensures every photo in your gallery looks its very best.\n\n"
                    "If there is a specific moment from the day that you're hoping to see in your gallery, please let me know! "
                    "I'm always happy to take a second look through my archive and see if there's an additional photo I can edit for you.\n\n"
                    "Warmly,\n[Your Name]"
                ),
                "alt_label": "Firm Alternative",
                "alt_body": (
                    "Hi [Client Name], per [Contract Clause] of our agreement, unedited RAW files are not included in our wedding packages "
                    "and are not released. All keeper images from your day have been carefully culled and edited in your delivered gallery."
                ),
                "note": "Check your contract before referencing it. Offering to check for one specific missed moment often completely resolves the request."
            },
            {
                "num": "15",
                "title": "Responding When a Client Wants RAW Files 'Just to Edit in Their Own Filter'",
                "situation": "A client wants the RAWs so a friend, designer, or preset can edit them in a different style.",
                "when_to_use": "Use when a client already has a gallery or is booking and mentions re-editing your work.",
                "subject": "Re: Unedited files & editing style",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thanks for being open about what you're looking for! I completely respect having a personal vision for your photos.\n\n"
                    "Because my editing is a core part of my creative signature and finished product, I don't provide unedited RAW files "
                    "for outside editing or re-filtering. Every image I deliver is finished carefully so it stays consistent with the portfolio "
                    "you booked me for.\n\n"
                    "If there's a particular photo you'd like adjusted slightly — for example, a black-and-white version or a slightly warmer tone — "
                    "I'd be glad to discuss what's possible directly.\n\n"
                    "Take care,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Stay calm and non-defensive. Position your editing consistency as quality control, not control over the client."
            },
            {
                "num": "16",
                "title": "Offering a Paid RAW File Buyout Option (If Your Policy Permits)",
                "situation": "Your studio allows RAW file buyouts for an additional fee and licensing agreement.",
                "when_to_use": "Send only if you actually offer paid RAW buyouts and have a written addendum/license ready.",
                "subject": "Re: RAW file archive option for your wedding",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you for asking! Standard wedding packages cover finished, edited photographs rather than original camera files. "
                    "Exporting, archiving, and providing unedited RAW files requires separate time and clear written terms.\n\n"
                    "If you'd like to request access to the unedited archive from your day, I offer a RAW file buyout option for "
                    "[Buyout Fee]. This covers [brief description, e.g., delivery via download link / hard drive within X weeks] "
                    "along with a brief written addendum clarifying the difference between edited deliverables and unedited files, "
                    "as well as the agreed usage rights and licensing terms.\n\n"
                    "Let me know if you'd like me to send over the details, addendum, and invoice to review.\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check your actual signed contract and applicable copyright or licensing terms before offering a RAW buyout. Consider using a lawyer-reviewed addendum so ownership, permitted uses, and editing expectations are clearly documented."
            },
        ],
    },
    {
        "id": 5,
        "name": "Unrealistic Client Expectations",
        "description": "Gently resetting Pinterest expectations, lighting realities, massive shot lists, and weather constraints.",
        "templates": [
            {
                "num": "17",
                "title": "Resetting Expectations Around a Massive Pinterest Shot List",
                "situation": "A couple sends a 50+ item posed shot list inspired by styled shoots that won't fit their real wedding timeline.",
                "when_to_use": "Send during timeline planning — well before the wedding day.",
                "subject": "Re: Your photo inspiration & wedding timeline",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thank you so much for sharing your inspiration board — I love getting a sense of the vibe and moments that matter most to you!\n\n"
                    "To make sure you actually get to enjoy your wedding day instead of feeling rushed through a checklist, I usually recommend "
                    "treating inspiration boards as a *feel* rather than a shot-for-shot script. On a real wedding day, lighting, timing, and candid "
                    "energy are constantly shifting — and keeping the formal list tight leaves room for the genuine, unscripted moments you'll treasure most.\n\n"
                    "Could you pick your top [Number, e.g., 5–8] absolute must-have photos from the list? I'll prioritize those around our timeline "
                    "and let the rest of the day flow naturally.\n\n"
                    "Best regards,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Frame this around protecting the couple's wedding-day experience rather than making your job easier."
            },
            {
                "num": "18",
                "title": "Explaining Why Your Editing Won't Mimic Another Photographer's Style",
                "situation": "A client sends inspiration photos with a completely different editing style (e.g., moody dark tones vs. bright airy) and asks you to edit like that.",
                "when_to_use": "Send immediately upon noticing a style mismatch so expectations are aligned before shooting.",
                "subject": "Re: Photo style & editing expectations",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Thanks for sending over those reference images! It's always helpful to see what catches your eye.\n\n"
                    "I want to be completely transparent with you: those photos reflect a different editing and lighting style than my own. "
                    "My finished work follows the [describe your style briefly, e.g., warm, true-to-color / soft, editorial] approach shown "
                    "in my portfolio, and I'm not able to replicate another photographer's exact look.\n\n"
                    "If you love my portfolio style for your wedding, I'm excited to deliver that consistency for you! If you have any questions "
                    "before we finalize plans, let's hop on a quick call to make sure we're completely on the same page.\n\n"
                    "With thanks,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Catching a style mismatch before the wedding saves enormous pain after gallery delivery."
            },
            {
                "num": "19",
                "title": "Setting Realistic Expectations for Low-Light or Night Reception Venues",
                "situation": "A client expects bright, sunlit-style photos in a very dark indoor venue or candlelit barn.",
                "when_to_use": "Send during pre-wedding timeline consultation.",
                "subject": "Quick lighting note for [Venue Name]",
                "body": (
                    "Hi [Client Name],\n\n"
                    "I'm really looking forward to photographing your celebration at [Venue Name]! While reviewing the timeline, "
                    "I wanted to share a quick note about lighting so there are no surprises.\n\n"
                    "Because [ceremony / reception space] has limited natural light after [Time], I'll be using professional flash/lighting "
                    "equipment to keep images crisp and well-exposed. Those photos will have an authentic evening atmosphere — richer shadows "
                    "and warm ambient tones — rather than the bright daytime look from outdoor portraits.\n\n"
                    "If you'd love bright natural-light portraits, building in [15–20 minutes] before sunset (around [Sunset Time]) will give us "
                    "the best light of the day. Let me know what you think!\n\n"
                    "Best,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Check the actual sunset time for their wedding date and location before sending."
            },
            {
                "num": "20",
                "title": "Resetting Expectations on Total Number of Delivered Photos",
                "situation": "A client expects 1,500+ photos when your package delivers a curated range (e.g., 500–700).",
                "when_to_use": "Send when a client compares raw click counts or asks for 'every photo taken.'",
                "subject": "Re: Expected photo count for your gallery",
                "body": (
                    "Hi [Client Name],\n\n"
                    "Great question — I'm happy to clarify how gallery curation works! For [Hours] of coverage, your package includes "
                    "approximately [Estimated Count Range] fully edited images.\n\n"
                    "Rather than overwhelming you with duplicates, blinks, or test frames, I carefully curate the strongest images from "
                    "every part of the day so that your gallery tells a complete, cohesive story from start to finish.\n\n"
                    "If there's a particular portion of the day that's extra meaningful to you, let me know ahead of time so I can be sure "
                    "to give it plenty of focus!\n\n"
                    "Thank you,\n[Your Name]"
                ),
                "alt_label": None,
                "alt_body": None,
                "note": "Avoid guaranteeing an exact maximum image count unless your contract specifies one."
            },
        ],
    },
]
