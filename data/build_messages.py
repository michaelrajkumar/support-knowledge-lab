"""Write data/support-messages.csv from the hand-written messages below.

Every message is synthetic: written for this lab about the fictional AdHarbor
platform, not taken from any real support queue. Each one is labelled with the
contact driver a support analyst would file it under. Channels rotate so the
file looks like a mixed queue; they don't affect the analysis.
"""
import csv
from pathlib import Path

MESSAGES = {
    "ad-disapproved": [
        "Why was my ad disapproved?",
        "My ad says Disapproved but it doesn't tell me what I did wrong",
        "ad rejected for 'destination not working' but my website works fine",
        "How do I appeal a disapproved ad?",
        "Ad got disapproved for editorial. All I wrote was FREE SHIPPING",
        "I sell wine, the ad was rejected straight away. Is alcohol not allowed?",
        "It says 'destination mismatch'. What does that mean?",
        "My ad was disapproved for a trademark but it's my own brand name",
        "Disapproved for misleading claims. I really am the #1 bakery in town",
        "I fixed the disapproved ad, do I need to resubmit it somewhere?",
        "How long does it take to review the ad again after I fix it?",
        "Request review button: what happens after I click it?",
        "all 6 of my ads are disapproved since yesterday, help",
        "Can I talk to someone about my disapproved ad? I think it's a mistake",
        "Ad disapproved - financial services. I'm a licensed broker",
        "Why is my ad disapproved for punctuation? I used two exclamation marks",
        "Second review also rejected my ad. Can it be reviewed a third time?",
        "My landing page loads in Thailand but the ad still says destination not working",
        "disapproved because of 'gimmicky symbols'?? there's one star emoji",
        "How do I get certified to advertise gambling?",
        "My ad was approved last week and now it's disapproved. What changed?",
        "Which policy did my ad break? The status just says Disapproved",
        "Ad disapproved: the price on the page is different from the ad. I updated the page",
        "Can I use a competitor's name in my ad text?",
        "Is 'guaranteed results' allowed in an ad?",
        "My video ad was disapproved but I can't see the reason anywhere",
    ],
    "payment-failed": [
        "Payment failed. What do I do?",
        "Why did my payment fail? The card is fine",
        "Red banner says payment failed",
        "My bank declined the AdHarbor charge",
        "How long will my ads run after a payment fails?",
        "My card expired and now the payment failed. How do I update it?",
        "Got an email that my payment failed, ads still running, will they stop?",
        "How do I pay my balance manually?",
        "Pay now keeps failing",
        "Payment failed because of 3D Secure, the bank window closed",
        "Can I pay with a different card than the one that failed?",
        "My ads are paused because of a failed payment, I paid, when do they restart?",
        "The bank says they blocked an international payment to ADHARBOR",
        "Will you try charging my card again automatically?",
        "Not enough funds on the card at the moment. What happens now?",
        "I got a new card with the same number, payment still failing",
        "Payment failed twice with two different cards",
        "Does the unpaid balance expire if I don't pay?",
        "How can I stop this happening again? Failed payment third month in a row",
        "Is there a way to have a second card charged if the first one fails?",
        "The payment failed banner is still there after I paid",
        "payment declined, ads paused, urgent, campaign launch today",
    ],
    "ads-not-showing": [
        "My ads aren't showing",
        "I searched for my ad and can't find it",
        "Campaign is live but 0 impressions",
        "Why are my ads not running?",
        "Ad status is Eligible but nobody sees it",
        "Keyword says below first page bid. What does that mean?",
        "I saw my ad yesterday and now I don't see it anymore",
        "My ads stopped showing this morning",
        "No impressions since I created the campaign 3 hours ago",
        "Low search volume on all my keywords",
        "Is my ad showing in Bangkok? I'm in Bangkok and I don't see it",
        "How can I check if my ad is running without clicking on it?",
        "ad group enabled, campaign enabled, still nothing",
        "Ads only show in the morning, not in the evening",
        "My competitor's ads show but mine don't",
        "Why did impressions drop to zero overnight?",
        "Ads approved but not live",
        "My ad doesn't appear when I google my business name",
        "Under review for 2 days and still not showing",
    ],
    "unexpected-charges": [
        "I was charged more than my daily budget",
        "Why was I charged twice this month?",
        "My budget is 20 dollars a day and you charged me 40 today",
        "What is this ADHARBOR*ADS charge on my card?",
        "How does the payment threshold work?",
        "Why do I get charged every few days instead of once a month?",
        "My threshold changed from 50 to 200, I didn't ask for that",
        "Can I be charged more than my budget in a month?",
        "I don't recognise this charge from AdHarbor",
        "What is an overdelivery credit?",
        "Charged 3 times in one week, is this a mistake?",
        "I lowered my budget but was still charged the full amount today",
        "How do I find which account a charge belongs to?",
        "Is the charge on my statement for last month or this month?",
        "Spent more than I planned. How do I stop spending right now?",
        "The amount on my bank statement doesn't match my budget",
        "There's a charge but I paused my campaign last week",
    ],
    "account-suspended": [
        "My account has been suspended",
        "Why was my account suspended?",
        "Account suspended for suspicious payment activity",
        "How do I appeal my account suspension?",
        "My account is suspended, can I just open a new one?",
        "Suspended for unpaid balance, I paid, when will it be back?",
        "Can you unsuspend my account? I need my ads running today",
        "Account suspended, I opened a chargeback with my bank",
        "Suspended for policy violation, I don't know which policy",
        "How long does an appeal take?",
        "I appealed 5 days ago and heard nothing",
        "Can I still download invoices while suspended?",
        "Do I still have to pay if my account is suspended?",
        "My new account got suspended too",
    ],
    "sign-in": [
        "I can't log in",
        "Forgot my password",
        "Lost my phone, can't get the 2-step code",
        "Password reset email never arrived",
        "The reset link says expired",
        "Can you turn off 2-step verification for me? I'm the owner",
        "New phone, how do I move 2-step verification?",
        "I think someone else logged into my account",
        "Where do I use a backup code?",
        "How long does account recovery take?",
        "Locked out, the only admin left the company",
        "I don't have backup codes and changed my number",
    ],
    "conversion-tracking": [
        "My conversions aren't showing",
        "How do I set up conversion tracking?",
        "Conversion status says Tag inactive",
        "Where do I put the AdHarbor tag on my site?",
        "No recent conversions but I had sales yesterday",
        "Conversion action unverified",
        "Conversions showing on the wrong day",
        "How do I check if the tag is installed?",
        "Does the event snippet go on every page?",
        "Conversions take how long to appear?",
        "Sales in Shopify, nothing in AdHarbor",
    ],
    "invoices": [
        "Where can I download my invoice?",
        "I need a receipt for last month",
        "How do I change the company name on my invoices?",
        "Can you reissue last month's invoice with the new address?",
        "When is the monthly statement available?",
        "My accountant needs a tax invoice",
        "I can't see the Billing menu to download invoices",
        "Is there a receipt for each payment?",
        "Need all invoices for 2026 as PDF",
    ],
    "refunds": [
        "Can I get a refund?",
        "I want a refund for clicks that didn't convert",
        "How do I close my account and get my money back?",
        "I paid twice by mistake, refund please",
        "How long does a refund take?",
        "Refund for invalid clicks from bots?",
        "I paid too much by bank transfer, how do I get it back?",
        "I want to dispute a charge, should I call my bank?",
    ],
    "user-access": [
        "How do I add my marketing agency to my account?",
        "Give my accountant access to invoices only",
        "The invitation link expired",
        "How do I remove a former employee?",
        "Can a Standard user see billing?",
        "I can't remove myself as admin",
        "What's the difference between Admin and Standard?",
    ],
    "verification": [
        "Why do I need to verify my identity?",
        "What documents do you accept for verification?",
        "Verification failed, name doesn't match",
        "How long does advertiser verification take?",
    ],
    "tax": [
        "How do I add my VAT number?",
        "Why was VAT added? I'm an EU business",
        "Can you remove VAT from past invoices? I added my number now",
    ],
    "ad-review-time": [
        "How long does ad review take?",
        "My ad has been under review for 2 days",
        "Can you speed up the review? Launch is tomorrow",
    ],
    "create-campaign": [
        "How do I create a campaign?",
        "Which campaign type should I choose for my shop?",
        "Can I change my account currency?",
    ],
    "clicks-vs-visits": [
        "100 clicks but only 70 visits in my analytics",
        "Why don't AdHarbor clicks match Google Analytics?",
    ],
}

CHANNELS = ["chat", "email", "chat", "phone", "chat"]


def main():
    out = Path(__file__).with_name("support-messages.csv")
    rows, n = [], 0
    for driver, messages in MESSAGES.items():
        for m in messages:
            n += 1
            rows.append({"id": f"M{n:03d}", "channel": CHANNELS[n % len(CHANNELS)],
                         "message": m, "driver": driver})
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "channel", "message", "driver"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} messages -> {out}")


if __name__ == "__main__":
    main()
