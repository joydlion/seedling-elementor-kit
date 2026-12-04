"""Builds the Good to Grow Therapy Elementor kit (.zip) for Elementor 4.4.x + Pro."""
import json, pathlib, zipfile, datetime, random
from el import *

random.seed(2026)
VERSION = '1.3.0'
ROOT = pathlib.Path(__file__).resolve().parent
SVG = ROOT / 'svg'
OUT = ROOT / 'build'
svg = lambda n: (SVG / n).read_text()
TORN = (ROOT / 'torn.txt').read_text().strip()
CSS = (ROOT / 'elementor.css').read_text().replace('{{TORN}}', TORN)

U = {'home': '/', 'about': '/about/', 'partner': '/partner-with-us/', 'join': '/join-our-team/', 'contact': '/contact/',
     'faq': '/compliance-and-faq/', 'privacy': '/privacy-policy/', 'a11y': '/accessibility/'}

BRAND = f'https://raw.githubusercontent.com/joydlion/seedling-elementor-kit/v{VERSION}/brand/web'

def LOGO(file, cls, alt='Good to Grow Therapy'):
    """Brand logo as a stock Image widget. Elementor downloads it into the Media Library on import."""
    return W('image', {'image': {'url': f'{BRAND}/{file}', 'id': '', 'size': '', 'alt': alt, 'source': 'library'},
                       'image_size': 'full', 'link_to': 'custom',
                       'link': {'url': '/', 'is_external': '', 'nofollow': '', 'custom_attributes': 'aria-label|Good to Grow Therapy, home'}}, cls)

ic = lambda body: ('<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                   f'stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')
I_SPEECH = ic('<path d="M7 6h18a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H15l-6 5v-5H7a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z"/><path d="M12 12v4M16 10v8M20 12v4"/>')
I_OT = ic('<path d="M21 5l6 6L12 26H6v-6z"/><path d="M18 8l6 6"/><path d="M6 20l6 6"/>')
I_PT = ic('<path d="M11 4c3 0 5 3 5 7s-2 7-5 7-4-3-4-7 1-7 4-7z"/><path d="M7 21h8"/><path d="M21 12c3 0 4 3 4 7s-1.5 6-4 6-4-2.5-4-6 1-7 4-7z"/><path d="M17 28h8"/>')
I_HEART = ic('<path d="M16 27S6 20.8 6 14a5.5 5.5 0 0 1 10-3.2A5.5 5.5 0 0 1 26 14c0 6.8-10 13-10 13z"/><path d="M16 21v-5c0-2 1.5-3.5 4-3.5 0 2-1.5 3.5-4 3.5"/>')
I_PSY = ic('<path d="M19 27v-4h3a3 3 0 0 0 3-3v-3l2-1-2-4a9 9 0 0 0-9-7 9 9 0 0 0-9 9c0 3 1.5 5.5 3 7v6"/><path d="M14 13a2.5 2.5 0 0 1 5 0c0 2-2.5 2-2.5 4"/><path d="M16.5 20v.5"/>')
I_NURSE = ic('<rect x="5" y="9" width="22" height="17" rx="3"/><path d="M12 9V6h8v3"/><path d="M16 13v9M11.5 17.5h9"/>')
I_SOCIAL = ic('<circle cx="11" cy="10" r="3.5"/><circle cx="22" cy="12" r="3"/><path d="M4 26c0-4 3-7 7-7s7 3 7 7"/><path d="M18 22.5c.8-2 2.3-3.5 4-3.5 3 0 5 2.5 5 6"/>')
I_EAR = ic('<path d="M9 13a7 7 0 0 1 14 0c0 4-3 5-4 7.5S17 27 13 27"/><path d="M13 13a3 3 0 0 1 6 0c0 2-2 2.5-2 4"/>')
I_EYE = ic('<path d="M3 16s5-9 13-9 13 9 13 9-5 9-13 9S3 16 3 16z"/><circle cx="16" cy="16" r="4"/>')
I_MORE = ic('<circle cx="16" cy="16" r="11"/><path d="M16 10.5v11M10.5 16h11"/>')
# One folder open at a time: the folders are separate accordions, so opening one clicks the open one closed
# (the click goes through Elementor's own accordion handler, so its animation and aria-expanded stay correct).
FOLDER_JS = ("<script>document.addEventListener('click',function(e){var s=e.target.closest&&e.target.closest('.folder .e-n-accordion-item-title');"
             "if(!s)return;var d=s.parentElement;if(d.open)return;document.querySelectorAll('.folder details[open]').forEach(function(o){"
             "if(o!==d){var t=o.querySelector('.e-n-accordion-item-title');if(t)t.click();}});},true);</script>")
BINDER_ICO = ('<svg viewBox="0 0 54 54" aria-hidden="true" focusable="false"><rect x="8" y="6" width="16" height="42" rx="3" fill="#325453" stroke="#1f3a39" stroke-width="2.5"/>'
              '<rect x="26" y="6" width="16" height="42" rx="3" fill="#f8ad5c" stroke="#1f3a39" stroke-width="2.5"/><rect x="11" y="12" width="10" height="10" rx="2" fill="#fffaf3"/>'
              '<rect x="29" y="12" width="10" height="10" rx="2" fill="#fffaf3"/><path d="M4 49h46" stroke="#1f3a39" stroke-width="3" stroke-linecap="round"/></svg>')
BINDER_CLIP = ('<svg class="binder" viewBox="0 0 92 60" aria-hidden="true" focusable="false"><path d="M8 24h76v30a6 6 0 0 1-6 6H14a6 6 0 0 1-6-6z" fill="#1f3a39"/>'
               '<path d="M26 26c0-14 4-22 20-22s20 8 20 22" fill="none" stroke="#1f3a39" stroke-width="5"/><path d="M14 30h64" stroke="#fffaf3" stroke-width="2" opacity=".25"/></svg>')
MARGIN_DOODLE = ('<svg class="margin-doodle" viewBox="0 0 110 80" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
                 '<path d="M70 10l5 11 12 2-9 8 2 12-10-6-11 6 2-12-9-8 12-2z"/><path d="M60 50C46 66 26 70 8 64M8 64l12-8M8 64l10 10"/></svg>')
NOTICE = ('<p class="notice"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true" focusable="false">'
          '<circle cx="12" cy="12" r="10"/><path d="M12 8v5M12 16.5v.5"/></svg>Please do not include student names or student information in this form.</p>')
TRAY = '<span class="tray" aria-hidden="true"></span><span class="chalk" aria-hidden="true"></span><span class="chalk b" aria-hidden="true"></span>'
STUB = '<div class="stub" aria-hidden="true"><span>Next step</span><i></i></div>'

# ---------------------------------------------------------------- shared sections
def page_intro(eyebrow, h1, lede, actions, art, extra=''):
    return C(f'pintro {extra}'.strip(),
             C('wrap pintro-grid',
               C('copy', EYE(eyebrow), H(h1, 'h1'), T(f'<p>{lede}</p>', 'lede'), actions),
               X(art, 'art-w') if art else None),
             tag='section', title='Page intro')

def steps_cards(steps, c3=False, stages=(1, 2, 3, 4)):
    cards = []
    for i, (title, text) in enumerate(steps):
        cards.append(C('card rv',
                       X(f'<div class="head"><span class="n" aria-hidden="true">{i+1}.</span>{svg(f"stage{stages[i]}.svg")}</div>'),
                       H(title, 'h3'), T(f'<p>{text}</p>'), title=f'Card {i+1}'))
    return C('cards c3' if c3 else 'cards', *cards, title='Cards')

def ticket(h2, btn, url, flush=False):
    return C('ticket rv' + (' flush' if flush else ''), X(STUB), C('tmain', H(h2, 'h2'), B(btn, url, 'btn-w')), title='Ticket CTA')

HOW_STEPS = [('Partner', 'Initial conversations about related services opportunities within the schools or districts.'),
             ('Identify needs', 'Together, we determine any areas that we can provide services for.'),
             ('Match and onboard', 'We hire and onboard our top-quality therapy professionals.'),
             ('Good to grow!', 'Expect a seamless experience and trust that our professionals are providing the best care for your students.')]
HOW_H2 = 'Four steps, from conversation to <span class="it">Good to Grow!</span>'
HOW_NOTE = 'Every partnership grows the same way. You have the referrals, and we provide the services.'

def how_band(eyebrow, h2, note, steps, c3=False, stages=(1, 2, 3, 4), note_is_tag=False):
    right = None if not note else (H(note, 'p', 'tag') if note_is_tag else T(f'<p>{note}</p>', 'how-note'))
    return C('how dark', C('wrap', C('how-top', C('', EYE(eyebrow), H(h2, 'h2')), right), steps_cards(steps, c3, stages)),
             tag='section', title='How it works')

def form_section(eyebrow, h2, intro, next_steps, form_title, form, side_extra=None, torn=True):
    ol = ''.join(f'<li><strong>{a}</strong>{b}</li>' for a, b in next_steps)
    side = [EYE(eyebrow), H(h2, 'h2'), T(f'<p>{intro}</p>')]
    if next_steps: side.append(T(f'<ol>{ol}</ol>', 'next'))
    if side_extra: side.append(side_extra)
    return C('formsec' + (' torn' if torn else ''),
             C('wrap form-grid', C('', *side), C('clipboard rv', C('paper', H(form_title, 'h2'), form))),
             tag='section', title='Form')

def common_fields_end(prefix):
    return [field('honeypot', 'hp', 'Leave this field empty'),
            field('acceptance', 'optin', '', acceptance_text='Send me occasional email updates from Good to Grow Therapy. You can unsubscribe at any time.'),
            field('html', 'privacy', '', field_html=f'<a href="{U["privacy"]}">Read our Privacy Policy</a>')]

# ---------------------------------------------------------------- HOME
def home():
    hero = C('hero',
             C('wrap hero-grid',
               C('hero-copy', EYE('School-based therapy for K-12'),
                 H('School-based therapy, providing the <span class="it">care</span> your <span class="circled">students need.</span>', 'h1'),
                 T('<p>We bring peace of mind to families and schools by connecting students with compassionate, high-quality therapy professionals that support growth, competence and success in all learning environments.</p>', 'lede'),
                 C('acts', B('Partner With Us', U['partner']), B('Join Our Team', U['join'], 'btn-link'))),
               X(svg('hero.svg'), 'hero-art')),
             tag='section', title='Hero')
    how = how_band('How it works', HOW_H2, HOW_NOTE, HOW_STEPS)
    services = [('Speech-language therapy', "Support for students' communication goals, from licensed speech-language pathologists matched to your school.", 'folder clip'),
                ('Occupational therapy', 'Support for fine motor, sensory and daily-living goals, from licensed occupational therapists.', 'folder f2'),
                ('Physical therapy', 'Support for movement, mobility and access to the school setting, from licensed physical therapists.', 'folder f3'),
                ('School counseling', 'Support for social and emotional goals, from licensed counselors working alongside your school team.', 'folder f4'),
                ('School Psychology', 'Provide psycho/behavioral evaluations and psychological services.', 'folder f2'),
                ('Registered Nurse', 'Administers hearing/visual screenings and reviews intake documents.', 'folder f4'),
                ('Social Workers', 'Provide family support, trauma response, and transitional services.', 'folder'),
                ('THI/TVI', 'Provide services for students with hearing and/or visual impairments for daily success at school.', 'folder f3')]
    folders = [ACC([(f'<span class="lbl" aria-hidden="true">File 0{i+1}</span>{n}', [T(f'<p>{d}</p>')])], cls)
               for i, (n, d, cls) in enumerate(services)]
    svc = C('svc', C('wrap',
                     C('svc-top', C('', EYE('Services'), H('Support across the therapies your students need.', 'h2'))),
                     C('folders', *folders), X(FOLDER_JS, 'js-hook')), tag='section', title='Services')
    schools = C('schools', C('wrap schools-grid',
                C('sheet rv', X(BINDER_CLIP), EYE('For schools and districts'),
                  H('From school partnership to <span class="hl">student service delivery</span>', 'h2'),
                  T('<p>For special education directors and procurement teams looking for one therapy partner from start to finish.</p>'),
                  T('<ul><li>Identifying related services need</li><li>Onboarding, fast and efficient</li><li>Experienced service delivery</li></ul>'),
                  B('Partner With Us', U['partner']), X(MARGIN_DOODLE), title='Notebook sheet'),
                C('note rv', H('Virtual or Face to Face', 'p'),
                  T('<p>Whether you are a virtual academy or public school, we can provide the therapy your students need.</p>'), title='Sticky note')),
                tag='section', title='For schools')
    board = C('board-sec', C('wrap', C('board dark rv',
              C('', EYE('For therapy professionals'), H('Bring your license. Find <span class="chalk-ul">your fit</span> in school-based work.', 'h2'),
                T('<p>We are building a network of licensed SLPs, OTs, PTs, school counselors, and more!</p>'
                  '<p>Tell us about your license and where you would like to grow!</p>'),
                C('acts', B('Join Our Team', U['join']))),
              X(svg('doodle.svg') + TRAY, 'deco'), title='Chalkboard')), tag='section', title='For clinicians')
    stats = [('12 years', 'collectively in the industry'), ('200+', 'contractors hired, onboarded and trained'), ('20+ states', 'contracted nationwide')]
    proof = C('proof', C('wrap',
              C('sec-head', EYE('Experience that schools can lean on'), H('Built on years inside school-based therapy.', 'h2')),
              C('stats', *[C('stat rv', H(n, 'p', 'num'), T(f'<p>{l}</p>'), title=n) for n, l in stats])),
              tag='section', title='Experience')
    qa = ACC([('Do you work with families directly?', [T('<p>No. We work with school systems, districts and institutions. Students are served through their school.</p>')]),
              ('What do you handle for our school?', [T('<p>We handle our therapy professional oversight, onboarding, and referral/caseload management.</p>')]),
              ('Does this website collect student information?', [T("<p>No. None of our forms ask for student names or student information, and we ask that you don't include any.</p>")])], 'qa-acc')
    faq = C('faq torn', C('wrap',
            C('faq-grid', C('', EYE('FAQ'), H('Questions schools <span class="it">ask us.</span>', 'h2'),
                            T('<p>Short answers here. More detail, and compliance documents when they are ready, live on one page.</p>'),
                            B('Read the Compliance and FAQ page', U['faq'], 'btn-link')), qa),
            ticket("Let's talk about what your <span class=\"it\">students need.</span>", 'Contact Us', U['contact'])),
            tag='section', title='FAQ and closing call to action')
    return top(hero, how, svc, schools, board, proof, faq)

# ---------------------------------------------------------------- ABOUT
def about():
    story = C('sec', C('wrap story',
              C('sheet rv', EYE('Our story'), H('Built around how schools <span class="hl">already work.</span>', 'h2'),
                T('<p>We are a team of two who have a uniquely deep understanding of this industry with collectively 12 years of experience.</p>'
                  '<p><strong>Our operational experience:</strong></p>'),
                T('<ul><li>Employed directly with virtual schools</li><li>Trained provider companies for virtual therapy and school systems</li>'
                  '<li>Worked for other provider companies in every operational position</li><li>Provided support and training for 20-100 contracted therapy professionals</li>'
                  '<li>Contracted with over 20 states nationwide</li><li>Hired, onboarded and trained over 200 contractors individually</li></ul>'),
                T('<p>Our well-rounded knowledge has allowed us to hit the ground running due to the lack of training or learning curve needed. '
                  "We have a passion to harvest a team of the highest-quality professionals who have students' growth as their priority in mind.</p>"), title='Story sheet'),
              C('note rv', H('Based in Cherokee County, GA.', 'p'), T('<p>Working with pre-K and K-12 school systems.</p>'), title='Sticky note')),
              tag='section', title='Story')
    pr = C('sec tight on-paper', C('wrap',
           C('sec-head', EYE('What guides us'), H('Three principles.', 'h2')),
           steps_cards([('Growth', 'We support and harness the growth of our professionals, schools, students, families, and community.'),
                        ('Reliable Support', 'We have a vast knowledge of this industry and full confidence that we provide exceptional service and care.'),
                        ('Peace of Mind', 'Schools, parents, and students will understand our intentions of providing the highest quality of care.')], c3=True, stages=(2, 3, 4))),
           tag='section', title='Principles')
    cta = C('sec tight on-grid', C('wrap', ticket('Working with a school system? <span class="it">Let\'s talk.</span>', 'Partner With Us', U['partner'], flush=True)),
            tag='section', title='Closing call to action')
    return top(page_intro('About', 'Therapy for K-12 students, <span class="it">through their schools.</span>',
                          'Good to Grow Therapy is based in Cherokee County, GA. We provide therapy to pre-K to 12th grade students through school systems.',
                          B('Partner With Us', U['partner']), svg('about.svg')), story, pr, cta)

# ---------------------------------------------------------------- PARTNER
def partner():
    ways = C('sec', C('wrap',
             C('sec-head', EYE('Ways to partner'), H('Two ways to work with us.', 'h2')),
             C('ways',
               C('way rv', X(f'<span class="flag">Available now</span><div class="ibox">{svg("ico-laptop.svg")}</div>'), H('Virtual services', 'h3'),
                 T('<p>Licensed therapy professionals work with your students virtually. Let us know your needs and we will provide the service.</p>'), title='Virtual'),
               C('way alt rv', X(f'<span class="flag">Available now</span><div class="ibox">{svg("ico-school.svg")}</div>'), H('In-person services at your school or facility', 'h3'),
                 T('<p>Licensed therapy professionals work with your students at your school or facility. Let us know your needs and we will provide the service.</p>'), title='In person'))),
             tag='section', title='Ways to partner')
    proc = how_band('The process', HOW_H2, HOW_NOTE, HOW_STEPS)
    split = C('sec', C('wrap',
              C('sec-head', EYE('Who does what'), H('What we handle, and what your team keeps.', 'h2')),
              C('split',
                C('board dark rv', EYE('We handle'), T('<ul><li>Identifying related services need</li><li>Onboarding, fast and efficient</li><li>Experienced service delivery</li></ul>'),
                  X(TRAY, 'deco'), title='We handle'),
                C('sheet rv', EYE('Your team keeps'), T('<ul><li>Identifying student need</li><li>Assigning referrals</li></ul>'), title='Your team keeps'))),
              tag='section', title='What we handle')
    pointer = C('sec tight', C('wrap', C('pointer rv',
                C('pointer-l', X(BINDER_ICO), T('<p>Vetting a vendor? Our compliance questions and answers are in one place.</p>')),
                B('Compliance and FAQ', U['faq'], 'btn-w'))), tag='section', title='Compliance pointer')
    form = FORM('Partner inquiry', [
        field('html', 'notice', '', field_html=NOTICE),
        field('text', 'name', 'Name', True, '50'),
        field('text', 'role', 'Role or title', True, '50'),
        field('text', 'organization', 'School or organization', True),
        field('email', 'email', 'Work email', True, '50'),
        field('tel', 'phone', 'Phone (optional)', False, '50'),
        field('textarea', 'message', 'Message', True, rows='5'),
        *common_fields_end('p')], '/thanks-partner/')
    fs = form_section('Partner inquiry', 'Tell us about your school.', 'Share a little about your school or organization, and we will follow up by email.',
                      [('You send the form', 'Name, role, organization and a short message.'), ('We follow up by email', 'To set up a first conversation.'),
                       ('We talk through your needs', 'Then we plan the support together.')], 'Partner inquiry', form)
    fs['settings']['_element_id'] = 'inquiry'
    return top(page_intro('Partner With Us', 'A therapy partner for your <span class="it">school or district.</span>',
                          'For virtual and brick-and-mortar schools that need therapy support for pre-K to 12th grade students.',
                          B('Start an inquiry', '#inquiry', 'btn-r btn-down'), svg('partner.svg')), ways, proc, split, pointer, fs)

# ---------------------------------------------------------------- JOIN
def join():
    roles = [('Speech-Language Pathologists', I_SPEECH), ('Occupational Therapists', I_OT), ('Physical Therapists', I_PT), ('School Counselors', I_HEART),
             ('School Psychologists', I_PSY), ('Registered Nurses', I_NURSE), ('Social Workers', I_SOCIAL), ('Teachers of the Hearing Impaired', I_EAR),
             ('Teachers of the Visually Impaired', I_EYE), ('And more!', I_MORE)]
    rl = C('sec', C('wrap',
           C('sec-head', EYE('Roles we are building toward'), H('Licensed professionals we work with.', 'h2')),
           C('roles', *[C('rbadge rv', X(f'<span class="ibox">{i}</span>'), H(t, 'h3'), title=t) for t, i in roles])),
           tag='section', title='Roles')
    hj = how_band('How joining works', 'Three plain steps.', None,
                  [('Share your interest', 'Tell us your license type and the states where you are licensed.'),
                   ('We follow up', 'We reach out by email to learn more about your practice.'),
                   ('Find your fit', 'We talk through school-based contract work that fits your license.')], c3=True, stages=(2, 3, 4), note_is_tag=True)
    form = FORM('Join Our Team interest', [
        field('html', 'notice', '', field_html=NOTICE),
        field('text', 'name', 'Name', True),
        field('email', 'email', 'Email', True, '50'),
        field('tel', 'phone', 'Phone (optional)', False, '50'),
        field('select', 'license', 'License or credential type', True, '50',
              field_options='Choose one|\nSpeech-language pathologist\nOccupational therapist\nPhysical therapist\nCounselor\nOther'),
        field('text', 'states', 'States licensed', True, '50'),
        field('textarea', 'message', 'Message', True, rows='5'),
        *common_fields_end('j')], '/thanks-careers/')
    note = C('note rv', H('Independent contractors.', 'p'), T('<p>Professionals work with schools through us as independent contractors.</p>'), title='Sticky note')
    fs = form_section('Interest form', 'Tell us about your license.',
                      "We only ask for the basics. Please don't send credentials or verification documents through this site.", [], 'Join Our Team', form,
                      side_extra=note, torn=False)
    fs['settings']['_element_id'] = 'interest'
    return top(page_intro('Join Our Team', 'Bring your license. Find your fit in <span class="it">school-based work.</span>',
                          'For licensed therapy professionals who want to serve pre-K to 12th grade students as independent contractors.',
                          B('Share your interest', '#interest', 'btn-r btn-down'), svg('join.svg'), 'dark'), rl, hj, fs)

# ---------------------------------------------------------------- CONTACT
def contact():
    form = FORM('Contact', [
        field('html', 'notice', '', field_html=NOTICE),
        field('text', 'name', 'Name', True, '50'),
        field('email', 'email', 'Email', True, '50'),
        field('text', 'organization', 'Organization (optional)', False),
        field('textarea', 'message', 'Message', True, rows='5'),
        *common_fields_end('c')], '/thanks-contact/')
    fs = form_section('Contact form', 'Send us a message.',
                      'Schools and districts can also use the partner inquiry form. Therapy professionals can use the interest form on the Join Our Team page.',
                      [('You send a message', 'Your name, email and a short note.'), ('We follow up by email', 'We read every message.')], 'Contact us', form, torn=False)
    acts = C('acts', B('Schools: Partner With Us', U['partner'], 'btn-link'), B('Professionals: Join Our Team', U['join'], 'btn-link'))
    return top(page_intro('Contact', 'One place to <span class="it">reach us.</span>', 'Send us a message and we will follow up by email.', acts, svg('contact.svg')), fs)

# ---------------------------------------------------------------- COMPLIANCE AND FAQ
def compliance():
    qa = ACC([('Do you work with families directly?', [T('<p>No. We work with school systems, districts, and institutions. Students with IEPs and 504 plans are provided therapy as school-based services.</p>')]),
              ('What do you handle for our school?', [T('<p>We handle our therapy professional oversight, onboarding, and referral/caseload management.</p>')]),
              ('Does this website collect student information?', [T("<p>No. None of our forms ask for student names or student information, and we ask that you don't include any.</p>")]),
              ('Do you provide services virtually or in person?', [T('<p>We serve students both virtually and in-person in Georgia. If you have a need elsewhere, please reach out so we can have a conversation of growth!</p>')]),
              ('How do we get started?', [T('<p>Send a partner inquiry from our Partner With Us page, and we will follow up by email to set up a first conversation.</p>')])], 'qa-acc faq-list')
    faq = C('sec', C('wrap', C('sec-head', EYE('Section 1'), H('Frequently asked questions.', 'h2')), qa), tag='section', title='FAQ')
    docs = C('sec tight', C('wrap', C('cabinet dark rv',
             C('drawer', X('<div class="holder" aria-hidden="true"><span>Compliance</span></div>'),
               C('', EYE('Section 2'), H('Compliance documents.', 'h2'),
                 T('<p>This drawer will hold the documents districts ask for when they review a partner.</p>'),
                 C('ph', T('<p><strong>[PLACEHOLDER: compliance documents, none published until approved]</strong>A document list or a request-access form goes here later.</p>'))),
               X('<span class="handle" aria-hidden="true"></span>', 'deco')),
             X('<div class="closed-drawer" aria-hidden="true"><div class="holder"><span>Reserved</span></div><span class="handle"></span></div>'), title='Filing cabinet')),
             tag='section', title='Compliance documents')
    docs['settings']['_element_id'] = 'documents'
    cta = C('sec tight on-grid', C('wrap', ticket('Ready to talk about <span class="it">your students?</span>', 'Partner With Us', U['partner'], flush=True)),
            tag='section', title='Closing call to action')
    return top(page_intro('Compliance and FAQ', 'Questions and answers for <span class="it">school teams.</span>',
                          'Plain answers to the questions districts ask when they vet a therapy partner.',
                          None, svg('compliance.svg')), faq, cta)

# ---------------------------------------------------------------- LEGAL + THANKS
PRIVACY_HTML = (
    '<p>Good to Grow Therapy, LLC ("Good to Grow Therapy", "we", "us") is based in Cherokee County, Georgia. This Privacy Policy explains how we handle information you share with us through this website.</p>'
    '<h2>What this policy covers</h2>'
    '<p>This policy covers this website and the forms on it. It does not cover records about students we serve through school systems. Those records are handled under our agreements with each school or district and the privacy laws that apply to them.</p>'
    '<h2>Please do not send student information</h2>'
    '<p>Our forms are for contact details only. Please do not include student names, student records or any health or education information about a student. If we receive student information through this website, we will delete it from the website and our email.</p>'
    '<h2>Information we collect</h2>'
    '<p>When you fill out a form, we collect what you type in:</p>'
    '<ul><li><strong>Partner inquiry form:</strong> name, role or title, school or organization, work email, phone (optional) and your message.</li>'
    '<li><strong>Join Our Team interest form:</strong> name, email, phone (optional), license or credential type, states where you are licensed and your message.</li>'
    '<li><strong>Contact form:</strong> name, email, organization (optional) and your message.</li></ul>'
    '<p>When you visit the site, our hosting and security tools automatically record basic technical details, such as your IP address, browser type, the pages you visit and the date and time. We use these to keep the site working and secure.</p>'
    '<h2>How we use your information</h2>'
    '<ul><li>To reply to your inquiry or message.</li><li>To talk with schools and districts about therapy services.</li>'
    '<li>To review interest from therapy professionals who want to work with us.</li>'
    '<li>To send occasional email updates, only if you tick the box on a form asking for them.</li>'
    '<li>To protect the website from spam and misuse.</li></ul>'
    '<p>We do not sell your personal information.</p>'
    '<h2>Email updates</h2>'
    '<p>We only send email updates if you choose to receive them. You can unsubscribe at any time using the link in any email or by contacting us.</p>'
    '<h2>Who we share information with</h2>'
    '<p>We share information only with service providers who help us run this website and our business, such as our website host, SiteGround, and our email provider, Google (Gmail). They may use it only to provide their service to us. We may also share information if the law requires it.</p>'
    '<h2>Cookies</h2>'
    "<p>The website uses a small number of cookies needed for it to work and stay secure. If we add analytics tools in the future, we will update this policy. You can block or delete cookies in your browser settings, though some parts of the site may not work as expected.</p>"
    '<h2>Links to other websites</h2>'
    "<p>Our website links to our Instagram page. When you visit Instagram or any other website, that site's own privacy policy applies.</p>"
    '<h2>How long we keep information</h2>'
    '<p>We keep form submissions for up to 24 months, then delete them, unless we need to keep them longer for an ongoing working relationship or a legal reason.</p>'
    '<h2>How we protect information</h2>'
    '<p>We use reasonable safeguards, including a secure (HTTPS) connection, security software and limited access to form submissions. No website can be guaranteed to be completely secure.</p>'
    '<h2>Children</h2>'
    '<p>This website is meant for schools, districts and therapy professionals. It is not directed to children, and we do not knowingly collect personal information from children under 13 through this website.</p>'
    '<h2>Your choices</h2>'
    '<p>You can ask us to see, correct or delete the personal information you sent through this website. Contact us using the details below.</p>'
    '<h2>Changes to this policy</h2>'
    '<p>We may update this policy from time to time. The date at the top shows when it was last changed.</p>'
    '<h2>Contact us</h2>'
    '<p>Good to Grow Therapy, LLC<br>Cherokee County, Georgia<br>Email: <a href="mailto:admin1@goodtogrowtherapy.com">admin1@goodtogrowtherapy.com</a></p>')

ACCESS_HTML = (
    '<p>Good to Grow Therapy wants everyone to be able to use this website, including people with disabilities. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at Level AA.</p>'
    '<h2>What we have done</h2>'
    '<ul><li>Pages can be used with a keyboard, with a visible outline showing where you are.</li>'
    '<li>A "skip to content" link lets keyboard and screen reader users jump past the menu.</li>'
    '<li>Text and buttons are designed to meet WCAG colour contrast levels.</li>'
    '<li>Headings are used in order, so screen readers can move through each page.</li>'
    '<li>Images that carry meaning have text descriptions, and decorative images are hidden from screen readers.</li>'
    '<li>Every form field has a visible label, and required fields are marked.</li>'
    '<li>Animations are reduced or turned off if you have asked your device to reduce motion.</li>'
    '<li>No video or audio plays on its own.</li></ul>'
    '<h2>Known limitations</h2>'
    '<p>We are not aware of any accessibility problems on this website right now. Some content we link to, such as our Instagram page, is run by other companies and may not meet the same standards.</p>'
    "<h2>Tell us if something doesn't work</h2>"
    '<p>If you have trouble using any part of this website, or need information in a different format, please contact us:</p>'
    '<p>Email: <a href="mailto:admin1@goodtogrowtherapy.com">admin1@goodtogrowtherapy.com</a></p>'
    '<p>We aim to reply within 5 business days.</p>')

def legal(name, what, body, updated='[date of launch]'):
    return top(page_intro('Legal', name, what, None, None, 'compact'),
               C('sec', C('wrap', C('legal', C('sheet', T(f'<p class="meta">Last updated: {updated}</p>'),
                                                  T(body, 'legal-text'), title='Legal text'))),
                 tag='section', title='Legal text'))

def thanks(h1, p):
    return top(C('thanks', C('wrap', C('thanks-card', X(svg('stage4.svg')), H(h1, 'h1'), T(f'<p>{p}</p>'), C('acts', B('Back to Home', U['home'])), title='Thank-you card')),
                 tag='section', title='Thank you'))

# ---------------------------------------------------------------- HEADER / FOOTER
def header():
    return top(C('hdr', C('wrap hdr-row',
                 LOGO('g2g-logo-horizontal-color.png', 'site-logo'),
                 C('hdr-nav', NAV(), B('Join Our Team', U['join'], 'btn-r btn-cta'))), title='Header'))

def footer():
    social = ('<div class="soc"><a href="https://www.instagram.com/goodtogrowtherapy/" target="_blank" rel="noopener noreferrer" '
              'aria-label="Good to Grow Therapy on Instagram, opens in a new tab"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" focusable="false">'
              '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
              '<span aria-hidden="true">Instagram</span></a></div>')
    return top(C('ftr dark',
                 C('wrap',
                   C('ftop', C('', LOGO('g2g-logo-horizontal-champagne.png', 'site-logo'),
                               T('<p>Therapy for pre-K and K-12 students, delivered through school systems.</p>')),
                     C('', ICONLIST([('Compliance and FAQ', U['faq']), ('Privacy Policy', U['privacy']),
                                     ('Accessibility Statement', U['a11y']), ('Contact', U['contact'])], 'fl'), tag='nav')),
                   C('fbot', T('<p>Good to Grow Therapy, LLC. Cherokee County, GA.</p>'), X(social))), title='Footer'))


# ---------------------------------------------------------------- REUSABLE SAVED TEMPLATES (Templates > Saved Templates / My Templates)
def fresh_ids(els):
    """Give a reused section new element IDs so every saved template is independent."""
    import copy
    els = copy.deepcopy(els)
    def walk(es):
        for e in es:
            e['id'] = rid()
            for it in e.get('settings', {}).get('items', []) + e.get('settings', {}).get('form_fields', []) + e.get('settings', {}).get('icon_list', []):
                it['_id'] = rid()
            walk(e.get('elements', []))
    walk(els); return els

def saved_templates():
    ph = lambda s: f'[{s}]'
    intro = lambda dark=False: page_intro(ph('Page label'), f'{ph("Page headline")} <span class="it">{ph("italic accent")}.</span>',
                                          ph('One sentence that says who this page is for.'), B(ph('Main action'), U['contact']),
                                          svg('join.svg' if dark else 'about.svg'), 'dark' if dark else '')
    sheet = C('sec', C('wrap story',
              C('sheet rv', EYE(ph('Section label')), H(f'{ph("Section heading")} <span class="hl">{ph("highlight")}.</span>', 'h2'),
                T(f'<p>{ph("A short paragraph.")}</p><ul><li>{ph("Point one")}</li><li>{ph("Point two")}</li><li>{ph("Point three")}</li></ul>'), title='Notebook sheet'),
              C('note rv', H(ph('Short note.'), 'p'), T(f'<p>{ph("One supporting line.")}</p>'), title='Sticky note')), tag='section', title='Notebook + sticky note')
    cta = C('sec tight on-grid', C('wrap', ticket(f'{ph("Closing line")} <span class="it">{ph("accent")}.</span>', 'Contact Us', U['contact'], flush=True)),
            tag='section', title='Ticket call to action')
    steps = how_band(ph('Section label'), f'{ph("Section heading")} <span class="it">{ph("accent")}.</span>', ph('One supporting sentence.'),
                     [(ph(f'Step {i}'), ph('One or two sentences.')) for i in range(1, 5)])
    board = C('board-sec sec', C('wrap', C('board dark rv',
              C('', EYE(ph('Section label')), H(f'{ph("Heading with")} <span class="chalk-ul">{ph("underline")}</span>', 'h2'),
                T(f'<p>{ph("A short paragraph.")}</p>'), C('acts', B(ph('Button'), U['join']))),
              X(svg('doodle.svg') + TRAY, 'deco'), title='Chalkboard')), tag='section', title='Chalkboard')
    faq = C('sec', C('wrap', C('sec-head', EYE('FAQ'), H(ph('Questions heading'), 'h2')),
            ACC([(ph(f'Question {i}?'), [T(f'<p>{ph("Short, direct answer in two or three sentences.")}</p>')]) for i in range(1, 4)], 'qa-acc faq-list')),
            tag='section', title='FAQ accordion')
    ways = C('sec', C('wrap', C('sec-head', EYE(ph('Section label')), H(ph('Two options heading'), 'h2')),
             C('ways', *[C('way rv', X(f'<span class="flag">{ph("Label")}</span><div class="ibox">{svg("ico-laptop.svg" if i == 0 else "ico-school.svg")}</div>'),
                           H(ph(f'Option {i+1}'), 'h3'), T(f'<p>{ph("One or two sentences.")}</p>'), title=f'Card {i+1}') for i in range(2)])),
             tag='section', title='Two option cards')
    proof = C('proof', C('wrap', C('ph', T('<p><strong>[PLACEHOLDER: approved content only]</strong>Reserved space.</p>'), title='Placeholder')),
              tag='section', title='Placeholder box')
    form = FORM('Contact', [field('html', 'notice', '', field_html=NOTICE), field('text', 'name', 'Name', True, '50'),
                            field('email', 'email', 'Email', True, '50'), field('textarea', 'message', 'Message', True, rows='5'),
                            *common_fields_end('s')], '/thanks-contact/')
    formsec = form_section('Contact form', ph('Form heading'), ph('One sentence about what happens next.'),
                           [(ph('Step one'), ph('Short line.')), (ph('Step two'), ph('Short line.'))], ph('Form title'), form, torn=False)
    one = lambda el: top(el)
    return [
        ('301', 'G2G · Inner page starter', 'page', top(intro(), sheet, cta)),
        ('302', 'G2G · Page intro (light)', 'container', one(intro())),
        ('303', 'G2G · Page intro (dark)', 'container', one(intro(True))),
        ('304', 'G2G · Step cards (dark band)', 'container', one(steps)),
        ('305', 'G2G · Notebook + sticky note', 'container', one(sheet)),
        ('306', 'G2G · Chalkboard', 'container', one(board)),
        ('307', 'G2G · FAQ accordion', 'container', one(faq)),
        ('308', 'G2G · Two option cards', 'container', one(ways)),
        ('309', 'G2G · Ticket call to action', 'container', one(cta)),
        ('310', 'G2G · Form on clipboard (contact)', 'container', one(formsec)),
        ('311', 'G2G · Placeholder box', 'container', one(proof)),
    ]

# ---------------------------------------------------------------- SITE SETTINGS
def border(px): return {'unit': 'px', 'top': str(px), 'right': str(px), 'bottom': str(px), 'left': str(px), 'isLinked': True}
def size(v, unit='px'): return {'unit': unit, 'size': v, 'sizes': []}
TYPO = lambda fam, w: {'typography_typography': 'custom', 'typography_font_family': fam, 'typography_font_weight': w}
settings = {
    'system_colors': [{'_id': 'primary', 'title': 'Primary · Dark slate', 'color': '#325453'},
                      {'_id': 'secondary', 'title': 'Secondary · Carnelian', 'color': '#B92A0F'},
                      {'_id': 'text', 'title': 'Text · Deep slate', 'color': '#1F3A39'},
                      {'_id': 'accent', 'title': 'Accent · Rajah', 'color': '#F8AD5C'}],
    'custom_colors': [{'_id': 'a1c2e3f', 'title': 'Champagne', 'color': '#F7E4CC'},
                      {'_id': 'b2d3f4a', 'title': 'Warm white', 'color': '#FFFAF3'}],
    'system_typography': [{'_id': 'primary', 'title': 'Headings · Newsreader', **TYPO('Newsreader', '500')},
                          {'_id': 'secondary', 'title': 'Labels · Source Sans 3', **TYPO('Source Sans 3', '700')},
                          {'_id': 'text', 'title': 'Body · Source Sans 3', **TYPO('Source Sans 3', '400')},
                          {'_id': 'accent', 'title': 'Buttons · Source Sans 3', **TYPO('Source Sans 3', '700')}],
    'custom_typography': [],
    'default_generic_fonts': 'Sans-serif',
    'body_background_background': 'classic', 'body_background_color': '#F7E4CC',
    'body_color': '#1F3A39', 'body_typography_typography': 'custom', 'body_typography_font_family': 'Source Sans 3',
    'body_typography_font_size': size(18), 'body_typography_font_size_mobile': size(16), 'body_typography_line_height': size(1.55, 'em'),
    'link_normal_color': '#B92A0F', 'link_hover_color': '#1F3A39',
    **{f'h{i}_typography_{k}': v for i in range(1, 7) for k, v in [('typography', 'custom'), ('font_family', 'Newsreader'), ('font_weight', '500')]},
    'button_typography_typography': 'custom', 'button_typography_font_family': 'Source Sans 3', 'button_typography_font_weight': '700',
    'button_text_color': '#1F3A39', 'button_background_background': 'classic', 'button_background_color': '#F8AD5C',
    'button_border_border': 'solid', 'button_border_width': border(2), 'button_border_color': '#1F3A39', 'button_border_radius': border(14),
    'button_hover_text_color': '#1F3A39', 'button_hover_background_background': 'classic', 'button_hover_background_color': '#F8AD5C',
    'container_width': size(1240), 'container_padding': border(0),
    'space_between_widgets': {'column': '0', 'row': '0', 'isLinked': True, 'unit': 'px'},
    'page_title_selector': 'h1.entry-title',
    'custom_css': CSS,
}

# ---------------------------------------------------------------- PACKAGE
PAGES = [  # id, title (sets the slug), builder, extra manifest
    (201, 'Home', home, {'show_on_front': True}),
    (202, 'About', about, {}),
    (203, 'Partner With Us', partner, {}),
    (204, 'Join Our Team', join, {}),
    (205, 'Contact', contact, {}),
    (206, 'Compliance and FAQ', compliance, {}),
    (207, 'Privacy Policy', lambda: legal('Privacy Policy', 'How Good to Grow Therapy handles information sent through this website.', PRIVACY_HTML, 'December 4, 2026'), {}),
    (208, 'Accessibility', lambda: legal('Accessibility Statement', 'Our commitment to an accessible website, and how to reach us about a barrier.', ACCESS_HTML, 'December 4, 2026'), {}),
    (209, 'Thanks Partner', lambda: thanks('Thank you. We got your inquiry.', 'Thanks for reaching out about your students. We read every inquiry and will follow up by email.'), {}),
    (210, 'Thanks Careers', lambda: thanks('Thank you for your interest.', 'Thanks for telling us about your license. We will follow up by email.'), {}),
    (211, 'Thanks Contact', lambda: thanks('Thank you. We got your message.', 'We read every message and will follow up by email.'), {}),
]
PAGE_SETTINGS = {'template': 'default', 'hide_title': 'yes'}
SITE = 'https://goodtogrowtherapy.thekolabmarketing.com'

def doc(content, settings_=None):
    return {'content': content, 'settings': settings_ or {}, 'metadata': []}

def build():
    if OUT.exists():
        import shutil; shutil.rmtree(OUT)
    (OUT / 'templates').mkdir(parents=True); (OUT / 'content' / 'page').mkdir(parents=True)
    whole_site = [{'type': 'include', 'name': 'general', 'sub_name': '', 'sub_id': ''}]
    manifest = {
        'name': 'good-to-grow-therapy', 'title': 'Good to Grow Therapy',
        'description': 'Growth Chart template kit: brand logos, header, footer, 11 pages, 11 reusable saved templates, global colors, fonts and styles. Elementor + Elementor Pro stock widgets only.',
        'author': 'Joy De Leon', 'version': '2.0', 'elementor_version': '4.4.1',
        'created': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S'), 'thumbnail': False, 'site': SITE,
        'templates': {
            '101': {'title': 'G2G Header', 'doc_type': 'header', 'thumbnail': False, 'location': 'header', 'conditions': whole_site},
            '102': {'title': 'G2G Footer', 'doc_type': 'footer', 'thumbnail': False, 'location': 'footer', 'conditions': whole_site},
        },
        'content': {'page': {}},
        'site-settings': ['global-colors', 'global-typography', 'theme-style-typography', 'theme-style-buttons',
                          'settings-background', 'settings-layout', 'settings-custom-css'],
    }
    (OUT / 'templates' / '101.json').write_text(json.dumps(doc(header())))
    (OUT / 'templates' / '102.json').write_text(json.dumps(doc(footer())))
    for tid, title, dtype, content in saved_templates():
        content = fresh_ids(content)
        manifest['templates'][tid] = {'title': title, 'doc_type': dtype, 'thumbnail': False}
        (OUT / 'templates' / f'{tid}.json').write_text(json.dumps(doc(content, {'template': 'default', 'hide_title': 'yes'} if dtype == 'page' else {})))
    for pid, title, fn, extra in PAGES:
        slug = title.lower().replace(' ', '-')
        manifest['content']['page'][str(pid)] = {'title': title, 'excerpt': '', 'doc_type': 'wp-page', 'thumbnail': False,
                                                 'url': f'{SITE}/' if extra.get('show_on_front') else f'{SITE}/{slug}/', 'terms': [], **extra}
        (OUT / 'content' / 'page' / f'{pid}.json').write_text(json.dumps(doc(fn(), dict(PAGE_SETTINGS))))
    (OUT / 'site-settings.json').write_text(json.dumps({'content': [], 'settings': settings, 'metadata': []}))
    (OUT / 'manifest.json').write_text(json.dumps(manifest, indent=2))
    zpath = ROOT.parent / 'dist' / f'good-to-grow-therapy-kit-v{VERSION}.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob('*')):
            if f.is_file():
                z.write(f, f.relative_to(OUT).as_posix())
    return zpath

if __name__ == '__main__':
    z = build()
    print(z, round(z.stat().st_size / 1024, 1), 'KB')
