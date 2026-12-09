---
layout: single
title: "Enciclopedia"
permalink: /enciclopedia/
ref: enciclopedia
author_profile: false
seo_title: "Enciclopedia della pesca: pesci, canne, mulinelli, esche"
seo_description: "Enciclopedia della pesca: schede su pesci, canne da pesca, mulinelli, esche e tecniche."
---

Schede su pesci, attrezzatura e tecniche di pesca.

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;margin:1.2rem 0">
{% for c in site.data.enciclopedia %}<a href="{{ '/enciclopedia/' | append: c.slug | append: '/' | relative_url }}" style="display:block;padding:1rem;border:1px solid #d9d9d9;border-radius:8px;text-decoration:none;color:inherit"><b>{{ c.titolo }}</b><br><span style="font-size:.9rem;color:#555">{{ c.desc }}</span></a>{% endfor %}
</div>

{% include enciclopedia-lista.html %}