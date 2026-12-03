import re, subprocess, sys
S = '/tmp/claude-0/-home-user-Student-Parttime/99973008-a288-528f-b405-4ac2a7c9a0fa/scratchpad'
h = open(f'{S}/art/index.orig.html', encoding='utf8').read()
css = open(f'{S}/mk/mock.css', encoding='utf8').read()
js = open(f'{S}/mk/mock.js', encoding='utf8').read()
js += '\n' + open('/home/user/Student-Parttime/apps/karteikasten/mock/speak.js', encoding='utf8').read()
G = '/home/user/Student-Parttime/apps/karteikasten/grammar'
gcss = open(f'{G}/grammar.css', encoding='utf8').read()
gjs = open(f'{G}/drills.js', encoding='utf8').read() + open(f'{G}/grammar.js', encoding='utf8').read() + open(f'{G}/wordorder.js', encoding='utf8').read()
gfrag = open(f'{G}/grammar_fragment.html', encoding='utf8').read()


def rep(old, new, n=1):
    global h
    c = h.count(old)
    assert c == n, (c, old[:70])
    h = h.replace(old, new)


rep("</style>\n</head>", css + gcss + "</style>\n</head>")
rep('    <button role="tab" data-v="options" aria-selected="false">Settings</button>',
    '    <button role="tab" data-v="mock" aria-selected="false">Mock test</button>\n    <button role="tab" data-v="grammar" aria-selected="false">Grammar</button>\n    <button role="tab" data-v="options" aria-selected="false">Settings</button>')
rep('<section id="v-options" class="wrap sec" hidden>',
    '<section id="v-mock" class="wrap sec" hidden><div id="mkRoot"></div></section>\n\n<section id="v-grammar" class="wrap sec" hidden>' + gfrag + '</section>\n\n<section id="v-options" class="wrap sec" hidden>')
rep("if(!['learn','progress','words','options'].includes(v))v='learn';",
    "if(!['learn','progress','words','mock','grammar','options'].includes(v))v='learn';")
rep("['learn','progress','words','options'].forEach(x=>$('v-'+x).hidden=x!==v);",
    "['learn','progress','words','mock','grammar','options'].forEach(x=>$('v-'+x).hidden=x!==v);")
rep("if(v==='options')renderOptions();\n}", "if(v==='options')renderOptions();if(v==='mock')renderMock();if(v==='grammar')renderGrammar();\n}")
rep("  try{ref=db.doc('data/users/'+uid+'/state')}catch(e){ref=null;return}",
    "  mkConnect(db,uid);\n  try{ref=db.doc('data/users/'+uid+'/state')}catch(e){ref=null;return}")
rep("/* ---------- boot ---------- */", js + "\n" + gjs + "\n/* ---------- boot ---------- */")
rep("initCaps();\n}\n</script>", "mkBoot();\ninitCaps();\n}\n</script>")
open(f'{S}/art/index.html', 'w', encoding='utf8').write(h)
m = re.findall(r'<script>(.*?)</script>', h, re.S)[-1]
open(f'{S}/art/_check.js', 'w').write(m)
r = subprocess.run(['node', '--check', f'{S}/art/_check.js'], capture_output=True, text=True)
print('assembled', len(h), 'chars; syntax', 'OK' if r.returncode == 0 else r.stderr)
open(f'{S}/site/index.html', 'w', encoding='utf8').write(h)
