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
title = '메시온 CRM 대행 | 솔루션비·대행비 0원'
og_title = 'CRM 운영, 이제 맡기세요. 솔루션비·대행비 0원'
desc = '후기로 쓴 카피, 데이터로 정한 발송까지 메시온이 맡습니다. 카카오·네이버 메시지를 솔루션비·대행비 없이 발송비만으로.'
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
cstrip_i = intro.index('<div class="cstrip"'); cstrip = intro[cstrip_i:intro.index('\n', cstrip_i)].replace('--cd:22s', '--cd:40s')  # crm은 로고 띠를 더 천천히
# 최근 가입 고객사 로고 3곳 추가(crm 페이지만, 12/1): 기존 띠와 같은 양식(clg·clgimg 회색)
_new = ''.join(f'<span class="clg"><img class="clgimg" src="creatives/crm/{f}" alt="{n}"{st}></span>' for f, n, st in [
    ('logo-miamasvin.png', '미아마스빈', ''), ('logo-lagirl.png', '라걸', ''), ('logo-yoonsoo.png', '안녕윤수야', ' style="height:32px"')])
_last = re.findall(r'<span class="clg"><img class="clgimg"[^>]*alt="푸드올로지"[^>]*></span>', cstrip)[0]
cstrip = cstrip.replace(_last, _last + _new)
# 대웅제약 로고는 일부 브라우저(사파리)에서 회색 필터가 안 먹어 색이 남음 → 회색으로 바꾼 사본 사용
cstrip = cstrip.replace('creatives/intro/5257914d04a1.svg', 'creatives/crm/logo-daewoong-gray.svg')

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
