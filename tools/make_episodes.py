#!/usr/bin/env python3
"""Build one page per Collecting Scars episode (show notes + Q&A + schema).

Edit EPISODES below and run:  python3 tools/make_episodes.py
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://coffeycompassrealtygroup.com"
SPOTIFY = "https://open.spotify.com/show/1Q0vZeX5zHtaPFLy4Xs3ID"
APPLE_SHOW = "https://podcasts.apple.com/us/podcast/collecting-scars-with-mark-coffey/id6835724355"

EPISODES = [
    {
        "num": 3, "slug": "podcast-ep3-jod-woods",
        "title": "Business Is Personal", "guest": "Jod Woods",
        "guest_role": "second-generation owner, Economy Heating, Air Conditioning and Plumbing",
        "yt": "06YoLkX83ec", "apple": APPLE_SHOW,
        "lead": "Jod Woods was five when his dad started Economy Heating, Air Conditioning and Plumbing. Fifty years later he runs it with his brother Jeff and a staff of 27. Jod talks with Mark about growing up inside a family business, leaving it and coming back, covering payroll from his own savings, and the one conversation he would still want to have with his dad.",
        "moments": [
            "Why the smell of fuel oil still reminds him of his dad coming home from work",
            "What the stress of starting a business did to his parents' marriage",
            "Leaving the family business for a big engineering company, and what he regrets about how he left",
            "His dad's rule about the homeless man downtown: no cash, but a hot meal",
            "His wife, an accountant, taking over the office and the growth that followed",
            "The front porch where he decided to stop running sales calls and hand them to his nephew",
            "Taking money out of his personal savings to make payroll",
            "Why owners are quick to hire and slow to fire",
            "Why the last word on his dad is gratitude, not business",
        ],
        "qas": [
            ("What is it like to grow up in a family business?",
             "Jod says kids feel the stress even when parents try to shield them. His dad started the business when Jod was five, and the uncertainty of going from a steady job to a business that might bring in nothing one week and too much work the next was hard on the family."),
            ("Should you leave the family business to work somewhere else?",
             "Jod left for about four years to work at a large company because the business couldn't support three families yet. He says the change was good for him and he came back with a better perspective. What he regrets is how he left, not that he left."),
            ("When should a business owner stop doing sales themselves?",
             "When the business needs a full-time manager more than it needs another sales call. Jod remembers standing on a customer's front porch and deciding it was his last one. His nephew took over sales and, in Jod's words, is far better at it than he was."),
            ("Why do business owners keep employees too long?",
             "Jod says owners hire for potential, and when someone doesn't reach it, the owner blames himself and gives one more chance, one more class, one more tool. His lesson: some people don't want it, and no amount of training changes that. Be quicker to make the call."),
            ("What does owning a business cost a family?",
             "Sleepless nights, long days and moments you can't get back. Jod talks about being at the mall or a birthday party with his mind somewhere else. His advice: if you want firm boundaries between work and family, don't start a business."),
        ],
    },
    {
        "num": 2, "slug": "podcast-ep2-shane-harris",
        "title": "From Sweeping Floors to Owning the Shop", "guest": "Shane Harris",
        "guest_role": "owner, Big O Tires Mooresville",
        "yt": "bwMnDvMjGBw", "apple": APPLE_SHOW,
        "lead": "Shane Harris started at Big O Tires in Mooresville sweeping out cars at the oil change building. Twenty years later he and his wife Jessica bought the store. Shane talks with Mark about running a shop like you own it before you do, why flat repairs are still free, closing on Sundays, firing a customer, and why he doesn't believe in luck.",
        "moments": [
            "Going from sweeping out cars to owning the store, with no college degree",
            "How a tire shop keeps customers happy when nobody wants to be there",
            "Why flat repairs are still free, even though it ties up a bay and a tech",
            "Keeping nearly every employee after the sale, and working with your team instead of over them",
            "Calling another tire store to make sure a customer wasn't overcharged",
            "Why the shop is closed on Sundays",
            "The Big O car show and where the money goes",
            "Setting boundaries with customers, and why most of them come back",
            "Advice for young people: don't listen to the naysayers",
        ],
        "qas": [
            ("Do you need a college degree to own a business?",
             "Shane doesn't have one. He started sweeping out cars, learned the shop from the inside, and realized there was no ceiling at Big O other than owning it one day. Twenty years later he did."),
            ("Why does Big O Tires Mooresville still fix flats for free?",
             "It came from Big O's playbook and the previous owner, and Shane kept it even though many dealers have dropped it. It costs a bay and a technician's time, but he says it works: it shows customers the little things matter."),
            ("How do you keep employees when you buy the business you work for?",
             "Shane kept nearly all of the staff when he bought the store. He thinks it worked because the team had already worked alongside him, and he still steps in when someone calls in. He wants employees working with him, not for him."),
            ("Should a business owner ever fire a customer?",
             "Mark and Shane agree there's a difference between someone having a bad day and someone who is demanding or demeaning to your staff. You have to set boundaries. Shane's observation: nearly every customer they've parted ways with has eventually come back."),
            ("What advice does Shane give someone who wants to start a business?",
             "Find work you love, and be there when the business needs you. Don't spend your energy on why you can't do something; spend it on how you can. And don't listen to the naysayers. Far more people will cheer when you succeed than will notice if you fail."),
        ],
    },
    {
        "num": 1, "slug": "podcast-ep1-mike-wood",
        "title": "The Price of Success", "guest": "Mike Wood",
        "guest_role": "owner, Bailey & Wood Financial Group",
        "yt": "0fAGQLKhDVY",
        "apple": "https://podcasts.apple.com/us/podcast/the-price-of-success-mike-woods-untold-story/id6835724355?i=1000802562369",
        "lead": "Mike Wood started Bailey & Wood Financial Group heading into the 2008 crash, with no degree and a small office in Whiteland. He maxed out a credit card to take four top agents to Ruth's Chris and ask what they hated about lenders. Mike talks with Mark about splitting the first commission three ways, why hope is the most dangerous word in business, building culture, and what the early years cost his family.",
        "moments": [
            "The Ruth's Chris dinner and the notepad he still has",
            "Closing the first deal and splitting it three ways",
            "Why hope is the most dangerous word in business",
            "Getting better by subtraction: letting go of people who don't fit the culture",
            "Why \"it must be nice\" is the fastest way to make him mad",
            "A sales manager who got closing signatures in his tux on his wedding day",
            "What his oldest daughter gave up while the business was young",
            "Why real estate and lending need to get back to educating clients",
            "The farmer with a gym bag full of cash, and why you never judge a client",
        ],
        "qas": [
            ("How did Bailey & Wood Financial Group get started?",
             "Mike started it heading into the 2008 crash from a small office in Whiteland. He maxed out a credit card to take four prominent real estate agents to dinner and wrote down what they liked and didn't like about lenders. Communication came up over and over, so that's what he built the company around. He doesn't recommend the credit card part."),
            ("Why does Mike Wood say hope is dangerous?",
             "Because hoping something happens means you aren't making it happen. Mike says you have to picture the goal, believe it, and go do the work."),
            ("When should a business let go of a top producer?",
             "When they don't fit the culture, even if they bring in business. Mike compares it to a sports team that gets better by subtraction. It can mean stepping back in yourself for a while, but every time he's done it, the company came out better."),
            ("What does building a business cost a family?",
             "Mike is honest that it put strain on his home life. His oldest daughter grew up while he was still figuring out balance, and he says his younger two have benefited from what he learned. You only get one family."),
            ("What advice would Mike give his 18-year-old self?",
             "Slow down and be a better listener. Other people may have good ideas that contradict yours, and they may be right."),
        ],
    },
]


def esc(s):
    return html.escape(s, quote=True)


def page(ep):
    name = f"{ep['title']}: {ep['guest']}"
    url = f"{SITE}/{ep['slug']}.html"
    yt_url = f"https://www.youtube.com/watch?v={ep['yt']}"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "PodcastEpisode",
                "name": name,
                "episodeNumber": ep["num"],
                "url": url,
                "description": ep["lead"],
                "partOfSeries": {"@type": "PodcastSeries", "name": "Collecting Scars with Mark Coffey",
                                 "url": f"{SITE}/podcast.html"},
                "author": {"@type": "Person", "name": "Mark Coffey"},
                "actor": [{"@type": "Person", "name": "Mark Coffey"},
                          {"@type": "Person", "name": ep["guest"], "jobTitle": ep["guest_role"]}],
                "associatedMedia": {"@type": "VideoObject", "name": name, "embedUrl":
                                    f"https://www.youtube-nocookie.com/embed/{ep['yt']}", "url": yt_url,
                                    "thumbnailUrl": f"https://i.ytimg.com/vi/{ep['yt']}/hqdefault.jpg"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ep["qas"]],
            },
        ],
    }
    moments = "".join(f"<li>{esc(m)}</li>" for m in ep["moments"])
    qas = "".join(f'<details class="qa"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                  for q, a in ep["qas"])
    others = "".join(
        f'<li><a href="{o["slug"]}.html">Ep. {o["num"]}: {esc(o["title"])}, {esc(o["guest"])}</a></li>'
        for o in EPISODES if o is not ep)
    desc = f"Collecting Scars Ep. {ep['num']}: {ep['guest']}, {ep['guest_role']}, talks with Mark Coffey about {ep['title'].lower()}. Show notes, key moments and questions answered."
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(name)} | Collecting Scars Ep. {ep['num']}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="img/logo.webp">
<link rel="stylesheet" href="style.css">
<style>
.qa{{border-bottom:1px solid #e3e0da;padding:18px 0}}
.qa summary{{cursor:pointer;font-weight:600;font-size:1.1rem;list-style:none;position:relative;padding-right:32px}}
.qa summary::-webkit-details-marker{{display:none}}
.qa summary::after{{content:"+";position:absolute;right:4px;top:-2px;font-size:1.4rem;font-weight:400}}
.qa[open] summary::after{{content:"\\2212"}}
.qa p{{margin:12px 0 0;max-width:720px;line-height:1.6}}
.ep-wrap{{max-width:820px}}
.ep-wrap ul{{line-height:1.7;padding-left:20px}}
</style>
<script type="application/ld+json">{json.dumps(schema)}</script>
</head>
<body data-page="podcast">
<div id="site-header"></div>
<header class="page-hero"><div class="wrap">
<div class="eyebrow">Collecting Scars with Mark Coffey · Ep. {ep['num']}</div>
<h1>{esc(ep['title'])}: {esc(ep['guest'])}</h1>
<p class="lead">{esc(ep['lead'])}</p>
<div class="btns"><a class="btn solid" href="{yt_url}" target="_blank" rel="noopener">Watch on YouTube</a><a class="btn line" href="{SPOTIFY}" target="_blank" rel="noopener">Spotify</a><a class="btn line" href="{ep['apple']}" target="_blank" rel="noopener">Apple Podcasts</a></div>
</div></header>
<section><div class="wrap ep-wrap">
<div class="pod-video"><iframe src="https://www.youtube-nocookie.com/embed/{ep['yt']}" title="{esc(name)} | Collecting Scars Ep. {ep['num']}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
<h2>In this episode</h2>
<ul>{moments}</ul>
<h2>Questions this episode answers</h2>
{qas}
<h2>More episodes</h2>
<ul>{others}<li><a href="podcast.html">All episodes</a></li></ul>
<p>Collecting Scars is sponsored by <a href="index.html">Coffey Compass Realty Group</a> of Keller Williams in Mooresville, Indiana, and Bailey &amp; Wood Financial Group (NMLS #2334). <a href="podcast.html">Have a story worth telling?</a></p>
</div></section>
<div id="site-footer"></div>
<script src="site.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    for ep in EPISODES:
        path = os.path.join(ROOT, ep["slug"] + ".html")
        open(path, "w").write(page(ep))
        print("wrote", path)
