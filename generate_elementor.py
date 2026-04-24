"""
Gera template Elementor Free para a Portrip Landing Page.
Usa apenas widgets da versão gratuita do Elementor.
Template: Elementor Canvas (sem header/footer do tema).
"""
import json, random, textwrap

WA_NUMBER  = "35190528997"
WA_MSG_GERAL = "Ol%C3%A1%20Portrip!%20Gostaria%20de%20receber%20uma%20cota%C3%A7%C3%A3o%20de%20viagem%20%F0%9F%8C%8D"
WA_BASE    = f"https://wa.me/{WA_NUMBER}?text={WA_MSG_GERAL}"
IG_URL     = "https://www.instagram.com/agenciaportrip/"

# Unsplash image URLs (free to use in demos)
IMG_HERO     = "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1920&q=85&auto=format&fit=crop"
IMG_SANTORINI= "https://images.unsplash.com/photo-1570077188670-e3a8d69ac5ff?w=900&q=85&auto=format&fit=crop"
IMG_PARIS    = "https://images.unsplash.com/photo-1499856871958-5b9627545d1a?w=700&q=80&auto=format&fit=crop"
IMG_RIO      = "https://images.unsplash.com/photo-1483729558449-99ef09a8c325?w=700&q=80&auto=format&fit=crop"
IMG_DUBAI    = "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=700&q=80&auto=format&fit=crop"
IMG_BALI     = "https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?w=700&q=80&auto=format&fit=crop"
IMG_DEST_BG  = "https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=1920&q=80&auto=format&fit=crop"

# ── Colours ──
NAVY     = "#0B1F3A"
NAVY2    = "#162B4D"
BLUE     = "#1A56DB"
GOLD     = "#F59E0B"
GOLD_LT  = "#FCD34D"
WHITE    = "#FFFFFF"
GRAY1    = "#F8FAFC"
GRAY5    = "#64748B"
GREEN_WA = "#25D366"
GREEN_DK = "#128C7E"
TEXT     = "#1E293B"
TEXT_LT  = "#475569"

def gid():
    return ''.join(random.choices('0123456789abcdef', k=8))

# ─── Widget helpers ──────────────────────────────────────────────────────────

def _w(widget_type, settings, elements=None):
    return {"id": gid(), "elType": "widget", "widgetType": widget_type,
            "settings": settings, "elements": elements or []}

def heading(title, tag="h2", align="left", color=TEXT, size=36, weight="800",
            family="Outfit", italic=False, extra=None):
    s = {
        "title": title, "header_size": tag, "align": align,
        "title_color": color,
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_font_weight": weight,
        "typography_font_style": "italic" if italic else "normal",
    }
    if extra: s.update(extra)
    return _w("heading", s)

def text_editor(html, color=TEXT_LT, size=16, align="left", extra=None):
    s = {
        "editor": html, "text_color": color,
        "typography_typography": "custom",
        "typography_font_family": "Outfit",
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "align": align,
    }
    if extra: s.update(extra)
    return _w("text-editor", s)

def button(label, url, bg=BLUE, fg=WHITE, align="left",
           fs=17, pad_h=36, pad_v=17, radius=50, extra=None):
    s = {
        "text": label,
        "link": {"url": url, "is_external": True, "nofollow": True},
        "align": align,
        "background_color": bg,
        "button_text_color": fg,
        "border_radius": {"unit": "px", "top": radius, "right": radius,
                          "bottom": radius, "left": radius, "isLinked": True},
        "typography_typography": "custom",
        "typography_font_family": "Outfit",
        "typography_font_weight": "700",
        "typography_font_size": {"unit": "px", "size": fs, "sizes": []},
        "padding": {"unit": "px", "top": str(pad_v), "right": str(pad_h),
                    "bottom": str(pad_v), "left": str(pad_h), "isLinked": False},
    }
    if extra: s.update(extra)
    return _w("button", s)

def image_w(url, size="full", extra=None):
    s = {"image": {"url": url, "id": "", "alt": "", "source": "library"}, "image_size": size}
    if extra: s.update(extra)
    return _w("image", s)

def icon_box(icon, title, desc,
             icon_color=GOLD, title_color=WHITE, desc_color="rgba(255,255,255,0.65)",
             title_size=16, extra=None):
    s = {
        "icon": {"value": icon, "library": "fa-solid"},
        "title_text": title, "description_text": desc,
        "title_color": title_color,
        "description_color": desc_color,
        "icon_color": icon_color,
        "icon_size": {"unit": "px", "size": 32, "sizes": []},
        "title_typography_typography": "custom",
        "title_typography_font_family": "Outfit",
        "title_typography_font_weight": "700",
        "title_typography_font_size": {"unit": "px", "size": title_size, "sizes": []},
    }
    if extra: s.update(extra)
    return _w("icon-box", s)

def spacer(h=40):
    return _w("spacer", {"space": {"unit": "px", "size": h, "sizes": []}})

def divider(color="rgba(255,255,255,0.1)", w=1):
    return _w("divider", {
        "color": color,
        "weight": {"unit": "px", "size": w, "sizes": []},
        "gap": {"unit": "px", "size": 16, "sizes": []},
    })

def html_w(html):
    return _w("html", {"html": html})

def icon_list_item(icon, text):
    return {"_id": gid(), "text": text,
            "icon": {"value": icon, "library": "fa-solid"}}

def icon_list(items, color=BLUE, icon_color=BLUE, size=15, extra=None):
    s = {
        "icon_list": [icon_list_item(ic, tx) for ic, tx in items],
        "icon_color": icon_color,
        "text_color": TEXT,
        "typography_typography": "custom",
        "typography_font_family": "Outfit",
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "space_between": {"unit": "px", "size": 14, "sizes": []},
    }
    if extra: s.update(extra)
    return _w("icon-list", s)

def testimonial(content, name, job, extra=None):
    s = {
        "testimonial_content": content,
        "testimonial_name": name,
        "testimonial_job": job,
        "testimonial_image": {"url": "", "id": ""},
        "testimonial_alignment": "center",
        "content_typography_typography": "custom",
        "content_typography_font_family": "Outfit",
        "content_typography_font_size": {"unit": "px", "size": 15, "sizes": []},
        "content_typography_font_style": "italic",
        "name_typography_typography": "custom",
        "name_typography_font_family": "Outfit",
        "name_typography_font_weight": "700",
    }
    if extra: s.update(extra)
    return _w("testimonial", s)

def counter_w(num, suffix, label, size=48, color=WHITE, extra=None):
    s = {
        "starting_number": 1,
        "ending_number": num,
        "prefix": "",
        "suffix": suffix,
        "label": label,
        "number_size": {"unit": "px", "size": size, "sizes": []},
        "number_color": color,
        "title_color": "rgba(255,255,255,0.65)",
        "number_typography_typography": "custom",
        "number_typography_font_family": "Outfit",
        "number_typography_font_weight": "900",
        "title_typography_typography": "custom",
        "title_typography_font_family": "Outfit",
        "title_typography_font_size": {"unit": "px", "size": 13, "sizes": []},
    }
    if extra: s.update(extra)
    return _w("counter", s)

# ─── Layout helpers ───────────────────────────────────────────────────────────

def col(elements, pct=100, extra=None):
    s = {"_column_size": pct, "_inline_size": None}
    if extra: s.update(extra)
    return {"id": gid(), "elType": "column", "isInner": False,
            "settings": s, "elements": elements}

def inner_col(elements, pct=100, extra=None):
    s = {"_column_size": pct, "_inline_size": None}
    if extra: s.update(extra)
    return {"id": gid(), "elType": "column", "isInner": True,
            "settings": s, "elements": elements}

def inner_section(cols, extra=None):
    s = {"is_inner": True}
    if extra: s.update(extra)
    return {"id": gid(), "elType": "section", "isInner": True,
            "settings": s, "elements": cols}

def section(cols, extra=None):
    s = {}
    if extra: s.update(extra)
    return {"id": gid(), "elType": "section", "isInner": False,
            "settings": s, "elements": cols}

# ─── REUSABLE SECTION HEADER (label + title + subtitle) ──────────────────────

def section_header(label, title, subtitle, title_color=TEXT, sub_color=TEXT_LT,
                   label_color=BLUE):
    return [
        html_w(f'<div style="text-align:center;margin-bottom:8px;">'
               f'<span style="display:inline-block;font-family:Outfit,sans-serif;'
               f'font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;'
               f'color:{label_color};background:rgba(26,86,219,.08);padding:5px 16px;'
               f'border-radius:50px;border:1px solid rgba(26,86,219,.18);">{label}</span></div>'),
        heading(title, "h2", "center", title_color, 38),
        text_editor(f"<p>{subtitle}</p>", sub_color, 17, "center",
                    extra={"_margin": {"unit": "px", "top": "0", "right": "auto",
                                       "bottom": "0", "left": "auto", "isLinked": False},
                           "width": {"unit": "%", "size": 70, "sizes": []}}),
    ]

# ═══════════════════════════════════════════════════════════════════════════════
#  BUILD PAGE SECTIONS
# ═══════════════════════════════════════════════════════════════════════════════

sections = []

# ── 0: GLOBAL STYLES + FLOATING WA BUTTON (HTML) ─────────────────────────────
global_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap');

body { font-family:'Outfit',sans-serif; }

/* Floating WhatsApp Button */
.portrip-wa-float {
  position:fixed; bottom:30px; right:30px; z-index:9999;
  width:60px; height:60px; border-radius:50%;
  background:#25D366; display:flex; align-items:center; justify-content:center;
  box-shadow:0 4px 20px rgba(37,211,102,.55);
  transition:.3s; text-decoration:none;
}
.portrip-wa-float:hover { transform:scale(1.12); background:#128C7E; }
.portrip-wa-float svg { width:30px; height:30px; fill:#fff; }
.portrip-wa-pulse {
  position:absolute; inset:0; border-radius:50%;
  background:#25D366; animation:wa-pulse 2s ease-out infinite; z-index:-1;
}
@keyframes wa-pulse {
  0%   { transform:scale(1); opacity:.7; }
  100% { transform:scale(1.7); opacity:0; }
}

/* Section spacing */
.elementor-section { overflow:hidden; }

/* Destination card hover overlay */
.portrip-dest-overlay {
  position:absolute; inset:0; background:rgba(11,31,58,.6);
  display:flex; align-items:center; justify-content:center;
  opacity:0; transition:.3s; border-radius:12px;
}
.portrip-dest-wrap:hover .portrip-dest-overlay { opacity:1; }
.portrip-dest-wrap { position:relative; border-radius:12px; overflow:hidden; }
.portrip-dest-wrap img { width:100%; height:240px; object-fit:cover;
  transition:.4s; display:block; }
.portrip-dest-wrap:hover img { transform:scale(1.07); }

/* Step cards */
.portrip-step {
  background:#fff; border-radius:18px; padding:2rem 1.5rem;
  text-align:center; box-shadow:0 8px 24px rgba(0,0,0,.1);
  transition:.3s; height:100%;
}
.portrip-step:hover { transform:translateY(-6px); box-shadow:0 16px 40px rgba(0,0,0,.15); }
.portrip-step-num { font-size:.7rem; font-weight:800; color:#1A56DB;
  letter-spacing:.14em; text-transform:uppercase; opacity:.6; }
.portrip-step-icon { font-size:2.2rem; margin:12px 0; }
.portrip-step h3 { font-size:1.05rem; font-weight:700; color:#0B1F3A;
  font-family:'Outfit',sans-serif; margin-bottom:.5rem; }
.portrip-step p { font-size:.875rem; color:#475569; line-height:1.65;
  font-family:'Outfit',sans-serif; }

/* Testimonial card */
.portrip-depo {
  background:#fff; border-radius:18px; padding:2rem;
  box-shadow:0 8px 24px rgba(0,0,0,.09); transition:.3s; height:100%;
}
.portrip-depo:hover { transform:translateY(-4px); box-shadow:0 16px 40px rgba(0,0,0,.14); }
.portrip-depo-stars { font-size:.95rem; letter-spacing:2px; margin-bottom:1rem; }
.portrip-depo-quote { font-size:.95rem; color:#475569; line-height:1.75;
  font-style:italic; font-family:'Outfit',sans-serif; margin-bottom:1.5rem; }
.portrip-depo-author { display:flex; align-items:center; gap:12px; }
.portrip-depo-avatar {
  width:44px; height:44px; min-width:44px; border-radius:50%;
  background:linear-gradient(135deg,#1A56DB,#2563EB);
  display:flex; align-items:center; justify-content:center;
  color:#fff; font-weight:700; font-size:.85rem; font-family:'Outfit',sans-serif;
}
.portrip-depo-name { font-weight:700; font-size:.9rem; color:#0B1F3A;
  font-family:'Outfit',sans-serif; }
.portrip-depo-loc { font-size:.78rem; color:#64748B; font-family:'Outfit',sans-serif; }

/* Hero stats bar */
.portrip-stats { display:flex; align-items:center; gap:2.5rem; flex-wrap:wrap; }
.portrip-stat-num { font-size:2rem; font-weight:900; color:#fff;
  font-family:'Outfit',sans-serif; display:block; line-height:1; }
.portrip-stat-label { font-size:.75rem; color:rgba(255,255,255,.65);
  text-transform:uppercase; letter-spacing:.07em; font-family:'Outfit',sans-serif; }
.portrip-stat-div { width:1px; height:40px; background:rgba(255,255,255,.25); }

/* Service card dark */
.portrip-servico {
  background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.1);
  border-radius:18px; padding:2rem; transition:.3s; height:100%;
}
.portrip-servico:hover {
  background:rgba(255,255,255,.1);
  border-color:rgba(245,158,11,.4);
  transform:translateY(-4px);
}
.portrip-servico-icon {
  width:54px; height:54px; background:rgba(245,158,11,.15);
  border-radius:12px; display:flex; align-items:center; justify-content:center;
  font-size:1.5rem; margin-bottom:1.2rem; transition:.3s;
}
.portrip-servico:hover .portrip-servico-icon { background:rgba(245,158,11,.25); }
.portrip-servico h3 { color:#fff; font-size:1.05rem; font-weight:700;
  font-family:'Outfit',sans-serif; margin-bottom:.5rem; }
.portrip-servico p { color:rgba(255,255,255,.6); font-size:.875rem;
  line-height:1.7; font-family:'Outfit',sans-serif; }

/* CTA features */
.portrip-cta-features { display:flex; gap:2rem; justify-content:center;
  flex-wrap:wrap; color:#FCD34D; font-weight:600; font-size:.9rem;
  font-family:'Outfit',sans-serif; margin-bottom:2rem; }

/* Social proof bar items */
.portrip-proof-wrap { display:flex; align-items:center; justify-content:center;
  flex-wrap:wrap; gap:1.5rem 3rem; }
.portrip-proof-item { display:flex; align-items:center; gap:8px;
  color:rgba(255,255,255,.8); font-size:.9rem; font-weight:500;
  font-family:'Outfit',sans-serif; white-space:nowrap; }
.portrip-proof-dot { width:5px; height:5px; border-radius:50%; background:#F59E0B; }

/* About badge */
.portrip-about-badge {
  position:absolute; bottom:24px; left:24px;
  background:rgba(255,255,255,.95); backdrop-filter:blur(10px);
  border-radius:12px; padding:12px 20px;
  display:flex; align-items:center; gap:12px;
  box-shadow:0 8px 24px rgba(0,0,0,.15); z-index:2;
}
.portrip-about-badge strong { display:block; font-size:.9rem; font-weight:700;
  color:#0B1F3A; font-family:'Outfit',sans-serif; }
.portrip-about-badge small { font-size:.75rem; color:#64748B;
  font-family:'Outfit',sans-serif; }

/* Footer social button */
.portrip-footer-social { display:flex; gap:.75rem; margin-top:1.2rem; }
.portrip-social-btn {
  width:40px; height:40px; border-radius:50%;
  background:rgba(255,255,255,.08); display:flex; align-items:center;
  justify-content:center; transition:.3s; text-decoration:none;
}
.portrip-social-btn:hover { background:#1A56DB; }
.portrip-social-btn svg { width:18px; height:18px; fill:rgba(255,255,255,.75); }
.portrip-social-btn:hover svg { fill:#fff; }
</style>
"""

sections.append(section(
    [col([html_w(global_css + """
<a href=\"""" + WA_BASE + """\" class="portrip-wa-float" target="_blank" rel="noopener" aria-label="WhatsApp">
  <div class="portrip-wa-pulse"></div>
  <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51a12.8 12.8 0 0 0-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/>
  </svg>
</a>
""")])],
    extra={
        "background_background": "classic",
        "background_color": "#000000",
        "padding": {"unit": "px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False},
        "margin": {"unit": "px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False},
        "height": "min-height",
        "custom_height": {"unit": "px","size":0,"sizes":[]},
    }
))

# ── 1: HERO ───────────────────────────────────────────────────────────────────
hero_logo_html = """
<div style="display:flex;align-items:center;justify-content:space-between;
     flex-wrap:wrap;gap:1rem;padding:0 0 2rem;">
  <div style="display:flex;align-items:center;gap:10px;">
    <img src="LOGO_URL_PLACEHOLDER" alt="Portrip" 
         style="height:52px;width:auto;filter:brightness(0) invert(1);" />
  </div>
  <div style="display:flex;align-items:center;gap:2rem;flex-wrap:wrap;">
    <a href="#" style="color:rgba(255,255,255,.85);font-family:'Outfit',sans-serif;
       font-size:.95rem;font-weight:500;text-decoration:none;">Sobre nós</a>
    <a href="#" style="color:rgba(255,255,255,.85);font-family:'Outfit',sans-serif;
       font-size:.95rem;font-weight:500;text-decoration:none;">Destinos</a>
    <a href="#" style="color:rgba(255,255,255,.85);font-family:'Outfit',sans-serif;
       font-size:.95rem;font-weight:500;text-decoration:none;">Serviços</a>
    <a href=\"""" + WA_BASE + """\" target="_blank"
       style="background:#F59E0B;color:#0B1F3A;font-family:'Outfit',sans-serif;
       font-weight:700;font-size:.88rem;padding:10px 22px;border-radius:50px;
       text-decoration:none;display:inline-block;">&#128172; Pedir Cotação</a>
  </div>
</div>
"""

hero_badge_html = """
<div style="display:inline-flex;align-items:center;gap:8px;
  background:rgba(245,158,11,.22);border:1px solid rgba(245,158,11,.4);
  color:#FCD34D;padding:8px 18px;border-radius:50px;
  font-size:.82rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
  font-family:'Outfit',sans-serif;margin-bottom:1.5rem;backdrop-filter:blur(10px);">
  &#9992; Agência de Viagens
</div>
"""

hero_stats_html = f"""
<div class="portrip-stats" style="margin-top:2.5rem;">
  <div>
    <span class="portrip-stat-num">500+</span>
    <span class="portrip-stat-label">Clientes felizes</span>
  </div>
  <div class="portrip-stat-div"></div>
  <div>
    <span class="portrip-stat-num">50+</span>
    <span class="portrip-stat-label">Destinos</span>
  </div>
  <div class="portrip-stat-div"></div>
  <div>
    <span class="portrip-stat-num">5&#9733;</span>
    <span class="portrip-stat-label">Avaliação média</span>
  </div>
</div>
"""

sections.append(section(
    [col([
        html_w(hero_logo_html),
        html_w(hero_badge_html),
        heading("O seu próximo destino", "h1", "left", WHITE, 62, "900", "Outfit"),
        heading("<em>começa aqui</em>", "h2", "left", GOLD_LT, 54, "500", "Playfair Display",
                italic=True,
                extra={"_margin":{"unit":"px","top":"-16","right":"0",
                                  "bottom":"16","left":"0","isLinked":False}}),
        text_editor(
            "<p>Criamos viagens personalizadas e inesquecíveis para si.<br/>"
            "Atendimento humano, preços justos e experiências únicas.</p>",
            "rgba(255,255,255,0.85)", 18,
            extra={"_margin":{"unit":"px","top":"0","right":"0",
                              "bottom":"32","left":"0","isLinked":False}}),
        # Buttons row (inner section)
        inner_section([
            inner_col([button("&#128172; Pedir Cotação Grátis", WA_BASE,
                              GREEN_WA, WHITE, "left", 17, 34, 17)], 50),
            inner_col([button("&#127757; Ver Destinos", "#destinos",
                              "rgba(255,255,255,0.15)", WHITE, "left", 17, 34, 17,
                              extra={"border_border":"solid",
                                     "border_color":"rgba(255,255,255,0.5)",
                                     "border_width":{"unit":"px","top":"2","right":"2",
                                                     "bottom":"2","left":"2","isLinked":True}})], 50),
        ], extra={"gap":"no"}),
        html_w(hero_stats_html),
    ])],
    extra={
        "background_background": "classic",
        "background_image": {"url": IMG_HERO, "id": "", "alt": "", "source": "library"},
        "background_size": "cover",
        "background_position": "center center",
        "background_overlay_background": "classic",
        "background_overlay_color": "rgba(11,31,58,0.78)",
        "height": "100vh",
        "content_position": "middle",
        "stretch_section": "section-stretched",
        "padding": {"unit": "px","top":"36","right":"60","bottom":"80","left":"60","isLinked":False},
    }
))

# ── 2: SOCIAL PROOF BAR ───────────────────────────────────────────────────────
proof_html = """
<div class="portrip-proof-wrap">
  <div class="portrip-proof-item"><span>&#127775;</span> Atendimento Personalizado</div>
  <div class="portrip-proof-dot"></div>
  <div class="portrip-proof-item"><span>&#9992;&#65039;</span> Passagens Aéreas</div>
  <div class="portrip-proof-dot"></div>
  <div class="portrip-proof-item"><span>&#127968;</span> Hotéis Selecionados</div>
  <div class="portrip-proof-dot"></div>
  <div class="portrip-proof-item"><span>&#128506;&#65039;</span> Roteiros Exclusivos</div>
  <div class="portrip-proof-dot"></div>
  <div class="portrip-proof-item"><span>&#128176;</span> Melhores Preços</div>
</div>
"""

sections.append(section(
    [col([html_w(proof_html)])],
    extra={
        "background_background": "classic",
        "background_color": NAVY,
        "padding": {"unit":"px","top":"20","right":"30","bottom":"20","left":"30","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 3: SOBRE ─────────────────────────────────────────────────────────────────
sobre_img_html = f"""
<div style="position:relative;border-radius:18px;overflow:hidden;
     box-shadow:0 20px 60px rgba(0,0,0,.2);">
  <img src="{IMG_SANTORINI}" alt="Santorini, Grécia"
       style="width:100%;height:480px;object-fit:cover;display:block;" />
  <div class="portrip-about-badge">
    <span style="font-size:1.4rem;">&#128188;</span>
    <div>
      <strong>Portrip</strong>
      <small>A sua agência de confiança</small>
    </div>
  </div>
</div>
"""

sections.append(section(
    [
        col([html_w(sobre_img_html)], 50,
            extra={"padding":{"unit":"px","top":"0","right":"32","bottom":"0","left":"0","isLinked":False}}),
        col([
            html_w('<span style="display:inline-block;font-family:Outfit,sans-serif;'
                   'font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;'
                   f'color:{BLUE};background:rgba(26,86,219,.08);padding:5px 16px;'
                   'border-radius:50px;border:1px solid rgba(26,86,219,.18);margin-bottom:12px;">'
                   'Sobre a Portrip</span>'),
            heading("A viagem dos seus sonhos começa com um clique", "h2", "left", NAVY, 34),
            spacer(8),
            text_editor("<p>Na <strong>Portrip</strong>, acreditamos que viajar é muito mais do que "
                        "chegar a um destino — é sobre as memórias que criamos, as culturas que "
                        "descobrimos e as histórias que contamos.</p>", TEXT_LT, 16),
            spacer(4),
            text_editor("<p>Somos uma agência de viagens focada em criar experiências completamente "
                        "personalizadas, desde a escolha do destino até ao último detalhe do roteiro. "
                        "Com a nossa equipa dedicada, o seu próximo destino está apenas a uma mensagem "
                        "de distância.</p>", TEXT_LT, 16),
            spacer(8),
            icon_list([
                ("fas fa-check-circle", "Atendimento humanizado e exclusivo via WhatsApp"),
                ("fas fa-check-circle", "Roteiros 100% personalizados ao seu gosto"),
                ("fas fa-check-circle", "Pacotes com tudo incluído ou à medida"),
                ("fas fa-check-circle", "Suporte durante toda a sua viagem"),
            ], BLUE, BLUE, 15),
            spacer(20),
            button("&#128172; Falar com a nossa equipa",
                   f"https://wa.me/{WA_NUMBER}?text=Ol%C3%A1!%20Quero%20saber%20mais%20sobre%20a%20Portrip"),
        ], 50),
    ],
    extra={
        "background_background": "classic",
        "background_color": GRAY1,
        "padding": {"unit":"px","top":"100","right":"60","bottom":"100","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
        "gap": "no",
    }
))

# ── 4: DESTINOS ───────────────────────────────────────────────────────────────

def dest_card_html(img_url, flag, region, name, desc, wa_msg_encoded):
    return f"""
<div class="portrip-dest-wrap" style="border-radius:14px;overflow:hidden;
     box-shadow:0 8px 24px rgba(0,0,0,.1);background:#fff;margin-bottom:0;">
  <div style="position:relative;">
    <img src="{img_url}" alt="{name}" 
         style="width:100%;height:240px;object-fit:cover;display:block;transition:.4s;" />
    <div class="portrip-dest-overlay">
      <a href="https://wa.me/{WA_NUMBER}?text={wa_msg_encoded}"
         target="_blank"
         style="background:#fff;color:#0B1F3A;font-family:'Outfit',sans-serif;
                font-weight:700;font-size:.88rem;padding:11px 22px;border-radius:50px;
                text-decoration:none;">&#128172; Pedir Cotação</a>
    </div>
  </div>
  <div style="padding:1.2rem 1.4rem;">
    <div style="font-size:.75rem;font-weight:700;text-transform:uppercase;
         letter-spacing:.1em;color:{BLUE};margin-bottom:.4rem;">{flag} {region}</div>
    <h3 style="font-size:1.15rem;font-weight:700;color:{NAVY};
         font-family:'Outfit',sans-serif;margin:0 0 .4rem;">{name}</h3>
    <p style="font-size:.88rem;color:{TEXT_LT};line-height:1.6;
         font-family:'Outfit',sans-serif;margin:0;">{desc}</p>
  </div>
</div>"""

dest_featured_html = f"""
<div style="border-radius:18px;overflow:hidden;box-shadow:0 8px 24px rgba(0,0,0,.12);
     background:#fff;display:grid;grid-template-columns:1.6fr 1fr;margin-bottom:1.5rem;">
  <div class="portrip-dest-wrap" style="border-radius:0;overflow:hidden;position:relative;">
    <img src="{IMG_SANTORINI}" alt="Santorini, Grécia"
         style="width:100%;height:360px;object-fit:cover;display:block;transition:.4s;" />
    <div class="portrip-dest-overlay">
      <a href="https://wa.me/{WA_NUMBER}?text=Ol%C3%A1!%20Tenho%20interesse%20em%20Santorini!%20%F0%9F%87%AC%F0%9F%87%B7"
         target="_blank"
         style="background:#fff;color:#0B1F3A;font-family:'Outfit',sans-serif;
                font-weight:700;font-size:.88rem;padding:11px 22px;border-radius:50px;
                text-decoration:none;">&#128172; Pedir Cotação</a>
    </div>
  </div>
  <div style="padding:2.5rem;">
    <div style="font-size:.75rem;font-weight:700;text-transform:uppercase;
         letter-spacing:.1em;color:{BLUE};margin-bottom:.6rem;">&#127468;&#127479; Europa</div>
    <h3 style="font-size:1.8rem;font-weight:800;color:{NAVY};
         font-family:'Outfit',sans-serif;margin:0 0 .8rem;">Santorini, Grécia</h3>
    <p style="font-size:.95rem;color:{TEXT_LT};line-height:1.7;
         font-family:'Outfit',sans-serif;margin:0 0 1.5rem;">
      Casas brancas, pôr-do-sol inesquecível e o azul infinito do Mediterrâneo.
      O destino mais romântico da Europa.</p>
    <a href="https://wa.me/{WA_NUMBER}?text=Ol%C3%A1!%20Tenho%20interesse%20em%20Santorini!%20%F0%9F%87%AC%F0%9F%87%B7"
       target="_blank"
       style="display:inline-block;background:{BLUE};color:#fff;
              font-family:'Outfit',sans-serif;font-weight:700;font-size:.9rem;
              padding:12px 24px;border-radius:50px;text-decoration:none;">
      &#128172; Quero ir para Santorini</a>
  </div>
</div>
"""

dest_custom_html = f"""
<div style="background:linear-gradient(135deg,{NAVY},{NAVY2});border-radius:14px;
     height:100%;min-height:320px;display:flex;align-items:center;justify-content:center;
     padding:2rem;box-shadow:0 8px 24px rgba(0,0,0,.15);">
  <div style="text-align:center;color:#fff;">
    <div style="font-size:3rem;margin-bottom:1rem;">&#127758;</div>
    <h3 style="font-size:1.2rem;font-weight:700;font-family:'Outfit',sans-serif;
         margin:0 0 .8rem;">Tem outro destino em mente?</h3>
    <p style="font-size:.88rem;opacity:.8;line-height:1.6;font-family:'Outfit',sans-serif;
         margin:0 0 1.5rem;">
      Trabalhamos com destinos em todo o mundo. Diga-nos para onde quer ir!</p>
    <a href="https://wa.me/{WA_NUMBER}?text=Ol%C3%A1!%20Tenho%20um%20destino%20em%20mente%20%F0%9F%8C%8E%20Pode%20ajudar-me?"
       target="_blank"
       style="display:inline-block;background:{GOLD};color:{NAVY};
              font-family:'Outfit',sans-serif;font-weight:700;font-size:.88rem;
              padding:12px 24px;border-radius:50px;text-decoration:none;">
      &#128172; Falar Connosco</a>
  </div>
</div>
"""

sections.append(section(
    [col([
        *section_header("Destinos em Destaque", "Para onde quer ir?",
                        "Temos pacotes para os destinos mais sonhados do mundo. Não encontra o seu? Peça uma cotação personalizada!"),
        spacer(20),
        html_w(dest_featured_html),
        # Row with 3 destination cards
        inner_section([
            inner_col([html_w(dest_card_html(IMG_PARIS,"&#127467;&#127479;","Europa","Paris, França",
                "A cidade do amor e da luz, repleta de cultura, gastronomia e arte.",
                "Ol%C3%A1!%20Tenho%20interesse%20em%20Paris!%20%F0%9F%87%AB%F0%9F%87%B7"))], 33),
            inner_col([html_w(dest_card_html(IMG_RIO,"&#127463;&#127479;","América do Sul","Rio de Janeiro, Brasil",
                "Praias paradisíacas, Carnaval, Cristo Redentor e Pão de Açúcar.",
                "Ol%C3%A1!%20Tenho%20interesse%20no%20Brasil!%20%F0%9F%87%A7%F0%9F%87%B7"))], 33),
            inner_col([html_w(dest_card_html(IMG_DUBAI,"&#127462;&#127466;","Médio Oriente","Dubai, Emirados",
                "Luxo, arquitetura futurista, deserto e compras num só lugar.",
                "Ol%C3%A1!%20Tenho%20interesse%20em%20Dubai!%20%F0%9F%87%A6%F0%9F%87%AA"))], 34),
        ], extra={"gap":"custom","column_gap":{"unit":"px","size":20,"sizes":[]}}),
        spacer(16),
        inner_section([
            inner_col([html_w(dest_card_html(IMG_BALI,"&#127477;&#127481;&#127473;&#127472;","Ásia","Bali, Indonésia",
                "Templos ancestrais, arrozais em terraço e praias de tirar o fôlego.",
                "Ol%C3%A1!%20Tenho%20interesse%20em%20Bali!%20%F0%9F%87%AE%F0%9F%87%A9"))], 50),
            inner_col([html_w(dest_custom_html)], 50),
        ], extra={"gap":"custom","column_gap":{"unit":"px","size":20,"sizes":[]}}),
    ])],
    extra={
        "background_background": "classic",
        "background_color": WHITE,
        "padding": {"unit":"px","top":"100","right":"60","bottom":"100","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 5: COMO FUNCIONA ─────────────────────────────────────────────────────────
steps_html = """
<div style="display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1fr;
     align-items:stretch;gap:.5rem;">
  <div class="portrip-step">
    <div class="portrip-step-num">01</div>
    <div class="portrip-step-icon">&#128172;</div>
    <h3>Contacta-nos</h3>
    <p>Envie-nos uma mensagem via WhatsApp com o seu destino, datas e número de viajantes.</p>
  </div>
  <div style="display:flex;align-items:center;justify-content:center;
       font-size:1.5rem;color:#1A56DB;opacity:.4;padding:0 8px;">&#10132;</div>
  <div class="portrip-step">
    <div class="portrip-step-num">02</div>
    <div class="portrip-step-icon">&#128203;</div>
    <h3>Recebe a cotação</h3>
    <p>A nossa equipa prepara uma cotação personalizada e detalhada sem qualquer compromisso.</p>
  </div>
  <div style="display:flex;align-items:center;justify-content:center;
       font-size:1.5rem;color:#1A56DB;opacity:.4;padding:0 8px;">&#10132;</div>
  <div class="portrip-step">
    <div class="portrip-step-num">03</div>
    <div class="portrip-step-icon">&#9989;</div>
    <h3>Aprova e reserva</h3>
    <p>Gosta da proposta? Confirmamos tudo e tratamos de cada detalhe por si.</p>
  </div>
  <div style="display:flex;align-items:center;justify-content:center;
       font-size:1.5rem;color:#1A56DB;opacity:.4;padding:0 8px;">&#10132;</div>
  <div class="portrip-step">
    <div class="portrip-step-num">04</div>
    <div class="portrip-step-icon">&#129523;</div>
    <h3>Viaje tranquilo</h3>
    <p>Faça as malas! Estamos disponíveis 24h durante a viagem para qualquer necessidade.</p>
  </div>
</div>
"""

sections.append(section(
    [col([
        *section_header("Processo", "Como funciona?",
                        "Simples, rápido e totalmente personalizado. Em 4 passos a sua viagem está marcada."),
        spacer(20),
        html_w(steps_html),
        spacer(32),
        inner_section([
            inner_col([button("&#128172; Começar a Planear a Minha Viagem",
                              WA_BASE, GREEN_WA, WHITE, "center", 17, 36, 17,
                              extra={"_margin":{"unit":"px","top":"0","right":"auto","bottom":"0","left":"auto","isLinked":False}})], 100),
        ]),
    ])],
    extra={
        "background_background": "classic",
        "background_color": "#FFF8F0",
        "padding": {"unit":"px","top":"100","right":"60","bottom":"100","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 6: SERVIÇOS ───────────────────────────────────────────────────────────────
servicos_html = """
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem;">
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#9992;&#65039;</div>
    <h3>Voos</h3>
    <p>Encontramos as melhores tarifas aéreas para o mundo inteiro, incluindo voos diretos e com escala.</p>
  </div>
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#127968;</div>
    <h3>Hotéis</h3>
    <p>Selecionamos os melhores hotéis adaptados ao seu estilo — económico, conforto ou luxo.</p>
  </div>
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#128230;</div>
    <h3>Pacotes All-Inclusive</h3>
    <p>Pacotes completos com voo, hotel, transfers e atividades incluídas. Zero preocupações.</p>
  </div>
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#128506;&#65039;</div>
    <h3>Roteiros Personalizados</h3>
    <p>Criamos roteiros feitos à medida dos seus gostos, tempo e orçamento disponível.</p>
  </div>
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#128674;</div>
    <h3>Cruzeiros</h3>
    <p>Os melhores cruzeiros pelo Mediterrâneo, Caribe e todo o mundo com as principais companhias.</p>
  </div>
  <div class="portrip-servico">
    <div class="portrip-servico-icon">&#128737;&#65039;</div>
    <h3>Seguros de Viagem</h3>
    <p>Viaje com total tranquilidade com os melhores seguros de viagem adaptados às suas necessidades.</p>
  </div>
</div>
"""

sections.append(section(
    [col([
        *section_header("O que oferecemos", "Os nossos serviços",
                        "Cuidamos de tudo para que só precise de desfrutar.",
                        WHITE, "rgba(255,255,255,0.7)", GOLD_LT),
        spacer(20),
        html_w(servicos_html),
    ])],
    extra={
        "background_background": "classic",
        "background_color": NAVY,
        "padding": {"unit":"px","top":"100","right":"60","bottom":"100","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 7: DEPOIMENTOS ───────────────────────────────────────────────────────────
def depo_card(initials, name, location, stars, quote):
    return f"""
<div class="portrip-depo">
  <div class="portrip-depo-stars">{"&#11088;" * stars}</div>
  <div class="portrip-depo-quote">&ldquo;{quote}&rdquo;</div>
  <div class="portrip-depo-author">
    <div class="portrip-depo-avatar">{initials}</div>
    <div>
      <div class="portrip-depo-name">{name}</div>
      <div class="portrip-depo-loc">{location}</div>
    </div>
  </div>
</div>"""

sections.append(section(
    [col([
        *section_header("Depoimentos", "O que dizem os nossos clientes",
                        "Mais de 500 clientes satisfeitos que voltam sempre a escolher a Portrip."),
        spacer(20),
        inner_section([
            inner_col([html_w(depo_card("MR","Mariana Rodrigues","Lisboa — Santorini, Grécia",5,
                "A Portrip organizou a viagem da minha lua de mel em Santorini ao mais ínfimo detalhe. "
                "Tudo perfeito, do voo ao hotel romântico com vista para o vulcão. Recomendo a 100%!"))], 33),
            inner_col([html_w(depo_card("JS","João Santos","Porto — Dubai, Emirados",5,
                "Atendimento espetacular! Pedi cotação para Dubai e em menos de 24h já tinha tudo preparado. "
                "Preços muito competitivos e suporte fantástico durante toda a viagem. Obrigado!"))], 33),
            inner_col([html_w(depo_card("AC","Ana Carvalho","Braga — Bali, Indonésia",5,
                "Já fiz 3 viagens com a Portrip e não podia estar mais satisfeita. São extremamente "
                "atenciosos, dão atenção a todos os detalhes e o atendimento pelo WhatsApp é super cómodo!"))], 34),
        ], extra={"gap":"custom","column_gap":{"unit":"px","size":20,"sizes":[]}}),
    ])],
    extra={
        "background_background": "classic",
        "background_color": GRAY1,
        "padding": {"unit":"px","top":"100","right":"60","bottom":"100","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 8: CTA FINAL ─────────────────────────────────────────────────────────────
wa_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" style="width:22px;height:22px;vertical-align:middle;margin-right:8px;"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51a12.8 12.8 0 0 0-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>"""

cta_html = f"""
<div style="text-align:center;">
  <div style="display:inline-block;background:rgba(245,158,11,.2);
       border:1px solid rgba(245,158,11,.4);color:#FCD34D;
       padding:6px 18px;border-radius:50px;font-size:.8rem;font-weight:700;
       text-transform:uppercase;letter-spacing:.1em;
       font-family:'Outfit',sans-serif;margin-bottom:1.5rem;">
    &#127757; Oferta especial
  </div>
  <h2 style="font-size:clamp(2rem,4vw,3.2rem);font-weight:800;color:#fff;
       line-height:1.2;margin:0 0 1.2rem;font-family:'Outfit',sans-serif;">
    Pronto para a viagem dos seus sonhos?
  </h2>
  <p style="font-size:1.05rem;color:rgba(255,255,255,.8);max-width:560px;
       margin:0 auto 1.5rem;line-height:1.7;font-family:'Outfit',sans-serif;">
    A cotação é gratuita e sem compromisso. Fale connosco agora via WhatsApp 
    e a nossa equipa responde em menos de 1 hora!
  </p>
  <div class="portrip-cta-features">
    <span>&#10003; Cotação gratuita</span>
    <span>&#10003; Sem compromisso</span>
    <span>&#10003; Resposta em 1h</span>
  </div>
  <a href="{WA_BASE}" target="_blank" rel="noopener"
     style="display:inline-flex;align-items:center;justify-content:center;
            background:linear-gradient(135deg,{GREEN_WA},{GREEN_DK});color:#fff;
            font-family:'Outfit',sans-serif;font-weight:700;font-size:1.15rem;
            padding:22px 50px;border-radius:50px;text-decoration:none;
            box-shadow:0 8px 40px rgba(37,211,102,.45);transition:.3s;
            letter-spacing:.01em;">
    {wa_svg} Peça a sua Cotação Grátis no WhatsApp
  </a>
  <p style="font-size:.85rem;color:rgba(255,255,255,.6);margin-top:1.2rem;
       font-family:'Outfit',sans-serif;">
    &#128241; +351 905 289 97 &nbsp;|&nbsp; Resposta garantida
  </p>
</div>
"""

sections.append(section(
    [col([html_w(cta_html)])],
    extra={
        "background_background": "classic",
        "background_image": {"url": IMG_DEST_BG, "id": "", "alt": "", "source": "library"},
        "background_size": "cover",
        "background_position": "center center",
        "background_overlay_background": "classic",
        "background_overlay_color": "rgba(11,31,58,0.88)",
        "padding": {"unit":"px","top":"120","right":"60","bottom":"120","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ── 9: FOOTER ────────────────────────────────────────────────────────────────
ig_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>"""

footer_html = f"""
<div style="background:#060F1E;padding:60px 0 0;margin:0 -60px;">
  <div style="max-width:1200px;margin:0 auto;padding:0 60px;">
    <div style="display:grid;grid-template-columns:2fr 1fr 1fr 1.5fr;gap:3rem;
         padding-bottom:3rem;border-bottom:1px solid rgba(255,255,255,.08);">
      
      <!-- Brand -->
      <div>
        <div style="display:flex;align-items:center;gap:8px;font-family:'Outfit',sans-serif;
             font-size:1.4rem;font-weight:800;color:#fff;letter-spacing:.08em;margin-bottom:1rem;">
          &#9992; PORTRIP
        </div>
        <p style="font-size:.875rem;color:rgba(255,255,255,.65);line-height:1.7;
             font-family:'Outfit',sans-serif;max-width:260px;margin:0 0 1.5rem;">
          O seu próximo destino começa aqui. Criamos experiências únicas e personalizadas para si.
        </p>
        <div class="portrip-footer-social">
          <a href="{IG_URL}" target="_blank" class="portrip-social-btn" title="Instagram">
            {ig_svg}
          </a>
          <a href="https://wa.me/{WA_NUMBER}" target="_blank" class="portrip-social-btn" title="WhatsApp">
            {wa_svg.replace('style="width:22px;height:22px;vertical-align:middle;margin-right:8px;"','style="width:18px;height:18px;"')}
          </a>
        </div>
      </div>

      <!-- Links -->
      <div>
        <h4 style="color:#fff;font-family:'Outfit',sans-serif;font-size:.95rem;
             font-weight:700;margin:0 0 1rem;">Links Rápidos</h4>
        <ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:.6rem;">
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Sobre nós</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Destinos</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Serviços</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Depoimentos</a></li>
        </ul>
      </div>

      <!-- Destinos -->
      <div>
        <h4 style="color:#fff;font-family:'Outfit',sans-serif;font-size:.95rem;
             font-weight:700;margin:0 0 1rem;">Destinos</h4>
        <ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:.6rem;">
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Santorini, Grécia</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Paris, França</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Dubai, Emirados</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Bali, Indonésia</a></li>
          <li><a href="#" style="color:rgba(255,255,255,.65);font-family:'Outfit',sans-serif;
               font-size:.875rem;text-decoration:none;">Rio de Janeiro, Brasil</a></li>
        </ul>
      </div>

      <!-- Contact -->
      <div>
        <h4 style="color:#fff;font-family:'Outfit',sans-serif;font-size:.95rem;
             font-weight:700;margin:0 0 1rem;">Contacto</h4>
        <a href="https://wa.me/{WA_NUMBER}" target="_blank"
           style="display:inline-flex;align-items:center;color:{GREEN_WA};
                  font-family:'Outfit',sans-serif;font-weight:600;font-size:1rem;
                  text-decoration:none;">
          &#128241; +351 905 289 97
        </a>
        <p style="font-size:.82rem;color:rgba(255,255,255,.5);margin-top:.6rem;
             font-family:'Outfit',sans-serif;line-height:1.6;">
          Disponíveis todos os dias via WhatsApp.<br/>Resposta garantida em menos de 1h.
        </p>
      </div>
    </div>

    <div style="padding:1.5rem 0;display:flex;justify-content:space-between;
         flex-wrap:wrap;gap:.5rem;">
      <p style="font-size:.8rem;color:rgba(255,255,255,.4);
           font-family:'Outfit',sans-serif;margin:0;">
        &copy; 2024 Portrip — Agência de Viagens. Todos os direitos reservados.
      </p>
      <p style="font-size:.8rem;color:rgba(255,255,255,.4);
           font-family:'Outfit',sans-serif;margin:0;">
        Desenvolvido com &#10084;&#65039; para levar o mundo até si.
      </p>
    </div>
  </div>
</div>
"""

sections.append(section(
    [col([html_w(footer_html)])],
    extra={
        "background_background": "classic",
        "background_color": "#060F1E",
        "padding": {"unit":"px","top":"0","right":"60","bottom":"0","left":"60","isLinked":False},
        "stretch_section": "section-stretched",
    }
))

# ═══════════════════════════════════════════════════════════════════════════════
#  ASSEMBLE & EXPORT
# ═══════════════════════════════════════════════════════════════════════════════

template = {
    "version": "0.4",
    "title": "Portrip — Landing Page Agência de Viagens",
    "type": "page",
    "content": sections,
    "page_settings": {
        "template": "elementor_canvas",
        "_wp_page_template": "elementor_canvas",
    }
}

output_path = r"C:\Users\Hellen\.gemini\antigravity\scratch\portrip-site\portrip-elementor-template.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(template, f, ensure_ascii=False, separators=(',', ':'))

print(f"SUCCESS: JSON saved to {output_path}")
print(f"Size: {len(json.dumps(template, ensure_ascii=False)) / 1024:.1f} KB")
print(f"Sections: {len(sections)}")
