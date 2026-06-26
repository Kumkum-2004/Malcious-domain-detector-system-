# =============================================================================
#  MDDS — Step 1: Generate Training Dataset
#  Run: python generate_dataset.py
#  Output: data/domains.csv
# =============================================================================

import pandas as pd
import random
import string
import pathlib

random.seed(42)

# ── Safe / Benign Domains ─────────────────────────────────────────────────────
SAFE_DOMAINS = [
    "google.com", "youtube.com", "facebook.com", "twitter.com", "instagram.com",
    "linkedin.com", "amazon.com", "amazon.in", "flipkart.com", "wikipedia.org",
    "github.com", "stackoverflow.com", "reddit.com", "netflix.com", "microsoft.com",
    "apple.com", "adobe.com", "dropbox.com", "slack.com", "zoom.us",
    "hotmail.com", "outlook.com", "yahoo.com", "gmail.com", "live.com",
    "python.org", "nodejs.org", "reactjs.org", "vuejs.org", "npmjs.com",
    "pypi.org", "docker.com", "kubernetes.io", "nginx.com", "apache.org",
    "bbc.com", "cnn.com", "reuters.com", "nytimes.com", "theguardian.com",
    "medium.com", "dev.to", "hashnode.dev", "wordpress.com", "shopify.com",
    "stripe.com", "paypal.com", "razorpay.com", "paytm.com", "phonepe.com",
    "hdfc.com", "sbi.co.in", "icicibank.com", "axisbank.com", "kotak.com",
    "irctc.co.in", "indiapost.gov.in", "uidai.gov.in", "incometax.gov.in",
    "ndtv.com", "hindustantimes.com", "thehindu.com", "livemint.com",
    "mail.google.com", "docs.google.com", "drive.google.com",
    "developer.android.com", "developer.apple.com",
    "support.microsoft.com", "learn.microsoft.com",
    "en.wikipedia.org", "hi.wikipedia.org",
    "shop.amazon.in", "seller.flipkart.com",
    "api.github.com", "raw.githubusercontent.com",
]

# ── DGA (Domain Generation Algorithm) Domains ────────────────────────────────
def gen_dga(n=300):
    domains = []
    tlds = ["com", "net", "org", "info", "biz"]
    for _ in range(n):
        length = random.randint(12, 25)
        name = "".join(random.choices(string.ascii_lowercase, k=length))
        domains.append(f"{name}.{random.choice(tlds)}")
    return domains

# ── Phishing Domain Templates ─────────────────────────────────────────────────
PHISHING_FIXED = [
    "paypal-secure-login.com",    "secure-paypal-update.net",  "paypa1-account.com",
    "amazon-deals-offer.com",     "amazon-secure-login.net",   "amaz0n-verify.com",
    "google-account-recovery.com","google-security-alert.net", "g00gle-verify.com",
    "apple-id-suspended.com",     "apple-verify-account.net",  "appIe-support.com",
    "facebook-security.net",      "faceb00k-login.com",        "facebook-account-help.tk",
    "microsoft-support-team.com", "micr0soft-update.net",      "microsoft-alert.tk",
    "netflix-billing-update.com", "netf1ix-account.net",       "netflix-verify.ml",
    "hdfc-bank-kyc-update.com",   "hdfc-net-banking.tk",       "hdfc-verify.ml",
    "sbi-bank-update.com",        "sbi-kyc-alert.net",         "sbibank-login.tk",
    "icici-account-suspended.com","icicibank-update.tk",        "icici-verify.ml",
    "login-paypal-secure.com",    "update-amazon-account.net",
    "free-iphone15-winner.com",   "claim-prize-amazon.net",    "win-reward-now.tk",
    "lucky-draw-winner.ml",       "get-free-gift-card.com",    "cashback-offer-now.net",
    "income-tax-refund.net",      "itr-refund-apply.tk",       "pan-update-required.ml",
    "hdfc-kyc-update.tk",         "sbi-otp-verify.ml",         "icici-secure-login.tk",
    "paytm-kyc-required.com",     "flipkart-reward-claim.tk",  "razorpay-verify.ml",
]

def gen_phishing(n=200):
    brands   = ["paypal","amazon","google","apple","facebook","microsoft",
                "netflix","hdfc","sbi","icici","flipkart","paytm"]
    keywords = ["secure","login","update","verify","account","support",
                "alert","kyc","otp","confirm","suspended","recover","refund"]
    tlds     = ["com","net","org","tk","ml","ga","xyz","top"]
    domains  = []
    for _ in range(n):
        b = random.choice(brands)
        k = random.choice(keywords)
        t = random.choice(tlds)
        pattern = random.choice([
            f"{b}-{k}.{t}", f"{k}-{b}.{t}", f"{b}{k}.{t}",
            f"{b}-{k}-now.{t}", f"secure-{b}-{k}.{t}",
        ])
        if random.random() < 0.3:   # add homoglyph
            pattern = pattern.replace("o", "0", 1).replace("a", "4", 1)
        domains.append(pattern)
    return domains

# ── Typosquatting Domains ─────────────────────────────────────────────────────
TYPO_DOMAINS = [
    "googel.com","gogle.com","g00gle.com","gooogle.com",
    "amaz0n.com","amazzon.com","amazone.com","amaozn.com",
    "facebok.com","facbook.com","faceb0ok.com","faceebook.com",
    "youtub.com","youtubbe.com","yotube.com","youtbe.com",
    "twiter.com","twtter.com","twittter.com","twiter.net",
    "linkedln.com","linlkedin.com","linkedn.com","1inkedin.com",
    "instagaram.com","instgram.com","instagam.com","1nstagram.com",
    "paypa1.com","paypall.com","paaypal.com","paypa.com",
    "flipkart.cm","flipkrt.com","f1ipk"
    "art.com","filpkart.com",
    "netfl1x.com","netlfix.com","netfflix.com","netfix.com",
    "microsft.com","micros0ft.com","microsofft.com",
    "githb.com","gitub.com","gihub.com","githhub.com",
    "wkipedia.org","wikipedea.org","wikpedia.org",
    "arnazon-offers.net","arnazon.com","arnazon.net",
    "googlr.com","goofle.com","gooogle.net",
]


def build_dataset():
    records = []

    for d in SAFE_DOMAINS:
        records.append({"domain": d, "label": 0, "threat": "safe"})

    for d in gen_dga(300):
        records.append({"domain": d, "label": 1, "threat": "dga"})

    for d in PHISHING_FIXED + gen_phishing(200):
        records.append({"domain": d, "label": 1, "threat": "phishing"})

    for d in TYPO_DOMAINS:
        records.append({"domain": d, "label": 1, "threat": "typosquatting"})

    df = pd.DataFrame(records).drop_duplicates(subset="domain").reset_index(drop=True)

    out = pathlib.Path(__file__).parent / "data" / "domains.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)

    print(f"  Dataset saved  →  {out}")
    print(f"  Total rows     :  {len(df)}")
    print(f"  Safe           :  {(df.label == 0).sum()}")
    print(f"  Malicious      :  {(df.label == 1).sum()}")
    return df


if __name__ == "__main__":
    print("\n[Step 1] Generating dataset...")
    build_dataset()
    print("  Done!\n")
