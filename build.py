from html import escape
from pathlib import Path
import json, re
from xml.sax.saxutils import escape as xml_escape
ROOT=Path(__file__).parent
URL="https://blood-programming-language.github.io"
ORG="https://github.com/blood-programming-language"
CAT=json.loads((ROOT/"repositories.json").read_text())
pages={}
def link(url,label):return f'<a href="{escape(url,quote=True)}">{escape(label)}</a>'
def public_path(path):
    return "/" if path == "/" else "/" + path.strip("/").replace("/", "-") + ".html"
def add(path,title,description,body):pages[path]=(title,description,body)
cards=''.join(f'<article><h2>{link("/libraries/"+r["name"]+"/",r["name"])}</h2><p>{escape(r["description"])}</p><small>Experimental community project</small></article>' for r in CAT)
add("/", "Blood Programming Language — Community Developer Tools","Independent Blood language libraries, editor tooling, MCP, Python interoperability and migration examples.", '<section class="hero"><div><p class="eyebrow">INDEPENDENT OPEN SOURCE</p><h1>Build with the Blood programming language.</h1><p>Explore experimental community tools for model context protocol, Python interop, WebAssembly and agent workflows. Start small, verify results, contribute safely.</p><a class="button" href="/libraries/">Explore projects</a> <a class="button secondary" href="/guides/getting-started/">Getting started</a></div><img src="/assets/logo.webp" width="320" height="320" alt="Crimson community Blood code emblem"></section><h2>Project catalog</h2><div class="cards">'+cards+'</div>')
add("/libraries/","Blood language libraries and tools","Explore community Blood language packages, examples, and developer integrations.",'<h1>Libraries and developer tools</h1><p>Each entry documents its actual scope and verification command. These are independent experimental projects; consult each repository for release status.</p><div class="cards">'+cards+'</div>')
for r in CAT:
    n=r['name'];repo=link(ORG+'/'+n,n+' repository') if r['existing'] else 'Proposed repository; link added after publication.'
    add('/libraries/'+n+'/', n+' — Blood programming language',r['description'],f'<h1>{escape(n)}</h1><p>{escape(r["description"])}.</p><p class="tag">Independent · experimental</p><h2>Verification</h2><pre><code>{escape(r["verify"])}</code></pre><h2>When should I use it?</h2><p>{escape(r["description"])}.</p><h2>Limits</h2><p>{escape(r["limits"])}</p><h2>Project source</h2><p>{repo}</p><p>{link("/libraries/","All community projects")}</p>')
guides={
"getting-started":("Getting started with Blood","Use the upstream installation instructions and check the compiler version.","Get the pinned compiler from upstream Releases. The local ecosystem bundle includes Blood 0.0.28 for Linux x86-64. Blood is pre-alpha; review the version before using it.","blood --version\nblood new hello\ncd hello\nblood check\nblood test","blood-mcp"),
"mcp":("Build an MCP server in Blood","Build a small MCP tool with the upstream package rather than a custom JSON parser.","The community MCP example exposes greet and allowlisted file_read tools. Register the compiled binary absolute path in a compatible client; protocol behavior comes from upstream pkg/mcp.","blood check\nblood test\nblood build -o blood_mcp\npython3 test_stdio.py ./blood_mcp","blood-mcp"),
"python":("Call Blood from Python","Use a scalar native function through Python ctypes.","The sample adds integers and floating-point values and measures UTF-8 byte length via ctypes. The wheel wrapper is not published to PyPI and requires the native library.","blood build blood_python --emit cdylib --emit-header blood_python.h -o libblood_python.so\npython3 -m unittest discover -v","blood-python"),
"migration":("Migrate code to Blood incrementally","Scan a workspace and generate verified arithmetic-only Python ports.","Keep the source project intact. The converter accepts a restricted AST subset and emits generated parity vectors. Do not treat generated examples as whole-application equivalence.","python3 scan.py /path/to/source\npython3 migrate.py /path/to/source /new/output --compiler blood","blood-migrate"),
"wasm":("Run Blood WebAssembly locally","Compile with the local Blood compiler and run in a browser worker.","The editor starts a localhost server and imports only minimal WASI capabilities. Never host the compiler service publicly without a separate reviewed isolation design.","python3 server.py","blood-playground"),
"capabilities":("Capability policies for Blood agents","Use explicit policy boundaries and offline verification.","A path-string validator and Python tool allowlist are application-level controls. They cannot replace kernel isolation for untrusted code.","blood check\nblood test\nblood lint","blood-sandbox"),
}
for slug,(title,desc,intro,cmd,repo) in guides.items():
 add("/guides/"+slug+"/",title,desc,f"<h1>{escape(title)}</h1><p>{escape(desc)}</p><p>{escape(intro)}</p><h2>From the project directory</h2><pre><code>{escape(cmd)}</code></pre><p>{link('/libraries/'+repo+'/',repo+' reference')} · {link('https://github.com/anomalyco/blood','Upstream compiler')}</p>")
add("/support/","Support independent Blood community development","Sponsor maintenance, reproducible testing and useful developer guides.","<h1>Support the community</h1><p>Help fund maintenance, compatibility testing, developer documentation and reproducible benchmarks. Sponsorship never changes catalog rankings.</p><p>"+link("https://github.com/sponsors/CodesbyFebin","Sponsor @CodesbyFebin")+" · "+link(ORG,"GitHub organization")+"</p>")
add("/about/","About the Blood Community Libraries","Independent Blood programming language community maintained by CodesbyFebin.","<h1>About this community</h1><p>Maintained by CodesbyFebin. Unofficial and independent of Anomaly. No guarantee of production readiness, performance, adoption or search ranking.</p><p>"+link("https://github.com/anomalyco/blood","Upstream Blood")+" · "+link("https://github.com/CodesbyFebin","Maintainer profile")+"</p>")
for path,(title,desc,body) in pages.items():
 canonical=URL+public_path(path)
 nav=' '.join(link(p,t) for p,t in [('/','Home'),('/libraries/','Libraries'),('/guides/getting-started/','Guides'),('/support/','Support'),('/about/','About')])
 guide_nav=' · '.join(link('/guides/'+s+'/',g[0]) for s,g in guides.items())
 structured={"@context":"https://schema.org","@type":"WebSite","url":URL+"/","name":"Blood Programming Language Community","publisher":{"@type":"Organization","name":"Blood Programming Language Community","url":ORG,"founder":{"@type":"Person","name":"CodesbyFebin","url":"https://github.com/CodesbyFebin"}}}
 # Only factual page-level metadata. No invented ratings or FAQ rich-result promises.
 html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc,quote=True)}"><link rel="canonical" href="{canonical}"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(desc,quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{URL}/assets/logo.webp"><meta property="og:image:alt" content="Community Blood code emblem"><meta name="twitter:card" content="summary"><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{json.dumps(structured)}</script></head><body><a class="skip" href="#content">Skip to content</a><header><a class="brand" href="/">Blood <span>Community</span></a><nav aria-label="Main navigation">{nav}</nav></header><main id="content">{body}</main><footer><nav aria-label="Guides">{guide_nav}</nav><p>Independent community · Experimental tooling · {link(ORG,"GitHub")} · {link("/llms.txt","Agent index")}</p></footer></body></html>'''
 html=re.sub(r'(?<=href=")/[^"#?]*/', lambda m: public_path(m.group()),html)
 html=html.replace("/assets/logo.webp","/logo.webp")
 p=ROOT/("index.html" if path=="/" else public_path(path).lstrip("/"));p.write_text(html)
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{xml_escape(URL+public_path(p))}</loc></url>" for p in pages)+"</urlset>")
(ROOT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+URL+"/sitemap.xml\n")
(ROOT/"llms.txt").write_text("# Blood Programming Language Community\n\n> Independent, experimental Blood language developer tools.\n\n## Project references\n"+"\n".join(f"- [{r['name']}]({URL}/libraries-{r['name']}.html): {r['description']}" for r in CAT)+"\n")
(ROOT/"llms-full.txt").write_text("# Blood Programming Language Community\n\n"+json.dumps(CAT,indent=2)+"\n")
(ROOT/".nojekyll").touch()
print(f"Generated {len(pages)} static pages")
