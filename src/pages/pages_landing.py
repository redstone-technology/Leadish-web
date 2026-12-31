"""The four topic pages (stage 1). Facts only from the live site, the business
model canvas and the team: no invented customers, stats, prices or features."""
from leadish_site import section, cards, prose, table, panel

BOOK = "Run a free team challenge"
CLOSE = ("See how your team performs.",
         "Your first team challenge is free: 30 minutes, your whole sales team, one live leaderboard.",
         BOOK)

# ── Shared product snippets (built with the homepage's real examples) ──

# The app's live leaderboard (css/app.css), as on the homepage
LEADERBOARD = """<div class="u-card">
<div class="ab ab--s">
        <div class="ab__head">
          <div><span class="ab__label">Live leaderboard</span><b class="ab__title">Full call</b></div>
          <p class="ab__code">Join with code<b class="num">482 193</b></p>
        </div>
        <div data-board>
          <div class="ab__podium">
            <div class="ab__col ab__col--1" data-slot><svg class="ab__crown" viewBox="0 0 32 24" aria-hidden="true"><path d="M2 7l7 6 7-11 7 11 7-6-3 15H5z" fill="#F5C542" stroke="#B8860B" stroke-width="1.5" stroke-linejoin="round"/><circle cx="2" cy="7" r="2" fill="#F5C542"/><circle cx="16" cy="2" r="2" fill="#F5C542"/><circle cx="30" cy="7" r="2" fill="#F5C542"/></svg><div class="ab__who" data-name="Noor" data-points="172" data-won="2" data-calls="2"><img class="robot" src="/assets/robots/noor.svg" alt="" width="60" height="60" loading="lazy"><b>Noor</b><span class="ab__meta num">2 closed · 2 calls</span><span class="ab__pts num">172</span></div><span class="ab__step">1</span></div>
            <div class="ab__col ab__col--2" data-slot><div class="ab__who" data-name="Sara" data-points="148" data-won="1" data-calls="2"><img class="robot" src="/assets/robots/sara.svg" alt="" width="60" height="60" loading="lazy"><b>Sara</b><span class="ab__meta num">1 closed · 2 calls</span><span class="ab__pts num">148</span></div><span class="ab__step">2</span></div>
            <div class="ab__col ab__col--3" data-slot><div class="ab__who" data-name="Omar" data-points="121" data-won="1" data-calls="2"><img class="robot" src="/assets/robots/omar.svg" alt="" width="60" height="60" loading="lazy"><b>Omar</b><span class="ab__meta num">1 closed · 2 calls</span><span class="ab__pts num">121</span></div><span class="ab__step">3</span></div>
          </div>
          <ol class="ab__rows">
            <li class="ab__row"><span class="ab__pos num">4</span><div data-slot><div class="ab__who" data-name="Maha" data-points="64" data-won="0" data-calls="1"><img class="robot" src="/assets/robots/maha.svg" alt="" width="60" height="60" loading="lazy"><b>Maha</b><span class="ab__meta num">0 closed · 1 call</span><span class="ab__pts num">64</span></div></div></li>
          </ol>
        </div>
      </div>
</div>"""

CALL = """<div class="u-card">
  <div class="u-cust"><img class="buyer" src="/assets/customer-cap.webp" alt="" width="40" height="40" loading="lazy"><span><b>Khalid Aziz <span class="u-ai">AI customer</span></b><small>Owner · Marsa Cafe</small></span></div>
  <p class="u-say"><small>Khalid</small>I'm busy. You have one minute.</p>
  <p class="u-say u-say--you"><small>Noor</small>One question, then. What does an empty table cost you on a Tuesday?</p>
  <p class="u-say"><small>Khalid</small>Too much. Go on.</p>
</div>"""

SCORES = """<div class="u-card">
  <div class="u-title"><span class="u-rep"><img class="robot" src="/assets/robots/noor.svg" alt="" width="28" height="28" loading="lazy">Noor's scores</span> <span class="u-pill">out of 100</span></div>
  <div class="u-tries">
    <div><i style="height:32%"></i><b>38</b><small>Call 1</small></div>
    <div><i style="height:52%"></i><b>61</b><small>Call 2</small></div>
    <div><i style="height:74%"></i><b>86</b><small>Call 3</small></div>
  </div>
</div>"""


def history_row(robot, name, about, score, result, kind="", extra=""):
    note = f"<small>{extra}</small>" if extra else ""
    cls = f" res--{kind}" if kind else ""
    return (f'<div class="hist__row"><img class="robot" src="/assets/robots/{robot}.svg" alt="" width="40" height="40" loading="lazy">'
            f'<span class="hist__who"><b>{name}</b><small>{about}</small>{note}</span>'
            f'<span class="of100 num"><b>{score}</b>/100</span><span class="res{cls}">{result}</span></div>')


HISTORY = f"""<div class="u-card">
  <div class="u-title">History <span class="u-pill">Today</span></div>
  <div class="hist hist--s">
    {history_row("noor", "Noor", "with Khalid Aziz", 86, "Won", "won")}
    {history_row("sara", "Sara", "with Adel Rasheed", 78, "Won", "won")}
    {history_row("omar", "Omar", "with Mariam Saleh", 55, "Step forward", "step")}
    {history_row("yousef", "Yousef", "with Khalid Aziz", 0, "Not won", "", "Buyer hung up at 1:57")}
  </div>
</div>"""

RAMP = ('New reps take <strong>5.7 months</strong> on average to get up to speed (source: Sailes). '
        'Until then, every weak call is a lost deal.')

SCENARIOS = [
    ("customer-cap.webp", "Khalid Aziz", "Restaurant owner · Brisk", "I'm busy. You have one minute.",
     "Goal: earn ten minutes on Thursday."),
    ("customer-neutral.webp", "Adel Rasheed", "Property buyer · Sceptical", "Why this building and not the one next door?",
     "Goal: book a viewing for Sunday."),
    ("customer-hat.webp", "Mariam Saleh", "Gym owner · Guarded", "We already have a supplier.",
     "Goal: get her to ask for your price."),
]


def scenario_cards():
    out = []
    for img, name, role, line, goal in SCENARIOS:
        out.append(f"""<div class="u-card">
  <div class="u-cust"><img class="buyer" src="/assets/{img}" alt="" width="40" height="40" loading="lazy"><span><b>{name} <span class="u-ai">AI customer</span></b><small>{role}</small></span></div>
  <p class="u-say">{line}</p>
  <p style="margin-top:12px;font-size:13px;font-weight:600;color:#087547">{goal}</p>
</div>""")
    return f'<div class="u-grid">{"".join(out)}</div>'


# ─────────────────────────────── 1. AI Sales Training ───────────────────────────────

AI_SALES_TRAINING = {
    "file": "ai-sales-training.html",
    "url": "/ai-sales-training",
    "lang": "en",
    "title": "AI Sales Training for Sales Teams | Leadish",
    "description": "What AI sales training is, how it works and how to run it with your team. Leadish lets reps practise live calls with an AI customer, in Arabic or English.",
    "crumbs": [("Home", "/"), ("AI sales training", None)],
    "kicker": "AI sales training",
    "h1": "AI sales training your reps actually do.",
    "lede": "Leadish is AI sales training built as a game. Your reps sell to an AI customer out loud, get a score after every call, and race on a live leaderboard. You hear every call.",
    "note": "Free first challenge · 30 minutes · Arabic or English",
    "answer": ("What is AI sales training?",
               "AI sales training means salespeople practise real sales conversations with an AI that plays the customer. "
               "The AI talks back, raises objections and reacts to what the rep says, and every call is scored. "
               "Reps can repeat the same situation until they get it right, without risking a real customer. "
               "Leadish does this by voice, in Arabic or English, as a team game with a live leaderboard."),
    "panel": panel(f'<div class="u-grid">{CALL}{SCORES}{LEADERBOARD}</div>'),
    "body": "".join([
        section("How AI sales training works", prose("""<ol>
<li><strong>Set the customer.</strong> We set up AI customers around what you sell: their business, what they care about and their mood (brisk, guarded or sceptical).</li>
<li><strong>The rep calls and sells, out loud.</strong> No typing. It feels like a phone call, in Arabic or English.</li>
<li><strong>The AI customer answers back.</strong> It doubts, it haggles, and it can hang up, just like a real buyer.</li>
<li><strong>Every call ends with a score.</strong> It's out of 100. You also get the transcript, the recording and a coach's take on the call.</li>
<li><strong>The rep plays again to beat it.</strong> In a challenge they make as many calls as the clock allows, so practice turns into progress you can see.</li>
</ol>"""), lede="One round takes a few minutes. Nobody has to be told to play another one."),
        section("Why sales teams need it",
                prose(f"<p>Most sales training is watching: videos, slides, a workshop once a year. Then reps learn the objections for real, on your customers. {RAMP}</p>"
                      "<p>Practice is what closes that gap, but it rarely happens. Roleplay with a colleague feels awkward, managers don't have the time, and nobody keeps score. "
                      "AI sales training makes practice available any time, scored the same way for every rep, and measurable.</p>")
                + cards([
                    ("Practise without losing deals", "Mistakes happen with the AI customer, not with a real one. Reps arrive at real calls having already heard the hard questions."),
                    ("Repeat until it sticks", "The objections your team hears, from a new customer each time, and a score after every call."),
                    ("See who is ready", "Every call is scored and recorded, so you know who is ready for real customers and who needs one more round."),
                    ("Reps want to play", "Scores and a live leaderboard turn practice into a competition. The team plays because it's fun, not because it's mandatory."),
                ], cols=4)),
        section("AI sales training vs traditional training",
                table(["", "Videos and workshops", "Roleplay with a colleague", "Leadish"], [
                    ("How reps learn", "Watching and listening", "Acting out a call", "Selling out loud to an AI customer"),
                    ("How often", "Once, then forgotten", "When someone has time", "Any time, a few minutes per round"),
                    ("Realism", "None", "The colleague breaks character", "The customer doubts, haggles and can hang up"),
                    ("Feedback", "A quiz at best", "An opinion", "A score, transcript, recording and a coach's take"),
                    ("Manager view", "Who attended", "Nothing written down", "Every call, every rep, on one leaderboard"),
                    ("Language", "Usually one", "Whatever the pair speaks", "Arabic (several dialects) or English"),
                ], us_col=3),
                lede="Not a replacement for coaching. A way to make sure reps practise between coaching sessions."),
        section("What makes Leadish different", cards([
            ("It's a game", "Scores, a clock, and a live leaderboard the whole team can see. Reps sign in and join with a code, like a quiz game."),
            ("Voice, not chat", "Reps speak and listen, like a real phone call. Selling is said out loud, so practice should be too."),
            ("Arabic and English", "The AI customer speaks Gulf, Egyptian or Levantine Arabic, or English. See <a href=\"/arabic-sales-training\">Arabic sales training</a>."),
            ("Built around what you sell", "AI customers are set up for your industry, your customers and the objections your reps hear, not generic scripts."),
            ("You hear every call", "Score, transcript and recording for each rep, without sitting in on a single call."),
            ("Runs in the browser", "Reps open play.leadish.app, sign in and enter a code. Online or at your office."),
        ])),
        section("Who it's for", prose("""<ul>
<li><strong>Sales managers and heads of sales</strong> who want their team to practise more and want to know who is ready.</li>
<li><strong>Business owners</strong> with a sales team of six or more reps, who can't sit in on every call.</li>
<li><strong>HR and training (L&amp;D) teams</strong> looking for sales training that people actually finish.</li>
</ul>
<p>Leadish is used by teams that sell over the phone or face to face, such as real estate, cars, insurance, telecom, retail, software and agencies. It's built in Doha for sales teams in Qatar, Saudi Arabia and across the GCC.</p>""")),
    ]),
    "faq": [
        ("Does AI sales training replace a sales coach?",
         "No. A coach teaches the method; AI sales training gives reps the reps. With Leadish your team practises between coaching sessions, and you can see from the scores and recordings where coaching is needed."),
        ("How long does a round take?",
         "A single call takes a few minutes. A team challenge, where the whole team plays at the same time, takes 30 minutes."),
        ("Which languages does Leadish support?",
         "Arabic and English. In Arabic the AI customer speaks a Gulf, Egyptian or Levantine dialect. <a href=\"/arabic-sales-training\">More on Arabic sales training</a>."),
        ("Do reps need to install anything?",
         "No. Reps open play.leadish.app in the browser, sign in with their team account, and join with a code, a link or a QR code."),
        ("Can the AI customer match our products and customers?",
         "Yes. We set up the AI customer around what you sell: your industry, the kind of customer and the objections your reps actually hear."),
        ("How can we try it?",
         "Book a free 30-minute team challenge. We set up the customer, your team plays, and you get every score, transcript and recording. <a href=\"/book\">Book it here</a>."),
    ],
    "related": [
        ("/ai-sales-roleplay", "AI sales roleplay", "Practise the hard calls before they're real", "Objections, pitches and closing, with example scenarios."),
        ("/sales-training-for-teams", "For teams", "Train the whole team at once", "How a 30-minute team challenge works, and what managers get."),
        ("/arabic-sales-training", "Arabic", "Sales practice in everyday Arabic", "Gulf, Egyptian and Levantine Arabic, for teams across the GCC."),
    ],
    "close": CLOSE,
}

# ─────────────────────────────── 2. AI Sales Roleplay ───────────────────────────────

AI_SALES_ROLEPLAY = {
    "file": "ai-sales-roleplay.html",
    "url": "/ai-sales-roleplay",
    "lang": "en",
    "stage": True,
    "title": "AI Sales Roleplay: Practise Real Sales Calls | Leadish",
    "description": "AI sales roleplay lets reps practise objections, pitches and closing with an AI customer that talks back. Example scenarios and how Leadish runs it.",
    "crumbs": [("Home", "/"), ("AI sales roleplay", None)],
    "kicker": "AI sales roleplay",
    "h1": "Practise the hard calls before they're real.",
    "lede": "With Leadish, your rep picks up, the AI customer pushes back, and every call is scored and recorded. Objections, pitches and closing, one call after another.",
    "note": "Also called AI sales simulation",
    "answer": ("What is AI sales roleplay?",
               "AI sales roleplay is a practice call where an AI plays the customer. Instead of a colleague pretending to be a buyer, "
               "the AI stays in character: it has a business, a mood and real objections, and it reacts to what the rep says. "
               "It's also called AI sales simulation. With Leadish the roleplay is spoken, scored, and played as a team game."),
    "panel": panel('<div class="ld-host" data-ld-stage role="img" aria-label="A Leadish roleplay: a rep wins a call with an AI customer, the score flies to the live leaderboard and the crown moves to the new leader"></div>', stage=True),
    "body": "".join([
        section("What reps practise", cards([
            ("Objection handling", "“It's too expensive.” “We already have a supplier.” “Just send me an email.” The objections your reps hear every week, until answering them is automatic."),
            ("Cold calls and openers", "“I'm busy. You have one minute.” Practise the first 30 seconds, where most calls are won or lost."),
            ("Pitching", "Explain what you sell clearly and briefly, to a customer who interrupts and asks why it matters to them."),
            ("Negotiating", "The AI customer haggles. Practise holding your price and trading value instead of giving discounts."),
            ("Closing", "Ask for the meeting, the viewing or the order, and handle the last doubt before the yes."),
            ("Staying calm", "A customer who has had enough can hang up. Reps learn to keep the call alive without taking it personally."),
        ]), lede="Pick the situation. Every call is scored the same way, so practice is fair and comparable."),
        section("Example roleplay scenarios",
                panel(scenario_cards())
                + prose("<p>Each scenario is a customer, a mood and a goal, set up around what your team sells. Start a new challenge whenever you like.</p>"),
                lede="Three AI customers from Leadish, each with a different mood and a clear goal for the rep."),
        section("AI roleplay vs practising with a colleague",
                table(["", "Roleplay with a colleague", "AI roleplay with Leadish"], [
                    ("Realism", "Hard to stay in character", "The customer stays in character, every time"),
                    ("Availability", "When two people are free", "Any time, in a few minutes"),
                    ("Consistency", "Every colleague plays it differently", "The same scoring for every rep"),
                    ("Feedback", "An opinion", "A score, transcript, recording and a coach's take"),
                    ("Comfort", "Awkward in front of peers", "Practise alone with the AI, compete as a team"),
                ], us_col=2)),
        section("Sales simulation: use roleplay to assess your team",
                prose("<p>Because every call is scored the same way, a roleplay is also a fair test. "
                      "You can compare reps on the same kind of call and see who wins it, who takes a step forward, and who gets hung up on.</p>"
                      "<ul><li><strong>Onboarding check:</strong> make sure new reps can handle your top objections before they talk to real customers.</li>"
                      "<li><strong>Before a launch:</strong> practise the new pitch with the whole team before it goes live.</li>"
                      "<li><strong>Regular check-ins:</strong> a short challenge shows who has improved and who needs coaching.</li></ul>"
                      "<p>Every call comes with a score, the transcript, the recording and a coach's take. "
                      "See how this works for a whole team on <a href=\"/sales-training-for-teams\">sales training for teams</a>.</p>")),
        section("How a roleplay round works", cards([
            ("Voice", "Your rep picks up and sells, out loud. In Arabic or English."),
            ("Response", "The AI customer answers back. It doubts, it haggles, and it can hang up."),
            ("Progress", "Every call ends with a score out of 100. Then your rep plays again to beat it."),
            ("Competition", "Scores land on a live leaderboard. The whole team sees who is on top."),
        ], cols=4, numbered=True)),
    ]),
    "faq": [
        ("Is AI sales roleplay the same as AI sales simulation?",
         "Mostly, yes. Both mean practising a sales conversation with an AI customer. “Simulation” is often used when the goal is to assess a rep; “roleplay” when the goal is practice. Leadish does both: every roleplay is scored."),
        ("Can the AI customer hang up?",
         "Yes. If the rep loses the customer's interest, the customer can end the call, just like in real life."),
        ("Can we roleplay our own product and customers?",
         "Yes. We set up the AI customer around what you sell, including the objections your reps actually hear."),
        ("Does the roleplay work in Arabic?",
         "Yes. The AI customer speaks Gulf, Egyptian or Levantine Arabic, or English. <a href=\"/arabic-sales-training\">More on Arabic sales training</a>."),
        ("How long is a roleplay call?",
         "A few minutes. Then reps can call again to beat their score."),
        ("What feedback do reps get?",
         "A score out of 100 after every call, plus the transcript, the recording and a coach's take. Managers see all of it for every rep."),
    ],
    "related": [
        ("/ai-sales-training", "AI sales training", "What AI sales training is", "How it works, why teams need it, and how it compares to traditional training."),
        ("/sales-training-for-teams", "For teams", "Run it with your whole team", "A 30-minute team challenge with a live leaderboard."),
        ("/arabic-sales-training", "Arabic", "Roleplay in Arabic", "Practise in Gulf, Egyptian or Levantine Arabic."),
    ],
    "close": ("Start practising against AI.",
              "Book a free 30-minute team challenge. We set up the AI customers around what you sell, and your team plays.",
              BOOK),
}

# ─────────────────────────────── 3. Sales Training for Teams ───────────────────────────────

SALES_TRAINING_TEAMS = {
    "file": "sales-training-for-teams.html",
    "url": "/sales-training-for-teams",
    "lang": "en",
    "title": "Sales Training for Teams: Practice, Scores and a Live Leaderboard | Leadish",
    "description": "Train your whole sales team with AI practice calls, a score for every rep and a live leaderboard. Run a free 30-minute team challenge with Leadish.",
    "crumbs": [("Home", "/"), ("Sales training for teams", None)],
    "kicker": "Sales training for teams",
    "h1": "Train the whole team, not one rep at a time.",
    "lede": "A team challenge puts every rep in the same game at the same time: the same challenge, the same clock, and one live leaderboard. You get every call.",
    "note": "Free first challenge · 30 minutes · Online or at your office",
    "answer": ("How do you train a sales team with Leadish?",
               "You run a team challenge. We set up AI customers around what you sell. Your reps sign in, join with a code and make as many calls as the clock allows, "
               "and scores land on a live leaderboard. You get every score, transcript and recording, so you know who is ready and who needs coaching."),
    "panel": panel(f'<div class="u-grid u-grid--2">{HISTORY}{LEADERBOARD}</div>'),
    "body": "".join([
        section("The problems it solves", cards([
            ("Onboarding takes months", RAMP),
            ("No time to listen to calls", "Managers can't sit in on every call. Leadish records and scores every practice call, so you can review the ones that matter."),
            ("Training doesn't stick", "A workshop is forgotten within weeks. Short, regular rounds keep the skills fresh, and reps come back because it's a game."),
            ("You can't see who's ready", "Every call is scored the same way, so the leaderboard is a fair comparison. You see who wins the call and who gets hung up on."),
        ], cols=4)),
        section("How a team challenge works", cards([
            ("Tell us what you sell", "A short onboarding call: your industry, your customers, the objections your reps hear."),
            ("We set up the AI customers", "Around your business, your customers and your objections."),
            ("Reps join with a code", "They open play.leadish.app, sign in with their team account and enter the code, or use a link or QR code. Nothing to install."),
            ("Thirty minutes, one leaderboard", "Reps make as many calls as they can. Scores land on the live leaderboard for the whole team to see."),
            ("You get the results", "Every score, transcript, recording and coach's take, for each rep."),
        ], cols=3, numbered=True), lede="Thirty minutes from start to leaderboard."),
        section("Use it for", cards([
            ("Onboarding new reps", "New reps practise your real objections before they meet real customers, and you can see when they're ready."),
            ("Weekly practice", "Start a new challenge every week. The leaderboard keeps the team coming back."),
            ("Before a launch", "Practise a new product, price or pitch with the whole team before it reaches customers."),
            ("Performance check", "The same scoring for everyone makes the results comparable. Spot who needs coaching, and on what."),
        ], cols=4)),
        section("What managers get", prose("""<ul>
<li><strong>A score out of 100 for every call</strong>, and what made it.</li>
<li><strong>The buyer's mood</strong>: how warm the customer was by the end.</li>
<li><strong>The transcript and recording</strong> of each call, so you can hear exactly what was said.</li>
<li><strong>The result</strong>: won, a step forward, or not won.</li>
<li><strong>A live leaderboard</strong> that you and your team both see during the challenge.</li>
</ul>
<p>You know who is ready for real customers and who needs one more round, without sitting in on a single call.</p>""")),
        section("Teams already play", cards([
            ("250 people", "played Leadish at a single event."),
            ("~30 challenges a day", "from one sales team in Doha."),
        ], cols=2), lede="Leadish is built in Doha for sales teams in Qatar, Saudi Arabia and across the GCC."),
    ]),
    "faq": [
        ("How many reps can play?",
         "The whole team plays at the same time. The free team challenge works best for a team of about ten reps."),
        ("Do reps need to download anything?",
         "No. Leadish runs in the browser at play.leadish.app. Reps sign in with their team account and join with a code, a link or a QR code."),
        ("Can we do it at our office?",
         "Yes. A team challenge can run online or in person at your office."),
        ("How long does a team challenge take?",
         "30 minutes, plus a short onboarding call beforehand so we can set up the AI customers for what you sell."),
        ("What does it cost?",
         "Your first team challenge is free. After it, we'll suggest a plan that fits your team size."),
        ("Does it work for Arabic-speaking teams?",
         "Yes. Reps can practise in Arabic (Gulf, Egyptian and Levantine) or English. <a href=\"/arabic-sales-training\">More on Arabic sales training</a>."),
    ],
    "related": [
        ("/ai-sales-roleplay", "AI sales roleplay", "Example roleplay scenarios", "The AI customers your reps practise with, and what they learn."),
        ("/ai-sales-training", "AI sales training", "What AI sales training is", "And how it compares to workshops and peer roleplay."),
        ("/arabic-sales-training", "Arabic", "For teams across the GCC", "Practice in Gulf, Egyptian and Levantine Arabic."),
    ],
    "close": ("Experience Leadish with your team.",
              "Book a free 30-minute team challenge. Your team plays, you get every score and recording.",
              BOOK),
}

# ─────────────────────────────── 4. Arabic AI Sales Training (English) ───────────────────────────────

DIALECTS = [
    ("Gulf Arabic", "خليجي", "السعر غالي شوي.", "“The price is a bit high.”"),
    ("Egyptian Arabic", "مصري", "الكلام ده حلو، بس السعر عالي أوي.", "“That sounds nice, but the price is really high.”"),
    ("Lebanese Arabic", "لبناني", "خليني فكّر فيها.", "“Let me think about it.”"),
    ("Jordanian Arabic", "أردني", "مش وقته هسّا.", "“Now's not the time.”"),
]
FACES = ["customer-cap.webp", "customer-hat.webp", "customer-neutral.webp", "customer-cap.webp"]


def dialect_cards(lang="en"):
    out = []
    for (name, name_ar, ar, en), face in zip(DIALECTS, FACES):
        label = name_ar if lang == "ar" else name
        tag = "عميل افتراضي" if lang == "ar" else "AI customer"
        trans = "" if lang == "ar" else f'<p class="u-trans">{en}</p>'
        out.append(f"""<div class="u-card">
  <div class="u-cust"><img class="buyer" src="/assets/{face}" alt="" width="40" height="40" loading="lazy"><span><b>{label} <span class="u-ai">{tag}</span></b></span></div>
  <p class="u-say" lang="ar" dir="rtl">{ar}</p>{trans}
</div>""")
    return f'<div class="u-grid u-grid--2">{"".join(out)}</div>'


ARABIC_EN = {
    "file": "arabic-sales-training.html",
    "url": "/arabic-sales-training",
    "lang": "en",
    "alternates": [("en", "/arabic-sales-training"), ("ar", "/ar/sales-training")],
    "title": "Arabic AI Sales Training for GCC Sales Teams | Leadish",
    "description": "AI sales roleplay in Arabic: reps practise with an AI customer in Gulf, Egyptian or Levantine Arabic, or English. Built in Doha for teams in Qatar, Saudi Arabia and the GCC.",
    "crumbs": [("Home", "/"), ("Arabic sales training", None)],
    "kicker": "Arabic AI sales training",
    "h1": "Sales practice in the Arabic your customers speak.",
    "lede": "Leadish's AI customers speak Gulf, Egyptian and Levantine Arabic, and English. Your reps practise the conversations they have with real customers, in everyday Arabic.",
    "note": "Built in Doha for teams in Qatar, Saudi Arabia and the GCC",
    "actions": [("Run a free team challenge", "/book", "primary"), ("اقرأ بالعربية", "/ar/sales-training", "glass")],
    "answer": ("What is Arabic AI sales training?",
               "It's sales practice where the AI customer speaks Arabic. With Leadish, reps talk out loud to an AI customer in Gulf, Egyptian or Levantine Arabic, or in English. "
               "The customer pushes back like a real buyer, and every call is scored. Leadish is built in Doha, Qatar, for sales teams across the GCC."),
    "panel": panel(dialect_cards("en")),
    "body": "".join([
        section("Why dialect matters in sales", prose(
            "<p>Customers in Riyadh, Doha or Cairo don't speak textbook Arabic, and they don't buy in it either. "
            "A rep who has only practised in English, or in formal Arabic, hears a different conversation on the real call: different words for “expensive”, different ways of saying “not now”.</p>"
            "<p>Practising in the dialect is practising the real call. With Leadish the AI customer speaks everyday Arabic and raises the objections your team gives us, so your reps practise what they will hear.</p>")),
        section("Built for Qatar, Saudi Arabia and the GCC", cards([
            ("Qatar", "Leadish is built in Doha. Challenges can run at your office or online, for teams in real estate, cars, insurance, telecom, retail and more."),
            ("Saudi Arabia", "Practise with an AI customer that speaks Gulf Arabic. Challenges run online, so teams anywhere in the Kingdom can play."),
            ("Mixed teams", "Many GCC sales teams mix Arabic and English speakers. Each rep can practise in Arabic or in English."),
        ])),
        section("What your reps can practise in Arabic", prose("""<ul>
<li><strong>Price objections:</strong> “السعر غالي شوي” and every other way of saying it.</li>
<li><strong>Competitor objections:</strong> “We already have a supplier.”</li>
<li><strong>Timing:</strong> “Not now”, “Call me next month”, “Send me the details.”</li>
<li><strong>Cold calls and openers:</strong> the first 30 seconds with a busy customer.</li>
<li><strong>Closing:</strong> asking for the meeting, the viewing or the order.</li>
</ul>
<p>See all the situations reps practise on <a href="/ai-sales-roleplay">AI sales roleplay</a>.</p>""")),
        section("Arabic sales training options",
                table(["", "Classroom courses", "English-first AI roleplay tools", "Leadish"], [
                    ("Language", "Arabic, often formal", "Mainly English", "Gulf, Egyptian or Levantine Arabic, or English"),
                    ("Practice per rep", "Little", "Yes", "Yes, out loud, call after call"),
                    ("Feedback", "From the trainer", "Scores and reports", "Score, transcript, recording and a coach's take"),
                    ("Team format", "A class", "Usually individual", "A team challenge with a live leaderboard"),
                    ("Built in the region", "Often", "Rarely", "Built in Doha"),
                ], us_col=3)),
    ]),
    "faq": [
        ("Which Arabic dialects does Leadish speak?",
         "Gulf (Khaleeji), Egyptian and Levantine (Lebanese and Jordanian). Reps can also practise in English."),
        ("Is Leadish available in Saudi Arabia?",
         "Yes. Leadish is based in Doha, and team challenges can run online, so teams anywhere in Saudi Arabia and the GCC can play."),
        ("Can Arabic- and English-speaking reps play in the same challenge?",
         "Yes. A challenge can mix Arabic and English customers, and everyone's score lands on the same leaderboard."),
        ("How do we start?",
         "Book a free 30-minute team challenge. Tell us what you sell and whether your customers speak Arabic, English or both, and we set up the AI customers. <a href=\"/book\">Book it here</a>."),
    ],
    "related": [
        ("/ar/sales-training", "العربية", "اقرأ هذه الصفحة بالعربية", "تدريب المبيعات بالذكاء الاصطناعي باللغة العربية."),
        ("/ai-sales-roleplay", "AI sales roleplay", "Example roleplay scenarios", "The AI customers your reps practise with."),
        ("/sales-training-for-teams", "For teams", "Run it with your whole team", "A 30-minute team challenge with a live leaderboard."),
    ],
    "close": ("Practise in Arabic with your team.",
              "Book a free 30-minute team challenge. Tell us what you sell and which languages your customers speak.",
              BOOK),
}

# ─────────────────────────────── 4b. Arabic version ───────────────────────────────

ARABIC_AR = {
    "file": "ar/sales-training.html",
    "url": "/ar/sales-training",
    "lang": "ar",
    "alternates": [("en", "/arabic-sales-training"), ("ar", "/ar/sales-training")],
    "title": "تدريب المبيعات بالذكاء الاصطناعي باللغة العربية | Leadish",
    "description": "تدريب مبيعات بالذكاء الاصطناعي باللهجات العربية: يتدرّب فريقك على مكالمات صوتية مع عميل افتراضي يتحدث الخليجية والمصرية والشامية. من الدوحة لفرق المبيعات في قطر والسعودية والخليج.",
    "crumbs": [("الرئيسية", "/"), ("تدريب المبيعات بالعربية", None)],
    "kicker": "تدريب المبيعات بالذكاء الاصطناعي",
    "h1": "تدرّب على البيع باللهجة التي يتحدث بها عملاؤك.",
    "lede": "العملاء الافتراضيون في Leadish يتحدثون الخليجية والمصرية والشامية، والإنجليزية أيضاً. يتدرّب مندوبوك على المحادثات التي يخوضونها مع العملاء الحقيقيين، بالعربية اليومية.",
    "note": "صُنع في الدوحة لفرق المبيعات في قطر والسعودية والخليج",
    "actions": [("احجز تحدياً مجانياً لفريقك", "/book", "primary"), ("Read in English", "/arabic-sales-training", "glass")],
    "answer": ("ما هو تدريب المبيعات بالذكاء الاصطناعي باللغة العربية؟",
               "هو تدريب على البيع يكون فيه العميل ذكاءً اصطناعياً يتحدث العربية. مع Leadish يتحدث المندوب بصوته مع عميل افتراضي باللهجة الخليجية أو المصرية أو الشامية، أو بالإنجليزية. "
               "يعترض العميل ويفاوض مثل أي مشترٍ حقيقي، وتحصل كل مكالمة على تقييم. تم تطوير Leadish في الدوحة لفرق المبيعات في قطر والسعودية ودول الخليج."),
    "panel": panel(dialect_cards("ar")),
    "body": "".join([
        section("لماذا تهمّ اللهجة في البيع؟", prose(
            "<p>العملاء في الرياض والدوحة والقاهرة لا يتحدثون العربية الفصحى، ولا يشترون بها أيضاً. "
            "المندوب الذي تدرّب بالإنجليزية أو بالفصحى فقط يسمع محادثة مختلفة في المكالمة الحقيقية: كلمات مختلفة لكلمة «غالي»، وطرق مختلفة لقول «مو الحين».</p>"
            "<p>التدريب باللهجة هو تدريب على المكالمة الحقيقية. مع Leadish يتحدث العميل الافتراضي بالعربية اليومية ويطرح الاعتراضات التي يعطينا إياها فريقك، فيتدرّب مندوبوك على ما سيسمعونه.</p>")),
        section("كيف يعمل التدريب؟", cards([
            ("نجهّز العملاء", "نجهّز عملاء افتراضيين حول ما تبيعه: نوع نشاطهم، وما يهمّهم، ومزاجهم (مستعجل أو متحفّظ أو متشكّك)."),
            ("المندوب يتصل ويبيع", "بصوته، مثل مكالمة هاتفية حقيقية، بالعربية أو بالإنجليزية."),
            ("العميل يرد ويعترض", "يشكّك ويفاوض على السعر، وقد يُنهي المكالمة."),
            ("تقييم بعد كل مكالمة", "نتيجة من ١٠٠، مع النص الكامل والتسجيل وملاحظات المدرّب. ويتصل المندوب مرة بعد مرة حتى ينتهي وقت التحدي."),
        ], cols=4, numbered=True)),
        section("مصمَّم لقطر والسعودية والخليج", cards([
            ("قطر", "تم تطوير Leadish في الدوحة. يمكن تنظيم التحديات في مكتبك أو عبر الإنترنت، لفرق العقارات والسيارات والتأمين والاتصالات والتجزئة وغيرها."),
            ("السعودية", "تدرّب مع عميل افتراضي يتحدث اللهجة الخليجية. التحديات تعمل عبر الإنترنت، فيمكن لأي فريق في المملكة المشاركة."),
            ("الفرق المختلطة", "كثير من فرق المبيعات في الخليج تجمع متحدثين بالعربية والإنجليزية. ويمكن أن يجمع التحدي الواحد عملاء بالعربية وعملاء بالإنجليزية."),
        ])),
        section("على ماذا يتدرّب مندوبوك؟", prose("""<ul>
<li><strong>اعتراضات السعر:</strong> «السعر غالي شوي» وكل الطرق الأخرى لقولها.</li>
<li><strong>اعتراضات المنافسين:</strong> «عندنا مورّد من زمان».</li>
<li><strong>التوقيت:</strong> «مو الحين»، «كلمني الشهر الجاي»، «أرسل لي التفاصيل».</li>
<li><strong>المكالمات الباردة:</strong> أول ٣٠ ثانية مع عميل مشغول.</li>
<li><strong>الإغلاق:</strong> طلب الاجتماع أو المعاينة أو الطلب.</li>
</ul>""")),
        section("ما الذي يحصل عليه المدير؟", prose("""<ul>
<li><strong>نتيجة من ١٠٠ لكل مكالمة</strong>، وما الذي صنعها.</li>
<li><strong>النص الكامل والتسجيل</strong> لكل مكالمة، لتسمع بالضبط ما قيل.</li>
<li><strong>لوحة نتائج مباشرة</strong> يراها الفريق كله أثناء التحدي.</li>
</ul>
<p>تعرف من هو جاهز للعملاء الحقيقيين ومن يحتاج جولة أخرى، دون أن تحضر أي مكالمة.</p>""")),
    ]),
    "faq": [
        ("ما اللهجات العربية التي يتحدثها Leadish؟",
         "الخليجية والمصرية والشامية (اللبنانية والأردنية). ويمكن للمندوبين التدرّب بالإنجليزية أيضاً."),
        ("هل Leadish متاح في السعودية؟",
         "نعم. مقرّنا في الدوحة، والتحديات الجماعية تعمل عبر الإنترنت، فيمكن لأي فريق في السعودية والخليج المشاركة."),
        ("كم تستغرق المكالمة الواحدة؟",
         "بضع دقائق. والتحدي الجماعي، حيث يلعب الفريق كله في نفس الوقت، يستغرق ٣٠ دقيقة."),
        ("هل يحتاج المندوبون إلى تثبيت تطبيق؟",
         "لا. يفتح المندوب play.leadish.app في المتصفح، ويسجّل الدخول بحسابه في الفريق، ثم ينضم إلى التحدي برمز أو رابط أو رمز QR."),
        ("كيف نبدأ؟",
         "احجز تحدياً جماعياً مجانياً مدته ٣٠ دقيقة. أخبرنا بما تبيعه وباللغات التي يتحدث بها عملاؤك، ونحن نجهّز العملاء الافتراضيين. <a href=\"/book\">احجز من هنا</a>."),
    ],
    "related": [
        ("/arabic-sales-training", "English", "Read this page in English", "Arabic AI sales training for GCC sales teams."),
        ("/ai-sales-roleplay", "AI roleplay", "AI sales roleplay", "Example scenarios (in English)."),
        ("/sales-training-for-teams", "For teams", "Sales training for teams", "How a team challenge works (in English)."),
    ],
    "close": ("جرّب Leadish مع فريقك.",
              "التحدي الجماعي الأول مجاني: ٣٠ دقيقة، فريقك كله، ولوحة نتائج مباشرة.",
              "احجز تحدياً مجانياً"),
}

PAGES = [AI_SALES_TRAINING, AI_SALES_ROLEPLAY, SALES_TRAINING_TEAMS, ARABIC_EN, ARABIC_AR]
