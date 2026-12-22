"""Build the Perlica bicycle-benchmark illustration as a self-contained SVG."""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).with_name("perlica_bicycle.svg")

# ---------------------------------------------------------------- helpers

def capsule(p0, p1, r0, r1, extra=""):
    """A tapered capsule between two joints, used for limbs."""
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    a = (x0 + nx * r0, y0 + ny * r0)
    b = (x1 + nx * r1, y1 + ny * r1)
    c = (x1 - nx * r1, y1 - ny * r1)
    d = (x0 - nx * r0, y0 - ny * r0)
    return (
        f"M {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f} "
        f"A {r1} {r1} 0 0 1 {c[0]:.1f} {c[1]:.1f} "
        f"L {d[0]:.1f} {d[1]:.1f} A {r0} {r0} 0 0 1 {a[0]:.1f} {a[1]:.1f} Z"
    )


def wheel(cx, cy, r=150, phase=0.0, spin_id=None):
    spokes = []
    for i in range(24):
        ang = math.radians(i * 15 + phase)
        x1 = cx + 18 * math.cos(ang)
        y1 = cy + 18 * math.sin(ang)
        x2 = cx + 128 * math.cos(ang)
        y2 = cy + 128 * math.sin(ang)
        spokes.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#d9d6cb" stroke-width="{2.0 if i % 3 else 2.6}" opacity="{0.82 if i % 2 else 0.58}"/>'
        )
    rotor = [f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#aaaca5" stroke-width="5" opacity="0.8"/>']
    for i in range(6):
        ang = math.radians(i * 60 + 20)
        rx = cx + 31 * math.cos(ang)
        ry = cy + 31 * math.sin(ang)
        rotor.append(
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="4" fill="none" stroke="#8e918c" stroke-width="2" opacity="0.65"/>'
        )
    spin_open = f'<g id="{spin_id}" class="wheel-spin">' if spin_id else "<g>"
    return f"""
    <g>
      <!-- tyre -->
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1f2227" stroke-width="17"/>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3b3e43" stroke-width="13" stroke-dasharray="3 8" opacity="0.55"/>
      <circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" stroke="#0f1114" stroke-width="3" opacity="0.65"/>
      <!-- deep rim -->
      <circle cx="{cx}" cy="{cy}" r="135" fill="none" stroke="#2c3036" stroke-width="15"/>
      <circle cx="{cx}" cy="{cy}" r="142" fill="none" stroke="#f1eee4" stroke-width="2.2" opacity="0.8"/>
      <circle cx="{cx}" cy="{cy}" r="136" fill="none" stroke="#efd11d" stroke-width="3.2" stroke-dasharray="16 30 5 24" opacity="0.95"/>
      <circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="#63666a" stroke-width="2.2" opacity="0.7"/>
      {spin_open}
        {''.join(spokes)}
        {''.join(rotor)}
      </g>
      <circle cx="{cx}" cy="{cy}" r="19" fill="#25282d" stroke="#7b7e7d" stroke-width="3"/>
      <circle cx="{cx}" cy="{cy}" r="8" fill="#e5e2d6"/>
      <circle cx="{cx}" cy="{cy}" r="3" fill="#33363a"/>
      <path d="M {cx+98} {cy-96} l 8 -8" stroke="#f0d11d" stroke-width="4" stroke-linecap="round" opacity="0.85"/>
    </g>
    """


# ---------------------------------------------------------------- document

parts: list[str] = []
parts.append(r'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900" viewBox="0 0 1200 900" role="img" aria-labelledby="title desc">
  <title id="title">佩丽卡骑自行车</title>
  <desc id="desc">A stylized illustration of Perlica from Arknights: Endfield riding a futuristic road bicycle.</desc>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#edf5f1"/>
      <stop offset="0.52" stop-color="#f5f5ee"/>
      <stop offset="1" stop-color="#e6ebe4"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#e8ede7"/>
      <stop offset="0.45" stop-color="#dfe5de"/>
      <stop offset="1" stop-color="#d2dad3"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#ffe978" stop-opacity="0.95"/>
      <stop offset="0.62" stop-color="#ffe36a" stop-opacity="0.58"/>
      <stop offset="1" stop-color="#f6e07a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hairFade" x1="0.18" y1="0.02" x2="0.82" y2="0.98">
      <stop offset="0" stop-color="#faf4e8"/>
      <stop offset="0.34" stop-color="#eee3d0"/>
      <stop offset="0.68" stop-color="#c3b29a"/>
      <stop offset="0.88" stop-color="#8b7869"/>
      <stop offset="1" stop-color="#5f534f"/>
    </linearGradient>
    <linearGradient id="hairBack" x1="0.30" y1="0.05" x2="0.65" y2="0.95">
      <stop offset="0" stop-color="#f5eee1"/>
      <stop offset="0.40" stop-color="#e3d5bf"/>
      <stop offset="0.70" stop-color="#b09e88"/>
      <stop offset="0.90" stop-color="#79685d"/>
      <stop offset="1" stop-color="#514744"/>
    </linearGradient>
    <linearGradient id="hairLight" x1="0.5" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="#fbf6eb"/>
      <stop offset="0.55" stop-color="#f0e6d4"/>
      <stop offset="1" stop-color="#cdbb9f"/>
    </linearGradient>
    <linearGradient id="hairSide" x1="0.35" y1="0" x2="0.65" y2="1">
      <stop offset="0" stop-color="#f7f0e2"/>
      <stop offset="0.58" stop-color="#e4d4bb"/>
      <stop offset="0.86" stop-color="#a38f78"/>
      <stop offset="1" stop-color="#6f5e54"/>
    </linearGradient>
    <linearGradient id="earFur" x1="0.68" y1="0.95" x2="0.20" y2="0.06">
      <stop offset="0" stop-color="#f2e8d7"/>
      <stop offset="0.50" stop-color="#d9c9b2"/>
      <stop offset="0.82" stop-color="#8c7b6e"/>
      <stop offset="1" stop-color="#4d4440"/>
    </linearGradient>
    <linearGradient id="earFurRight" x1="0.20" y1="0.90" x2="0.82" y2="0.08">
      <stop offset="0" stop-color="#efe4d1"/>
      <stop offset="0.50" stop-color="#d5c2a9"/>
      <stop offset="0.83" stop-color="#89776b"/>
      <stop offset="1" stop-color="#514641"/>
    </linearGradient>
    <linearGradient id="earInner" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stop-color="#b59e86"/>
      <stop offset="0.6" stop-color="#7e6a5e"/>
      <stop offset="1" stop-color="#4e423d"/>
    </linearGradient>
    <linearGradient id="skin" x1="0.2" y1="0" x2="0.75" y2="1">
      <stop offset="0" stop-color="#fbeada"/>
      <stop offset="0.64" stop-color="#f4d9c4"/>
      <stop offset="1" stop-color="#e2bea8"/>
    </linearGradient>
    <linearGradient id="skinShade" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#efceb8"/>
      <stop offset="1" stop-color="#d5a68e"/>
    </linearGradient>
    <linearGradient id="dress" x1="0.15" y1="0" x2="0.85" y2="1">
      <stop offset="0" stop-color="#fffef9"/>
      <stop offset="0.5" stop-color="#f5f5ef"/>
      <stop offset="0.82" stop-color="#dbe1e2"/>
      <stop offset="1" stop-color="#bcc6ca"/>
    </linearGradient>
    <linearGradient id="dressSkirt" x1="0.08" y1="0" x2="0.82" y2="1">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.52" stop-color="#f0f2ee"/>
      <stop offset="0.82" stop-color="#d2dade"/>
      <stop offset="1" stop-color="#aab6bd"/>
    </linearGradient>
    <linearGradient id="jacket" x1="0.1" y1="0" x2="0.85" y2="1">
      <stop offset="0" stop-color="#fffefa"/>
      <stop offset="0.52" stop-color="#eef0ec"/>
      <stop offset="0.84" stop-color="#d4dadd"/>
      <stop offset="1" stop-color="#b2bbc0"/>
    </linearGradient>
    <linearGradient id="tights" x1="0.2" y1="0" x2="0.8" y2="1">
      <stop offset="0" stop-color="#3b3c49"/>
      <stop offset="0.45" stop-color="#242530"/>
      <stop offset="1" stop-color="#12131a"/>
    </linearGradient>
    <linearGradient id="tightsFar" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#282a35"/>
      <stop offset="1" stop-color="#101118"/>
    </linearGradient>
    <linearGradient id="glove" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#3c3a48"/>
      <stop offset="0.55" stop-color="#292732"/>
      <stop offset="1" stop-color="#18171f"/>
    </linearGradient>
    <linearGradient id="metal" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f4f2e8"/>
      <stop offset="0.45" stop-color="#c8c9c1"/>
      <stop offset="1" stop-color="#777c77"/>
    </linearGradient>
    <linearGradient id="eyeBlue" x1="0.2" y1="0" x2="0.7" y2="1">
      <stop offset="0" stop-color="#1c4f70"/>
      <stop offset="0.45" stop-color="#2d86ad"/>
      <stop offset="0.78" stop-color="#72d8ed"/>
      <stop offset="1" stop-color="#c2f3f6"/>
    </linearGradient>
    <linearGradient id="bikeWhite" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fffdf4"/>
      <stop offset="0.55" stop-color="#eeeee7"/>
      <stop offset="1" stop-color="#c2c9c8"/>
    </linearGradient>
    <linearGradient id="bikeDark" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#4a4d54"/>
      <stop offset="1" stop-color="#17191e"/>
    </linearGradient>
    <linearGradient id="ribbonRed" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ee6770"/>
      <stop offset="1" stop-color="#b42738"/>
    </linearGradient>
    <linearGradient id="ribbonBlue" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#74aed0"/>
      <stop offset="1" stop-color="#315f8f"/>
    </linearGradient>
    <linearGradient id="vignette" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.26"/>
      <stop offset="0.55" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="1" stop-color="#485a52" stop-opacity="0.10"/>
    </linearGradient>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="blur6" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="6"/>
    </filter>
    <filter id="blur3" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3"/>
    </filter>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#403f36" flood-opacity="0.20"/>
    </filter>
    <filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="9" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="nearEyeClip">
      <path d="M 735 245 C 742 235 762 232 778 244 C 775 254 762 260 747 258 C 741 257 737 252 735 245 Z"/>
    </clipPath>
    <clipPath id="farEyeClip">
      <path d="M 786 243 C 791 234 803 234 808 243 C 807 250 799 254 792 253 C 788 251 786 247 786 243 Z"/>
    </clipPath>
    <clipPath id="frameClip">
      <rect width="1200" height="900"/>
    </clipPath>
    <pattern id="hatch" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="13" stroke="#7f8d87" stroke-width="1" opacity="0.25"/>
    </pattern>
    <pattern id="gridDots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#7e8d86" opacity="0.20"/>
    </pattern>
  </defs>

  <g clip-path="url(#frameClip)">
    <!-- ================================================= background -->
    <rect width="1200" height="900" fill="url(#sky)"/>
    <rect width="1200" height="900" fill="url(#gridDots)" opacity="0.45"/>

    <!-- topographic contour lines -->
    <g fill="none" stroke="#cddcd5" stroke-width="1.4" opacity="0.72">
      <path d="M -40 120 C 150 80 250 165 430 145 C 590 127 710 62 905 88 C 1050 107 1160 77 1250 45"/>
      <path d="M -30 185 C 130 155 250 222 405 207 C 565 192 678 128 838 148 C 980 165 1110 143 1240 112"/>
      <path d="M -20 252 C 154 225 231 282 380 272 C 522 262 660 205 795 221 C 929 237 1050 221 1230 188"/>
      <path d="M -40 334 C 145 308 256 353 410 344 C 563 335 685 283 825 295 C 1000 310 1128 292 1240 261"/>
      <path d="M -30 412 C 120 390 248 430 386 422 C 536 414 665 372 795 379 C 931 386 1058 383 1245 348"/>
      <path d="M -20 506 C 150 480 277 517 418 511 C 574 505 706 459 836 471 C 986 485 1102 463 1250 437"/>
    </g>

    <!-- big sun disc / halo -->
    <circle cx="795" cy="266" r="350" fill="url(#sunGlow)" opacity="0.7"/>
    <circle cx="795" cy="266" r="242" fill="#f9e787" opacity="0.36"/>
    <circle cx="795" cy="266" r="242" fill="none" stroke="#edd781" stroke-width="1.5" opacity="0.72"/>
    <g fill="none" stroke="#e8d17c" opacity="0.65">
      <circle cx="795" cy="266" r="262" stroke-width="1.5" stroke-dasharray="2 14"/>
      <circle cx="795" cy="266" r="313" stroke-width="1.2" stroke-dasharray="44 19 8 19"/>
    </g>
    <g stroke="#e2ca70" stroke-width="2" opacity="0.55">
      <line x1="795" y1="4" x2="795" y2="31"/>
      <line x1="1037" y1="266" x2="1062" y2="266"/>
      <line x1="553" y1="266" x2="578" y2="266"/>
    </g>

    <!-- distant mountain ranges -->
    <path d="M 0 735 L 88 674 L 135 699 L 202 644 L 258 685 L 323 661 L 392 712 L 470 687 L 540 720 L 610 690 L 690 730 L 776 690 L 850 720 L 943 679 L 1018 716 L 1085 676 L 1150 712 L 1200 695 L 1200 900 L 0 900 Z" fill="#d9e3dc"/>
    <path d="M 0 757 L 128 720 L 188 738 L 267 702 L 354 741 L 437 718 L 524 750 L 597 726 L 668 752 L 749 724 L 830 750 L 912 724 L 987 750 L 1060 722 L 1140 755 L 1200 737 L 1200 900 L 0 900 Z" fill="#ccd9d1" opacity="0.88"/>
    <g fill="none" stroke="#b2c5bc" stroke-width="1.2" opacity="0.7">
      <path d="M 45 767 L 133 739 L 215 759 L 286 732 L 352 751 L 423 739"/>
      <path d="M 732 761 L 815 738 L 889 758 L 965 734 L 1043 756 L 1121 740"/>
    </g>

    <!-- Endfield-ish distant structures -->
    <g opacity="0.93">
      <path d="M 1030 737 L 1046 517 L 1082 473 L 1104 511 L 1113 737 Z" fill="#eef1ea" stroke="#c4d0c8" stroke-width="2"/>
      <path d="M 1054 575 L 1094 575 L 1096 600 L 1053 600 Z" fill="#f2d51f"/>
      <path d="M 1054 641 L 1101 641 L 1102 656 L 1053 656 Z" fill="#ced8d0"/>
      <path d="M 1060 512 L 1082 473 L 1082 414" fill="none" stroke="#aabbb1" stroke-width="3"/>
      <circle cx="1082" cy="411" r="5" fill="#efd31e"/>
      <path d="M 1130 738 L 1141 591 L 1163 558 L 1181 596 L 1194 738 Z" fill="#e8ede7" stroke="#c4d0c8" stroke-width="2"/>
      <path d="M 1148 619 L 1178 619 L 1180 637 L 1147 637 Z" fill="#f0d21e"/>
      <path d="M 985 737 L 991 612 L 1010 589 L 1023 618 L 1027 737 Z" fill="#edf0e9" stroke="#c7d2ca" stroke-width="1.6" opacity="0.85"/>
      <path d="M 1002 652 L 1023 652 L 1025 669 L 1002 669 Z" fill="#f1d41e"/>
      <!-- antenna lines -->
      <g stroke="#b9c8bf" stroke-width="1.6">
        <line x1="1036" y1="515" x2="1050" y2="465"/>
        <line x1="1143" y1="565" x2="1150" y2="511"/>
        <line x1="1044" y1="456" x2="1057" y2="456"/>
        <line x1="1144" y1="502" x2="1157" y2="502"/>
      </g>
    </g>

    <!-- horizon + ground -->
    <rect x="0" y="737" width="1200" height="163" fill="url(#ground)"/>
    <path d="M 0 738 C 180 731 330 744 505 739 C 690 734 855 744 1030 737 C 1115 734 1170 736 1200 734 L 1200 900 L 0 900 Z" fill="#e7ece5"/>
    <path d="M 0 738 C 180 731 330 744 505 739 C 690 734 855 744 1030 737 C 1115 734 1170 736 1200 734" fill="none" stroke="#9eb0a6" stroke-width="1.5" opacity="0.8"/>
    <rect x="0" y="786" width="1200" height="114" fill="#dfe6de" opacity="0.55"/>
    <line x1="0" y1="786" x2="1200" y2="786" stroke="#c4d0c7" stroke-width="1.5"/>
    <line x1="0" y1="867" x2="1200" y2="867" stroke="#c8d2cb" stroke-width="2" stroke-dasharray="64 32" opacity="0.7"/>

    <!-- wind / speed lines -->
    <g fill="none" stroke-linecap="round">
      <path d="M 32 444 L 270 444" stroke="#f5f6f0" stroke-width="2" opacity="0.85"/>
      <path d="M 58 468 L 214 468" stroke="#ffffff" stroke-width="1.5" opacity="0.7"/>
      <path d="M 0 611 L 185 611" stroke="#ffffff" stroke-width="2.2" opacity="0.6"/>
      <path d="M 113 662 L 262 662" stroke="#f6f6ef" stroke-width="1.5" opacity="0.62"/>
      <path d="M 26 717 L 213 717" stroke="#ffffff" stroke-width="1.8" opacity="0.55"/>
      <path d="M 1012 556 L 1174 556" stroke="#f8f8f2" stroke-width="1.7" opacity="0.62"/>
      <path d="M 1075 612 L 1190 612" stroke="#fffef7" stroke-width="1.3" opacity="0.58"/>
      <path d="M 72 760 L 148 760" stroke="#ffffff" stroke-width="1.6" opacity="0.7"/>
    </g>

    <!-- ground shadow of bike and rider -->
    <ellipse cx="567" cy="824" rx="363" ry="17" fill="#4f6259" opacity="0.17" filter="url(#soft)"/>
    <ellipse cx="578" cy="822" rx="240" ry="8" fill="#3e4f48" opacity="0.22" filter="url(#blur6)"/>

    <!-- title block -->
    <g font-family="Bahnschrift, 'DIN Alternate', 'Segoe UI', Arial, sans-serif">
      <rect x="62" y="60" width="7" height="154" fill="#f0cf1e"/>
      <text x="90" y="77" font-size="15" letter-spacing="4.2" fill="#66756d" font-weight="600">ARKNIGHTS: ENDFIELD</text>
      <text x="86" y="139" font-size="66" letter-spacing="1.2" fill="#1f2429" font-weight="700">PERLICA</text>
      <text x="91" y="171" font-family="'Microsoft YaHei', 'PingFang SC', 'Noto Sans SC', sans-serif" font-size="23" letter-spacing="5" fill="#4c5a53">佩丽卡</text>
      <text x="92" y="198" font-size="11.5" letter-spacing="2.9" fill="#7a8881">OPERATOR FILE 001  /  BICYCLE TEST</text>
      <path d="M 91 214 L 371 214" stroke="#b9c6be" stroke-width="1.1"/>
      <g transform="translate(88 240)">
        <path d="M 0 22 L 16 0 L 31 22 L 22 22 L 16 12 L 9 22 Z" fill="#23282d"/>
        <path d="M 29 22 L 40 7 L 50 22 L 43 22 L 40 16 L 35 22 Z" fill="#f0cf1e"/>
      </g>
      <text x="151" y="257" font-size="10" letter-spacing="2.3" fill="#8a958e">TALOS-II  ·  PROTOCOL RECOVERY</text>
    </g>

    <g font-family="Bahnschrift, 'DIN Alternate', 'Segoe UI', Arial, sans-serif">
      <text x="1138" y="76" text-anchor="end" font-size="10.5" letter-spacing="2.2" fill="#7a8881">TALOS-II  //  SECTOR 04</text>
      <text x="1138" y="95" text-anchor="end" font-size="9" letter-spacing="1.8" fill="#9aa59f">WEATHER: CLEAR / WIND +12</text>
      <g transform="translate(1108 120)" stroke="#78877f" fill="none" stroke-width="1.2">
        <path d="M 0 0 L 20 0 L 20 20"/>
        <circle cx="8" cy="8" r="3" fill="#f0cf1e" stroke="none"/>
      </g>
    </g>

    <g font-family="Bahnschrift, 'DIN Alternate', 'Segoe UI', Arial, sans-serif">
      <text x="63" y="849" font-size="9.5" letter-spacing="2.2" fill="#87948d">ENDFIELD INDUSTRIES  /  PROTOCOL RECOVERY DIVISION</text>
      <text x="1138" y="849" text-anchor="end" font-size="9.5" letter-spacing="2.2" fill="#87948d">PELICAN BENCHMARK — OPERATOR EDITION</text>
    </g>
  </g>
''')

# =============================================================== character and bike
# (Everything below is painted within the clipped area.)
parts.append('<g id="scene">')

# ---------------------------------------------------------------- far arm
parts.append(f'''
  <g id="far-arm">
    <path d="{capsule((633, 336), (697, 398), 17, 14)}" fill="url(#skinShade)" stroke="#5e4a44" stroke-width="2.4"/>
    <path d="M 688 375 C 703 368 720 379 729 396 L 760 412 C 771 418 778 428 773 437 C 764 447 745 443 730 431 L 700 409 C 688 397 682 384 688 375 Z" fill="#d9ddda" stroke="#4a4b52" stroke-width="2.4"/>
    <path d="M 695 389 C 713 390 727 403 736 417" fill="none" stroke="#b0b9bb" stroke-width="1.7" opacity="0.8"/>
    <path d="M 744 414 C 758 416 770 424 775 434" fill="none" stroke="#292832" stroke-width="6" stroke-linecap="round" opacity="0.75"/>
    <path d="M 762 421 C 775 423 785 429 791 437 C 794 445 787 451 778 449 L 765 444 C 757 439 755 430 762 421 Z" fill="#1f1e27" stroke="#111119" stroke-width="2.2"/>
    <path d="M 783 434 l 7 6" stroke="#efd01c" stroke-width="4" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- rear wheel + front wheel (behind legs)
parts.append('  <g id="wheels">')
parts.append(wheel(292, 670, spin_id="rear-wheel"))
parts.append(wheel(842, 670, phase=8, spin_id="front-wheel"))
parts.append('</g>')

# ---------------------------------------------------------------- far leg (before frame)
parts.append(f'''
  <g id="far-leg">
    <path d="{capsule((493, 469), (559, 594), 24, 17)}" fill="url(#tightsFar)" stroke="#0e0f16" stroke-width="2.2"/>
    <path d="{capsule((559, 594), (481, 697), 17, 10)}" fill="url(#tightsFar)" stroke="#0e0f16" stroke-width="2.2"/>
    <circle cx="559" cy="594" r="23" fill="url(#tightsFar)"/>
    <path d="M 543 581 C 548 571 560 571 568 579 C 575 586 572 599 561 604 C 551 607 541 600 543 581 Z" fill="#3b3d4d" opacity="0.22"/>
    <path d="M 510 592 L 488 650" stroke="#4d5063" stroke-width="3" stroke-linecap="round" opacity="0.22"/>
    <!-- far crank + pedal -->
    <line x1="530" y1="688" x2="458" y2="728" stroke="#1c1e23" stroke-width="11" stroke-linecap="round"/>
    <line x1="530" y1="688" x2="458" y2="728" stroke="#5c5f63" stroke-width="3" stroke-linecap="round"/>
    <g transform="rotate(22 455 730)">
      <rect x="433" y="724" width="44" height="11" rx="4" fill="#23262b" stroke="#111318" stroke-width="2"/>
      <rect x="437" y="726" width="24" height="3" rx="1.5" fill="#e6c91c"/>
    </g>
    <!-- far boot -->
    <path d="M 467 685 C 478 687 488 694 494 703 L 513 712 C 522 717 520 727 509 729 L 483 729 C 472 724 463 712 460 699 C 458 691 461 686 467 685 Z" fill="#16171d" stroke="#090a0f" stroke-width="2.4"/>
    <path d="M 491 714 C 500 712 510 717 513 723 L 487 726 C 483 722 485 716 491 714 Z" fill="#d9d9d1"/>
    <path d="M 472 699 L 489 713" stroke="#292b34" stroke-width="5" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- bicycle
parts.append('''
  <g id="bicycle">
    <!-- chain -->
    <path d="M 530 652 L 292 650" fill="none" stroke="#3b3e40" stroke-width="4.2" stroke-dasharray="5 3" opacity="0.9"/>
    <path d="M 530 724 L 292 691" fill="none" stroke="#3b3e40" stroke-width="4.2" stroke-dasharray="5 3" opacity="0.82"/>
    <!-- frame underlay (black) -->
    <g fill="none" stroke="#1d2024" stroke-linecap="round" stroke-linejoin="round">
      <path d="M 500 482 L 741 455" stroke-width="19"/>
      <path d="M 754 514 L 532 687" stroke-width="20"/>
      <path d="M 530 688 L 500 482" stroke-width="18"/>
      <path d="M 292 670 L 530 688" stroke-width="13"/>
      <path d="M 292 670 L 500 482" stroke-width="12"/>
      <path d="M 760 524 C 778 566 802 611 825 647 C 830 656 837 664 842 670" stroke-width="14"/>
      <path d="M 741 454 L 760 524" stroke-width="21"/>
    </g>
    <!-- white tubes -->
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M 500 482 L 741 455" stroke="#f4f2e8" stroke-width="13"/>
      <path d="M 754 514 L 532 687" stroke="#f6f4ea" stroke-width="14"/>
      <path d="M 530 688 L 500 482" stroke="#eeeee7" stroke-width="12"/>
      <path d="M 760 524 C 778 566 802 611 825 647 C 830 656 837 664 842 670" stroke="#f0f0e9" stroke-width="8"/>
      <path d="M 500 482 L 741 455" stroke="#ffffff" stroke-width="5" opacity="0.65"/>
      <path d="M 538 680 L 718 548" stroke="#ffffff" stroke-width="3" opacity="0.55"/>
    </g>
    <!-- dark rear triangle -->
    <g fill="none" stroke="#2d3036" stroke-linecap="round">
      <path d="M 292 670 L 530 688" stroke-width="9"/>
      <path d="M 292 670 L 500 482" stroke-width="8"/>
    </g>
    <path d="M 292 670 L 530 688" fill="none" stroke="#e7c91e" stroke-width="2.4" stroke-dasharray="28 15" opacity="0.85"/>
    <path d="M 292 670 L 500 482" fill="none" stroke="#f4f2e8" stroke-width="2" opacity="0.7"/>
    <!-- head tube / fork crown -->
    <path d="M 741 454 L 760 524" fill="none" stroke="#24272c" stroke-width="15" stroke-linecap="round"/>
    <path d="M 738 464 L 757 533" fill="none" stroke="#f0cf1e" stroke-width="4" opacity="0.95"/>
    <path d="M 755 522 C 771 567 798 612 820 647" fill="none" stroke="#23252a" stroke-width="3.8" opacity="0.8"/>
    <path d="M 821 645 L 835 663" fill="none" stroke="#f0cf1e" stroke-width="7" stroke-linecap="round"/>
    <!-- down tube yellow accent -->
    <path d="M 546 694 L 756 531" fill="none" stroke="#f0cf1e" stroke-width="4.2" stroke-linecap="round" opacity="0.9"/>
    <path d="M 563 683 L 742 546" fill="none" stroke="#2b2e33" stroke-width="3.6" stroke-linecap="round" opacity="0.75"/>
    <!-- frame logo -->
    <g transform="translate(651 595) rotate(38)">
      <rect x="-23" y="-18" width="46" height="36" rx="5" fill="#24272c" stroke="#111318" stroke-width="2"/>
      <path d="M -11 12 L -1 -10 L 9 12 L 3 12 L -1 2 L -5 12 Z" fill="#f0cf1e"/>
      <path d="M 4 10 L 12 2 L 19 10" fill="none" stroke="#f5f2e8" stroke-width="2"/>
    </g>
    <!-- seatpost, saddle -->
    <path d="M 500 482 L 491 461" fill="none" stroke="#25282d" stroke-width="11" stroke-linecap="round"/>
    <path d="M 491 461 L 491 455" fill="none" stroke="#64676a" stroke-width="5"/>
    <path d="M 438 458 C 450 443 478 440 502 447 L 540 456 C 549 458 549 469 535 470 L 465 474 C 449 474 434 469 438 458 Z" fill="url(#bikeDark)" stroke="#101216" stroke-width="2.4"/>
    <path d="M 450 456 C 468 448 493 448 519 456" fill="none" stroke="#6d7072" stroke-width="2.2" opacity="0.58"/>
    <path d="M 471 471 C 477 482 487 482 493 471" fill="none" stroke="#1a1c21" stroke-width="4"/>
    <!-- stem and bars -->
    <path d="M 741 454 L 776 433" fill="none" stroke="#22252a" stroke-width="10" stroke-linecap="round"/>
    <path d="M 761 441 L 781 433" fill="none" stroke="#73777a" stroke-width="3" opacity="0.7"/>
    <path d="M 775 433 C 798 425 821 430 828 446 C 834 462 824 475 806 475 L 795 474" fill="none" stroke="#1d2025" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M 779 431 C 801 425 819 430 826 445" fill="none" stroke="#5b5e61" stroke-width="2" opacity="0.7"/>
    <!-- brake lever -->
    <path d="M 801 432 C 812 437 818 448 814 461" fill="none" stroke="#c9c9c1" stroke-width="3.5" stroke-linecap="round"/>
    <circle cx="800" cy="431" r="4" fill="#8f9290"/>
    <!-- chainring, cassette, crank -->
    <circle cx="292" cy="670" r="26" fill="#202328" stroke="#686b6e" stroke-width="2"/>
    <circle cx="292" cy="670" r="18" fill="#2c2f34" stroke="#8a8d8b" stroke-width="1.5"/>
    <circle cx="292" cy="670" r="10" fill="#4c4f53"/>
    <circle cx="530" cy="688" r="35" fill="#1f2227" stroke="#0e1014" stroke-width="3"/>
    <circle cx="530" cy="688" r="32" fill="none" stroke="#efd01e" stroke-width="3.6" stroke-dasharray="4 5"/>
    <g fill="none" stroke="#666a6e" stroke-width="5" stroke-linecap="round">
      <path d="M 530 688 L 530 659"/><path d="M 530 688 L 557 676"/><path d="M 530 688 L 545 713"/>
      <path d="M 530 688 L 513 713"/><path d="M 530 688 L 501 676"/>
    </g>
    <circle cx="530" cy="688" r="10" fill="#44474b" stroke="#111318" stroke-width="2"/>
    <circle cx="530" cy="688" r="4" fill="#d0d0c8"/>
    <line x1="530" y1="688" x2="597" y2="650" stroke="#17191e" stroke-width="11" stroke-linecap="round"/>
    <line x1="530" y1="688" x2="597" y2="650" stroke="#6e7174" stroke-width="3" stroke-linecap="round"/>
    <!-- front reflector / fork detail -->
    <path d="M 764 545 L 777 568" stroke="#f3f2e9" stroke-width="3" stroke-linecap="round" opacity="0.78"/>
    <path d="M 315 638 L 364 626" stroke="#f1efe5" stroke-width="2" opacity="0.7"/>
    <path d="M 800 624 L 830 632" stroke="#f1efe5" stroke-width="2" opacity="0.7"/>
    <!-- rear light -->
    <circle cx="466" cy="472" r="4" fill="#ef5a58"/>
    <circle cx="466" cy="472" r="9" fill="#ef5a58" opacity="0.2" filter="url(#blur3)"/>
    <!-- near pedal (under the near shoe) -->
    <g transform="rotate(-32 600 650)">
      <rect x="577" y="645" width="48" height="12" rx="4" fill="#23262b" stroke="#101317" stroke-width="2"/>
      <rect x="581" y="648" width="27" height="3" rx="1.5" fill="#ecd01d"/>
    </g>
  </g>
''')

# ---------------------------------------------------------------- near leg
parts.append(f'''
  <g id="near-leg">
    <!-- thigh -->
    <path d="{capsule((520, 478), (660, 512), 27, 19)}" fill="url(#tights)" stroke="#0d0e15" stroke-width="2.6"/>
    <path d="{capsule((660, 512), (589, 624), 19, 11)}" fill="url(#tights)" stroke="#0d0e15" stroke-width="2.6"/>
    <!-- thigh sheen -->
    <path d="M 538 464 C 576 472 609 482 637 493" fill="none" stroke="#53566c" stroke-width="6" stroke-linecap="round" opacity="0.28"/>
    <path d="M 552 465 C 583 472 613 480 640 490" fill="none" stroke="#a8a9b5" stroke-width="1.6" stroke-linecap="round" opacity="0.28"/>
    <!-- shin sheen -->
    <path d="M 650 526 C 635 551 616 580 599 608" fill="none" stroke="#45495e" stroke-width="5" stroke-linecap="round" opacity="0.36"/>
    <path d="M 652 533 C 638 558 620 585 603 613" fill="none" stroke="#9c9eae" stroke-width="1.5" stroke-linecap="round" opacity="0.24"/>
    <!-- boot -->
    <path d="M 573 604 C 588 602 604 610 611 623 L 627 636 C 639 642 636 655 623 658 L 595 658 C 583 651 573 637 569 621 C 567 612 567 606 573 604 Z" fill="#17181f" stroke="#090a0f" stroke-width="2.6"/>
    <path d="M 603 608 C 612 612 619 619 622 626 L 633 636 C 640 640 637 648 630 651" fill="none" stroke="#343643" stroke-width="4" opacity="0.65"/>
    <path d="M 612 640 C 622 638 632 644 630 651 L 601 656 C 597 648 603 641 612 640 Z" fill="#e7e7df" stroke="#a9afad" stroke-width="1.2"/>
    <path d="M 591 652 C 604 657 618 657 630 652 L 630 659 L 593 662 Z" fill="#f2f1e8" stroke="#b7bcb8" stroke-width="1.2"/>
    <path d="M 585 629 L 608 645" stroke="#e8ca1e" stroke-width="5" stroke-linecap="round"/>
    <path d="M 580 612 L 607 625" stroke="#343540" stroke-width="7" stroke-linecap="round" opacity="0.8"/>
    <path d="M 585 617 L 594 622" stroke="#d9d9d0" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="621" cy="634" r="3.2" fill="#9a9d99"/>
  </g>
''')

# ---------------------------------------------------------------- back hair
parts.append('''
  <g id="back-hair">
    <path d="M 705 161 C 667 170 645 200 639 235 C 633 270 624 302 607 327 C 578 364 537 376 497 360 C 514 388 541 400 568 398 C 546 412 520 412 500 402 C 515 431 548 443 579 430 C 608 418 630 392 641 364 C 656 391 677 400 692 388 C 698 359 699 330 701 307 L 719 280 Z" fill="url(#hairBack)" stroke="#77685c" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M 663 208 C 649 255 641 301 618 340 C 595 379 558 404 515 411 C 542 430 578 428 610 405 C 639 384 658 344 670 306 C 679 278 682 237 684 209 Z" fill="url(#hairBack)" stroke="#6f6057" stroke-width="2.2" opacity="0.96"/>
    <path d="M 648 265 C 630 308 612 354 576 385 C 548 408 516 415 483 408 C 501 427 533 434 563 425 C 599 414 622 380 638 345 C 646 327 652 300 660 273 Z" fill="url(#hairBack)" stroke="#6b5d55" stroke-width="2.0"/>
    <!-- shadowed underside -->
    <path d="M 632 290 C 609 340 580 378 536 401 C 566 397 592 380 610 359 C 621 347 628 333 632 318 Z" fill="#594e49" opacity="0.38"/>
    <path d="M 523 413 C 552 425 579 419 603 401 C 581 411 552 415 529 407 Z" fill="#5b5049" opacity="0.45"/>
    <path d="M 499 404 C 526 425 555 433 582 424 C 552 431 527 424 505 410 Z" fill="#564c46" opacity="0.35"/>
    <!-- weightless flyaway strands -->
    <g fill="none" stroke-linecap="round">
      <path d="M 655 232 C 641 277 629 320 602 351" stroke="#5f524a" stroke-width="4.2" opacity="0.85"/>
      <path d="M 647 280 C 629 327 606 360 570 383" stroke="#6e6057" stroke-width="3" opacity="0.9"/>
      <path d="M 618 328 C 600 352 575 366 548 373" stroke="#5d5049" stroke-width="3.4" opacity="0.82"/>
      <path d="M 579 390 C 553 404 527 410 501 406" stroke="#4e433e" stroke-width="2.7" opacity="0.75"/>
      <path d="M 548 372 C 523 379 500 374 480 362" stroke="#6b5d54" stroke-width="2.4" opacity="0.7"/>
      <!-- fine highlights -->
      <path d="M 675 190 C 651 222 636 261 625 295" stroke="#fff9ed" stroke-width="3.6" opacity="0.65"/>
      <path d="M 648 278 C 633 319 610 354 580 375" stroke="#f7eedf" stroke-width="2.0" opacity="0.55"/>
      <path d="M 614 339 C 595 365 570 381 541 389" stroke="#f9f0e0" stroke-width="1.8" opacity="0.48"/>
    </g>
  </g>
''')

# ---------------------------------------------------------------- jacket tails
parts.append('''
  <g id="jacket-tails">
    <path d="M 624 330 C 591 336 562 353 533 364 C 512 371 493 370 476 360 C 493 383 519 392 546 386 C 566 381 584 369 599 356 C 611 346 620 339 628 336 Z" fill="url(#jacket)" stroke="#575a5c" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M 610 391 C 582 408 554 423 520 429 C 502 433 486 429 472 421 C 490 444 518 452 546 443 C 574 434 600 416 620 398 Z" fill="url(#jacket)" stroke="#55585b" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M 604 438 C 582 452 555 462 527 463 C 510 464 495 461 483 454 C 503 473 533 477 561 466 C 584 458 602 450 613 440 Z" fill="#e4e8e4" stroke="#4c5053" stroke-width="2.2" stroke-linejoin="round"/>
    <!-- dark lining peeking out -->
    <path d="M 480 364 C 492 376 508 382 525 383 C 511 378 496 370 488 361 Z" fill="#252830"/>
    <path d="M 478 424 C 490 438 507 447 526 448 C 510 439 494 428 486 419 Z" fill="#252830"/>
    <path d="M 487 456 C 500 468 517 473 536 473 C 519 464 505 457 496 450 Z" fill="#252830"/>
    <!-- fold lines and yellow technical stripe -->
    <path d="M 606 344 C 583 353 557 367 529 375 C 551 372 575 365 598 356" fill="none" stroke="#bdc5c7" stroke-width="2" opacity="0.85"/>
    <path d="M 592 406 C 568 420 541 432 510 437" fill="none" stroke="#b9c1c3" stroke-width="2" opacity="0.8"/>
    <path d="M 590 448 C 569 459 546 467 520 469" fill="none" stroke="#b8bfc0" stroke-width="1.8" opacity="0.75"/>
    <path d="M 570 360 C 563 363 556 366 549 370" fill="none" stroke="#efd11e" stroke-width="5.5" stroke-linecap="round"/>
    <path d="M 516 429 L 535 426" fill="none" stroke="#24272c" stroke-width="4" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- skirt
parts.append('''
  <g id="skirt">
    <path d="M 660 464 C 632 472 596 474 560 467 C 547 487 524 504 492 516 C 512 526 538 526 558 518 C 576 527 598 528 621 518 C 640 520 654 517 666 505 C 663 494 660 480 660 464 Z" fill="url(#dressSkirt)" stroke="#4e5156" stroke-width="2.6" stroke-linejoin="round"/>
    <!-- wind-blown hem layer -->
    <path d="M 561 469 C 548 489 526 505 497 517 C 517 521 540 517 561 508 C 571 496 578 483 582 475 C 574 474 567 472 561 469 Z" fill="#f1f4f2" stroke="#6f757a" stroke-width="1.8" opacity="0.9"/>
    <path d="M 563 470 C 551 489 531 505 505 517" fill="none" stroke="#c6cfd4" stroke-width="2" opacity="0.9"/>
    <!-- pleats -->
    <g fill="none" stroke="#b6c1c8" stroke-width="2" opacity="0.9">
      <path d="M 620 473 C 622 490 621 504 620 516"/>
      <path d="M 597 474 C 596 490 593 504 588 518"/>
      <path d="M 575 472 C 572 487 566 502 556 516"/>
      <path d="M 642 468 C 644 484 642 500 638 513"/>
    </g>
    <g fill="none" stroke="#ffffff" stroke-width="1.4" opacity="0.9">
      <path d="M 628 475 C 630 491 629 504 627 516"/>
      <path d="M 604 476 C 603 492 600 506 596 517"/>
      <path d="M 582 474 C 578 489 572 504 563 516"/>
    </g>
    <!-- hem trim -->
    <path d="M 558 518 C 576 526 598 527 621 517 C 640 519 654 516 666 504" fill="none" stroke="#3e4146" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M 561 513 C 578 519 598 520 618 512 C 632 514 647 510 660 499" fill="none" stroke="#f1d31d" stroke-width="2.2" stroke-linecap="round"/>
    <!-- waist shadow -->
    <path d="M 566 472 C 591 478 624 478 654 470" fill="none" stroke="#c1c9cc" stroke-width="5" opacity="0.7"/>
  </g>
''')

# ---------------------------------------------------------------- torso
parts.append('''
  <g id="torso">
    <!-- neck -->
    <path d="M 705 268 L 690 302 C 703 313 720 314 733 304 L 746 280 Z" fill="url(#skinShade)" stroke="#6b5148" stroke-width="2.2"/>
    <path d="M 712 278 C 710 291 704 301 699 307" fill="none" stroke="#d8aa93" stroke-width="2.5" opacity="0.7"/>
    <!-- bare shoulder / upper chest -->
    <path d="M 622 328 C 631 315 646 305 663 300 C 676 297 687 301 694 312 L 680 344 C 668 340 655 340 643 345 L 625 355 C 616 348 616 338 622 328 Z" fill="url(#skin)" stroke="#6b5148" stroke-width="2.4"/>
    <!-- white bodice -->
    <path d="M 646 305 C 666 307 685 317 695 333 C 688 357 678 382 669 405 C 660 426 657 446 658 464 C 628 473 596 477 566 470 C 569 449 570 426 573 405 C 579 373 594 346 614 328 C 625 318 637 311 646 305 Z" fill="url(#dress)" stroke="#474b51" stroke-width="2.8" stroke-linejoin="round"/>
    <!-- dress shading and seams -->
    <path d="M 683 350 C 679 375 671 397 663 418 C 657 435 654 451 655 465 C 633 470 611 473 588 472 C 602 462 619 448 634 431 C 650 412 661 380 669 350 Z" fill="#cfd8dc" opacity="0.72"/>
    <path d="M 649 317 C 665 327 676 342 682 359" fill="none" stroke="#ffffff" stroke-width="3.5" opacity="0.9"/>
    <path d="M 629 333 C 626 352 623 374 621 395" fill="none" stroke="#c8d0d4" stroke-width="1.8" opacity="0.85"/>
    <path d="M 603 359 C 595 384 587 415 585 445" fill="none" stroke="#c6ced2" stroke-width="1.6" opacity="0.85"/>
    <path d="M 575 470 C 589 474 606 476 623 473" fill="none" stroke="#aab6bb" stroke-width="5" opacity="0.65"/>
    <!-- collar trim along armhole / neckline -->
    <path d="M 614 329 C 625 318 637 311 648 306" fill="none" stroke="#272a30" stroke-width="4" stroke-linecap="round"/>
    <path d="M 646 306 C 665 308 683 317 694 332" fill="none" stroke="#e9e9e2" stroke-width="2.2" opacity="0.95"/>
    <!-- shoulder seam shadow -->
    <path d="M 626 340 C 632 348 641 354 651 359" fill="none" stroke="#b9c1c4" stroke-width="2" opacity="0.7"/>
    <!-- waist belt -->
    <path d="M 553 430 C 586 435 627 443 665 453 L 659 470 C 621 461 586 453 548 448 Z" fill="#3d3f46" stroke="#17191e" stroke-width="2.2"/>
    <path d="M 554 432 C 587 437 627 445 663 455" fill="none" stroke="#a1a4a1" stroke-width="1.8" opacity="0.8"/>
    <g transform="rotate(13 606 450)">
      <rect x="589" y="438" width="34" height="24" rx="4" fill="#1f2126" stroke="#a4a7a3" stroke-width="3"/>
      <rect x="595" y="444" width="22" height="12" rx="2" fill="#70746f"/>
      <rect x="600" y="447" width="12" height="6" rx="1" fill="#1c1e22"/>
      <circle cx="581" cy="450" r="2.2" fill="#17191e"/>
    </g>
  </g>
''')

# ---------------------------------------------------------------- front shoulder lock (behind the arm)
parts.append('''
  <g id="shoulder-lock">
    <path d="M 692 199 C 680 238 670 280 667 321 C 665 345 667 365 674 387 C 679 363 683 339 688 317 C 698 274 708 235 716 205 Z" fill="url(#hairSide)" stroke="#7a6857" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 696 218 C 687 257 680 301 676 343" fill="none" stroke="#fffaf0" stroke-width="2.2" opacity="0.6" stroke-linecap="round"/>
    <path d="M 704 232 C 699 268 693 306 689 340" fill="none" stroke="#bca98f" stroke-width="1.4" opacity="0.75" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- near arm / sleeve / hand
parts.append(f'''
  <g id="near-arm">
    <path d="{capsule((645, 347), (708, 408), 18, 15)}" fill="url(#skin)" stroke="#6b5148" stroke-width="2.4"/>
    <path d="M 660 352 C 669 363 678 373 688 383" fill="none" stroke="#f9e7d8" stroke-width="4" stroke-linecap="round" opacity="0.55"/>
    <!-- black arm band -->
    <path d="M 678 368 C 688 375 696 384 702 394" fill="none" stroke="#252630" stroke-width="8"/>
    <path d="M 678 368 C 688 375 696 384 702 394" fill="none" stroke="#e8ca1e" stroke-width="2" stroke-dasharray="8 12"/>
    <!-- off-shoulder puffed sleeve -->
    <path d="M 696 386 C 712 379 730 388 741 403 L 758 414 C 770 420 776 430 770 438 C 761 449 742 445 726 434 L 702 416 C 689 405 687 394 696 386 Z" fill="url(#jacket)" stroke="#45494e" stroke-width="2.8" stroke-linejoin="round"/>
    <path d="M 701 391 C 714 390 727 397 735 409" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.85"/>
    <path d="M 700 409 C 716 415 730 424 743 434" fill="none" stroke="#b7c0c2" stroke-width="2.2" opacity="0.9"/>
    <path d="M 713 393 C 722 403 729 414 735 425" fill="none" stroke="#c7cfd0" stroke-width="1.8" opacity="0.8"/>
    <path d="M 707 394 C 717 401 725 411 732 423" fill="none" stroke="#24262c" stroke-width="3.2" opacity="0.8"/>
    <path d="M 716 402 C 724 409 731 419 736 430" fill="none" stroke="#f0cf1e" stroke-width="1.8" stroke-dasharray="3 7" opacity="0.9"/>
    <!-- cuff band -->
    <path d="M 757 412 C 769 418 776 427 774 436" fill="none" stroke="#24262c" stroke-width="8" stroke-linecap="round"/>
    <path d="M 759 414 C 769 419 775 426 775 433" fill="none" stroke="#e6c91c" stroke-width="2.3" stroke-dasharray="5 8"/>
    <!-- glove -->
    <path d="M 767 422 C 779 418 791 424 798 433 C 803 440 799 449 791 451 L 780 451 C 771 448 765 438 767 422 Z" fill="url(#glove)" stroke="#111119" stroke-width="2.4"/>
    <path d="M 778 430 C 788 433 795 438 800 444" fill="none" stroke="#5b5967" stroke-width="2" opacity="0.8"/>
    <path d="M 786 425 C 795 430 801 436 803 443" fill="none" stroke="#2c2a35" stroke-width="3" opacity="0.9"/>
    <path d="M 795 443 l 7 4 M 793 448 l 6 3" stroke="#e8ca1e" stroke-width="3.4" stroke-linecap="round"/>
    <path d="M 771 433 l 7 6" stroke="#d6d6ce" stroke-width="3" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- jacket shoulder piece
parts.append('''
  <g id="jacket-shoulder">
    <!-- off-shoulder lapel bunching behind the sleeve -->
    <path d="M 610 332 C 619 322 632 317 644 319 L 660 329 C 648 330 638 335 630 344 L 616 350 C 608 346 606 339 610 332 Z" fill="#f7f7f1" stroke="#4b4e52" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 620 334 C 628 330 640 331 649 338" fill="none" stroke="#b9c2c4" stroke-width="2" opacity="0.85"/>
    <path d="M 635 328 l 8 -7" stroke="#25282e" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 642 323 l 6 -5" stroke="#e9ca1d" stroke-width="3.2" stroke-linecap="round"/>
  </g>
''')

# ---------------------------------------------------------------- head, ears, hair
parts.append('''
  <g id="head">
    <!-- far ear (behind head) -->
    <path d="M 765 184 C 782 160 807 137 839 113 C 838 145 827 175 800 196 C 786 207 769 202 761 191 Z" fill="url(#earFurRight)" stroke="#4d423e" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M 781 183 C 798 165 817 150 832 136 C 827 158 816 176 799 190 C 790 197 781 193 778 187 Z" fill="url(#earInner)" stroke="#4a3e39" stroke-width="2"/>
    <g fill="#f6eedf" stroke="#b4a28e" stroke-width="1.1">
      <path d="M 779 184 C 790 173 800 165 811 159 C 803 170 794 181 783 190 Z"/>
      <path d="M 784 191 C 795 183 805 178 815 176 C 805 185 795 193 786 196 Z"/>
      <path d="M 792 197 C 802 191 811 189 820 190 C 810 196 801 199 796 200 Z"/>
      <path d="M 811 158 C 802 167 794 176 789 185 C 799 179 808 171 818 162 Z"/>
      <path d="M 822 163 C 813 174 804 183 795 189 C 806 184 817 178 826 171 Z"/>
    </g>
    <!-- far ear tuft / tip -->
    <path d="M 832 117 C 837 128 836 139 833 148 C 833 136 832 126 827 119 Z" fill="#eee2cf" opacity="0.9"/>

    <!-- face -->
    <path d="M 704 169 C 727 152 774 154 797 180 C 811 197 812 220 806 241 C 805 251 810 259 808 264 C 806 268 801 267 800 272 C 795 285 785 295 773 300 C 758 305 739 300 724 291 C 705 281 691 265 686 242 C 680 218 687 190 704 169 Z" fill="url(#skin)" stroke="#6a5148" stroke-width="2.7" stroke-linejoin="round"/>
    <!-- face shadow under fringe / side hair -->
    <path d="M 694 200 C 693 228 700 253 711 272 C 707 248 705 223 709 200 Z" fill="#d8a98f" opacity="0.42"/>
    <path d="M 769 296 C 781 287 791 275 797 261 C 800 258 804 259 804 263 C 800 278 789 292 773 299 Z" fill="#d8a98f" opacity="0.34"/>
    <!-- cheek warmth -->
    <ellipse cx="723" cy="267" rx="16" ry="9" transform="rotate(-7 723 267)" fill="#efaa97" opacity="0.26"/>
    <ellipse cx="791" cy="263" rx="9" ry="6" transform="rotate(-10 791 263)" fill="#efaa97" opacity="0.22"/>
    <!-- eyes -->
    <g id="eyes">
      <!-- near eye -->
      <path d="M 735 245 C 742 235 762 232 778 244 C 775 254 762 260 747 258 C 741 257 737 252 735 245 Z" fill="#fffaf7"/>
      <g clip-path="url(#nearEyeClip)">
        <ellipse cx="758" cy="247" rx="11.5" ry="14.5" fill="url(#eyeBlue)"/>
        <ellipse cx="758" cy="247" rx="10.4" ry="13.2" fill="none" stroke="#1a4056" stroke-width="1.7" opacity="0.65"/>
        <ellipse cx="758" cy="247" rx="4.6" ry="9.2" fill="#183c50"/>
        <circle cx="758" cy="251" r="4.4" fill="#f0df62" opacity="0.9"/>
        <path d="M 749 251 C 753 258 763 258 768 251" fill="none" stroke="#f2e56f" stroke-width="2.4" opacity="0.9"/>
        <ellipse cx="753" cy="241" rx="3.4" ry="4.5" transform="rotate(26 753 241)" fill="#ffffff" opacity="0.95"/>
        <circle cx="765" cy="253" r="1.7" fill="#e9ffff"/>
        <path d="M 743 261 C 753 264 764 262 773 257" fill="none" stroke="#93d7e6" stroke-width="2.2" opacity="0.55"/>
      </g>
      <path d="M 734 245 C 741 233 762 230 780 243" fill="none" stroke="#28232e" stroke-width="4.8" stroke-linecap="round"/>
      <path d="M 735 245 C 732 242 730 241 728 240" stroke="#28232e" stroke-width="3" stroke-linecap="round" opacity="0.9"/>
      <path d="M 748 258 C 758 261 769 257 776 251" fill="none" stroke="#5b4750" stroke-width="1.5" opacity="0.7" stroke-linecap="round"/>
      <!-- far eye -->
      <path d="M 786 243 C 791 234 803 234 808 243 C 807 250 799 254 792 253 C 788 251 786 247 786 243 Z" fill="#fffaf7"/>
      <g clip-path="url(#farEyeClip)">
        <ellipse cx="797" cy="244" rx="6.7" ry="12" fill="url(#eyeBlue)"/>
        <ellipse cx="797" cy="244" rx="5.7" ry="10.9" fill="none" stroke="#1a4056" stroke-width="1.4" opacity="0.65"/>
        <ellipse cx="797" cy="244" rx="2.6" ry="7.5" fill="#183c50"/>
        <circle cx="797" cy="247" r="2.6" fill="#f0df62" opacity="0.88"/>
        <path d="M 791 248 C 794 252 800 252 803 247" fill="none" stroke="#f2e56f" stroke-width="1.8" opacity="0.9"/>
        <ellipse cx="794" cy="239" rx="2" ry="3" transform="rotate(22 794 239)" fill="#ffffff" opacity="0.95"/>
        <circle cx="801" cy="249" r="1.1" fill="#e9ffff"/>
      </g>
      <path d="M 784 243 C 790 232 803 232 810 242" fill="none" stroke="#28232e" stroke-width="4.2" stroke-linecap="round"/>
      <path d="M 791 251 C 797 254 804 251 808 246" fill="none" stroke="#5b4750" stroke-width="1.3" opacity="0.65" stroke-linecap="round"/>
      <!-- eyebrows (visible softly through fringe) -->
      <path d="M 736 226 C 747 218 764 218 775 225" fill="none" stroke="#7e6b5a" stroke-width="3.1" stroke-linecap="round" opacity="0.7"/>
      <path d="M 787 224 C 795 219 803 219 807 223" fill="none" stroke="#7e6b5a" stroke-width="2.6" stroke-linecap="round" opacity="0.65"/>
    </g>
    <!-- nose and mouth -->
    <path d="M 803 255 C 807 260 805 264 801 265" fill="none" stroke="#a47a64" stroke-width="1.7" stroke-linecap="round"/>
    <path d="M 786 279 C 791 283 797 282 801 278" fill="none" stroke="#7c4f4a" stroke-width="2.5" stroke-linecap="round"/>
    <path d="M 789 285 C 793 287 797 286 799 284" fill="none" stroke="#c9877c" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/>
    <path d="M 782 273 C 786 275 787 275 789 273" fill="none" stroke="#d0a08c" stroke-width="1.2" opacity="0.6"/>

    <!-- near ear -->
    <path d="M 702 191 C 681 172 656 142 628 116 C 653 111 681 126 700 149 C 716 168 720 186 714 202 Z" fill="url(#earFur)" stroke="#4d423e" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M 694 183 C 676 165 657 144 640 127 C 661 132 679 145 692 161 C 702 172 706 182 707 192 Z" fill="url(#earInner)" stroke="#433833" stroke-width="2"/>
    <g fill="#f7eee0" stroke="#b8a58f" stroke-width="1.1">
      <path d="M 704 190 C 693 178 682 169 670 164 C 680 175 688 186 695 199 Z"/>
      <path d="M 697 197 C 686 188 675 184 664 183 C 674 191 683 198 690 205 Z"/>
      <path d="M 706 203 C 697 196 687 194 678 195 C 686 201 694 206 701 207 Z"/>
      <path d="M 622 116 C 630 126 638 138 643 148 C 635 141 629 131 626 120 Z" fill="#e8dcc9"/>
      <path d="M 652 142 C 666 150 678 161 688 174 C 675 168 662 157 651 147 Z"/>
      <path d="M 670 161 C 682 169 691 180 698 190 C 687 186 677 178 669 169 Z"/>
    </g>
    <!-- soft fur wisps at the ear bases -->
    <g fill="none" stroke="#f4ebdc" stroke-width="2" stroke-linecap="round" opacity="0.9">
      <path d="M 638 133 C 644 143 651 151 658 158"/>
      <path d="M 662 162 C 667 171 672 178 678 184"/>
      <path d="M 700 195 C 705 202 708 210 708 218"/>
    </g>

    <!-- hair cap -->
    <path d="M 686 236 C 681 196 696 163 724 148 C 754 132 793 139 815 162 C 833 180 840 207 834 236 C 828 225 819 215 808 208 C 797 186 773 172 747 170 C 724 168 706 177 694 194 C 689 208 688 222 688 241 Z" fill="url(#hairLight)" stroke="#8b7a68" stroke-width="2.4" stroke-linejoin="round"/>
    <!-- crown highlight -->
    <path d="M 709 160 C 728 146 760 142 786 153" fill="none" stroke="#fffdf4" stroke-width="5" stroke-linecap="round" opacity="0.8"/>
    <path d="M 695 194 C 700 178 714 166 730 160" fill="none" stroke="#fffaf0" stroke-width="3" stroke-linecap="round" opacity="0.75"/>

    <!-- straight-ish anime fringe with pointed clumps -->
    <path d="M 694 197 C 703 176 721 162 743 157 C 772 150 801 158 818 177 C 828 188 833 203 832 221 C 824 219 817 215 812 209 C 811 219 812 229 816 237 C 804 234 794 226 787 216 C 783 224 781 232 782 240 C 770 236 760 226 754 214 C 748 223 746 232 746 241 C 736 234 727 223 721 211 C 714 221 710 230 708 239 C 700 229 695 214 694 197 Z" fill="url(#hairLight)" stroke="#8a7867" stroke-width="2.3" stroke-linejoin="round"/>
    <!-- fringe strands / highlights -->
    <g fill="none" stroke-linecap="round">
      <path d="M 746 161 C 731 177 720 198 715 222" stroke="#fffaf0" stroke-width="3.2" opacity="0.78"/>
      <path d="M 766 157 C 756 176 748 199 746 225" stroke="#fffaf0" stroke-width="2.5" opacity="0.7"/>
      <path d="M 786 160 C 795 175 803 195 809 217" stroke="#fffaf0" stroke-width="2.8" opacity="0.75"/>
      <path d="M 803 184 C 810 196 815 209 818 221" stroke="#c9b9a4" stroke-width="1.5" opacity="0.8"/>
      <path d="M 731 188 C 723 201 716 214 712 228" stroke="#b5a48e" stroke-width="1.4" opacity="0.65"/>
      <path d="M 771 189 C 767 202 764 214 764 228" stroke="#c6b7a3" stroke-width="1.4" opacity="0.75"/>
      <path d="M 795 196 C 800 207 805 222 808 233" stroke="#fffaf0" stroke-width="1.7" opacity="0.6"/>
    </g>
    <!-- part line -->
    <path d="M 750 160 C 748 166 747 172 748 178" fill="none" stroke="#a4917d" stroke-width="1.7" opacity="0.8"/>

    <!-- long near-side locks -->
    <path d="M 700 187 C 688 229 679 274 677 322 C 688 305 696 288 702 270 C 708 243 712 213 716 190 Z" fill="url(#hairSide)" stroke="#756352" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 714 193 C 708 229 707 263 713 299 C 717 272 722 246 728 218 Z" fill="url(#hairSide)" stroke="#776655" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 701 206 C 694 240 690 276 687 304" fill="none" stroke="#fffaf0" stroke-width="2.1" opacity="0.7" stroke-linecap="round"/>
    <path d="M 720 211 C 717 238 715 263 715 283" fill="none" stroke="#fff8e9" stroke-width="1.4" opacity="0.6" stroke-linecap="round"/>

    <!-- small hair pin -->
    <g transform="rotate(-22 696 226)">
      <rect x="684" y="220" width="24" height="7" rx="3.5" fill="#2b2d34" stroke="#111318" stroke-width="1.6"/>
      <rect x="685" y="222" width="8" height="3" rx="1.5" fill="#efd01e"/>
      <circle cx="706" cy="223.5" r="2.6" fill="#b6b7b1"/>
    </g>

    <!-- choker and ribbons -->
    <g id="collar">
      <path d="M 680 291 C 694 300 710 299 722 288 L 726 300 C 712 313 692 315 676 304 Z" fill="#23232b" stroke="#111119" stroke-width="2"/>
      <path d="M 680 294 C 694 302 710 301 722 291" fill="none" stroke="#6a6a72" stroke-width="2.2" opacity="0.75"/>
      <!-- lace scallops -->
      <path d="M 681 303 Q 686 310 691 306 Q 696 314 702 308 Q 708 315 713 307 Q 718 310 723 300" fill="none" stroke="#22222a" stroke-width="2.8"/>
      <!-- metal ring -->
      <circle cx="697" cy="310" r="7" fill="none" stroke="url(#metal)" stroke-width="2.6"/>
      <circle cx="697" cy="310" r="7" fill="none" stroke="#4c504d" stroke-width="0.9"/>
      <!-- red ribbon -->
      <path d="M 698 315 L 705 316 L 707 342 L 699 343 Z" fill="url(#ribbonRed)" stroke="#5f1f29" stroke-width="1.5"/>
      <path d="M 700 318 L 700 339" stroke="#ffb0b3" stroke-width="1.2" opacity="0.7"/>
      <!-- blue/white ribbons -->
      <path d="M 706 315 L 714 313 L 720 347 L 710 349 Z" fill="#e9eceb" stroke="#6d7777" stroke-width="1.4"/>
      <path d="M 711 314 L 718 312 L 724 341 L 717 343 Z" fill="url(#ribbonBlue)" stroke="#254a68" stroke-width="1.4"/>
      <path d="M 708 318 L 712 341" stroke="#ffffff" stroke-width="1.5" opacity="0.65"/>
      <!-- end charm -->
      <circle cx="703" cy="346" r="5.2" fill="url(#metal)" stroke="#444842" stroke-width="1.2"/>
      <circle cx="703" cy="346" r="2" fill="#d34c50"/>
    </g>
  </g>
''')

# ---------------------------------------------------------------- belt harness / skirt accessories (over skirt and torso)
parts.append('''
  <g id="gear">
    <!-- diagonal leather belt -->
    <path d="M 558 446 C 573 462 590 481 604 501 L 593 511 C 578 491 562 470 549 454 Z" fill="#3b3c42" stroke="#181a1f" stroke-width="2"/>
    <path d="M 557 449 C 570 465 584 483 597 500" fill="none" stroke="#a4a6a3" stroke-width="1.4" opacity="0.65"/>
    <circle cx="586" cy="482" r="3.2" fill="#1a1c21"/>
    <circle cx="595" cy="495" r="5.5" fill="none" stroke="url(#metal)" stroke-width="2.4"/>
    <!-- yellow pouch at hip -->
    <g transform="rotate(-12 550 495)">
      <rect x="535" y="470" width="28" height="50" rx="6" fill="#efcf1e" stroke="#2a2a2a" stroke-width="2"/>
      <rect x="535" y="478" width="28" height="8" fill="#25262c"/>
      <rect x="539" y="492" width="19" height="12" rx="2" fill="#f5e35b" opacity="0.8"/>
      <circle cx="549" cy="514" r="3" fill="#2a2c31"/>
      <path d="M 541 471 l 4 -13" stroke="#25262c" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- vertical harness straps -->
    <g fill="none" stroke-linecap="round">
      <path d="M 620 472 C 618 488 615 503 611 516" stroke="#202127" stroke-width="7"/>
      <path d="M 620 472 C 618 488 615 503 611 516" stroke="#7c7f7e" stroke-width="1.2" opacity="0.7"/>
      <path d="M 576 473 C 571 489 566 505 562 518" stroke="#202127" stroke-width="6"/>
      <circle cx="611" cy="520" r="5" fill="none" stroke="#c5c6bf" stroke-width="2.2"/>
      <circle cx="561" cy="520" r="4" fill="none" stroke="#c5c6bf" stroke-width="2"/>
    </g>
    <!-- small yellow leg/hip tag -->
    <g transform="rotate(24 610 507)">
      <rect x="601" y="496" width="17" height="23" rx="3" fill="#f0d01d" stroke="#2a2b2e" stroke-width="1.8"/>
      <rect x="604" y="500" width="11" height="4" fill="#2b2d32"/>
      <circle cx="609" cy="512" r="2" fill="#2b2d32"/>
    </g>
  </g>
''')

# subtle foreground and lighting
parts.append('''
  <g id="foreground">
    <!-- foreground grass / grit -->
    <g fill="none" stroke="#9daf9f" stroke-width="2" stroke-linecap="round" opacity="0.7">
      <path d="M 46 812 C 51 799 56 791 63 786"/>
      <path d="M 57 812 C 60 803 66 797 73 794"/>
      <path d="M 1124 820 C 1127 810 1131 804 1138 800"/>
      <path d="M 1134 821 C 1138 813 1143 808 1150 806"/>
    </g>
    <!-- moving petals / dust motes -->
    <g opacity="0.85">
      <path d="M 424 548 C 430 543 438 545 440 550 C 435 554 428 555 423 553 Z" fill="#f0d869"/>
      <path d="M 105 592 C 109 587 116 586 120 590 C 115 594 110 595 105 594 Z" fill="#f4e7ba"/>
      <path d="M 482 300 C 488 297 494 299 496 303 C 491 306 486 305 482 304 Z" fill="#e7d279" opacity="0.75"/>
      <circle cx="173" cy="391" r="3.2" fill="#e8d797" opacity="0.8"/>
      <circle cx="1050" cy="648" r="2.6" fill="#dfd08a" opacity="0.75"/>
      <circle cx="975" cy="534" r="2.2" fill="#f2e7b7" opacity="0.8"/>
      <circle cx="91" cy="530" r="2" fill="#e7d798" opacity="0.8"/>
    </g>
    <!-- white speed wisps near wheels -->
    <g fill="none" stroke="#ffffff" stroke-linecap="round" opacity="0.72">
      <path d="M 132 755 C 194 746 234 745 278 749" stroke-width="2.2"/>
      <path d="M 119 772 C 164 764 198 763 229 766" stroke-width="1.5"/>
      <path d="M 913 777 C 949 769 981 768 1013 771" stroke-width="1.6"/>
    </g>
  </g>
  <!-- lighting vignette / paper cut -->
  <rect width="1200" height="900" fill="url(#vignette)" pointer-events="none"/>
  <rect x="22" y="22" width="1156" height="856" fill="none" stroke="#7f938a" stroke-width="1.2" opacity="0.32"/>
  <g fill="none" stroke="#f0cf1e" stroke-width="2.4" opacity="0.85">
    <path d="M 22 72 L 22 22 L 72 22"/>
    <path d="M 1128 22 L 1178 22 L 1178 72"/>
    <path d="M 22 828 L 22 878 L 72 878"/>
    <path d="M 1128 878 L 1178 878 L 1178 828"/>
  </g>
</g>
</svg>
''')

OUT.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")
