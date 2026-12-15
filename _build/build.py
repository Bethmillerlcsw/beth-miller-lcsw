"""Generates the site's HTML pages from the content in this file.

Pages: /, /about/, /adoption/, /reviews/, /faq/, /forms/, /contact/
Styles: css/site.css (plain CSS, edit it directly). Images: img/. Forms: forms/downloads/.

To change text, edit this file, then from the repository root run:

    python3 _build/build.py

and commit the updated index.html files. Editing an index.html by hand also works,
but the next build will overwrite it. This script only writes the seven index.html
files; it never deletes anything. (GitHub Pages ignores this _build folder.)
"""
import datetime, json, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent
YEAR = datetime.date.today().year

SITE = 'https://www.bethmillerlcsw.com'
CAL = 'https://calendly.com/bethmillerlcsw'
TEL, TEL_TXT = 'tel:+18284190655', '(828) 419-0655'
EMAIL = 'beth@bethmillerlcsw.com'
MAPS = 'https://www.google.com/maps?q=900+Hendersonville+Road,+Asheville,+NC+28803'
PSYTODAY = 'https://www.psychologytoday.com/profile/760617'
FB, IG = 'https://www.facebook.com/BethMillerLCSW', 'https://www.instagram.com/BethMillerLCSW'

ICON = {
    'fb': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>',
    'ig': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/></svg>',
    'dl': '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/></svg>',
}

# ---------------------------------------------------------------- content
FAQ = [
    ('new-clients', 'Are you accepting new clients?',
     ['Yes. We can start with a free phone consultation to talk about scheduling and see whether we’re a good fit.']),
    ('couples', 'Do you work with couples?',
     ['Yes, for adoption-related support. Otherwise, my practice focuses on individuals and families.']),
    ('evenings', 'Do you offer evening or weekend appointments?',
     ['I have limited availability for evening and weekend sessions. Reach out and I’ll do my best to accommodate your schedule.']),
    ('what-therapy-looks-like', 'What does therapy look like?',
     ['The first step is a free phone consultation to talk about what’s bringing you in and whether we’re a good fit. After that, you’ll complete the new client paperwork from this website.',
      'We then meet for a 60–90 minute intake about what you want from therapy, your background, and so on. If you’re using insurance, a mental health diagnosis will likely be discussed during this appointment.',
      'After that, sessions usually last 45–55 minutes and generally happen weekly, adjusted to your needs and schedule. Bring topics and situations from your week; we’ll talk through emotions and thoughts, practice scenarios, make plans, and use research-proven techniques to support your goals.']),
    ('telehealth', 'Do you offer telehealth?',
     ['Yes. I see clients both in person and through a secure, HIPAA-compliant video platform you can use from your phone, tablet, or computer. Telehealth means less commuting and fewer barriers to attending, and studies show it is as effective as in-person therapy.',
      'Please choose a private place where you can speak freely without being overheard, such as an office, your car, or a room at home.']),
    ('how-long', 'How long will I need to be in therapy?',
     ['Some clients come for shorter-term support (6–12 months), others for longer-term support (12+ months), and many don’t know at first what they’re looking for. Some come for clarity and support; others are working through major traumatic events with approaches like EMDR. I support the length of treatment that works best for you.']),
    ('homework', 'Do you assign homework?',
     ['Sometimes. I often suggest treating exercises as experiments: noticing behaviors, changes, reactions, and goals during your week. Meeting together supports change, but often the most progress comes from taking techniques into everyday life.']),
    ('negative-experience', 'I’ve had a negative experience with therapy. Should I try again?',
     ['Not every therapist is the right fit for every client, and what you learned from past experiences is valuable. Phone consultations make it easier to see whether I’m a good fit for you.',
      'If we work together and it doesn’t feel right, I welcome that conversation. If another therapist would be a better fit, I have a network I can refer you to.']),
    ('medication', 'What about medication?',
     ['I don’t prescribe medication. If medication is helping you, I support that. In my experience it is sometimes a needed addition and sometimes not the right fit, and I’ll support whatever you decide.']),
    ('payment', 'How is payment accepted?',
     ['I accept Blue Cross Blue Shield, United, Aetna, Cigna, Oscar, CareSource, and AmeriHealth (with a mental health diagnosis, given previously or at intake), or self-pay by cash or major credit card.',
      'I can also provide a superbill, and at times insurance companies may reimburse some therapy fees.']),
]
INSURERS = ['Blue Cross Blue Shield', 'United', 'Aetna', 'Cigna', 'Oscar', 'CareSource', 'AmeriHealth']
FORMS = [
    ('New client paperwork', 'Please complete these before your first session.', [
        ('Client Rights and Terms', 'beth-miller-client-rights-and-terms.pdf'),
        ('Consent for Telehealth Services', 'beth-miller-consent-for-telehealth-services.pdf'),
        ('Demographic Information', 'beth-miller-demographic-information.pdf'),
        ('Financial Agreement and Credit Card Authorization', 'beth-miller-financial-agreement-and-authorization.pdf')]),
    ('If you’re self-paying', 'Only needed if you’re not using insurance.', [
        ('Self Pay Agreement', 'beth-miller-self-pay.pdf')]),
    ('Optional', '', [
        ('Consent to Release Information', 'beth-miller-consent-to-release-information.pdf')]),
]


# Client reviews, shared by Beth (initials only). Two spelling fixes pending Beth's OK:
# "dismorhpia" -> "dysmorphia" (CR) and "about my Beth" -> "about Beth" (SO).
REVIEWS = [
    dict(by='MM',
         snippet='I never feel like she’s standing outside of my experience trying to figure me out. She’s willing to actually be in it with me.',
         pull='I experience another human being who is extraordinarily skilled and genuinely willing to meet me. That combination is rare.',
         paras=['Working with Beth has changed me in ways that are difficult to reduce to a testimonial. I’ve worked with and learned from a lot of people in the healing world, and what makes Beth unusual is that I never feel like she’s standing outside of my experience trying to figure me out. She’s willing to actually be in it with me. She listens deeply, offers what she sees without needing to be right, and when I disagree with her, she gets curious rather than defensive. We’ve even returned to moments between us that didn’t quite work and figured them out together. That has mattered enormously to me.',
                'Over time, I’ve become more able to stay with myself when things feel uncertain or uncomfortable, less responsible for managing everyone else’s experience, and more trusting that I can remain connected to myself even when a relationship doesn’t go the way I want it to.',
                'Beth is deeply perceptive, but I think what I value most is her humility. I don’t experience her as someone performing expertise at me. I experience another human being who is extraordinarily skilled and genuinely willing to meet me. That combination is rare. I’m profoundly grateful for our work together.']),
    dict(by='SO',
         snippet='I always feel heard, understood, and supported, and she provides guidance that I can actually put into practice in my everyday life.',
         pull='She has helped me set meaningful goals, develop practical strategies, and work through challenges in real time rather than simply talking about them.',
         paras=['I cannot say enough wonderful things about Beth. She is incredibly supportive, compassionate, and genuinely invested in helping me navigate life’s challenges. One of the things I appreciate most is knowing that she is there for me, even during particularly difficult moments when I need support the most. She has helped me set meaningful goals, develop practical strategies, and work through challenges in real time rather than simply talking about them. I always feel heard, understood, and supported, and she provides guidance that I can actually put into practice in my everyday life. Her dedication, accessibility, and genuine care have made such a positive difference. I am truly grateful for her support and would highly recommend her to anyone looking for a therapist who goes above and beyond for her clients.']),
    dict(by='CR',
         snippet='I’m happier and better adjusted in midlife than I was as a younger woman, thanks to Beth’s guidance and the work I’ve done with Beth.',
         pull='Beth immediately taught me the tools that could help in my worst moments.',
         paras=['When I began seeing Beth, I was in crisis. Due to childhood trauma, I had insomnia, anxiety, body dysmorphia, and self-hatred. These were all exacerbated by perimenopause. Beth immediately taught me the tools that could help in my worst moments. We then moved forward toward self acceptance, self love, and day-to-day skills that keep me resilient, whatever comes my way. We’ve also navigated my perimenopause symptoms, and Beth has helped me express my concerns and advocate for what I need from my health care providers. I’m happier and better adjusted in midlife than I was as a younger woman, thanks to Beth’s guidance and the work I’ve done with Beth.']),
]

# ---------------------------------------------------------------- shared parts
NAV = [('about', 'About'), ('adoption', 'Adoption'), ('reviews', 'Reviews'), ('faq', 'FAQ'), ('forms', 'Forms'), ('contact', 'Contact')]


def head(pg, p):
    url = SITE + '/' + (pg['slug'] + '/' if pg['slug'] else '')
    ld = json.dumps(pg['ld'](url), ensure_ascii=False, separators=(',', ':'))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{pg['title']}</title>
<meta name="description" content="{pg['desc']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{pg['title']}">
<meta property="og:description" content="{pg['desc']}">
<meta property="og:image" content="{SITE}/img/nick-dunlap-unsplash.jpg">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/site.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header(pg, p):
    def link(slug, label):
        cur = ' aria-current="page"' if pg['slug'] == slug else ''
        return f'<a href="{p}{slug}/"{cur}>{label}</a>'
    nav = ''.join(link(s, l) for s, l in NAV)
    drawer = ''.join(f'<li>{link(s, l)}</li>' for s, l in [('', 'Home')] + NAV).replace(f'href="{p}/"', f'href="{p or "./"}"')
    return f'''<header class="hdr">
  <div class="wrap">
    <a class="mark" href="{p or './'}"><b>Beth Miller</b><span>LCSW · Asheville</span></a>
    <nav class="nav" aria-label="Main">{nav}<a class="btn btn-ghost" href="{CAL}">Book a consultation</a></nav>
    <button class="menu-btn" type="button" aria-controls="drawer" aria-expanded="false">Menu</button>
  </div>
</header>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="top"><a class="mark" href="{p or './'}"><b>Beth Miller</b></a><button class="menu-btn close" type="button">Close</button></div>
  <ul>{drawer}</ul>
  <a class="btn btn-brass" href="{CAL}">Book a free consultation</a>
  <p class="tel">or call or text <a href="{TEL}">{TEL_TXT}</a></p>
</div>
'''


def closing(kicker='When you’re ready', title='Take the <em>first step.</em>', label='Book a free consultation'):
    return f'''<section class="closing">
  <div class="wrap reveal">
    <div class="kicker">{kicker}</div>
    <h2>{title}</h2>
    <div class="acts"><a class="btn btn-brass" href="{CAL}">{label}</a></div>
    <p class="alt">or call or text <a href="{TEL}">{TEL_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
'''


def footer(pg, p):
    return f'''<aside class="care" aria-label="Support any time">
  <div class="wrap">
    <span class="star" aria-hidden="true">✦</span>
    <p><b>You don’t have to carry it alone.</b> If you’re struggling right now, support is always there: call or text <a href="tel:988">988</a>, any time, day or night. In an emergency, call 911.</p>
  </div>
</aside>
<footer>
  <div class="wrap">
    <div class="fgrid">
      <div>
        <a class="mark" href="{p or './'}"><b>Beth Miller</b></a>
        <p style="margin-top:16px;max-width:340px">Licensed Clinical Social Worker. Therapy for individuals and families, and adoption support, in Asheville, North Carolina, and by telehealth.</p>
        <div class="soc"><a href="{FB}" aria-label="Facebook" rel="noopener">{ICON['fb']}</a><a href="{IG}" aria-label="Instagram" rel="noopener">{ICON['ig']}</a></div>
      </div>
      <nav aria-label="Footer"><h2>Explore</h2><ul><li><a href="{p or './'}">Home</a></li><li><a href="{p}about/">About</a></li><li><a href="{p}adoption/">Adoption support</a></li><li><a href="{p}reviews/">Reviews</a></li><li><a href="{p}faq/">FAQ</a></li><li><a href="{p}forms/">Forms</a></li><li><a href="{p}contact/">Contact</a></li></ul></nav>
      <div><h2>Contact</h2><ul><li><a href="{CAL}">Book a free consultation</a></li><li><a href="{TEL}">Call or text {TEL_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>900 Hendersonville Road<br>Asheville, NC 28803</li></ul></div>
    </div>
    <div class="base"><span>© {YEAR} Beth Miller, LCSW</span><span>NC License C011339</span></div>
  </div>
</footer>
<script>
(function(){{
  var h=document.querySelector('.hdr');
  function s(){{h.classList.toggle('solid',window.scrollY>120)}}
  s();window.addEventListener('scroll',s,{{passive:true}});
  var d=document.getElementById('drawer'),b=document.querySelector('.hdr .menu-btn'),c=d.querySelector('.close');
  function open(){{d.classList.add('open');document.body.classList.add('locked');b.setAttribute('aria-expanded','true');c.focus()}}
  function close(){{d.classList.remove('open');document.body.classList.remove('locked');b.setAttribute('aria-expanded','false');b.focus()}}
  b.addEventListener('click',open);c.addEventListener('click',close);
  document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&d.classList.contains('open'))close()}});
  var v=document.querySelector('.voices');
  if(v){{var sl=v.querySelectorAll('.slide'),bt=v.querySelectorAll('.dots button');
    bt.forEach(function(x,i){{x.addEventListener('click',function(){{
      sl.forEach(function(s,j){{s.classList.toggle('is-on',i===j)}});
      bt.forEach(function(y,j){{y.setAttribute('aria-pressed',i===j?'true':'false')}})}})}})}}
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){{
    var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{threshold:.12}});
    els.forEach(function(el){{io.observe(el)}});
  }} else els.forEach(function(el){{el.classList.add('in')}});
}})();
</script>
</body>
</html>
'''


def faq_items(items, open_first=True):
    out = []
    for n, (fid, q, ans) in enumerate(items):
        o = ' open' if open_first and n == 0 else ''
        body = ''.join(f'<p>{a}</p>' for a in ans)
        out.append(f'<details id="{fid}"{o}><summary>{q}</summary>{body}</details>')
    return '\n      '.join(out)


# ---------------------------------------------------------------- structured data
def local_business():
    return {"@type": "LocalBusiness", "@id": SITE + "/#localbusiness", "name": "Beth Miller, LCSW",
            "description": "Licensed Clinical Social Worker in Asheville, North Carolina, seeing clients since 2015. Therapy for individuals and families, and adoption support for prospective adoptive parents, adoptive parents, and adult adoptees.",
            "url": SITE + "/", "telephone": "+1-828-419-0655", "email": EMAIL,
            "image": [SITE + "/img/beth.jpg", SITE + "/img/nick-dunlap-unsplash.jpg"],
            "address": {"@type": "PostalAddress", "streetAddress": "900 Hendersonville Road", "addressLocality": "Asheville",
                        "addressRegion": "NC", "postalCode": "28803", "addressCountry": "US"},
            "geo": {"@type": "GeoCoordinates", "latitude": 35.5434, "longitude": -82.5387},
            "areaServed": {"@type": "City", "name": "Asheville"}, "sameAs": [FB, IG]}


def crumbs(name):
    def f(url):
        return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]}
    return f


def faq_ld(url):
    bc = crumbs('FAQ')(url)
    bc.pop('@context')
    return {"@context": "https://schema.org", "@graph": [bc,
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ' '.join(a)}} for _, q, a in FAQ]}]}


# ---------------------------------------------------------------- pages
def home(p):
    preview = [f for f in FAQ if f[0] in ('new-clients', 'couples', 'telehealth', 'payment')]
    slides = ''.join(f'<figure class="slide{" is-on" if i == 0 else ""}"><blockquote>“{r["snippet"]}”</blockquote><figcaption>{r["by"]}</figcaption></figure>' for i, r in enumerate(REVIEWS))
    dots = ''.join(f'<button type="button" aria-label="Review {i + 1} of {len(REVIEWS)}" aria-pressed="{"true" if i == 0 else "false"}"></button>' for i in range(len(REVIEWS)))
    return f'''<main id="main">
<section class="hero">
  <div class="bg" role="img" aria-label="A parent and child walking hand in hand on a forest path, sunlight streaming through the trees"></div>
  <div class="content">
    <div class="wrap">
      <div class="kicker">Therapy in Asheville, North Carolina</div>
      <h1>Find more<br><em>balance.</em></h1>
      <div class="sub">
        <p>For you and your family, with steady support through difficult times.</p>
        <div class="acts"><a class="btn btn-brass" href="{CAL}">Book a free consultation</a><a class="btn btn-ghost" href="#begin">How to begin</a></div>
      </div>
      <ul class="facts"><li>Accepting new clients</li><li>In person &amp; telehealth</li><li>BCBS, Aetna, Cigna &amp; more</li><li>Individuals &amp; families</li><li>Adoption support</li></ul>
    </div>
  </div>
</section>

<section class="statement cream">
  <div class="wrap reveal">
    <div class="kicker">Welcome</div>
    <h2>Think of me as your support: a safe, steady place to discover <em>who you truly are</em>, what you need, and the path that fits you.</h2>
    <div class="orn"><span>Beth</span></div>
  </div>
</section>

<section class="dark voices" aria-label="Client reviews">
  <div class="wrap reveal">
    <div class="kicker">In clients’ words</div>
    <div class="slides" aria-live="polite">{slides}</div>
    <div class="dots" role="group" aria-label="Choose a review">{dots}</div>
    <a class="more" href="{p}reviews/">Read the full reviews</a>
  </div>
</section>

<section class="meet cream">
  <div class="wrap">
    <div class="frame reveal"><img src="{p}img/beth.jpg" width="320" height="400" alt="Portrait of Beth Miller"></div>
    <div class="reveal">
      <div class="kicker">Meet Beth Miller</div>
      <h2>Seeing clients in Asheville <em>since 2015.</em></h2>
      <p>Before private practice, I worked with homeless teenagers, foster children and parents, and foreign exchange students, and provided in-home and in-school services for children and families with high needs.</p>
      <p>Many of my clients carry the enormous weight of expectations: caring for children and everyone else while somehow also caring for themselves. Together, we build security and safety in who you are. You don’t have to feel alone.</p>
      <dl class="dl">
        <div><dt>License</dt><dd>LCSW, North Carolina<br>No. C011339</dd></div>
        <div><dt>Education</dt><dd>Master of Social Work,<br>University of Southern California</dd></div>
        <div><dt>Specialized training</dt><dd>Adoption Competent Therapist<br>EMDR trained</dd></div>
        <div><dt>Membership</dt><dd>National Association<br>of Social Workers</dd></div>
      </dl>
      <a class="more" href="{p}about/">Read Beth’s story</a>
    </div>
  </div>
</section>

<section class="dark help">
  <div class="wrap">
    <div class="help-head reveal">
      <div><div class="kicker">How I can help</div><h2 class="h2">Support for the <em>whole person</em></h2></div>
      <p>Anxiety, depression, trauma responses, adoption and integration, parenting, self-talk, and values can all be explored in therapy.</p>
    </div>
    <div class="panels">
      <article class="panel reveal"><img src="{p}img/juliane-liebermann-unsplash.jpg" alt="A parent carrying two children through a field of poppies" style="object-position:38% 50%">
        <div class="t"><div class="num">i.</div><h3>Solid relationships</h3><p>Healing past trauma and building more secure connections with the people who matter most.</p></div></article>
      <article class="panel reveal"><img src="{p}img/priscilla-du-preez-unsplash.jpg" alt="Young person in a counseling session, hands clasped">
        <div class="t"><div class="num">ii.</div><h3>Your own needs</h3><p>Noticing what drives, triggers, and motivates you, and the messages and values you live by.</p></div></article>
      <article class="panel reveal"><img src="{p}img/jon-flobrant-unsplash.jpg" alt="A person walking carefully along a fallen log on a forest path" style="object-position:48% 50%">
        <div class="t"><div class="num">iii.</div><h3>Steadier emotions</h3><p>Anxiety, depression, cycles of survival mode, children’s emotional dysregulation, and major life transitions.</p></div></article>
    </div>
  </div>
  <div class="modal">
    <div class="wrap reveal">
      <div class="kicker">Approaches</div>
      <p class="m">EMDR<i>✦</i>Attachment work<i>✦</i>Somatic approaches<i>✦</i>Community Resiliency Model<i>✦</i>Dialectical Behavior Therapy<i>✦</i>Cognitive Behavioral Therapy<i>✦</i>Solution-focused therapy</p>
      <p class="note">There are evidence-based tools to help support you right now.</p>
    </div>
  </div>
</section>

<section class="adopt sec cream" id="adoption">
  <div class="wrap">
    <div class="reveal">
      <div class="kicker">Adoption support</div>
      <h2 class="h2">Support before and after <em>adoption</em></h2>
      <p class="lead">Adoption brings its own questions about attachment, identity, and belonging. As an Adoption Competent Therapist, I support people on every side of the adoption story.</p>
      <ul class="alist">
        <li><b>Prospective adoptive parents</b><span>Preparing to adopt, on your own or as a couple</span></li>
        <li><b>Adoptive parents</b><span>Attachment, belonging &amp; integration at home</span></li>
        <li><b>Adult adoptees</b><span>Identity, history &amp; relationships</span></li>
        <li><b>Couples</b><span>Adoption-related support</span></li>
      </ul>
      <div class="acts"><a class="btn btn-dark" href="{p}adoption/">Learn about adoption support</a></div>
    </div>
    <figure class="aframe reveal"><div class="arch"><img src="{p}img/ryunosuke-kikuno-unsplash.jpg" alt="Silhouette of a family holding hands outdoors at dusk"></div><figcaption><span>Adoption Competent Therapist</span> <span class="sep">·</span> <span>C.A.S.E. trained</span></figcaption></figure>
  </div>
</section>

<section class="sec cream-2" id="begin">
  <div class="wrap">
    <div class="top2 reveal">
      <div><div class="kicker">The path forward</div><h2 class="h2">How to <em>begin</em></h2></div>
      <p>Starting therapy can feel like a big step. Here is exactly what to expect, from the first call to your regular sessions.</p>
    </div>
    <ol class="steps">
      <li class="step reveal"><div class="n">01</div><h3>A free consultation</h3><p>A short phone call about what’s bringing you in. <a href="{CAL}">Book a time online</a>, or call or text.</p></li>
      <li class="step reveal"><div class="n">02</div><h3>New client forms</h3><p>Download and complete the <a href="{p}forms/">new client forms</a> before your first session.</p></li>
      <li class="step reveal"><div class="n">03</div><h3>Your intake session</h3><p>Sixty to ninety minutes on what you want from therapy, your background, and your goals.</p></li>
      <li class="step reveal"><div class="n">04</div><h3>Regular sessions</h3><p>Usually weekly and 45–55 minutes, adjusted to your needs and schedule.</p></li>
    </ol>
    <div class="acts reveal"><a class="btn btn-dark" href="{CAL}">Book a free consultation</a><a class="more" href="{p}forms/">New client forms</a></div>
  </div>
</section>

<section class="faq sec cream">
  <div class="wrap">
    <div class="side reveal">
      <div class="kicker">Questions</div>
      <h2 class="h2">What to <em>expect</em></h2>
      <img src="{p}img/dan-coad.jpg" alt="A person leaping across rocks at the water’s edge at sunset" style="object-position:58% 50%">
    </div>
    <div class="reveal">
      {faq_items(preview)}
      <a class="more" href="{p}faq/">All questions</a>
    </div>
  </div>
</section>

<section class="dark visit sec">
  <div class="wrap">
    <figure class="room reveal"><img src="{p}img/office-interior.jpg" alt="Beth’s therapy office: a yellow armchair, plants, and soft lamplight"></figure>
    <div class="reveal">
      <div class="kicker">Visit</div>
      <h2 class="h2">A comfortable room <em>near Biltmore Forest</em></h2>
      <div class="vgrid">
        <div class="col"><div class="kicker">The office</div><h3>900 Hendersonville Road</h3><p>Asheville, NC 28803. Park behind the building and enter on the left. Accessible entrance and elevator.</p><p><a href="{p}contact/#location">Directions &amp; arrival &rarr;</a></p></div>
        <div class="col"><div class="kicker">Insurance &amp; fees</div><h3>Generally in network</h3><p>Blue Cross Blue Shield, United, Aetna, Cigna, Oscar, CareSource, and AmeriHealth. Self-pay and superbills available.</p></div>
      </div>
    </div>
  </div>
</section>

{closing()}</main>
'''


def about(p):
    explore = ['Anxiety', 'Depression', 'Trauma responses', 'Adoption &amp; integration', 'Parenting', 'Self-talk messages &amp; values', 'Emotional regulation', 'Life transitions']
    methods = ['Attachment work', 'EMDR', 'Somatic approaches', 'Community Resiliency Model', 'Dialectical Behavior Therapy', 'Cognitive Behavioral Therapy', 'Solution-focused therapy']
    training = [('Adoption Competent Therapist', 'NTI trained · Center for Adoption Support and Education'),
                ('EMDR', 'Eye Movement Desensitization and Reprocessing'),
                ('Dialectical Behavior Therapy', ''),
                ('Community Resiliency Model', 'And everyday life'),
                ('Attachment &amp; Attuned Parenting', 'The power of showing up'),
                ('Cognitive Behavioral Therapy', 'Strategies')]
    chips = ''.join(f'<li>{c}</li>' for c in explore)
    meth = ''.join(f'<li><b>{m}</b></li>' for m in methods)
    train = ''.join(f'<li><b>{t}</b><span>{s}</span></li>' for t, s in training)
    ins = ''.join(f'<li>{i}</li>' for i in INSURERS)
    return f'''<main id="main">
<section class="phero split">
  <div class="wrap">
    <div>
      <div class="kicker">About Beth</div>
      <h1>Seeing clients in Asheville <em>since 2015.</em></h1>
      <p>I support individuals and families through difficult times in a safe, therapeutic space.</p>
      <div class="acts" style="margin-top:36px"><a class="btn btn-brass" href="{CAL}">Book a free consultation</a><a class="btn btn-ghost" href="#approach">My approach</a></div>
    </div>
    <div class="frame"><img src="{p}img/beth.jpg" width="320" height="400" alt="Portrait of Beth Miller, Licensed Clinical Social Worker"></div>
  </div>
</section>

<section class="sec cream">
  <div class="wrap twocol">
    <div class="side reveal"><div class="kicker">Who I am</div></div>
    <div class="prose reveal">
      <p class="lead">My name is Beth Miller, and I’m licensed as a Clinical Social Worker in North Carolina. I support individuals and families through difficult times in a safe, therapeutic space.</p>
      <p>I’ve been seeing clients in the Asheville area since 2015, but it wasn’t always this way. I’ve had many different roles: I worked with homeless teenagers, foster children and parents, and foreign exchange students, and provided in-home therapy and in-school services for children and families with high needs.</p>
      <p>Ultimately, I found the best balance of my own passions and self-care in private practice. Here I provide a safe space for individuals and families to discover who they truly are, what their needs are, and how to decide the most successful path for themselves.</p>
    </div>
  </div>
</section>

<section class="sec cream-2" id="approach">
  <div class="wrap twocol">
    <div class="side reveal"><div class="kicker">My approach</div></div>
    <div class="prose reveal">
      <p class="lead">I specialize in supporting clients with the enormous weight of expectations: handling what’s happening in the world, in themselves, and in their families.</p>
      <p>We are expected to be caregiving for children and somehow also taking care of ourselves. My goal is to empower clients to develop security and safety in who they are, which leads to a better daily life, personal identity, emotional regulation, trauma responses, and relationships.</p>
      <p>Clients dive into past, current, and future stressors while noticing patterns and needs. I normalize what being human can mean and how we react in situations. Clients often bring anxiety and cycles of being in survival mode; to me, it’s important to feel supported as a human, with all that brings, including these patterns and cycles.</p>
      <p>I believe in empowering emotional development and cognitive awareness, and in autonomy and active choices. Noticing what drives us, triggers us, and motivates us can be highly impactful, and taking an inventory of negative messages and recurring thoughts can help you decide what to do moving forward.</p>
      <blockquote class="pull">You don’t have to feel alone. There are evidence-based tools to help support you right now.</blockquote>
      <div class="grid2">
        <div><h3>What we can explore</h3><ul class="chips">{chips}</ul></div>
        <div><h3>How I work</h3><ul class="rules">{meth}</ul></div>
      </div>
    </div>
  </div>
</section>

<section class="sec dark" id="credentials">
  <div class="wrap grid2">
    <div class="reveal">
      <div class="kicker">Credentials</div>
      <h3 class="h2" style="font-size:46px">License, education &amp; <em>associations</em></h3>
      <ul class="rules sub-h">
        <li><b>Licensed Clinical Social Worker</b><span>North Carolina · No. C011339</span></li>
        <li><b>Master of Social Work</b><span>University of Southern California</span></li>
        <li><b>Member</b><span>National Association of Social Workers</span></li>
        <li><b><a href="{PSYTODAY}" rel="noopener">Verified by Psychology Today</a></b><span>Professional profile</span></li>
      </ul>
    </div>
    <div class="reveal">
      <div class="kicker">Training</div>
      <h3 class="h2" style="font-size:46px">Training &amp; <em>specialties</em></h3>
      <ul class="rules sub-h">{train}</ul>
    </div>
  </div>
</section>

<section class="sec cream" id="location">
  <div class="wrap twocol">
    <div class="side reveal"><div class="kicker">Location</div><h2 class="h2" style="font-size:52px">Near <em>Biltmore Forest</em></h2></div>
    <div class="prose reveal">
      <p class="lead">My office is at 900 Hendersonville Road, Asheville, NC 28803.</p>
      <p>There’s a parking lot behind the building, plus an accessible entrance and an elevator. Please park behind the building and enter through the entrance on the left. The waiting room is at the top of the stairs, and restrooms are down the hall from the waiting room.</p>
      <p>Prefer to meet from home? I also see clients by secure telehealth.</p>
      <div class="photos">
        <img src="{p}img/office-interior.jpg" alt="Beth’s therapy office: a yellow armchair, plants, and soft lamplight">
        <img src="{p}img/900-hendersonville-rd-building.jpg" alt="Exterior of the office building at 900 Hendersonville Road, Asheville">
      </div>
      <p style="margin-top:32px"><a class="more" href="{MAPS}" rel="noopener">Get directions</a></p>
    </div>
  </div>
</section>

<section class="sec cream-2" id="payment">
  <div class="wrap twocol">
    <div class="side reveal"><div class="kicker">Payment</div></div>
    <div class="prose reveal">
      <p class="lead" style="margin-bottom:6px">I’m generally in network with:</p>
      <ul class="ins">{ins}</ul>
      <p>Self-pay is also an option, by cash or major credit card. I can provide a superbill if you’d like to seek reimbursement from your insurance company.</p>
      <a class="more" href="{p}faq/#payment">Payment questions</a>
    </div>
  </div>
</section>

{closing()}</main>
'''


def adoption(p):
    return f'''<main id="main">
<section class="phero" style="background-image:url({p}img/ryunosuke-kikuno-unsplash.jpg);background-position:50% 72%">
  <div class="wrap">
    <div class="kicker">Adoption support</div>
    <h1>Before and after<br><em>adoption.</em></h1>
    <p>Support for prospective adoptive parents, adoptive parents, and adult adoptees, in person in Asheville and by telehealth.</p>
  </div>
</section>

<section class="sec cream">
  <div class="wrap twocol">
    <div class="side reveal"><div class="kicker">Adoption-competent care</div></div>
    <div class="prose reveal">
      <p class="lead">Adoption brings its own questions about attachment, identity, and belonging, for everyone it touches.</p>
      <p>I’m an Adoption Competent Therapist, NTI trained by the Center for Adoption Support and Education (C.A.S.E.). Whether you’re preparing to adopt, parenting after adoption, or an adult adoptee exploring your own story, you’ll find a space here that understands adoption.</p>
      <p>Couples are welcome for adoption-related support.</p>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="reveal"><div class="kicker">Who I support</div><h2 class="h2">Wherever you are <em>in the story</em></h2></div>
    <ul class="cards3">
      <li class="reveal"><div class="num">i.</div><h3>Prospective adoptive parents</h3><p>Preparing to adopt: talking through hopes, expectations, and the emotions of the process, on your own or as a couple.</p></li>
      <li class="reveal"><div class="num">ii.</div><h3>Adoptive parents</h3><p>Building attachment and belonging as your family grows, with support for adoption and integration and attuned parenting through each stage.</p></li>
      <li class="reveal"><div class="num">iii.</div><h3>Adult adoptees</h3><p>A space that understands adoption, for exploring identity, history, and relationships at any stage of life.</p></li>
    </ul>
  </div>
</section>

<section class="sec cream-2">
  <div class="wrap grid2">
    <div class="reveal"><div class="kicker">What we can explore</div><h3>Questions adoption can bring</h3>
      <ul class="chips"><li>Readiness &amp; expectations</li><li>Attachment &amp; bonding</li><li>Identity &amp; belonging</li><li>Adoption &amp; integration</li><li>Parenting through each stage</li><li>Family relationships</li><li>Trauma responses</li></ul></div>
    <div class="reveal"><div class="kicker">How I work</div><h3>Approaches I draw on</h3>
      <ul class="rules"><li><b>Attachment work</b></li><li><b>EMDR</b></li><li><b>Somatic approaches</b></li><li><b>Community Resiliency Model</b></li><li><b>Dialectical Behavior Therapy</b></li></ul></div>
  </div>
</section>

{closing(kicker='Adoption support', title='Let’s <em>talk.</em>')}</main>
'''


def faq(p):
    return f'''<main id="main">
<section class="phero" style="background-image:url({p}img/dan-coad.jpg);background-position:58% 50%">
  <div class="wrap">
    <div class="kicker">Questions</div>
    <h1>What to <em>expect</em></h1>
    <p>New to therapy or comparing options in Asheville? Start here.</p>
  </div>
</section>

<section class="faq sec cream">
  <div class="wrap">
    <div class="side reveal">
      <div class="ask">
        <div class="kicker">Still have questions?</div>
        <h3>Let’s talk</h3>
        <p>A free phone consultation is the easiest way to find out whether we’re a good fit.</p>
        <a class="btn btn-dark" href="{CAL}">Book a free consultation</a>
        <a class="tel" href="{TEL}">or call or text {TEL_TXT}</a>
      </div>
      <p style="margin-top:28px"><a class="more" href="{p}forms/">New client forms</a></p>
    </div>
    <div class="reveal">
      {faq_items(FAQ)}
    </div>
  </div>
</section>

{closing()}</main>
'''


def forms(p):
    groups = []
    for title, note, items in FORMS:
        rows = ''.join(f'<li><a href="downloads/{f}" download><b>{name}</b><span>PDF {ICON["dl"]}</span></a></li>' for name, f in items)
        note_html = f'<p>{note}</p>' if note else ''
        groups.append(f'<div class="fgroup reveal"><h2>{title}</h2>{note_html}<ul class="flist">{rows}</ul></div>')
    return f'''<main id="main">
<section class="phero" style="background-image:url({p}img/juliane-liebermann-unsplash.jpg);background-position:40% 45%">
  <div class="wrap">
    <div class="kicker">For new clients</div>
    <h1>Client <em>forms</em></h1>
    <p>Please download and complete these PDFs before your first session.</p>
  </div>
</section>

<section class="sec cream">
  <div class="wrap twocol">
    <div class="side reveal">
      <div class="ask">
        <div class="kicker">Questions?</div>
        <h3>Not sure what you need?</h3>
        <p>For questions about telehealth or insurance, see the FAQ, or call or text {TEL_TXT}.</p>
        <a class="btn btn-dark" href="{TEL}">Call or text</a>
        <a class="tel" href="{p}faq/">Read the FAQ</a>
      </div>
    </div>
    <div>
      {''.join(groups)}
    </div>
  </div>
</section>

{closing()}</main>
'''


def contact(p):
    return f'''<main id="main">
<section class="phero" style="background-image:url({p}img/vardan-papikyan-unsplash.jpg);background-position:50% 55%">
  <div class="wrap">
    <div class="kicker">Contact</div>
    <h1>Let’s <em>talk.</em></h1>
    <p>New clients usually start with a free phone consultation: a short call to see whether we’re a good fit.</p>
  </div>
</section>

<section class="sec cream">
  <div class="wrap">
    <ul class="ways">
      <li class="primary reveal"><div class="kicker">Book online</div><h2>Free phone consultation</h2><p>Choose a time that works for you on my calendar.</p><a class="btn btn-brass" href="{CAL}">Book a free consultation</a></li>
      <li class="reveal"><div class="kicker">Call or text</div><h2>By phone</h2><p>Call or text with a question, or to schedule.</p><a class="big" href="{TEL}">{TEL_TXT}</a></li>
      <li class="reveal"><div class="kicker">Email</div><h2>By email</h2><p>Prefer to write? Send me a note.</p><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
</section>

<section class="dark visit sec" id="location">
  <div class="wrap">
    <figure class="room reveal"><img src="{p}img/office-interior.jpg" alt="Beth’s therapy office: a yellow armchair, plants, and soft lamplight"></figure>
    <div class="reveal">
      <div class="kicker">Visit</div>
      <h2 class="h2">A comfortable room <em>near Biltmore Forest</em></h2>
      <div class="vgrid">
        <div class="col"><div class="kicker">The office</div><h3>900 Hendersonville Road</h3><p>Asheville, NC 28803</p><p><a href="{MAPS}" rel="noopener">Get directions &rarr;</a></p></div>
        <div class="col"><div class="kicker">Arriving</div><h3>Parking &amp; entrance</h3><p>Park in the lot behind the building and enter on the left. Accessible entrance and elevator; the waiting room is at the top of the stairs.</p></div>
      </div>
      <p style="margin-top:28px;font-size:15.5px">Prefer to meet from home? I also see clients by secure telehealth.</p>
    </div>
  </div>
</section>
</main>
'''


def reviews(p):
    sep = '<div class="orn" aria-hidden="true"><span>✦</span></div>'
    items = []
    for r in REVIEWS:
        paras = ''.join(f'<p>{x}</p>' for x in r['paras'])
        items.append(f'<article class="review reveal"><p class="pull">“{r["pull"]}”</p><div class="full">{paras}</div><p class="by">{r["by"]}</p></article>')
    return f'''<main id="main">
<section class="phero" style="background-image:url({p}img/priscilla-du-preez-unsplash.jpg);background-position:50% 35%">
  <div class="wrap">
    <div class="kicker">Reviews</div>
    <h1>In clients’ <em>words</em></h1>
    <p>What it’s like to work with Beth, in the words of her clients.</p>
  </div>
</section>

<section class="sec cream">
  <div class="wrap narrow reviews">
    {sep.join(items)}
    <p class="privacy">Initials are used to protect clients’ privacy.</p>
  </div>
</section>

{closing()}</main>
'''


PAGES = [
    dict(slug='', fn=home, title='Therapist in Asheville, NC | Beth Miller, LCSW',
         desc='Licensed Clinical Social Worker in Asheville, NC, since 2015. Therapy for individuals and families, and adoption support before and after adoption: trauma, anxiety, parenting, and EMDR. Hendersonville Road office; telehealth available.',
         ld=lambda url: {"@context": "https://schema.org", "@graph": [local_business(), {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Beth Miller, LCSW", "publisher": {"@id": SITE + "/#localbusiness"}}]}),
    dict(slug='about', fn=about, title='About Beth Miller, LCSW | Asheville Therapist',
         desc='Meet Beth Miller, LCSW, seeing clients in Asheville since 2015. Attachment-informed care, EMDR, trauma, anxiety, parenting, and adoption support. Office on Hendersonville Road near Biltmore Forest.',
         ld=crumbs('About')),
    dict(slug='adoption', fn=adoption, title='Adoption Support | Beth Miller, LCSW, Asheville',
         desc='Adoption-competent therapy in Asheville with Beth Miller, LCSW. Support for prospective adoptive parents, adoptive parents, and adult adoptees, before and after adoption. In person and by telehealth.',
         ld=crumbs('Adoption support')),
    dict(slug='reviews', fn=reviews, title='Client Reviews | Beth Miller, LCSW, Asheville',
         desc='Reviews from clients of Beth Miller, LCSW, a therapist in Asheville, NC: what it’s like to work with Beth, in their own words. Free phone consultation; in person and by telehealth.',
         ld=crumbs('Reviews')),
    dict(slug='faq', fn=faq, title='FAQ | Beth Miller, LCSW — Asheville Therapy',
         desc='FAQ for Beth Miller, LCSW in Asheville: new clients, couples and adoption support, evening and weekend sessions, telehealth, the therapy process, insurance and payment, and how to get started.',
         ld=faq_ld),
    dict(slug='forms', fn=forms, title='New Client Forms | Beth Miller, LCSW, Asheville',
         desc='Download intake paperwork for Beth Miller, LCSW in Asheville: client rights and terms, telehealth consent, demographics, financial agreement, release of information, and self-pay. Questions? Use the contact page.',
         ld=crumbs('Forms')),
    dict(slug='contact', fn=contact, title='Contact &amp; Scheduling | Beth Miller, LCSW, Asheville',
         desc='Schedule a free phone consultation with Beth Miller, LCSW in Asheville via Calendly, call or text (828) 419-0655, or email. In person and by telehealth. Office at 900 Hendersonville Road.',
         ld=crumbs('Contact')),
]


def build():
    for pg in PAGES:
        p = '../' if pg['slug'] else ''
        html = head(pg, p) + header(pg, p) + pg['fn'](p) + footer(pg, p)
        d = OUT / pg['slug'] if pg['slug'] else OUT
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(html)
        print('built', (d / 'index.html').relative_to(OUT), f'{len(html)//1024} KB')


if __name__ == '__main__':
    build()
