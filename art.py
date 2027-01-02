"""SewerRoster icons and illustrations. All drawn for this site (no third-party art), inline SVG."""

_P = {
    # 24x24 line icons, stroke = currentColor
    "repair": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3.5 17.3a1.8 1.8 0 0 0 2.5 2.5l5.8-5.8a4 4 0 0 0 5.2-5.4l-2.4 2.4-2.1-.4-.4-2.1z"/>',
    "replacement": '<path d="M3 8h11"/><path d="M11 5l3 3-3 3"/><path d="M21 16H10"/><path d="M13 13l-3 3 3 3"/>',
    "trenchless": '<path d="M2 9h20" stroke-dasharray="2 2.5"/><path d="M4 15h13"/><path d="M14 12l3 3-3 3"/><circle cx="20" cy="15" r="1.6"/>',
    "lining": '<rect x="2.5" y="7" width="19" height="10" rx="5"/><rect x="5.5" y="9.6" width="13" height="4.8" rx="2.4"/>',
    "bursting": '<path d="M3 12h5M16 12h5"/><path d="M12 4v3M12 17v3M6.3 6.3l2.1 2.1M15.6 15.6l2.1 2.1M17.7 6.3l-2.1 2.1M8.4 15.6l-2.1 2.1"/><circle cx="12" cy="12" r="2.2"/>',
    "camera": '<rect x="2.5" y="7" width="13" height="10" rx="2"/><path d="M15.5 10.5l6-3v9l-6-3"/><circle cx="9" cy="12" r="2.2"/>',
    "jetting": '<path d="M3 12h7"/><path d="M10 9.5v5l3-2.5z"/><path d="M15 9l5-2M15 12h6M15 15l5 2"/>',
    "cleaning": '<path d="M6 3v7a6 6 0 0 0 12 0V3"/><path d="M12 16v5"/><path d="M9 21h6"/><path d="M9 8h6"/>',
    "shield": '<path d="M12 2.8l7.5 3v5.6c0 4.6-3.2 8.2-7.5 9.8-4.3-1.6-7.5-5.2-7.5-9.8V5.8z"/><path d="M8.7 12l2.3 2.3 4.4-4.6"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M9 15l2 2 4-4"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "dollar": '<circle cx="12" cy="12" r="9"/><path d="M15 9.2c-.5-1-1.6-1.6-3-1.6-1.8 0-3 .9-3 2.2 0 3.1 6 1.7 6 4.6 0 1.3-1.3 2.3-3 2.3-1.5 0-2.7-.7-3.1-1.8M12 6v1.6M12 16.7v1.5"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "house": '<path d="M3 11l9-7 9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5.5h4V20"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "check": '<path d="M5 12.5l4.2 4.2L19 7"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1.2"/><circle cx="4.5" cy="12" r="1.2"/><circle cx="4.5" cy="18" r="1.2"/>',
    "nostar": '<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/><path d="M3.5 20.5l17-17"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.3-4.4L4 8.5"/><path d="M4 4v4.5h4.5"/><path d="M4 13a8 8 0 0 0 14.3 4.4l1.7-1.9"/><path d="M20 20v-4.5h-4.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "city": '<path d="M3 21h18"/><path d="M5 21V10l5-3v14M10 21V4l6 3v14M16 21v-9l3 1.5V21"/><path d="M7.5 12v.01M7.5 15v.01M13 9v.01M13 12v.01M13 15v.01"/>',
    "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.6 2.6 0 0 1 5 1c0 1.8-2.5 2.2-2.5 4"/><path d="M12 17.5v.01"/>',
    "smell": '<path d="M8 20c0-3 2-3 2-6s-2-3-2-6"/><path d="M12 20c0-3 2-3 2-6s-2-3-2-6"/><path d="M16 20c0-3 2-3 2-6s-2-3-2-6"/>',
    "slow": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><path d="M12 12h.01"/>',
    "gurgle": '<circle cx="8" cy="15" r="3.5"/><circle cx="15.5" cy="9" r="2.5"/><circle cx="17.5" cy="16.5" r="1.6"/><circle cx="9.5" cy="6" r="1.4"/>',
    "puddle": '<path d="M12 3.5s-5 5.6-5 9a5 5 0 0 0 10 0c0-3.4-5-9-5-9z"/><path d="M3 20.5c2 0 2-1 4.5-1s2.5 1 4.5 1 2-1 4.5-1 2.5 1 4.5 1"/>',
    "backup": '<path d="M12 20V7"/><path d="M7 11l5-5 5 5"/><path d="M4 20.5h16"/>',
    "roots": '<path d="M12 3v7"/><path d="M12 10c-3 1-5 3-6 7M12 10c3 1 5 3 6 7M12 10v10"/><path d="M8 4.5c1.2-1 2.5-1.4 4-1.5 1.5.1 2.8.5 4 1.5"/>',
    "bolt": '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>',
    "badge": '<path d="M12 2.5l2.2 1.7 2.8-.2.9 2.6 2.4 1.5-.8 2.7.8 2.7-2.4 1.5-.9 2.6-2.8-.2L12 19.6l-2.2-1.7-2.8.2-.9-2.6-2.4-1.5.8-2.7-.8-2.7 2.4-1.5.9-2.6 2.8.2z"/><path d="M8.8 11.2l2.2 2.2 4.2-4.3"/>',
    "chevron": '<path d="M9 6l6 6-6 6"/>',
    "shovel": '<path d="M14 4l6 6"/><path d="M17 7l-7.5 7.5"/><path d="M9.5 14.5l-2 -2-4 4a2.8 2.8 0 0 0 4 4l4-4z"/>',
    "plus": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
}


def icon(name, size=20, cls="ic"):
    return (f'<svg class="{cls}" aria-hidden="true" focusable="false" width="{size}" height="{size}" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{_P[name]}</svg>')


# One-line, plain descriptions of each sewer service (general information, no claims about any company).
SERVICE_INFO = {
    "repair": "Fixing a cracked, broken or leaking section of the sewer pipe, often by digging down to the damaged spot.",
    "replacement": "Taking out an old sewer line and laying a new one, usually when the pipe is collapsed or badly corroded.",
    "trenchless": "Repairing or replacing the pipe through small access holes, so the yard and driveway stay mostly intact.",
    "lining": "Pulling a resin-soaked liner into the old pipe and curing it in place, making a new pipe inside the old one.",
    "bursting": "Pulling a new pipe through the old one while a cone-shaped head breaks the old pipe apart.",
    "camera": "Running a waterproof camera through the line to find roots, cracks, sags and blockages before any digging.",
    "jetting": "Scouring the inside of the pipe with high-pressure water to clear grease, scale and roots.",
    "cleaning": "Clearing clogs in the main drain and sewer line with a cable machine or jetter.",
}


HERO_ART = '''<svg class="art" viewBox="0 0 560 400" role="img" aria-labelledby="ha-t">
<title id="ha-t">Drawing of a house with its sewer line running under the yard to the city sewer main, with a camera inspecting the pipe</title>
<defs>
<linearGradient id="ha-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4b73"/><stop offset="1" stop-color="#1e3a5c"/></linearGradient>
<linearGradient id="ha-soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a48"/><stop offset="1" stop-color="#5e4630"/></linearGradient>
</defs>
<rect x="0" y="0" width="560" height="400" rx="22" fill="url(#ha-sky)"/>
<circle cx="470" cy="70" r="26" fill="#f2b134" opacity=".9"/>
<path d="M0 170h560v208a22 22 0 0 1-22 22H22a22 22 0 0 1-22-22z" fill="url(#ha-soil)"/>
<rect x="0" y="160" width="560" height="14" fill="#3f8f5f"/>
<rect x="380" y="160" width="180" height="14" fill="#6b7682"/>
<path d="M380 160v-6M420 160v-6M460 160v-6M500 160v-6M540 160v-6" stroke="#e8edf2" stroke-width="3"/>
<g>
<rect x="70" y="80" width="170" height="80" fill="#f4f7f9"/>
<path d="M58 84l97-58 97 58z" fill="#0b6b58"/>
<rect x="95" y="104" width="34" height="28" rx="3" fill="#9cc7e8"/><rect x="178" y="104" width="34" height="28" rx="3" fill="#9cc7e8"/>
<rect x="140" y="112" width="28" height="48" rx="3" fill="#12263f"/>
<rect x="200" y="36" width="14" height="30" fill="#c9d3dc"/>
</g>
<path d="M235 158v40" stroke="#dde3ea" stroke-width="12"/>
<rect x="296" y="150" width="14" height="24" rx="3" fill="#dde3ea"/><rect x="292" y="146" width="22" height="8" rx="2" fill="#f2b134"/>
<path d="M235 200c0 0 20 2 70 12s100 30 165 44" fill="none" stroke="#dde3ea" stroke-width="16" stroke-linecap="round"/>
<path d="M303 174v36" stroke="#dde3ea" stroke-width="10"/>
<path d="M235 200c0 0 20 2 70 12s100 30 165 44" fill="none" stroke="#b8c3ce" stroke-width="3" stroke-dasharray="1 14" stroke-linecap="round"/>
<path d="M378 168v220" stroke="#f2b134" stroke-width="3" stroke-dasharray="8 7"/>
<circle cx="490" cy="262" r="38" fill="#4c5b69"/><circle cx="490" cy="262" r="28" fill="#2f3b47"/>
<path d="M150 260c10-8 20 6 30-2s18 8 28 0" fill="none" stroke="#3f8f5f" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(338 222) rotate(14)"><rect x="-14" y="-8" width="28" height="16" rx="4" fill="#f2b134"/><circle cx="12" cy="0" r="5" fill="#12263f"/><circle cx="12" cy="0" r="2.2" fill="#9cc7e8"/></g>
<path d="M372 237l60-20 6 40z" fill="#f2b134" opacity=".18"/>
<g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="15" font-weight="700">
<rect x="96" y="300" width="164" height="54" rx="10" fill="#12263f" opacity=".86"/>
<text x="112" y="324" fill="#fff">Your sewer line</text><text x="112" y="343" fill="#d4deea" font-size="13" font-weight="500">house to property line</text>
<rect x="398" y="318" width="146" height="54" rx="10" fill="#12263f" opacity=".86"/>
<text x="412" y="342" fill="#fff">City sewer main</text><text x="412" y="361" fill="#d4deea" font-size="13" font-weight="500">under the street</text>
<text x="388" y="196" fill="#f2b134" font-size="13">Property line</text>
<text x="318" y="144" fill="#fff" font-size="13">Cleanout</text>
</g>
</svg>'''


def owner_art(city):
    return f'''<svg class="art art-owner" viewBox="0 0 640 230" role="img" aria-labelledby="oa-t">
<title id="oa-t">Diagram of the sewer line in {city}: the private line from the house, the cleanout, the property line and the city sewer main</title>
<rect x="0" y="0" width="640" height="230" rx="16" fill="#f4f7f9"/>
<rect x="0" y="92" width="640" height="10" fill="#3f8f5f"/>
<path d="M0 102h640v112a16 16 0 0 1-16 16H16a16 16 0 0 1-16-16z" fill="#e9dccb"/>
<rect x="30" y="34" width="96" height="58" fill="#fff" stroke="#12263f" stroke-width="2"/><path d="M22 38l56-32 56 32z" fill="#0b6b58"/>
<path d="M110 92v28c0 8 6 12 14 14l372 60" fill="none" stroke="#12263f" stroke-width="12" stroke-linecap="round"/>
<rect x="268" y="80" width="12" height="74" fill="#12263f"/><rect x="263" y="74" width="22" height="8" rx="2" fill="#f2b134"/>
<path d="M400 40v186" stroke="#d99a1e" stroke-width="3" stroke-dasharray="8 6"/>
<circle cx="560" cy="196" r="26" fill="#4c5b69"/><circle cx="560" cy="196" r="18" fill="#2f3b47"/>
<g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="14" font-weight="700" fill="#12263f">
<text x="150" y="30">Private line</text><text x="150" y="48" font-weight="500" fill="#4c5b69">usually the owner's</text>
<text x="290" y="96" font-size="13">Cleanout</text>
<text x="408" y="30">City side</text><text x="408" y="48" font-weight="500" fill="#4c5b69">rules differ by city</text>
<text x="408" y="74" font-size="13" fill="#7a4e00">Property line</text>
<text x="520" y="160" font-size="13">Sewer main</text>
</g>
</svg>'''


SKYLINE = ('<svg class="sky" aria-hidden="true" viewBox="0 0 120 40" width="120" height="40" fill="currentColor">'
           '<path d="M0 40V26h8v-8h6v8h6V12h10v28h4V20h8v-6h6v6h6V8h12v32h4V22h10v-8h4v8h6v18h6V28h8v12z"/></svg>')


# Free photos from Pexels (pexels.com/license: free to use, no attribution required; we credit anyway).
# Served from Pexels' own image CDN (images.pexels.com) as compressed WebP in sized variants.
PHOTOS = {
    "trench": (37627673, "D Goug", "drainage-pipe-installation-in-elk-grove-trench-37627673", 750, 421,
               "New pipe laid on a gravel bed in an open trench, before the trench is filled"),
    "suburb": (37627672, "D Goug", "construction-site-with-trenches-and-pipes-in-suburban-area-37627672", 750, 421,
               "Long open trench with new pipe running toward a row of homes"),
    "dug": (29274530, "Sergei Starostin", "urban-pipework-construction-site-close-up-29274530", 600, 400,
            "Old pipes exposed in a dug-up section of ground during repair work"),
    "pro": (8486972, "Kindel Media", "handywoman-holding-a-plumbers-wrench-8486972", 800, 600,
            "Tradesperson in a hard hat, hi-vis vest and work gloves holding a pipe wrench"),
}


def photo(key, sizes="(max-width: 860px) 100vw, 50vw", cls="photo", caption="", crop=None):
    pid, who, slug, w, h, alt = PHOTOS[key]
    base = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&fm=webp"
    if crop:
        cw, ch = crop
        src = f"{base}&w={cw}&h={ch}&fit=crop"
        srcset = f"{src} 1x, {base}&w={cw * 2}&h={ch * 2}&fit=crop 2x"
        w, h, sz = cw, ch, ""
    else:
        src = f"{base}&w=800"
        srcset = ", ".join(f"{base}&w={x} {x}w" for x in (480, 800, 1200))
        sz = f' sizes="{sizes}"'
    cap = (f'{caption + " " if caption else ""}<span class="credit">Photo: '
           f'<a href="https://www.pexels.com/photo/{slug}/" rel="nofollow noopener" target="_blank">{who}</a> on Pexels</span>')
    return (f'<figure class="{cls}"><img src="{src}" srcset="{srcset}"{sz} width="{w}" height="{h}" '
            f'alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>')


def pex(pid, w, h=None):
    """Pexels CDN url, compressed; with h it is cropped to that size."""
    u = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&fm=webp&w={w}"
    return u + (f"&h={h}&fit=crop" if h else "")


# City photos (Pexels). key -> (id, photographer, page slug, alt)
CITY_PHOTOS = {
    "tx/houston": (29781715, "Tanya G", "modern-houston-skyline-in-daylight-29781715", "Downtown Houston skyscrapers under a clear blue sky"),
    "co/denver": (16108565, "Noel Aph", "denver-downtown-at-sunset-16108565", "Downtown Denver skyline under a colorful sunset sky"),
    "az/phoenix": (32371656, "Nicole Seidl", "scenic-phoenix-desert-landscape-at-sunset-32371656", "Phoenix at sunset, with the city spread below desert hills"),
    "nv/las-vegas": (2036432, "Prime Cinematics", "three-gray-concrete-buildings-2036432", "Las Vegas skyline at dusk with mountains behind"),
    "il/chicago": (26821665, "Kelly", "chicago-skyline-26821665", "Chicago skyline reflected in calm water under a clear sky"),
    "ga/atlanta": (33133738, "Kelly", "aerial-view-of-atlanta-skyline-on-a-sunny-day-33133738", "Aerial view of the Atlanta skyline on a sunny day"),
    "ca/san-diego": (2962004, "Athena Sandrini", "white-boat-on-body-of-water-near-buildings-2962004", "San Diego skyline and waterfront with boats under a clear blue sky"),
    "tx/dallas": (2051002, "Huihui Zhang", "aerial-photo-of-city-buildings-2051002", "Aerial view of the Dallas skyline and downtown skyscrapers"),
    "wa/seattle": (1796730, "Chait Goli", "photo-of-seattle-skyline-1796730", "Seattle skyline with the Space Needle and Mount Rainier behind"),
    "or/portland": (3551175, "Aleksey Kuprikov", "aerial-view-of-city-buildings-near-mountain-3551175", "Portland skyline at sunset with Mount Hood behind"),
    "ca/sacramento": (34276099, "Stephen Leonardi", "sacramento-tower-bridge-and-downtown-aerial-view-34276099", "Aerial view of the gold Tower Bridge over the Sacramento River with downtown Sacramento behind"),
    "ca/los-angeles": (28738232, "Simon Steiner", "stunning-los-angeles-skyline-at-sunset-28738232", "Downtown Los Angeles skyscrapers under a warm sunset sky"),
    "tx/san-antonio": (10886795, "Jorge Villarreal", "city-with-high-rise-buildings-10886795", "Aerial view of the San Antonio skyline at sunset"),
    "nc/charlotte": (20018783, "andres Nino", "skyline-of-charlotte-at-sunset-north-carolina-usa-20018783", "Charlotte skyline at sunset"),
    "ca/san-jose": (17727331, "Giona Mason", "san-jose-17727331", "San Jose skyline at sunset seen from the rolling hills above the city"),
    "nc/raleigh": (5489599, "Curtis Adams", "an-aerial-shot-of-a-city-5489599", "Downtown Raleigh skyline with green trees around it"),
    "nc/durham": (36777595, "Curtis Adams", "aerial-view-of-downtown-durham-north-carolina-36777595", "Aerial view of the downtown Durham skyline on a sunny day"),
    "in/indianapolis": (9317443, "Kelly", "aerial-view-of-a-metropolitan-area-9317443", "Aerial view of the Indianapolis skyline at sunset"),
    "tx/austin": (37215506, "Phil Evenden", "austin-skyline-reflected-in-lady-bird-lake-at-daybreak-37215506", "Austin skyline reflected in Lady Bird Lake at daybreak"),
    "tx/fort-worth": (36847210, "Talena Reese", "fort-worth-skyline-at-sunset-in-texas-36847210", "Fort Worth skyline at sunset"),
    "tx/el-paso": (17087502, "Raphael Loquellano", "hotel-paso-del-norte-in-el-paso-17087502", "Historic Hotel Paso del Norte in downtown El Paso"),
    "tx/arlington": (13868714, "Terrance Barksdale", "people-watching-football-game-13868714", "Crowd inside AT&amp;T Stadium in Arlington during a football game"),
    "tx/plano": (18689710, "Bryan Dickerson", "silhouette-of-cross-on-tower-by-church-in-plano-texas-usa-18689710", "Church tower in Plano against a sunset sky"),
    "tx/corpus-christi": (31754465, "Hameen Reynolds", "scenic-view-of-corpus-christi-gazebo-31754465", "White gazebo on the Corpus Christi waterfront"),
    "tx/denton": (18492162, "Phil Mitchell", "courthouse-in-denton-in-summer-18492162", "Historic Denton County Courthouse on a sunny day"),
    "az/tucson": (33363325, "Lindsey Willard", "mesmerizing-tucson-desert-landscape-with-saguaros-33363325", "Saguaro cactus in the desert around Tucson"),
    "az/mesa": (26990604, "Chuck Shields", "rugged-mountain-above-the-river-in-granite-reef-recreational-area-26990604", "Red rock cliffs above the Salt River in Mesa"),
    "az/chandler": (11471652, "Anthony Simuel", "aerial-photography-of-highway-between-towns-11471652", "Aerial view of Chandler homes and highways"),
    "az/gilbert": (34356412, "Chuck Shields", "majestic-saguaro-cacti-in-gilbert-arizona-landscape-34356412", "Tall saguaro cacti under a blue sky in Gilbert"),
    "az/tempe": (36845786, "Roy Serafin", "night-view-of-tempe-bridge-and-skyline-reflection-36845786", "Tempe bridge and skyline reflected in the lake at night"),
    "az/scottsdale": (32663640, "Chris The Island", "aerial-view-of-scottsdale-cityscape-at-sunset-32663640", "Aerial view of Scottsdale at sunset"),
    "co/colorado-springs": (7934580, "Jacob Moore", "garden-of-the-gods-colorado-springs-usa-7934580", "Red rock formations at Garden of the Gods in Colorado Springs"),
    "co/aurora": (32766758, "Matthew Baxter", "serene-summer-meadow-at-sunrise-in-colorado-32766758", "Meadow at sunrise in Aurora, Colorado"),
    "ca/fresno": (32557335, "Joe Howell", "historic-tower-building-in-fresno-california-32557335", "Historic high-rise in downtown Fresno"),
    "nc/greensboro": (16156540, "Hugo Magalhaes", "trees-reflected-in-river-16156540", "Autumn trees reflected in water at a Greensboro park"),
    "nc/winston-salem": (17898426, "Ashley Bailey Designs", "first-baptist-church-on-fifth-street-in-winston-salem-north-carolina-united-states-17898426", "First Baptist Church on Fifth Street in Winston-Salem"),
    "mo/kansas-city": (349506, "ANDREW PETERSON", "grass-field-beside-building-structures-349506", "Kansas City skyline beyond a green park"),
    "oh/columbus": (8331320, "Chris F", "park-and-river-near-modern-city-downtown-8331320", "Columbus skyline beside the river and park"),
    "oh/cincinnati": (29201416, "Eyes2Soul Eyes2Soul", "cincinnati-skyline-with-iconic-roebling-bridge-29201416", "Cincinnati skyline with the Roebling Bridge"),
    "oh/cleveland": (38040944, "Steve DiMatteo", "cleveland-skyline-and-lake-erie-view-from-park-38040944", "Cleveland skyline and Lake Erie seen from a park"),
    "ky/louisville": (19148164, "Matt Ashworth", "skyscrapers-of-louisville-in-usa-19148164", "Downtown Louisville skyscrapers"),
    "ky/lexington": (34761291, "Jay Brand", "rupp-arena-at-central-bank-center-exterior-view-34761291", "Rupp Arena in downtown Lexington"),
    "ks/overland-park": (12929014, "Benjamin White", "aerial-panorama-of-intricate-highway-interchange-12929014", "Aerial view of a highway interchange in Overland Park at golden hour"),
    "ia/des-moines": (9599896, "Giant Asparagus", "an-aerial-photography-of-a-river-under-the-bridge-9599896", "Aerial view of a bridge over the river in Des Moines"),
}
HOME_BG = (34873755, "Chris The Island", "aerial-view-of-residential-neighborhood-in-arizona-34873755",
           "Aerial view of a residential neighborhood of single-family homes")
DEFAULT_CITY = HOME_BG


def credit(p):
    pid, who, slug = p[0], p[1], p[2]
    return (f'<span class="credit">Photo: <a href="https://www.pexels.com/photo/{slug}/" rel="nofollow noopener" '
            f'target="_blank">{who}</a> on Pexels</span>')


def bg_img(p, eager=False):
    """Full-bleed background photo for a hero (decorative crop, with real alt text)."""
    pid, _, _, alt = p[:4]
    srcset = ", ".join(f"{pex(pid, w, round(w * .5))} {w}w" for w in (640, 1024, 1600, 2200))
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="bg" src="{pex(pid, 1600, 800)}" srcset="{srcset}" sizes="100vw" width="1600" height="800" '
            f'alt="{alt}" {load} decoding="async">')


def card_img(p, w=640, h=400):
    pid, _, _, alt = p[:4]
    return (f'<img src="{pex(pid, w, h)}" srcset="{pex(pid, w, h)} 1x, {pex(pid, w * 2, h * 2)} 2x" width="{w}" height="{h}" '
            f'alt="{alt}" loading="lazy" decoding="async">')


def city_photo(key):
    return CITY_PHOTOS.get(key, DEFAULT_CITY)


def city_art(key):
    """Drawn card for a city with no city photo of its own: a skyline and hills,
    shaped and coloured from the city key so no two cards look the same."""
    import hashlib
    h = hashlib.sha256(key.encode()).digest()
    hue = h[0] * 360 // 256
    hue2 = (hue + 30 + h[1] % 60) % 360
    x, bld = 0, []
    i = 2
    while x < 640:
        w = 26 + h[i % 32] % 38
        top = 150 + h[(i + 7) % 32] % 150
        bld.append(f'M{x} 400V{top}h{w}V400z')
        if h[(i + 3) % 32] % 3 == 0:
            bld.append(f'M{x + w // 2 - 2} {top}v-{18 + h[(i + 5) % 32] % 30}h4V{top}z')
        x += w + h[(i + 11) % 32] % 6
        i += 1
    hill = 300 + h[20] % 40
    return (f'<svg class="cc-art" viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true" width="640" height="400">'
            f'<defs><linearGradient id="g{h[3]}{h[4]}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="hsl({hue},55%,62%)"/><stop offset="1" stop-color="hsl({hue2},60%,32%)"/></linearGradient></defs>'
            f'<rect width="640" height="400" fill="url(#g{h[3]}{h[4]})"/>'
            f'<circle cx="{120 + h[5] * 400 // 256}" cy="{80 + h[6] % 60}" r="{28 + h[7] % 20}" fill="hsl({(hue + 40) % 360},90%,85%)" opacity=".7"/>'
            f'<path d="{"".join(bld)}" fill="hsl({hue2},45%,18%)" opacity=".85"/>'
            f'<path d="M0 400V{hill}Q160 {hill - 40} 320 {hill}T640 {hill - 10}V400z" fill="hsl({hue2},40%,12%)"/></svg>')


def city_media(key, w=640, h=400):
    """Card picture for a city: its own photo, or a drawn card when it has none."""
    return card_img(CITY_PHOTOS[key], w, h) if key in CITY_PHOTOS else city_art(key)


SYMPTOMS = [
    ("smell", "Sewage smell", "A smell in the yard or basement can mean a cracked line.", "camera", "Camera inspection"),
    ("slow", "Many slow drains", "When several drains slow down at once, the main line is the usual suspect.", "cleaning", "Main line cleaning"),
    ("gurgle", "Gurgling toilet", "Bubbling when water runs often means air is trapped by a blockage.", "camera", "Camera inspection"),
    ("puddle", "Soggy yard patches", "A leaking line can leave wet or extra green strips above it.", "repair", "Line repair"),
    ("backup", "Sewage backing up", "Water coming up a floor drain or tub means the line is blocked. Stop using water.", "cleaning", "Call a pro today"),
    ("roots", "Big trees nearby", "Roots grow into small cracks and joints in older clay pipe.", "jetting", "Jetting, then lining"),
]

OPTIONS = [
    ("repair", "Spot repair", 2, "One damaged section of an otherwise sound pipe."),
    ("replacement", "Dig and replace", 3, "A collapsed pipe, or breaks along much of the line."),
    ("lining", "Pipe lining", 1, "Cracks, leaks and root entry in a pipe that still holds its shape."),
    ("bursting", "Pipe bursting", 1, "A full new pipe without opening the whole yard."),
    ("jetting", "Hydro jetting", 0, "Grease, scale and roots clogging the inside of the pipe."),
]
DIG_WORDS = ["No digging", "Little digging", "Some digging", "Lots of digging"]
