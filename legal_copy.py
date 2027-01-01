"""Legal and policy copy for the bore-dom website.

Terms and Privacy Policy mirror the in-app launch baseline in
bore_dom/lib/screens/legal/legal_screen.dart (version 2026-11-29) and add a
short section covering this website and the interactive demo. Community
Guidelines, Grievance Officer and Account Deletion are the web versions of the
same baseline. Everything here must be reviewed by an Indian lawyer before the
public Play Store launch; see docs/LAUNCH_CHECKLIST.md.
"""

SUPPORT_EMAIL = "hello@boredom.in"
LEGAL_DATE = "29 November 2026"
LEGAL_VERSION = "2026-11-29"

PRIVACY = {
    "slug": "privacy",
    "title": "Privacy Policy",
    "nav": "Privacy Policy",
    "intro": (
        "bore-dom is built to reveal as little about you as possible while still "
        "letting you find people. This policy explains what we collect, why, and "
        "what you can do about it. It covers the bore-dom Android app and this website."
    ),
    "sections": [
        {
            "heading": "1. What we collect",
            "body": [
                "**Account details:** your name, email, mobile number and date of birth. "
                "Your date of birth is used to calculate your age and confirm you are 18+. "
                "Your birthday is not shown.",
                "**Profile content:** exactly two photos, your intro, your Pune area and your "
                "interests. Your email and mobile number are never shown to other members.",
                "**Activity:** the plans you pick each day, invites you send and receive, "
                "connections, messages and read receipts, reports and blocks. We also record "
                "basic technical data needed to run the service, such as device type, app "
                "version and error logs.",
                "**Verification result:** Didit tells us whether your check passed and whether "
                "your age was confirmed. Didit processes your ID images and video on its own "
                "systems. bore-dom does not store your ID images.",
            ],
        },
        {
            "heading": "2. Why we use it",
            "body": [
                "To create your account, verify you are 18+ and a real person, show you people "
                "who share today’s plans, deliver invites and messages, keep the community "
                "safe, and provide support.",
                "To send essential email such as confirmation codes and password resets. We do "
                "not sell your data and we do not use your photos or messages for advertising.",
            ],
        },
        {
            "heading": "3. Legal basis and consent",
            "body": [
                "We process your data to perform our contract with you (running your account), "
                "to comply with law, for legitimate safety and abuse-prevention purposes, and "
                "with your consent where required — including for identity verification and, "
                "where you enable them, notifications.",
                "You can withdraw consent for optional processing at any time in Settings, but "
                "some features will stop working without it.",
            ],
        },
        {
            "heading": "4. Who can see what",
            "body": [
                "Other verified members can see your name, age, area, photos, intro, interests "
                "and the plans you chose for today. They can see a shared activity when you "
                "invite them or when they invite you.",
                "They cannot see your email, mobile number, date of birth, exact location, "
                "verification documents or the identity of people you blocked.",
            ],
        },
        {
            "heading": "5. Service providers",
            "body": [
                "We use Supabase for authentication, database, file storage and realtime "
                "messaging; Didit for identity verification; and email delivery for confirmation "
                "and reset messages. These providers process data on our instructions and under "
                "their own security obligations.",
                "Some providers process data outside India. Where that happens, we rely on "
                "appropriate safeguards and keep the data limited to what the service needs.",
            ],
        },
        {
            "heading": "6. Retention and deletion",
            "body": [
                "We keep your account data while your account is open. When you delete your "
                "account, we remove your profile, photos, plans and chat content from the live "
                "service.",
                "We may keep a limited record of reports, blocks, verification outcomes and "
                "safety decisions for a period after deletion where needed to prevent re-abuse "
                "or to meet legal obligations. Backups are purged on a rolling schedule. The "
                "account deletion page explains the steps in detail.",
            ],
        },
        {
            "heading": "7. Security",
            "body": [
                "Data is encrypted in transit. Access is limited by row-level security, private "
                "database schemas and server-only functions. Verification decisions are accepted "
                "only from Didit’s signed webhook, never from the app.",
                "No system is perfectly secure. If a breach affects you, we will notify you and "
                "the relevant authority as required by law.",
            ],
        },
        {
            "heading": "8. Your rights",
            "body": [
                "You can access and correct most of your data in the app. You can also ask us "
                f"for a copy of your data, ask us to delete it, or ask us to restrict certain "
                f"processing. Write to {SUPPORT_EMAIL}.",
                "You can complain to us first, and to the Data Protection Board of India where "
                "the law gives you that right. We will respond within the period required by "
                "applicable law.",
            ],
        },
        {
            "heading": "9. Children",
            "body": [
                "bore-dom is strictly for people aged 18 and over. We do not knowingly collect "
                "data from anyone under 18. If we learn that an account belongs to a minor, we "
                "close it and delete the data.",
            ],
        },
        {
            "heading": "10. This website and the demo",
            "body": [
                "This website is a set of static pages hosted on GitHub Pages. We do not use "
                "cookies, advertising pixels or analytics trackers on it, and there is no "
                "contact form or login on the website. GitHub, as the host, keeps standard "
                "server logs such as IP addresses to run and protect the service.",
                "The interactive demo runs entirely in your browser with sample profiles, "
                "sample messages and stock photos. Anything you do in the demo stays in your "
                "browser tab and is gone when you close it; it never reaches our servers. The "
                "demo loads its sample photos from Unsplash and downloads its fallback emoji "
                "fonts from Google’s font CDN, so your browser makes requests to Unsplash’s and "
                "Google’s servers. Links that open your email app do so on your device.",
            ],
        },
        {
            "heading": "11. Grievance officer and contact",
            "body": [
                "For privacy questions, data requests or complaints, contact our grievance "
                f"officer at {SUPPORT_EMAIL}. Include the email address on your account so we "
                "can verify the request.",
                "We may update this policy. Material changes are shown in the app and, where "
                "required, we ask for fresh consent.",
            ],
        },
    ],
}

TERMS = {
    "slug": "terms",
    "title": "Terms of Use",
    "nav": "Terms of Use",
    "intro": (
        "bore-dom helps adults in Pune find people who want to do the same thing today. "
        "These terms are the deal between you and bore-dom. By creating an account you "
        "accept them."
    ),
    "sections": [
        {
            "heading": "1. Who can use bore-dom",
            "body": [
                "You must be at least 18 years old and legally able to enter a contract. You "
                "must be a real person using your own identity, and you must live in or "
                "genuinely spend time in Pune.",
                "One account per person. Accounts cannot be transferred, sold or shared. We may "
                "ask you to complete identity verification at any time.",
            ],
        },
        {
            "heading": "2. Your account",
            "body": [
                "Give us accurate information — your name, date of birth, email and mobile "
                "number. Keep your password private. You are responsible for activity on your "
                "account.",
                "If you believe someone else has access to your account, change your password "
                "and contact us immediately.",
            ],
        },
        {
            "heading": "3. Identity verification",
            "body": [
                "Before you can see other people, you complete a video and identity check with "
                "Didit, our verification provider. Didit processes your government ID and "
                "video. bore-dom receives only the result: whether you passed, and confirmation "
                "that you are 18 or older.",
                "Verification does not guarantee anyone’s intentions. It confirms identity and "
                "age, nothing more. Use the same judgement you would use meeting anyone new.",
            ],
        },
        {
            "heading": "4. Photos, intro and conduct",
            "body": [
                "You get exactly two photos and one short intro. Your photos must be recent, "
                "show your face clearly and be only you. Do not upload anyone else’s photos, "
                "images of minors, nudity, violence, hate symbols or anything misleading.",
                "Treat people with respect. Harassment, threats, discrimination, spam, scams, "
                "solicitation and pressure for money or sex are not allowed. bore-dom is not a "
                "dating app, and using it as one is a breach of these terms.",
                "You keep ownership of your content. You give bore-dom a licence to host, resize "
                "and display it inside the app for as long as your account exists. We do not "
                "sell your photos.",
            ],
        },
        {
            "heading": "5. Plans, invites and chats",
            "body": [
                "Your daily plans are visible to people who chose at least one of the same "
                "activities that day. An invite is tied to one shared activity. A chat opens "
                "only when the other person accepts.",
                "Invites are limited per day, one per person per day, and expire at midnight "
                "India time. Do not use invites to send the same message to everyone. Do not "
                "move a conversation to another app before you are comfortable.",
            ],
        },
        {
            "heading": "6. Safety, reporting and blocking",
            "body": [
                "Meet in public places, tell a friend where you are going, arrange your own "
                "transport and never send money to someone you met here.",
                "You can report or block anyone from their profile or the chat menu. Reports are "
                "reviewed by our team. We may warn, restrict or remove accounts, and we may "
                "preserve relevant records where the law requires it. Blocking is immediate and "
                "the other person is not told.",
            ],
        },
        {
            "heading": "7. Suspension and termination",
            "body": [
                "We may suspend or close your account if you break these terms, if we are "
                "required to by law, or if keeping your account creates a safety risk. Where it "
                "is safe and lawful to do so, we will tell you why.",
                "You can delete your account at any time from Settings. Deletion removes your "
                "profile, photos, plans, invites and chat history from the live service, "
                "subject to the retention described in the Privacy Policy.",
            ],
        },
        {
            "heading": "8. Availability and disclaimers",
            "body": [
                "bore-dom is a small, early product. We work hard to keep it available, but we "
                "do not promise uninterrupted service. Features may change.",
                "bore-dom helps you find company. It does not organise, supervise or guarantee "
                "any meet-up, and it is not responsible for what happens between people who "
                "meet. To the extent the law allows, the service is provided “as is”.",
            ],
        },
        {
            "heading": "9. Liability",
            "body": [
                "To the extent permitted by Indian law, bore-dom is not liable for indirect or "
                "consequential loss, or for loss arising from meetings arranged between users. "
                "Nothing in these terms limits liability that cannot be limited by law, "
                "including for fraud or death or personal injury caused by our negligence.",
            ],
        },
        {
            "heading": "10. Changes and governing law",
            "body": [
                "We may update these terms as the product changes. If a change is material, we "
                "will ask you to accept the new version before you continue. The version you "
                "accepted is recorded on your account.",
                "These terms are governed by the laws of India. Courts in Pune have exclusive "
                "jurisdiction, subject to any right you have to a statutory forum.",
            ],
        },
        {
            "heading": "11. This website and the interactive demo",
            "body": [
                "The interactive demo on this website is an illustration of the app. Every "
                "profile, name, photo, message and invite in it is sample content. No account "
                "is created, nothing you type is sent to us or saved, and nothing in the demo "
                "is a real offer of company.",
                "The demo is provided for preview only, “as is”, without any warranty. The rest "
                "of these terms apply to the app and your account, not to your use of these "
                "static pages and the demo.",
            ],
        },
    ],
}

GUIDELINES = {
    "slug": "guidelines",
    "title": "Community Guidelines",
    "nav": "Community Guidelines",
    "intro": (
        "bore-dom only works if people feel safe showing up. These guidelines explain what "
        "the community is for, what is never allowed, and what happens when someone breaks "
        "the rules. They are part of the Terms of Use."
    ),
    "sections": [
        {
            "heading": "1. Who bore-dom is for",
            "body": [
                "Adults aged 18 or over who live in, or genuinely spend time in, Pune. One "
                "account per person, in your own real name, with your own photos. You must be "
                "verified before you can see anyone else.",
            ],
        },
        {
            "heading": "2. What bore-dom is for — and what it is not",
            "body": [
                "bore-dom is for finding company for a real plan today: a coffee, a film, a "
                "badminton game, a trek, a street-food crawl. What connects two people is a "
                "plan you both chose.",
                "It is not a dating or hook-up app, not a place to solicit sex, and not a "
                "marketplace. Using it to hit on people, ask for or send sexual content, sell "
                "anything, promote another app or service, or pressure anyone for money breaks "
                "these guidelines.",
            ],
        },
        {
            "heading": "3. Your profile",
            "body": [
                "**Two photos, both of you.** Recent, clear, and yours alone. No group photos "
                "where it is hard to tell who you are, no photos of other people, no "
                "celebrities, no AI-generated faces.",
                "**Nothing explicit or harmful.** No nudity or sexual content, no images of "
                "minors, no violence, weapons, hate symbols or illegal activity, and nothing "
                "misleading about who you are.",
                "**One honest intro.** A few lines about you and what you are up for. No "
                "abuse, no advertisements, no other apps or websites, and no personal contact "
                "details — share those in chat once you feel comfortable.",
                "**Keep your age true.** Your date of birth is checked against your ID during "
                "verification. If we learn an account belongs to someone under 18, it is "
                "removed immediately.",
            ],
        },
        {
            "heading": "4. Invites and chats",
            "body": [
                "Every invite is tied to one activity you both chose for today. Say why you "
                "are inviting them — a short, specific line works better than a copy-paste "
                "message to everyone.",
                "Invites are limited to five a day (three in your first 24 hours), one per "
                "person per day, and they expire at midnight India time. If you both invite each "
                "other, you connect automatically.",
                "A chat opens only when someone accepts. Be respectful in it: no unwanted "
                "sexual messages, no repeated messaging after a no, no pressure to move to "
                "another app or to meet somewhere private before you are both ready, and never "
                "ask for money.",
            ],
        },
        {
            "heading": "5. Always off-limits",
            "body": [
                "Harassment, bullying, threats, stalking and doxxing.",
                "Hate speech or discrimination based on religion, caste, gender, sexuality, "
                "disability, region, language or appearance.",
                "Spam, scams, fraud, impersonation, solicitation, and any pressure for money, "
                "gifts or sexual favours.",
                "Sexual content involving minors, non-consensual sharing of private images, and "
                "any other illegal activity.",
            ],
        },
        {
            "heading": "6. Reporting and blocking",
            "body": [
                "When you report someone from their profile or a chat, they are blocked "
                "immediately and silently: they are not told, they disappear from your feed, "
                "plans and inbox, and they cannot contact you again.",
                "Reports go to our team for review. Include as much detail as you can — what "
                "happened, where, and when. You can also write to our grievance officer at "
                f"{SUPPORT_EMAIL}.",
            ],
        },
        {
            "heading": "7. Meeting in person",
            "body": [
                "Meet in a public place for a first plan, tell a friend where you are going, "
                "arrange your own transport, and keep an eye on your drink and belongings.",
                "Never send money to anyone you met on bore-dom. Verification confirms "
                "identity and age — it does not guarantee anyone’s intentions. If you ever "
                "feel unsafe, leave and report it.",
            ],
        },
        {
            "heading": "8. What happens when these guidelines are broken",
            "body": [
                "Depending on how serious it is, we may remove the content, limit your "
                "invites, pause your profile, or close your account. Serious cases — threats, "
                "fraud, sexual content involving minors, or other illegal activity — are "
                "reported to law enforcement and, where required, to the relevant authorities.",
                "We keep limited records of reports and safety decisions so that people cannot "
                "simply create a new account to return.",
            ],
        },
        {
            "heading": "9. If you disagree with a decision",
            "body": [
                f"Write to the grievance officer at {SUPPORT_EMAIL} within 15 days of our "
                "decision, explaining why you think it was wrong. We will look at it again and "
                "reply within 15 days.",
            ],
        },
    ],
}

GRIEVANCE = {
    "slug": "grievance",
    "title": "Grievance Officer",
    "nav": "Grievance Officer",
    "intro": (
        "If something has gone wrong on bore-dom — content, conduct, a decision on your "
        "account, or a question about your data — write to our grievance officer. We "
        "acknowledge every complaint within 24 hours and aim to resolve it within 15 days."
    ),
    "sections": [
        {
            "heading": "1. Grievance Officer contact",
            "body": [
                "**Grievance Officer**, bore-dom — Pune, Maharashtra, India",
                f"**Email:** {SUPPORT_EMAIL} (subject line: “Grievance”)",
            ],
        },
        {
            "heading": "2. What you can write to us about",
            "body": [
                "Content or behaviour that breaks our Terms of Use or Community Guidelines, "
                "including harassment, impersonation, spam and sexual content involving minors.",
                "An invite limit, pause, suspension or removal you believe was a mistake.",
                "Your privacy, a request for a copy of your data, or a complaint about how your "
                "data is handled.",
                "Account deletion, if you cannot use the in-app option.",
            ],
        },
        {
            "heading": "3. How we handle complaints",
            "body": [
                "We acknowledge every complaint within 24 hours. We may ask for more detail — "
                "a screenshot, the profile name, or the date it happened — to review it "
                "properly.",
                "We aim to resolve complaints within 15 days. Where the law requires it, "
                "complaints about illegal or harmful content are actioned within 24 hours of "
                "being received with enough information to act.",
                "We may need to keep a record of the complaint and what we did about it, even "
                "after your account is closed, where the law requires it. We will not tell the "
                "person you reported who reported them.",
            ],
        },
        {
            "heading": "4. Privacy requests",
            "body": [
                f"Send data access, correction or deletion requests to {SUPPORT_EMAIL} from the "
                "email address on your account so we can verify it is you. Requests are "
                "handled within the period required by applicable law.",
            ],
        },
        {
            "heading": "5. Account deletion",
            "body": [
                "You can delete your account from Settings in the app, or request deletion by "
                "email. The account deletion page explains exactly what is removed and what is "
                "kept.",
            ],
        },
        {
            "heading": "6. If you are not satisfied",
            "body": [
                "You can raise a complaint with the Data Protection Board of India for privacy "
                "matters, or approach the competent courts or consumer forum in Pune. These "
                "rights are in addition to our complaints process, not instead of it.",
            ],
        },
    ],
}

DELETION = {
    "slug": "delete-account",
    "title": "Delete your account",
    "nav": "Delete your account",
    "intro": (
        "You can ask us to delete your bore-dom account and its data at any time. This "
        "page explains how to do it from the app and from the web, and exactly what "
        "happens next."
    ),
    "sections": [
        {
            "heading": "1. Delete from the app",
            "body": [
                "Open bore-dom → **Me** → **Settings** → **Delete my account**. Type DELETE "
                "to confirm. You will be signed out and your account will be removed from the "
                "live service.",
                "Deletion is permanent. If you sign up again later, you start with a new "
                "account and a fresh verification; old chats do not come back.",
            ],
        },
        {
            "heading": "2. Request deletion from the web",
            "body": [
                f"Email {SUPPORT_EMAIL} from the email address you signed up with, with the "
                "subject line “Delete my account”.",
                "We reply to confirm the request is really from you. Once confirmed, we delete "
                "the account within 7 days, and in any case within 30 days of the verified "
                "request. We will email you when it is done.",
            ],
        },
        {
            "heading": "3. What is deleted",
            "body": [
                "Your profile: name, age, area, interests, intro and both photos.",
                "Your daily plans, invites sent and received, connections and chat messages "
                "(including messages still visible to people you were connected with).",
                "Your account details: email, mobile number, date of birth, password, "
                "notification and device tokens.",
                "Your verification record in the live service. Your ID documents and video "
                "are held by Didit, not by bore-dom; see Didit’s privacy policy for how they "
                "are removed there.",
            ],
        },
        {
            "heading": "4. What we keep, and why",
            "body": [
                "We may keep a limited record of reports, blocks, safety decisions and "
                "verification outcomes for a limited period where needed to prevent someone "
                "from evading a ban or to meet legal obligations. This record is not used for "
                "any other purpose.",
                "Backups are purged on a rolling schedule. Records we must keep by law are "
                "kept only for as long as the law requires.",
            ],
        },
        {
            "heading": "5. Other ways to stop using bore-dom",
            "body": [
                "Pausing your profile in Settings hides you from the feed and plans without "
                "deleting anything. Uninstalling the app does not delete your account — use "
                "one of the routes above.",
            ],
        },
        {
            "heading": "6. Questions",
            "body": [
                f"Write to {SUPPORT_EMAIL} with the subject “Delete my account”, or read the "
                "Privacy Policy for the full picture of what we collect and why.",
            ],
        },
    ],
}

LEGAL_DOCS = [PRIVACY, TERMS, GUIDELINES, GRIEVANCE, DELETION]
