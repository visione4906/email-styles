"""Generate 4 example emails to previews/ so you can open them in a browser.

Run:
    python demo.py
    open previews/welcome.html

In production you'd send these via Resend/SES/Postmark with:
    text = text_fallback(html)
    send({"html": html, "text": text, "to": ..., "subject": ...})
"""
import os
from email_styles import (
    wrap_email,
    eyebrow,
    hero_title,
    heading,
    paragraph,
    small_text,
    button,
    secondary_button,
    callout,
    data_table,
    divider,
    text_fallback,
)


def write(filename: str, html: str) -> None:
    os.makedirs("previews", exist_ok=True)
    path = os.path.join("previews", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    text_path = path.replace(".html", ".txt")
    with open(text_path, "w", encoding="utf-8") as f:
        f.write(text_fallback(html))
    print(f"wrote {path} ({len(html)} bytes html, {len(text_fallback(html))} bytes text)")


# ---------------------------------------------------------------------------
# Example 1: Welcome email with magic link
# ---------------------------------------------------------------------------

welcome = wrap_email(
    preheader="Your sign-in link is inside. Expires in 15 minutes.",
    body_blocks=[
        eyebrow("Sign in"),
        hero_title("Your dashboard is ready."),
        paragraph(
            "Tap the button below to sign in. No password, no reset flows, "
            "no shared credentials. The link verifies you on this device "
            "and keeps you signed in for 30 days."
        ),
        button("Sign in to my dashboard", "https://example.com/auth?token=DEMO"),
        callout(
            "Link expires in 15 minutes. If you did not ask for this, "
            "ignore the email and no session will be created."
        ),
        small_text(
            "If the button does not work, copy and paste this link into your browser:\n"
            "https://example.com/auth?token=DEMO"
        ),
    ],
)
write("welcome.html", welcome)


# ---------------------------------------------------------------------------
# Example 2: Monthly summary with data table
# ---------------------------------------------------------------------------

summary = wrap_email(
    preheader="April was your best month yet. Numbers inside.",
    body_blocks=[
        eyebrow("Monthly summary"),
        hero_title("April was your best month yet."),
        paragraph("Hi Alice,\n\nHere are the numbers for April."),
        data_table(
            [
                ("Total revenue", "£12,400"),
                ("Active customers", "47"),
                ("Net new this month", "+8"),
                ("Average ticket", "£264"),
                ("Estimated MRR", "£8,800"),
            ],
            accent_last=True,
        ),
        paragraph(
            "Two things worth noticing. Net new of +8 is your highest "
            "month since launch. Average ticket is up from £247 last "
            "month, which suggests your new pricing is sticking."
        ),
        button("Open the dashboard", "https://example.com/dashboard"),
        secondary_button("Forward to a colleague", "mailto:?subject=April%20summary"),
        callout(
            "Heads up - we're shipping a new export feature next week. "
            "Reply to this email if you'd like early access."
        ),
        paragraph("Best,\nSal"),
    ],
)
write("monthly-summary.html", summary)


# ---------------------------------------------------------------------------
# Example 3: Playback / receipt
# ---------------------------------------------------------------------------

playback = wrap_email(
    preheader="Your order has been processed. Receipt inside.",
    body_blocks=[
        eyebrow("Order receipt"),
        hero_title("Thanks for your order, Alice."),
        paragraph(
            "Your subscription is active. Here is what you'll see on your "
            "next bank statement."
        ),
        data_table(
            [
                ("Plan", "Pro monthly"),
                ("Amount", "£49.00"),
                ("Tax (VAT)", "Included"),
                ("Next renewal", "20 June 2026"),
                ("Total charged today", "£49.00"),
            ],
            accent_last=True,
        ),
        divider(),
        heading("What happens next", level=3),
        paragraph(
            "You'll get an email two days before each renewal so the charge "
            "is never a surprise. To cancel any time, tap the button below - "
            "no exit interview, no save-the-relationship form."
        ),
        button("Manage subscription", "https://example.com/billing"),
        paragraph(
            "Questions? Hit reply. This thread comes straight to a human."
        ),
    ],
)
write("playback.html", playback)


# ---------------------------------------------------------------------------
# Example 4: Cancellation confirmation
# ---------------------------------------------------------------------------

cancellation = wrap_email(
    preheader="Your subscription is cancelled. Service runs until 20 June 2026.",
    body_blocks=[
        eyebrow("Cancelled"),
        hero_title("Your subscription is cancelled."),
        paragraph(
            "Hi Alice,\n\nYour subscription is cancelled. Service ends on "
            "20 June 2026 - you paid for the month, you get the month."
        ),
        callout(
            "No follow-up sequence. No win-back campaign in your inbox "
            "tomorrow. If you change your mind, the door is at example.com."
        ),
        paragraph(
            "If you have 90 seconds for one line on what could have been "
            "better, just hit reply. That makes the next version better "
            "for everyone."
        ),
        paragraph("Sal"),
    ],
    unsubscribe_url="https://example.com/unsubscribe?token=DEMO",
)
write("cancellation.html", cancellation)

print("\nDone. Open the previews/ folder to view the rendered emails.")
