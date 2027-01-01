#!/usr/bin/env python3
"""Every inquiry form lands where Google Ads counts it, and nothing else lands there.

    python3 scripts/site/check_forms.py [root]

Google Ads' "Form Inquiry (success)" fires on a page view whose path holds /success
(loxley-rescue docs/site-tags.md: the trigger matches by "contains", 2026-08-25). So
every Netlify form on a public page must post to /success or /success.html. On
2026-10-23 the elopement and FAQ forms posted back to their own pages and the ads paid
for inquiries Google could not count. Runs in the Netlify build before publish: a
failing form fails the deploy. Exit 1 names each form that would not count.

The elopement form has its own door since 2026-11-04 (the Marketer's elopements memo,
item 3, routed by the Chief): /success-elopement, so its inquiries can count on their
own action, "Elopement Inquiry", once Mick's clicks make it (docs/elopement-conversion.md).
OWN holds the form there. The path holds /success on purpose: until his clicks, the old
action keeps counting elopement inquiries.

A form that offers "Proposal" (2027-01-01) is the one exception: it must be written to post to
/success-proposal.html, the page with no tag, and name /success.html in data-lf-landing, where
js/global.js sends every other occasion (check_proposal_landing.js proves both in a browser).

A form that is not an inquiry (the giveaway form, coming) must land on no path holding
/success, or Google would count an entry as an inquiry: NOT_INQUIRY keeps it off, and it
needs no ad click.

Every inquiry form also carries the ad click (2026-11-02, loxley-rescue
GATEHOUSE-SPEC 22): a hidden field named gclid, so an inquiry keeps the click
that brought it and a stay booked from it can be traced to the ad. A form
without one fails the deploy too.
"""
import os
import re
import sys

OK = {"/success", "/success.html"}
# A form with a door of its own: the paths it must post to, and no other.
OWN = {"elopement-inquiry": {"/success-elopement", "/success-elopement.html"}}
# Forms that are not inquiries, by name or the start of one: never on a path holding /success.
# anniversary-letter (2026-11-10): a guest's letter to their future selves, on a private page, posted
# in place and never to any path; named here for the record (this check reads the root pages only).
NOT_INQUIRY = ("giveaway", "anniversary-letter")
# Forms that are not inquiries and have their own page by design: none today.
EXEMPT = set()


def quiet():
    """The quiet pages (scripts/site/quiet_pages.py, staged dark): with that switch ON, /proposals (and the proposal guide) carries no tag at
    all and its form lands on its own untagged page, so its inquiry is NOT counted in Google Ads, on purpose (Mick's
    "zero retargeting on proposal visitors"). {page file: the one path its form must post to}; {} while the switch is off."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import quiet_pages as Q
    except ImportError:
        return {}
    return {p: {"/" + Q.LANDING, "/" + Q.LANDING[:-5]} for p in Q.FORM_PAGES if p in Q.PAGES} if Q.on() else {}


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..")
    bad = checked = kept_off = quiet_forms = 0
    QUIET = quiet()
    for name in sorted(os.listdir(root)):
        if not name.endswith(".html"):
            continue
        html = open(os.path.join(root, name), encoding="utf-8").read()
        for whole in re.findall(r"<form\b.*?</form>", html, re.I | re.S):
            tag = whole[:whole.index(">") + 1]
            if not re.search(r"data-netlify|netlify-honeypot|\bnetlify\b", tag, re.I):
                continue
            form = (re.search(r'name=["\']([^"\']+)', tag) or [None, "?"])[1]
            if form in EXEMPT:
                continue
            action = (re.search(r'action=["\']([^"\']*)', tag, re.I) or [None, ""])[1]
            path = action.split("?")[0].split("#")[0]
            if form.startswith(NOT_INQUIRY):
                kept_off += 1
                if "/success" in path:
                    print("FORM IS NOT AN INQUIRY: %s form %r posts to %r, where Google counts an inquiry" % (name, form, action))
                    bad += 1
                continue
            if name in QUIET:      # a quiet page's form: its own untagged landing page, and no other
                quiet_forms += 1
                if path not in QUIET[name]:
                    print("QUIET PAGE'S FORM LANDS ON A TAGGED PAGE: %s form %r posts to %r, not %s" % (name, form, action, " or ".join(sorted(QUIET[name]))))
                    bad += 1
                continue
            checked += 1
            want = OWN.get(form, OK)
            # A form that offers "Proposal" is written to land on the untagged page, so a surprise reaches no ad tag
            # even with no script; js/global.js moves every other occasion to data-lf-landing, where it counts (2027-01-01).
            if re.search(r'<option\b[^>]*\bvalue=["\']proposal["\']', whole, re.I):
                want = {"/success-proposal.html"}
                lands = (re.search(r'data-lf-landing=["\']([^"\']*)', tag) or [None, ""])[1]
                if lands not in OK:
                    print("FORM WILL NOT COUNT: %s form %r offers Proposal and names no counted landing for the rest (data-lf-landing %r)" % (name, form, lands))
                    bad += 1
            if path not in want:
                print("FORM WILL NOT COUNT: %s form %r posts to %r, not %s" % (name, form, action, " or ".join(sorted(want))))
                bad += 1
            if not re.search(r"<input\b[^>]*\bname=[\"']gclid[\"']", whole, re.I):
                print("FORM DROPS THE AD CLICK: %s form %r has no hidden gclid field" % (name, form))
                bad += 1
            # Every form that keeps the ad click also keeps which ad it was (the Chief's plumbing route, 2026-12-16):
            # one utm_medium and one utm_content field, or two posts in one campaign cannot be told apart.
            elif any(len(re.findall(r"<input\b[^>]*\bname=[\"']%s[\"']" % f, whole, re.I)) != 1 for f in ("utm_medium", "utm_content")):
                print("FORM DROPS WHICH AD: %s form %r lacks one utm_medium and one utm_content field" % (name, form))
                bad += 1
    print("check_forms: %d inquiry forms checked, %d would not count or carry the ad click; %d other forms kept off /success%s"
          % (checked, bad, kept_off, ("; %d form on a quiet page, uncounted on purpose" % quiet_forms) if quiet_forms else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
