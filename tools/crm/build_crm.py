# crm.html(CRM 대행 소개 페이지) 빌드
# intro.html의 머리(덱 CSS·추적)·상단 바·고객사 로고 띠·상담 폼·스크립트를 그대로 가져오고
# 본문은 tools/crm/body.html, 추가 스타일은 tools/crm/crm.css 에서 읽습니다.
# 실행: 저장소 맨 위에서  python3 tools/crm/build_crm.py
# intro.html 이 바뀌면(덱 CSS·폼) 이 스크립트를 다시 돌려 맞춥니다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(R, *a)
intro = open(P('intro.html'), encoding='utf-8').read()
body = open(P('tools/crm/body.html'), encoding='utf-8').read()
css = open(P('tools/crm/crm.css'), encoding='utf-8').read()

URL = 'https://neosongsanhae.github.io/mesionlanding-embed/crm.html'
title = '메시온 CRM 풀케어 | 솔루션비·대행비 0원 카카오 CRM 대행'
og_title = '솔루션비·대행비 0원, 리뷰 데이터로 설계하는 카카오 CRM'
desc = '자사·경쟁사 후기 분석부터 타겟 분기, 카피·소재 제작, 발송까지 메시온이 전담합니다. 솔루션비와 대행비 없이 보낸 만큼의 발송비만 내시면 됩니다.'
SRC = 'CRM 대행 페이지'

def cut(s, start, end_tok, from_idx=0):
    i = s.index(start, from_idx); j = s.index(end_tok, i) + len(end_tok); return s[i:j]

head = intro[:intro.index('</head>')]
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc, head)
head = re.sub(r'(<meta (?:property|name)="(?:og|twitter):description" content=")[^"]*', lambda m: m.group(1) + desc, head)
head = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + og_title, head)
head = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + '메시온 CRM 대행: ' + og_title, head)
head = head.replace('https://neosongsanhae.github.io/mesionlanding-embed/intro.html', URL)
head = head.replace("page_name:'intro'", "page_name:'crm'")
head = head.replace('{id:"intro",name:"소개서 웹페이지"', '{id:"crm",name:"%s"' % SRC)
head += '<style>\n' + css + '</style>\n'

topbar = cut(intro, '<div class="topbar">', '</div></div>').replace('href="intro.html"', 'href="crm.html"')
pbar = '<div class="pbar"><i id="pfill"></i></div>'
cstrip_i = intro.index('<div class="cstrip"'); cstrip = intro[cstrip_i:intro.index('\n', cstrip_i)].replace('<span class="fk2">주요 고객사</span>', '<span class="fk2">패션·뷰티·헬스케어까지 116개 브랜드가 메시온으로 보냈습니다</span>')
fb_i = intro.index('<div class="ldform" data-pre="b">')
fb_j = intro.index('<div class="lddone">', fb_i); fb_j = intro.index('</div>\n      </div>', fb_j) + len('</div>\n      </div>')
form_b = intro[fb_i:fb_j]
main = body.replace('<!--CSTRIP-->', cstrip).replace('<!--FORM_B-->', form_b)

tail = intro[intro.index('</main>'):]
# AX·영수증·매체 화면 스크립트는 대상 요소가 없으면 바로 끝나므로 그대로 둠. 리드 구분만 바꿈
tail = tail.replace("'소개서 웹페이지'", "'%s'" % SRC)

out = head + '</head>\n<body>\n' + topbar + '\n' + pbar + '\n<main class="deck" id="deck">\n' + main + tail
for bad in ['소개서 웹페이지', '<!--CSTRIP-->', '<!--FORM_B-->']:
    assert bad not in out, bad
open(P('crm.html'), 'w', encoding='utf-8').write(out)
print('crm.html', len(out), 'bytes')
