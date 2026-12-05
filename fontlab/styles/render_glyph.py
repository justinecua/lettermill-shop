from .render_aesthetic import render_aesthetic
from .render_blackletter import render_blackletter
from .render_bubble import render_bubble
from .render_candy import render_candy
from .render_chancery import render_chancery
from .render_didone import render_didone
from .render_distressed import render_distressed
from .render_dotted import render_dotted
from .render_drip import render_drip
from .render_glitch import render_glitch
from .render_halftone import render_halftone
from .render_hatched import render_hatched
from .render_inline import render_inline
from .render_outline import render_outline
from .render_ilaw import render_ilaw
from .render_parol import render_parol
from .render_pixel import render_pixel
from .render_rounded import render_rounded
from .render_script import render_script
from .render_sans import render_sans
from .render_shadow import render_shadow
from .render_slab import render_slab
from .render_stencil import render_stencil
from .render_striped import render_striped
from .render_taper import render_taper
from .render_triline import render_triline
from .render_wobble import render_wobble

RENDERERS = {
    "candy": render_candy,
    "parol": render_parol,
    "ilaw": render_ilaw,
    "aesthetic": render_aesthetic,
    "sans": render_sans,
    "bubble": render_bubble,
    "pixel": render_pixel,
    "shadow": render_shadow,
    "stencil": render_stencil,
    "slab": render_slab,
    "drip": render_drip,
    "rounded": render_rounded,
    "outline": render_outline,
    "inline": render_inline,
    "dotted": render_dotted,
    "taper": render_taper,
    "hatched": render_hatched,
    "wobble": render_wobble,
    "triline": render_triline,
    "didone": render_didone,
    "striped": render_striped,
    "halftone": render_halftone,
    "glitch": render_glitch,
    "distressed": render_distressed,
    "script": render_script,
    "chancery": render_chancery,
    "blackletter": render_blackletter,
}


def render_glyph(style, glyph, transform, settings):
    return RENDERERS[style](glyph, transform, settings)
