# All of the words, links and pictures on narb.cc. Most edits happen here.
# Pictures live in media/; refer to them as 'media/<file name>'.

SITE_NAME = 'narb'
EMAIL = 'support@narb.cc'
LINKEDIN = 'https://www.linkedin.com/company/narbtechnology'
COMPANY = 'Narb LLC'
ADDRESS = ['16192 Coastal Hwy', 'Lewes, DE 19958']

HOME_META = {
    'title': 'narb | AI products people actually use',
    'description': 'narb is a student-founded company building AI products people actually use, '
                   'including Nexus, NoTestudo, StarLarp, Erinys, Baltimore Dynamics and Surety.',
}

NAV = [('Platforms', '#platforms'), ('News', '#news'), ('Contact', '#contact')]

HERO = {
    'title': 'narb builds AI products people actually use.',
    'cards': [
        'We’re a student-founded company shipping real software.',
        'Classroom AI with teachers in control, a campus habit app, AI-native law firms, and more on the way.',
    ],
    'buttons': [('See our platforms', '#platforms'), ('Email us', 'mailto:' + EMAIL)],
}

# The row of logos under the hero. Each one links to the program or partner page.
LOGOS = [
    {'name': 'University of Maryland', 'file': 'media/logos/umd.png',
     'href': 'https://innovate.umd.edu/resources/startupshell'},
    {'name': 'Erinys', 'file': 'media/logos/erinys.png',
     'href': 'https://www.ycombinator.com/companies/erinys'},
    {'name': 'Northrop Grumman', 'file': 'media/logos/northrop-grumman.png',
     'href': 'https://www.northropgrumman.com/who-we-are/business-ventures'},
    {'name': 'xFoundry', 'file': 'media/logos/xfoundry.png',
     'href': 'https://www.xfoundry.org/mental-health-xperience'},
    {'name': 'Pfizer AI Festival', 'file': 'media/logos/pfizer-ai-festival.png',
     'href': 'https://www.linkedin.com/posts/fonseca_pfizers-second-annual-ai-festival-week-2025-activity-7399151476243189760-sq9H'},
]

INTRO = {
    'label': 'Introduction',
    'title': 'narb is an emerging technology company building human-centered AI products.',
    'paragraphs': [
        'We ship small, useful tools fast, then grow the ones people keep using.',
        'Our platforms so far span classrooms, campus life, law, infrastructure and athlete finance.',
    ],
    'stats': [
        ('1M+', 'prompts served by narbl, our first product'),
        ('6,000+', 'monthly users before narbl became Nexus'),
        ('6', 'platforms built or in development'),
    ],
    'button': ('Our platforms', '#platforms'),
}

PLATFORMS_INTRO = {
    'label': 'Our technology',
    'title': 'Our platforms',
    'text': 'Each platform below solves one real problem. Tap through to see them.',
}

# icon: a file in media/platforms. tags: short status notes shown under the text.
PLATFORMS = [
    {'name': 'Nexus', 'href': 'https://trynexus.cc/', 'site': 'trynexus.cc',
     'icon': 'media/platforms/nexus.svg', 'icon_size': 'wide',
     'text': 'Shows teachers how homework was actually done, whether students can explain it, '
             'and where their class is struggling.',
     'tags': ['Free six-week school pilots']},
    {'name': 'NoTestudo', 'href': 'https://notestudo.com/', 'site': 'notestudo.com',
     'icon': 'media/platforms/notestudo.png', 'icon_size': 'app',
     'text': 'A free iPhone app, made at UMD, that counts your visits to the places you choose '
             'toward weekly goals.',
     'tags': ['On the App Store', 'Campus pilot with xFoundry and Oura']},
    {'name': 'StarLarp', 'href': 'https://starlarp.com/', 'site': 'starlarp.com',
     'icon': 'media/platforms/starlarp.svg', 'icon_size': 'square',
     'text': 'A one-minute daily check-in turns sleep, food, fitness, mind and money into quests, '
             'with an AI crew to help.',
     'tags': ['Free plan']},
    {'name': 'Erinys', 'href': 'https://www.erinys.ai/', 'site': 'erinys.ai',
     'icon': 'media/platforms/erinys.png', 'icon_size': 'wide',
     'text': 'Launches and operates AI-native law firms.',
     'tags': ['Y Combinator, Spring 2026']},
    {'name': 'Baltimore Dynamics', 'href': 'https://baltimoredynamics.com/', 'site': 'baltimoredynamics.com',
     'icon': 'media/platforms/baltimore-dynamics.svg', 'icon_size': 'square',
     'text': 'Rovers for the pipes under the street, and aircraft that put water on fires.',
     'tags': ['Backed by Northrop Grumman and Mr. Trash Wheel']},
    {'name': 'Surety', 'href': '/surety', 'site': 'narb.cc/surety',
     'icon': 'media/platforms/surety.png', 'icon_size': 'logo',
     'text': 'Athlete financial case files and a practical field guide to trusts, ownership, '
             'oversight and life after sport.',
     'tags': ['Concept', 'Waitlist open']},
]

NEWS_INTRO = {'label': 'News', 'title': 'What we’ve been up to'}

NEWS = [
    {'date': 'Dec 2026', 'title': 'Presenting Nexus at AFCEA Central Maryland',
     'text': 'Our team presented Nexus, AI for classrooms with teachers in control, at the chapter’s December luncheon.',
     'image': 'media/news/afcea.webp',
     'alt': 'Student presenters with AFCEA Central Maryland chapter members on stage at the December luncheon.',
     'href': 'https://www.linkedin.com/feed/update/urn:li:activity:7534715769260032001/', 'link': 'LinkedIn'},
    {'date': 'Nov 2026', 'title': 'Meet StarLarp',
     'text': 'Our newest platform turns a one-minute daily check-in into quests, with an AI crew that helps you get them done.',
     'image': 'media/news/starlarp.webp',
     'alt': 'StarLarp banner: Your own AI crew. Watch them get it done.',
     'href': 'https://starlarp.com/', 'link': 'starlarp.com'},
    {'date': 'Oct 2026', 'title': 'NoTestudo launches on iOS',
     'text': 'After winning the MHX Oura Ring Challenge, our campus pilot with xFoundry and Oura runs through January 2027.',
     'image': 'media/news/notestudo.webp',
     'alt': 'Two NoTestudo iPhone screens: weekly goal progress and the History map.',
     'href': 'https://notestudo.com/', 'link': 'notestudo.com'},
    {'date': 'Oct 2026', 'title': 'On stage at the Idea Factory',
     'text': 'A narb co-founder represented xFoundry at the launch of the Clark School’s Idea Factory.',
     'image': 'media/news/idea-factory.webp',
     'alt': 'Speakers on stage at the launch of the Clark School’s Idea Factory.',
     'href': 'https://notestudo.com/magazine/dom-speaks-at-idea-factory-launch', 'link': 'Read the story'},
    {'date': 'Sep 2026', 'title': 'Game day with xFoundry',
     'text': 'xFoundry hosted our NoTestudo pilot team in its suite for the Maryland–UCLA game.',
     'image': 'media/news/game-day.webp',
     'alt': 'The NoTestudo pilot team in xFoundry’s suite at the Maryland–UCLA game.',
     'href': 'https://www.linkedin.com/posts/marchonward_game-day-in-xfoundrys-suite-on-september-activity-7518657537769054208-PZJ5',
     'link': 'LinkedIn'},
    {'date': 'Spring 2026', 'title': 'Erinys joins Y Combinator',
     'text': 'Erinys, which launches and operates AI-native law firms, is in Y Combinator’s Spring 2026 batch.',
     'image': 'media/news/erinys-yc.webp',
     'alt': 'The Erinys team outside Y Combinator in San Francisco.',
     'href': 'https://www.ycombinator.com/companies/erinys', 'link': 'Y Combinator'},
]

CONTACT = {
    'title': 'Contact us to explore partnerships, collaborations, or simply to say hello.',
}

FOOTER_LINKS = [('Home', '/'), ('Platforms', '/#platforms'), ('News', '/#news'), ('Surety', '/surety'),
                ('Disclaimer', '/disclaimer')]

LEGAL_LINKS = [('Nexus privacy', 'https://trynexus.cc/privacy'), ('Nexus terms', 'https://trynexus.cc/terms'),
               ('Disclaimer', '/disclaimer')]

# Old Framer pages that now live on another site. Each one forwards visitors there.
REDIRECTS = {
    '/nexus': 'https://trynexus.cc/',
    '/waitlist': 'https://trynexus.cc/nexus/pilot',
    '/nexuscontact': 'https://trynexus.cc/nexus/contact',
    '/nexusblog': 'https://trynexus.cc/nexus/blog',
    '/nexusblog/byok-here': 'https://trynexus.cc/nexus/blog',
    '/nexusblog/byok-coming-soon': 'https://trynexus.cc/nexus/blog',
    '/nexusblog/scaling-smarter-how-automation-helps-startups': 'https://trynexus.cc/nexus/blog',
    '/nexusblog/diversify-ai-tools-students-hallucinations': 'https://trynexus.cc/nexus/blog',
    '/nexusprivacy': 'https://trynexus.cc/privacy',
    '/nexus-terms': 'https://trynexus.cc/terms',
    '/notestudo': 'https://notestudo.com/',
}

DISCLAIMER_META = {
    'title': 'Disclaimer | narb',
    'description': 'The terms that apply to everything published on narb.cc.',
}

# Sections of the disclaimer page: (heading, text). The first entry has no heading.
DISCLAIMER = {
    'eyebrow': 'Disclaimer',
    'title': 'Ultimate Disclaimer',
    'updated': 'Last updated: December 18, 2025',
    'sections': [
        (None,
               'This website, its pages, rankings, content, text, images, graphics, videos, code, outputs, tools, '
               'data, models, comparisons, scores, and any other materials (collectively, the “Content”) are '
               'provided strictly for informational, educational, entertainment, artistic, illustrative, '
               'experimental, and/or satirical purposes only.'),
        ('No Advice of Any Kind',
               'Nothing on this website constitutes or shall be construed as financial, legal, medical, tax, '
               'accounting, investment, engineering, safety, mental health, academic, operational, or professional '
               'advice of any kind. Nothing on this website is a recommendation, endorsement, solicitation, '
               'instruction, or guarantee of any outcome. You should not act, rely, or refrain from acting based on '
               'any Content without first seeking independent advice from a qualified professional licensed in your '
               'jurisdiction.'),
        ('Fiction, Satire, and Non-Reality',
               'All examples, scenarios, rankings, simulations, images, characters, entities, data, metrics, '
               'comparisons, and narratives are entirely fictional, hypothetical, exaggerated, illustrative, or '
               'satirical in nature. Any resemblance to real persons, living or dead, organizations, products, '
               'services, protocols, assets, companies, or events is purely coincidental and unintended. Nothing '
               'herein asserts factual accuracy or real-world performance.'),
        ('No Reliance; No Duty; No Relationship',
               'Your use of this website does not create any fiduciary, advisory, client, professional, employment, '
               'partnership, joint venture, agency, confidential, or other relationship. We owe no duty of care, '
               'duty of loyalty, duty of accuracy, duty of suitability, or duty to update. You expressly agree that '
               'you will not rely on any Content for decision-making of any kind.'),
        ('User Responsibility',
               'You assume full and sole responsibility for how you interpret, use, misuse, or apply any Content. '
               'All decisions, actions, and outcomes are undertaken entirely at your own risk.'),
        ('As-Is; As-Available; No Warranties',
               'This website and all Content are provided “AS IS” and “AS AVAILABLE”, without warranties of any '
               'kind, whether express, implied, statutory, or otherwise, including but not limited to warranties of '
               'merchantability, fitness for a particular purpose, non-infringement, accuracy, completeness, '
               'availability, reliability, security, or error-free operation.'),
        ('Limitation of Liability',
               'To the maximum extent permitted by applicable law, we shall not be liable for any direct, indirect, '
               'incidental, consequential, special, exemplary, punitive, or economic damages, including but not '
               'limited to loss of profits, revenue, data, goodwill, business interruption, personal injury, '
               'emotional distress, reputational harm, or any other losses arising out of or related to your access '
               'to or use of this website or Content, even if advised of the possibility of such damages.'),
        ('Indemnification',
               'You agree to indemnify, defend, and hold harmless the website, its owners, operators, affiliates, '
               'contributors, licensors, service providers, and agents from and against any and all claims, '
               'liabilities, damages, losses, costs, and expenses (including reasonable attorneys’ fees) arising '
               'from your use of the website or violation of this disclaimer.'),
        ('Third-Party Content',
               'This website may reference, display, link to, or incorporate third-party content. We do not control,'
               ' endorse, verify, or assume responsibility for any third-party materials, opinions, services, '
               'products, or representations.'),
        ('Forward-Looking Statements',
               'The Content may include forward-looking statements, projections, rankings, or speculative commentary'
               ' that involve known and unknown risks, uncertainties, and assumptions. Actual outcomes may differ '
               'materially. We undertake no obligation to update or revise any such statements.'),
        ('Experimental and Automated Content',
               'Some Content may be generated, assisted, or influenced by automated or artificial intelligence '
               'systems. Such Content may contain inaccuracies, hallucinations, omissions, or bias. No '
               'representation is made as to correctness or suitability, and independent verification is strongly '
               'recommended.'),
        ('Jurisdiction and Compliance',
               'This website is operated without regard to any specific jurisdiction. Laws and regulations vary by '
               'location, and access to this website may not be legal in all jurisdictions. You are solely '
               'responsible for compliance with all applicable laws.'),
        ('Voluntary Use',
               'By accessing this website, you acknowledge that you do so voluntarily, without coercion or '
               'inducement, and with full understanding that the Content may be incomplete, incorrect, fictional, '
               'outdated, or misleading.'),
        ('Arbitration and Class Action Waiver',
               'Any disputes arising from or related to this website shall be resolved through binding arbitration '
               'on an individual basis, and you waive any right to participate in class actions or representative '
               'proceedings, to the fullest extent permitted by law.'),
        ('Severability',
               'If any provision of this disclaimer is found to be invalid or unenforceable, the remaining '
               'provisions shall remain in full force and effect.'),
        ('Meta-Disclaimer',
               'This disclaimer itself is provided without warranty and may be incomplete, unenforceable, or '
               'ineffective in certain jurisdictions.'),
    ],
}

SURETY = {
    'default_title': 'Surety — athlete case files',
    'default_description': 'Athlete financial case files and a practical field guide to trusts, ownership, oversight, '
                           'and life after sport.',
    'theme_color': '#0f3beb',
}
