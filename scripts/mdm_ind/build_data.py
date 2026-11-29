"""Merges the web research (scratchpad JSON, one object per industry) with the curated presentation fields below into scripts/mdm_ind/<slug>.json.
Run once; the JSON files are the source of truth afterwards. Usage: python3 build_data.py RESEARCH_DIR"""
import json, os, sys

HERE = os.path.dirname(__file__)

# slug: (label, pill, pill_icon, hero_icon, org, ent, ents, title2, tag_a, chan_icons, hub_icons, regs_short, tile tag)
M = {
 'banking': ('Banking', 'BANKING &amp; FINANCIAL SERVICES', 'landmark', 'landmark', 'bank', 'customer', 'customers', 'for Banks', 'Know Your Customer.',
             ['landmark', 'card', 'phone', 'building', 'gem'], ['landmark', 'card', 'phone', 'building', 'gem', 'umbrella'], ['PDPA', 'BNM RMiT', 'AML / KYC'], 'One customer across every account, card and channel.'),
 'insurance': ('Insurance', 'INSURANCE &amp; TAKAFUL', 'umbrella', 'umbrella', 'insurer', 'policyholder', 'policyholders', 'for Insurers', 'Know Your Policyholder.',
               ['heart', 'car', 'users', 'doc', 'phone'], ['heart', 'car', 'stetho', 'users', 'landmark', 'doc'], ['PDPA', 'BNM Customer Info', 'GDPR'], 'One policyholder across life, general and claims.'),
 'telecom': ('Telecom', 'TELECOMMUNICATIONS', 'signal', 'signal', 'telco', 'subscriber', 'subscribers', 'for Telcos', 'Know Your Subscriber.',
             ['phone', 'tel', 'wifi', 'building', 'wallet'], ['phone', 'tel', 'wifi', 'building', 'wallet', 'store'], ['PDPA', 'MCMC SIM Registration', 'CMA 1998'], 'One subscriber across SIM, broadband and app.'),
 'retail': ('Retail', 'RETAIL &amp; E-COMMERCE', 'store', 'store', 'retailer', 'shopper', 'shoppers', 'for Retailers', 'Know Your Shopper.',
            ['store', 'cart', 'gift', 'phone', 'tag'], ['store', 'cart', 'gift', 'phone', 'tag', 'headset'], ['PDPA', 'GDPR', 'CCPA'], 'One shopper across store, web, app and loyalty.'),
 'healthcare': ('Healthcare', 'HEALTHCARE &amp; HOSPITALS', 'heart', 'heart', 'hospital group', 'patient', 'patients', 'for Healthcare', 'Know Your Patient.',
                ['building', 'stetho', 'scan', 'flask', 'phone'], ['building', 'stetho', 'scan', 'flask', 'doc', 'phone'], ['PDPA', 'PHFS Act 1998', 'HIPAA'], 'One patient record across wards, clinics and portal.'),
 'pharma': ('Pharma &amp; Life Sciences', 'PHARMA &amp; LIFE SCIENCES', 'flask', 'flask', 'pharma company', 'HCP', 'HCPs', 'for Pharma', 'Know Your HCP.',
            ['users', 'stetho', 'doc', 'heart', 'globe'], ['users', 'stetho', 'flask', 'heart', 'shield', 'doc'], ['PDPA', 'GDPR', 'HIPAA'], 'One HCP and patient view across CRM, trials and support.'),
 'energy': ('Energy &amp; Utilities', 'ENERGY &amp; UTILITIES', 'zap', 'zap', 'utility', 'customer', 'customers', 'for Utilities', 'Know Your Customer.',
            ['home', 'factory', 'phone', 'sun', 'headset'], ['doc', 'gauge', 'phone', 'sun', 'car', 'headset'], ['PDPA', 'Energy Commission Act', 'GDPR'], 'One customer across billing, meters, solar and EV.'),
 'government': ('Government', 'GOVERNMENT &amp; PUBLIC SECTOR', 'flag', 'flag', 'agency', 'citizen', 'citizens', 'for Government', 'Know Your Citizen.',
                ['coin', 'heart', 'hands', 'car', 'phone'], ['user', 'coin', 'heart', 'hands', 'car', 'phone'], ['PDPA', 'Cyber Security Act 2024', 'GDPR'], 'One citizen across tax, health, welfare and licensing.'),
 'education': ('Education', 'EDUCATION &amp; UNIVERSITIES', 'cap', 'cap', 'university', 'student', 'students', 'for Education', 'Know Your Student.',
               ['users', 'cap', 'laptop', 'gift', 'building'], ['users', 'cap', 'laptop', 'coin', 'gift', 'building'], ['PDPA', 'MQA', 'GDPR'], 'One student from enquiry to alumni.'),
 'hospitality': ('Hospitality', 'HOSPITALITY &amp; HOTELS', 'bed', 'bed', 'hotel group', 'guest', 'guests', 'for Hotels', 'Know Your Guest.',
                 ['bed', 'globe', 'gift', 'fork', 'laptop'], ['bed', 'building', 'gift', 'globe', 'fork', 'users'], ['PDPA', 'GDPR', 'PCI DSS'], 'One guest across every stay, outlet and booking.'),
 'logistics': ('Logistics', 'LOGISTICS &amp; SUPPLY CHAIN', 'truck', 'truck', 'logistics business', 'shipper', 'shippers', 'for Logistics', 'Know Your Shipper.',
               ['box', 'globe', 'building', 'cart', 'phone'], ['box', 'globe', 'building', 'truck', 'server', 'doc'], ['PDPA', 'Indonesia PDP', 'GDPR'], 'One shipper across parcel, freight and warehousing.'),
 'manufacturing': ('Manufacturing', 'MANUFACTURING &amp; INDUSTRIAL', 'factory', 'factory', 'manufacturer', 'customer', 'customers', 'for Manufacturers', 'Know Your Customer.',
                   ['building', 'globe', 'users', 'gear', 'cart'], ['building', 'globe', 'users', 'gear', 'box', 'shield'], ['PDPA', 'GDPR', 'ISO 8000'], 'One customer, dealer and distributor view.'),
 'automotive': ('Automotive', 'AUTOMOTIVE &amp; MOBILITY', 'car', 'car', 'automotive group', 'owner', 'owners', 'for Automotive', 'Know Your Owner.',
                ['car', 'gear', 'card', 'phone', 'compass'], ['car', 'tag', 'gear', 'card', 'wifi', 'compass'], ['PDPA', 'GDPR', 'UNECE R155'], 'One owner across sales, service, finance and app.'),
 'realestate': ('Real Estate', 'REAL ESTATE &amp; PROPERTY', 'home', 'home', 'property group', 'buyer', 'buyers', 'for Real Estate', 'Know Your Buyer.',
                ['home', 'building', 'key', 'store', 'landmark'], ['home', 'key', 'building', 'store', 'bed', 'landmark'], ['PDPA', 'HDA 1966', 'AMLA 2001'], 'One buyer, tenant and owner across the portfolio.'),
 'media': ('Media', 'MEDIA &amp; ENTERTAINMENT', 'play', 'play', 'media group', 'subscriber', 'subscribers', 'for Media', 'Know Your Viewer.',
           ['tv', 'play', 'phone', 'globe', 'ticket'], ['tv', 'play', 'mic', 'book', 'ticket', 'bag'], ['PDPA', 'CMA 1998', 'ePrivacy'], 'One viewer across TV, streaming and events.'),
 'travel': ('Travel &amp; Tourism', 'TRAVEL &amp; TOURISM', 'compass', 'compass', 'travel group', 'traveller', 'travellers', 'for Travel', 'Know Your Traveller.',
            ['globe', 'phone', 'store', 'building', 'gift'], ['plane', 'bed', 'compass', 'car', 'building', 'gift'], ['PDPA', 'Indonesia PDP', 'GDPR'], 'One traveller across flights, hotels and tours.'),
 'fintech': ('Fintech &amp; Payments', 'FINTECH &amp; PAYMENTS', 'wallet', 'wallet', 'fintech', 'wallet user', 'wallet users', 'for Fintech', 'Know Your User.',
             ['wallet', 'card', 'globe', 'coin', 'gift'], ['wallet', 'card', 'globe', 'coin', 'up', 'gift'], ['BNM E-Money', 'AML / eKYC', 'PDPA'], 'One wallet user across pay, send, borrow and earn.'),
 'oilgas': ('Oil &amp; Gas', 'OIL, GAS &amp; FUEL RETAIL', 'drop', 'drop', 'fuel retailer', 'motorist', 'motorists', 'for Oil &amp; Gas', 'Know Your Motorist.',
            ['car', 'phone', 'truck', 'store', 'drop'], ['drop', 'truck', 'gift', 'store', 'flame', 'building'], ['PDPA', 'PCI DSS', 'GDPR'], 'One motorist across fuel, cards, store and fleet.'),
 'transit': ('Public Transport', 'PUBLIC TRANSPORT &amp; RAIL', 'train', 'train', 'transport operator', 'commuter', 'commuters', 'for Transport', 'Know Your Commuter.',
             ['card', 'phone', 'users', 'train', 'car'], ['train', 'bus', 'ticket', 'card', 'users', 'car'], ['PDPA', 'Indonesia PDP', 'GDPR'], 'One commuter across fare cards, app and passes.'),
 'fmcg': ('FMCG', 'FMCG &amp; CONSUMER GOODS', 'basket', 'basket', 'consumer-goods group', 'consumer', 'consumers', 'for FMCG', 'Know Your Consumer.',
          ['globe', 'gift', 'store', 'ticket', 'truck'], ['gift', 'globe', 'store', 'star', 'building', 'truck'], ['PDPA', 'Indonesia PDP', 'GDPR'], 'One consumer across brands, loyalty and retailers.'),
}

EXTRA_ICONS = {'gauge': 'M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 12l4-4M12 7v1M7 12h1M17 12h-1', 'mic': 'M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3zM19 10v2a7 7 0 0 1-14 0v-2M12 19v3'}


def main(rdir):
    res = {}
    for f in 'ABCD':
        for o in json.load(open(os.path.join(rdir, f + '.json'), encoding='utf8')):
            res[o['key']] = o
    for slug, m in M.items():
        r = res[slug]
        label, pill, pic, hic, org, ent, ents, t2, tag, chi, hbi, regs, tile = m
        d = dict(slug=slug, label=label, pill=pill, pill_icon=pic, hero_icon=hic, org=org, org_cap=org.title(), ent=ent, ents=ents, title2=t2, tag_a=tag,
                 chan_icons=chi, hub_icons=hbi, regs_short=regs, tile=tile, rec_word='accounts', unit_word='channel',
                 scale_label=r['scale_label'], scale_basis=r['scale_basis'], channels=r['channels'], hub=r['hub_entities'], pains=r['pains'],
                 regulations=r['regulations'], stats=r['stats'], tco_total_usd_m=r['tco_total_usd_m'], tco_reasoning=r.get('tco_reasoning', ''),
                 impl_team=r['impl_team'], ops_team=r['ops_team'], impl_months=r['impl_months'], key_question=r['key_question'], outcome=r['outcome'], impacts=r['impacts'])
        json.dump(d, open(os.path.join(HERE, slug + '.json'), 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print('wrote', len(M))


if __name__ == '__main__':
    main(sys.argv[1])
