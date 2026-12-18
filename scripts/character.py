"""A cartoon of me at my desk, drawn from my photo: swept-up dark hair, rectangular glasses, a big
smile, a blue plaid shirt over a white tee. It waves, blinks and has a steaming coffee.

draw(t) returns the SVG for the scene; defs(t) the patterns it needs. The scene is laid out around
(930, 228) in the banner's 1200-wide coordinates. Every animation leaves the figure complete when it
doesn't play.
"""

SKIN = "#b9805a"
SKIN_SHADE = "#a06a47"
HAIR = "#1c1a1f"
FRAME = "#1c1a1f"
SHIRT = "#36578f"
SHIRT_DARK = "#24406e"
TEE = "#f4f4f2"


def defs(t):
    return (f'<pattern id="plaid" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<rect width="22" height="22" fill="{SHIRT}"/>'
            f'<rect x="0" y="8" width="22" height="6" fill="{SHIRT_DARK}" opacity="0.75"/>'
            f'<rect x="8" y="0" width="6" height="22" fill="{SHIRT_DARK}" opacity="0.75"/>'
            f'<rect x="0" y="10" width="22" height="1.6" fill="#ffffff" opacity="0.55"/>'
            f'<rect x="10" y="0" width="1.6" height="22" fill="#ffffff" opacity="0.55"/>'
            f'<rect x="0" y="19" width="22" height="1" fill="#ffffff" opacity="0.25"/>'
            f'<rect x="19" y="0" width="1" height="22" fill="#ffffff" opacity="0.25"/></pattern>')


def wave_arm():
    """Raised arm that waves from the shoulder: a few quick waves, then a rest, on a loop."""
    sx, sy = 1012, 276
    return (f'<g><animateTransform attributeName="transform" type="rotate" '
            f'values="0 {sx} {sy};-14 {sx} {sy};6 {sx} {sy};-14 {sx} {sy};6 {sx} {sy};0 {sx} {sy};0 {sx} {sy}" '
            f'keyTimes="0;0.08;0.16;0.24;0.32;0.4;1" dur="4s" begin="0.8s" repeatCount="indefinite"/>'
            # sleeve: upper arm and forearm
            f'<path d="M{sx},{sy} C1030,250 1046,226 1052,196" fill="none" stroke="url(#plaid)" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M{sx},{sy} C1030,250 1046,226 1052,196" fill="none" stroke="{SHIRT_DARK}" stroke-width="30" stroke-linecap="round" opacity="0.15"/>'
            # cuff and hand
            f'<rect x="1038" y="180" width="30" height="10" rx="4" fill="{SHIRT_DARK}" transform="rotate(14 1053 185)"/>'
            f'<g transform="rotate(12 1058 160)">'
            f'<rect x="1044" y="140" width="28" height="36" rx="13" fill="{SKIN}"/>'
            f'<rect x="1045" y="124" width="7" height="24" rx="3.5" fill="{SKIN}"/>'
            f'<rect x="1053" y="119" width="7" height="27" rx="3.5" fill="{SKIN}"/>'
            f'<rect x="1061" y="122" width="7" height="25" rx="3.5" fill="{SKIN}"/>'
            f'<rect x="1068" y="129" width="6" height="20" rx="3" fill="{SKIN}"/>'
            f'<rect x="1034" y="152" width="16" height="8" rx="4" fill="{SKIN}" transform="rotate(-35 1042 156)"/>'
            f'</g></g>')


def eye(cx, cy):
    """An eye that blinks every few seconds."""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="4.2" ry="5" fill="{HAIR}">'
            f'<animate attributeName="ry" values="5;5;0.6;5;5" keyTimes="0;0.9;0.93;0.96;1" dur="4.2s" repeatCount="indefinite"/></ellipse>'
            f'<circle cx="{cx + 1.4}" cy="{cy - 1.8}" r="1.3" fill="#ffffff"/>')


def head():
    cx, cy = 930, 170
    return (
        # ears
        f'<ellipse cx="{cx - 49}" cy="{cy + 6}" rx="9" ry="12" fill="{SKIN_SHADE}"/>'
        f'<ellipse cx="{cx + 49}" cy="{cy + 6}" rx="9" ry="12" fill="{SKIN_SHADE}"/>'
        # face
        f'<path d="M{cx - 48},{cy - 10} C{cx - 50},{cy + 34} {cx - 28},{cy + 60} {cx},{cy + 60} '
        f'C{cx + 28},{cy + 60} {cx + 50},{cy + 34} {cx + 48},{cy - 10} C{cx + 46},{cy - 44} {cx + 26},{cy - 58} {cx},{cy - 58} '
        f'C{cx - 26},{cy - 58} {cx - 46},{cy - 44} {cx - 48},{cy - 10} Z" fill="{SKIN}"/>'
        # hair: short sides, volume swept up and to the right
        f'<path d="M{cx - 50},{cy - 4} C{cx - 56},{cy - 40} {cx - 44},{cy - 66} {cx - 18},{cy - 76} '
        f'C{cx + 4},{cy - 86} {cx + 34},{cy - 82} {cx + 48},{cy - 62} C{cx + 56},{cy - 50} {cx + 54},{cy - 26} {cx + 50},{cy - 6} '
        f'C{cx + 46},{cy - 26} {cx + 40},{cy - 38} {cx + 26},{cy - 44} C{cx + 10},{cy - 40} {cx - 14},{cy - 42} {cx - 30},{cy - 34} '
        f'C{cx - 40},{cy - 28} {cx - 46},{cy - 18} {cx - 50},{cy - 4} Z" fill="{HAIR}"/>'
        f'<path d="M{cx - 20},{cy - 70} C{cx - 4},{cy - 92} {cx + 26},{cy - 94} {cx + 40},{cy - 74} C{cx + 24},{cy - 80} {cx + 2},{cy - 78} {cx - 20},{cy - 70} Z" fill="{HAIR}"/>'
        # eyebrows
        f'<path d="M{cx - 33},{cy - 18} Q{cx - 22},{cy - 25} {cx - 10},{cy - 19}" stroke="{HAIR}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        f'<path d="M{cx + 10},{cy - 19} Q{cx + 22},{cy - 25} {cx + 33},{cy - 18}" stroke="{HAIR}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        # eyes behind rectangular glasses
        + eye(cx - 21, cy + 2) + eye(cx + 21, cy + 2) +
        f'<rect x="{cx - 40}" y="{cy - 11}" width="34" height="25" rx="6" fill="#ffffff" fill-opacity="0.12" stroke="{FRAME}" stroke-width="3.6"/>'
        f'<rect x="{cx + 6}" y="{cy - 11}" width="34" height="25" rx="6" fill="#ffffff" fill-opacity="0.12" stroke="{FRAME}" stroke-width="3.6"/>'
        f'<path d="M{cx - 6},{cy - 3} Q{cx},{cy - 7} {cx + 6},{cy - 3}" stroke="{FRAME}" stroke-width="3" fill="none"/>'
        f'<path d="M{cx - 40},{cy - 4} L{cx - 48},{cy - 2}" stroke="{FRAME}" stroke-width="3"/>'
        f'<path d="M{cx + 40},{cy - 4} L{cx + 48},{cy - 2}" stroke="{FRAME}" stroke-width="3"/>'
        # nose and the big smile
        f'<path d="M{cx - 2},{cy + 14} Q{cx - 6},{cy + 24} {cx + 2},{cy + 25}" stroke="{SKIN_SHADE}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
        f'<path d="M{cx - 19},{cy + 34} Q{cx},{cy + 54} {cx + 19},{cy + 34} Z" fill="#7a2e2a"/>'
        f'<path d="M{cx - 16},{cy + 35} Q{cx},{cy + 42} {cx + 16},{cy + 35} L{cx + 17},{cy + 34} L{cx - 17},{cy + 34} Z" fill="#ffffff"/>'
        f'<ellipse cx="{cx - 31}" cy="{cy + 28}" rx="7" ry="4" fill="#e0866a" opacity="0.35"/>'
        f'<ellipse cx="{cx + 31}" cy="{cy + 28}" rx="7" ry="4" fill="#e0866a" opacity="0.35"/>')


def body():
    return (
        # neck
        f'<path d="M914,214 L914,246 Q930,256 946,246 L946,214 Z" fill="{SKIN_SHADE}"/>'
        # torso in plaid with the white tee showing at the open collar
        f'<path d="M832,330 C834,282 862,254 902,246 L958,246 C998,254 1026,282 1028,330 Z" fill="url(#plaid)"/>'
        f'<path d="M906,246 L930,292 L954,246 Z" fill="{TEE}"/>'
        f'<path d="M914,246 Q930,262 946,246" fill="none" stroke="#d9d9d4" stroke-width="3"/>'
        f'<path d="M900,246 L918,282 L906,290 L892,252 Z" fill="{SHIRT_DARK}"/>'
        f'<path d="M960,246 L942,282 L954,290 L968,252 Z" fill="{SHIRT_DARK}"/>'
        # the other arm, resting towards the keyboard
        f'<path d="M852,282 C840,304 842,326 866,344" fill="none" stroke="url(#plaid)" stroke-width="30" stroke-linecap="round"/>')


def desk(t):
    return (
        # laptop seen from behind, with stickers
        f'<rect x="856" y="290" width="148" height="92" rx="9" fill="{t["lid"]}" stroke="{t["lid_edge"]}" stroke-width="2"/>'
        f'<circle cx="930" cy="334" r="16" fill="{t["accent"]}"/>'
        f'<text x="930" y="339" font-family="Consolas, monospace" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">&lt;/&gt;</text>'
        f'<g transform="rotate(-10 884 312)"><rect x="868" y="302" width="34" height="18" rx="9" fill="#ffffff" stroke="{t["lid_edge"]}" stroke-width="1"/>'
        f'<circle cx="877" cy="311" r="3" fill="#4285f4"/><circle cx="884" cy="311" r="3" fill="#ea4335"/>'
        f'<circle cx="891" cy="311" r="3" fill="#fbbc04"/><circle cx="898" cy="311" r="3" fill="#34a853"/></g>'
        f'<g transform="rotate(8 980 360)"><rect x="962" y="350" width="36" height="18" rx="4" fill="#ffd33d"/>'
        f'<text x="980" y="363" font-family="Consolas, monospace" font-size="10" font-weight="700" fill="#1f2328" text-anchor="middle">AI</text></g>'
        # desk
        f'<rect x="760" y="380" width="340" height="14" rx="7" fill="{t["desk"]}"/>'
        # coffee with steam
        f'<rect x="1046" y="344" width="32" height="36" rx="6" fill="{t["mug"]}"/>'
        f'<path d="M1078,352 q14,0 14,12 q0,12 -14,12" fill="none" stroke="{t["mug"]}" stroke-width="5"/>'
        + "".join(
            f'<path d="M{1054 + k * 9},338 q-6,-9 0,-18 q6,-9 0,-18" fill="none" stroke="{t["steam"]}" stroke-width="3" stroke-linecap="round">'
            f'<animate attributeName="opacity" values="0;0.9;0" dur="2.6s" begin="{k * 0.8:.1f}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 6;0 -6" dur="2.6s" begin="{k * 0.8:.1f}s" repeatCount="indefinite"/></path>'
            for k in range(2)))


def bubble(t):
    """A hello bubble that pops in once and stays."""
    return (f'<g><animate attributeName="opacity" values="0;0;1" keyTimes="0;0.6;1" dur="1.4s" fill="freeze"/>'
            f'<rect x="770" y="84" width="104" height="46" rx="23" fill="{t["bubble"]}" stroke="{t["edge"]}" stroke-width="1.5"/>'
            f'<path d="M846,128 L864,146 L858,126 Z" fill="{t["bubble"]}"/>'
            f'<text x="822" y="114" font-family="-apple-system, Segoe UI, Arial, sans-serif" font-size="18" font-weight="700" '
            f'fill="{t["ink"]}" text-anchor="middle">hi there!</text></g>')


def draw(t):
    return (f'<circle cx="930" cy="230" r="176" fill="{t["blob"]}"/>'
            + bubble(t) + body() + head() + wave_arm() + desk(t))
