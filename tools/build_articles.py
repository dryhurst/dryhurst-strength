#!/usr/bin/env python3
"""Builds the article pages in site/articles from the content below. Run: python3 tools/build_articles.py"""
import json, os, html

ROOT = os.path.join(os.path.dirname(__file__), '..', 'site', 'articles')
BASE = 'https://dryhurststrength.com'
PUBLISHED = '2026-12-05'
PUBLISHED_TEXT = 'December 5, 2026'

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<!-- Analytics opt-out for the owner's own browsers. Visit /?notrack=1 once to switch all analytics off in that browser, /?notrack=0 to switch them back on. -->
<script>
  (function () {{
    try {{
      var m = /[?&]notrack=([01])/.exec(location.search);
      if (m) {{
        if (m[1] === '1') localStorage.setItem('plausible_ignore', 'true'); else localStorage.removeItem('plausible_ignore');
        addEventListener('DOMContentLoaded', function () {{
          var n = document.createElement('div');
          n.textContent = m[1] === '1' ? 'Analytics are OFF in this browser. Your visits are not counted.' : 'Analytics are back ON in this browser.';
          n.style.cssText = 'position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:99;background:#eee9e1;color:#12161a;padding:12px 18px;font:600 16px/1.3 system-ui,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.5)';
          document.body.appendChild(n); setTimeout(function () {{ n.remove(); }}, 8000);
        }});
      }}
      window.dhsNoTrack = localStorage.getItem('plausible_ignore') === 'true';
    }} catch (e) {{ window.dhsNoTrack = false; }}
  }})();
  function dhsLoad(src) {{ var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); }}
</script>
<!-- Google tag (gtag.js) -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{ if (!window.dhsNoTrack) dataLayer.push(arguments); }}
  if (window.dhsNoTrack) window['ga-disable-G-KK9XJHJ6T9'] = true;
  else dhsLoad('https://www.googletagmanager.com/gtag/js?id=GTM-WCDNPQR9');
  gtag('js', new Date());

  gtag('config', 'GTM-WCDNPQR9');
  gtag('config', 'G-KK9XJHJ6T9');
  gtag('config', 'AW-18614030928');
</script>
<!-- Privacy-friendly analytics by Plausible -->
<script>
  if (window.dhsNoTrack) window.plausible = function () {{}};
  else {{
    dhsLoad('https://plausible.io/js/pa-ZJvEWShsc-6B55sFGBMFv.js');
    window.plausible=window.plausible||function(){{(plausible.q=plausible.q||[]).push(arguments)}},plausible.init=plausible.init||function(i){{plausible.o=i||{{}}}};
    plausible.init()
  }}
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_tag}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="DRYHURST STRENGTH">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://dryhurststrength.com/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12161a">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%2312161a'/%3E%3Cg transform='rotate(-35 32 32)' fill='%23d4853f'%3E%3Crect x='18' y='28.5' width='28' height='7'/%3E%3Crect x='12' y='15' width='9' height='34' rx='2.5'/%3E%3Crect x='43' y='15' width='9' height='34' rx='2.5'/%3E%3Crect x='4' y='22' width='6.5' height='20' rx='2'/%3E%3Crect x='53.5' y='22' width='6.5' height='20' rx='2'/%3E%3C/g%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;800;900&family=Newsreader:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/articles/articles.css">
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
<header class="top">
  <div class="topbar"><div class="wrap"><div><a href="https://wa.me/17086649771" target="_blank" rel="noopener">WhatsApp</a> <a href="tel:+17086649771">708-664-9771</a></div></div></div>
  <div class="wrap">
    <a class="mark" href="/" aria-label="DRYHURST STRENGTH, home">DRYHURST<span>STRENGTH</span></a>
    <a class="btn" href="/#apply">Apply</a>
  </div>
</header>
<main>
'''

FOOT = '''</main>
<footer>
  <div class="wrap">
    <a class="mark" href="/">DRYHURST<span>STRENGTH</span></a>
    <p>DRYHURST STRENGTH. Premium private 1:1 personal training and strength coaching in Oak Park, River Forest, and the surrounding areas of Illinois, including Forest Park, Elmwood Park, Riverside, Berwyn, Brookfield, and La Grange. Call, text, or WhatsApp <a href="tel:+17086649771">708-664-9771</a>.</p>
    <p>This article is general education. It is not medical care, dietetic treatment, or psychotherapy. Talk to your doctor before starting a new training, nutrition, or supplement plan.</p>
  </div>
</footer>
<script>
// Counts WhatsApp and phone taps as contact events for Plausible and Google.
document.addEventListener('click', function (e) {
  var link = e.target.closest ? e.target.closest('a[href^="https://wa.me"], a[href^="tel:"]') : null;
  if (!link) return;
  var method = link.href.indexOf('wa.me') > -1 ? 'whatsapp' : 'call';
  if (window.plausible) window.plausible(method === 'whatsapp' ? 'WhatsApp click' : 'Call click');
  if (window.gtag) {
    window.gtag('event', 'contact', { method: method });
    window.gtag('event', 'conversion', { send_to: method === 'whatsapp' ? 'AW-18614030928/zIW2CLn3_8UdENCk7qtF' : 'AW-18614030928/hyibCLz3_8UdENCk7qtF' });
  }
});
</script>
</body>
</html>
'''

CTA = '''  <div class="cta">
    <h2>Train with DRYHURST STRENGTH</h2>
    <p>DRYHURST STRENGTH offers premium private 1:1 personal training in Oak Park, River Forest, and the surrounding areas, by application. Tell us where you are and what you want to change, and you will get a personal reply.</p>
    <a class="btn" href="/#apply">Apply for coaching</a>
  </div>
'''

ARTICLES = [
  {
    'slug': 'how-to-choose-a-personal-trainer-in-oak-park',
    'title': 'How to Choose a Personal Trainer in Oak Park for Private 1:1 Coaching',
    'label': 'Personal trainer Oak Park',
    'description': 'What to look for in a personal trainer in Oak Park, Illinois: assessment, individual programming, nutrition support, and the questions to ask before you commit.',
    'standfirst': 'A good trainer changes more than your workouts. Here is how to tell a coach from a rep counter before you commit your time and money.',
    'body': '''
  <p>Oak Park has no shortage of gyms, studios, and trainers. That makes the choice harder, because from the outside most of them look alike. The differences show up in how a trainer starts with you, how they plan, and what happens between sessions.</p>
  <p>This guide covers what to look for and what to ask, whether you end up working with DRYHURST STRENGTH or with someone else.</p>

  <h2>Start with how they start</h2>
  <p>The first session tells you most of what you need to know. A coach worth hiring begins with an assessment and a conversation. A trainer who puts you straight into a hard workout is selling the feeling of effort.</p>
  <p>A proper start covers:</p>
  <ul>
    <li><strong>Your history.</strong> Past injuries, surgeries, medications, and what training you have done before.</li>
    <li><strong>How you move.</strong> A look at your squat, hinge, push, pull, and carry, to find what is strong and what needs work.</li>
    <li><strong>Your life outside the gym.</strong> Sleep, stress, work hours, travel, and how you eat on a normal week.</li>
    <li><strong>A clear goal.</strong> A specific result you both agree on, with a way to measure it.</li>
  </ul>
  <p>If none of that happens, the program you get was written for someone else.</p>

  <h2>Ask to see how they plan</h2>
  <p>Results come from progression: doing a little more over time, in a planned way. Ask a prospective trainer how they decide what you do each session and how they track it.</p>
  <p>Good answers sound like this: your sessions are written in advance, your lifts and weights are logged, and the plan changes when your numbers or your schedule change. A weak answer is some version of "we keep the body guessing." Random workouts make you tired. Planned training makes you stronger.</p>

  <h2>Private 1:1 is different from semi-private</h2>
  <p>Many studios sell small-group or semi-private training as personal training. It can work well, and it costs less. It is still a different service. In a true 1:1 session, the coach watches every rep you do, adjusts the load in the moment, and builds the hour around how you feel that day.</p>
  <p>If you are returning from an injury, new to lifting, or serious about a specific result, full attention matters. Ask directly: will I be the only client in the session?</p>

  <h2>Look for coaching beyond the workout</h2>
  <p>Two or three hours a week in the gym cannot outwork the other 165. Body composition is decided largely by what you eat, how you sleep, and how you handle stress. Ask what support you get for those:</p>
  <ul>
    <li>Do they set protein and calorie targets, or leave food to you?</li>
    <li>Do they check in between sessions?</li>
    <li>Do they talk about sleep and recovery?</li>
    <li>Do they know where their role ends and a doctor's, dietitian's, or therapist's begins?</li>
  </ul>
  <p>That last point matters. A responsible trainer refers out when something is beyond their scope, and works alongside your medical care.</p>

  <h2>Questions to ask before you commit</h2>
  <ol>
    <li>What happens in the first session?</li>
    <li>How will you measure my progress, and how often?</li>
    <li>Is every session private, or shared?</li>
    <li>What do you expect from me between sessions?</li>
    <li>How do you handle injuries or bad weeks?</li>
    <li>What does it cost, and what is included?</li>
    <li>What kind of client does not do well with you?</li>
  </ol>
  <p>The last question is the most revealing. A coach who can describe who they are not right for knows their own work.</p>

  <div class="note">
    <p><strong>A note on price.</strong> Private 1:1 coaching costs more than a membership or a class pack, because you are paying for one person's full attention and planning. The useful comparison is cost per result. A cheaper option you quit after six weeks is the expensive one.</p>
  </div>

  <h2>Signs you have found the right trainer</h2>
  <ul>
    <li>You leave sessions knowing what you did and why.</li>
    <li>Your numbers go up over months, and someone is keeping track.</li>
    <li>They ask about your sleep, your food, and your week.</li>
    <li>They tell you the truth, including when you are the thing in the way.</li>
    <li>You are still training with them a year later.</li>
  </ul>
  <p>Oak Park is a walkable village with good options close to home. Convenience helps, but it comes second. The right coach is worth a longer walk.</p>
'''
  },
  {
    'slug': 'private-personal-training-river-forest-what-to-expect',
    'title': 'What to Expect From Private Personal Training in River Forest',
    'label': 'Personal training River Forest',
    'description': 'What private 1:1 personal training looks like for River Forest clients: the first conversation, the assessment, your training and nutrition plan, and how progress builds.',
    'standfirst': 'If you have never worked with a private coach, the process can feel opaque. Here is what the first months look like, step by step.',
    'body': '''
  <p>People in River Forest who look into personal training usually have the same questions. What happens first? How hard will it be? How long before anything changes? This article walks through private 1:1 coaching from the first conversation to the point where training is simply part of your week.</p>
  <p>The details below describe how DRYHURST STRENGTH works. Any good private coach will follow a similar shape.</p>

  <h2>Step one: a straight conversation</h2>
  <p>Before any training, you talk. The point is to find out whether coaching is a fit for both sides. Expect questions about what you want to change, what you have tried, what got in the way, and how much time you can honestly give.</p>
  <p>This is also when you ask your own questions, including cost. A premium coach should tell you the price and what it includes before you commit to anything.</p>

  <h2>Step two: the assessment</h2>
  <p>Your first session is mostly measurement. A typical assessment covers:</p>
  <ul>
    <li><strong>Movement.</strong> How you squat, hinge, push, pull, and carry, and where you are stiff or unstable.</li>
    <li><strong>Baseline strength.</strong> Starting weights for a few key lifts, chosen for your level.</li>
    <li><strong>History.</strong> Injuries, surgeries, medications, and anything your doctor has told you to avoid.</li>
    <li><strong>Habits.</strong> How you eat, sleep, and handle stress in a normal week.</li>
  </ul>
  <p>Nobody is graded. The assessment exists so your plan starts from where you are, with nothing guessed.</p>

  <h2>Step three: your plan</h2>
  <p>From the assessment you get a written plan with three parts.</p>
  <h3>Training</h3>
  <p>A program built around a small number of proven movements, with weights and repetitions set for you. Each session builds on the one before. You will know what you are doing each day and what you are trying to beat.</p>
  <h3>Nutrition</h3>
  <p>Clear daily targets, usually starting with protein and total calories, and practical ways to hit them with food you already eat. Expect guidance for restaurants, travel, and family meals, because a plan that only works at home does not last.</p>
  <h3>Daily habits</h3>
  <p>A short list, often covering sleep, steps, and one or two personal sticking points. Small, repeatable actions beat ambitious ones you drop in week three.</p>

  <h2>What a session feels like</h2>
  <p>A private session is quiet and focused. You warm up, work through your main lifts with your coach watching every repetition, then finish with accessory work. The coach adjusts the load to how you are moving that day.</p>
  <p>It is hard work, but it should not leave you wrecked. Good training leaves you feeling better than when you walked in on most days. Soreness is common in the first couple of weeks and fades as your body adapts.</p>

  <h2>What happens between sessions</h2>
  <p>The hours outside the gym decide most of the result. Between sessions you follow your nutrition targets and habits, and you stay in contact with your coach. If a week falls apart because of work or family, the plan is adjusted. You do not start over.</p>

  <h2>A realistic timeline</h2>
  <p>Everyone responds differently, so treat this as a general pattern and not a promise.</p>
  <ul>
    <li><strong>First few weeks.</strong> Movements start to feel natural. Many people notice better sleep and steadier energy before anything visible changes.</li>
    <li><strong>First few months.</strong> Strength climbs steadily. Clothes start to fit differently. Eating to your targets takes less thought.</li>
    <li><strong>Six months and beyond.</strong> Visible changes in body composition, real strength, and habits that hold without supervision.</li>
  </ul>
  <p>Losing fat while building muscle is slow by nature. That is why private coaching is built as a long-term relationship and not a six-week program.</p>

  <div class="note">
    <p><strong>If you have a medical condition.</strong> Tell your coach at the start, and check with your doctor before beginning. Training can almost always be planned around an injury or a condition, but your coach needs to know about it first.</p>
  </div>

  <h2>Who private coaching suits</h2>
  <p>Private 1:1 training fits people who want full attention, who have stalled on their own, or who have a history that needs careful planning. It asks for months of consistent work and honesty about food and sleep. If that sounds like what you are ready for, the next step is a conversation.</p>
  <p>River Forest clients train in person wherever suits them: at home, at any gym they are a member of, or at one of the gyms the coach trains at.</p>
'''
  },
]


def page(title_tag, title, description, url, og_type, schema, main):
    return HEAD.format(title_tag=html.escape(title_tag), title=html.escape(title), description=html.escape(description),
                       url=url, og_type=og_type, schema=json.dumps(schema, indent=2)) + main + FOOT


def build():
    org = {'@type': 'Organization', 'name': 'DRYHURST STRENGTH', 'url': BASE + '/'}
    for a in ARTICLES:
        url = f"{BASE}/articles/{a['slug']}/"
        schema = {
            '@context': 'https://schema.org', '@type': 'Article', 'headline': a['title'], 'description': a['description'],
            'datePublished': PUBLISHED, 'dateModified': PUBLISHED, 'author': org, 'publisher': org,
            'image': BASE + '/img/og.jpg', 'mainEntityOfPage': url,
        }
        main = f'''<article>
  <header>
    <p class="label">{a['label']}</p>
    <h1>{html.escape(a['title'])}</h1>
    <p class="standfirst">{a['standfirst']}</p>
    <p class="meta">By DRYHURST STRENGTH · <time datetime="{PUBLISHED}">{PUBLISHED_TEXT}</time></p>
  </header>
{a['body']}
{CTA}</article>
'''
        out = os.path.join(ROOT, a['slug'])
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, 'index.html'), 'w') as f:
            f.write(page(a['title'] + ' | DRYHURST STRENGTH', a['title'], a['description'], url, 'article', schema, main))

    items = ''.join(
        f'''    <li><a href="/articles/{a['slug']}/"><p class="label">{a['label']}</p><h2>{html.escape(a['title'])}</h2></a><p>{a['description']}</p></li>\n'''
        for a in ARTICLES)
    desc = 'Articles from DRYHURST STRENGTH on private 1:1 personal training, strength, and nutrition for people in Oak Park, River Forest, and the surrounding areas of Illinois.'
    schema = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Articles | DRYHURST STRENGTH',
              'description': desc, 'url': BASE + '/articles/'}
    main = f'''<article>
  <header>
    <p class="label">Articles</p>
    <h1>Notes on training, from DRYHURST STRENGTH</h1>
    <p class="standfirst">Practical guides to private 1:1 personal training in Oak Park, River Forest, and the surrounding areas.</p>
  </header>
  <ul class="list">
{items}  </ul>
{CTA}</article>
'''
    with open(os.path.join(ROOT, 'index.html'), 'w') as f:
        f.write(page('Articles | DRYHURST STRENGTH', 'Articles from DRYHURST STRENGTH', desc, BASE + '/articles/', 'website', schema, main))


if __name__ == '__main__':
    build()
    print('built', len(ARTICLES), 'articles')
