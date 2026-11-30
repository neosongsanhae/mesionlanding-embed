# 메시온 랜딩 페이지 저장소

메시온 홍보 페이지 모음입니다. `main`에 푸시하면 1~2분 뒤 GitHub Pages에 반영됩니다.
주소: https://neosongsanhae.github.io/mesionlanding-embed/<파일명>

이 저장소는 **공개(public)** 입니다. 슬랙 웹훅 주소, 토큰, 고객 연락처 같은 비밀값은 절대 커밋하지 않습니다.

## 팀원이 처음 시작할 때

1. GitHub 저장소 초대 메일을 수락합니다.
2. Claude 데스크톱 Code 탭에서 작업할 폴더를 열고 이렇게 말합니다.
   > neosongsanhae/mesionlanding-embed 저장소를 받아서 이 폴더에 열어 줘. CLAUDE.md 읽고 시작해.
3. 그다음부터는 바로 고칠 내용을 말하면 됩니다. 예시:
   > intro.html 프로모션 섹션 문구를 "○○"으로 바꿔 줘. 데스크톱이랑 모바일 화면 확인하고 올려 줘.
   > intro.html 고객 후기에 ○○ 브랜드 하나 추가해 줘. 이미지는 첨부한 파일 써.
   > about.html 단가 표에서 ○○ 숫자 고쳐 줘.
   > 지금 올라가 있는 intro.html 모바일 화면 캡처해서 보여 줘.

## 모든 수정에 지키는 순서

1. 작업 전 `git pull` 로 최신본을 받습니다. 다른 사람이 먼저 고쳤을 수 있습니다.
2. 고칩니다.
3. 로컬에서 확인합니다: 저장소 맨 위에서 `python3 -m http.server 8900` 을 띄우고 `http://localhost:8900/<파일명>` 을 데스크톱 폭(1440)과 모바일 폭(390)에서 봅니다. 가로 스크롤이 생기지 않는지, 콘솔 오류가 없는지 봅니다.
4. 커밋 전 `git diff` 로 내가 바꾸려던 부분만 바뀌었는지 확인합니다. 작업 중 만든 캡처·임시 파일은 커밋하지 않습니다.
5. 커밋 메시지는 한국어로 무엇을 바꿨는지 짧게 씁니다. `git push` 후 실제 주소에서 바뀐 내용이 보이는지 확인합니다.

## 페이지별 메모

| 파일 | 용도 | 주의 |
|---|---|---|
| `intro.html` | 소개서(PDF)를 웹으로 옮긴 범용 소개 페이지 | **직접 고치지 말 것.** 아래 "intro.html 고치는 법" |
| `about.html` | 문서형 메시온 소개(용어 사전·참고 자료) | 틀린 문장만 최소로 고치고, 원문을 지우거나 통째로 다시 쓰지 않음. 홈 버튼은 들어오기 전 랜딩으로 돌아가는 스크립트가 있음 |
| `index-general.html` | 범용 랜딩 | `id="guide"` 섹션과 하단 자동 스크롤 스크립트는 링크드인 회신 링크용이라 **절대 삭제 금지** |
| `index.html` | 기본형 랜딩 | 네이버 버전 수정은 여기 말고 `index-naver.html` 에서만 |
| `index-naver.html`, `index-app.html`, `index-kisa.html`, `index-price.html` | 버전별 랜딩 | |
| `crm.html` | CRM 대행 소개(리뷰 기반·브랜드 맞춤·솔루션비 0원·호스팅사 연동) | **직접 고치지 말 것.** 본문 `tools/crm/body.html`, 스타일 `tools/crm/crm.css` 고친 뒤 `python3 tools/crm/build_crm.py`. 머리·폼·로고 띠는 intro.html에서 가져오므로 intro를 다시 빌드하면 이것도 다시 빌드 |
| `ax-promo.html`, `ax-receipt.html` | AX 출시 프로모션·기업별 발송비 영수증 | `ax-receipt.html` 의 AX 화면 블록은 `intro.html` 빌드가 가져다 씀. 고치면 intro도 다시 빌드 |
| `creatives/` | 이미지 | intro 이미지는 `creatives/intro/`, 카카오톡·네이버 공식 앱 로고는 `creatives/axp/a1207eb6a9.webp`·`40a22b9f91.webp` |

## intro.html 고치는 법

`intro.html` 은 손으로 쓴 파일이 아니라 스크립트가 만들어 내는 결과물입니다. `intro.html` 을 직접 고치면 다음 빌드 때 덮어써져 사라집니다.

- 원본: `tools/intro/mesion_intro_deck.html` (소개서 덱, 22장. PDF와 같은 내용)
- 빌드 스크립트: `tools/intro/build_intro.py` (파이썬 기본 모듈만 씀)
- 실행: 저장소 맨 위에서 `python3 tools/intro/build_intro.py` 한 줄이면 `intro.html` 과 `creatives/intro/` 이미지가 다시 만들어집니다.

무엇을 어디서 고치나:
- **덱 문구 자체**(소개서와 웹 둘 다 바뀌어야 하는 것): `mesion_intro_deck.html` 의 해당 `<section aria-label="...">` 을 고친 뒤 빌드.
- **웹에서만 다른 것**(배치·애니메이션·웹 전용 문구): `build_intro.py` 를 고친 뒤 빌드. 스크립트 안에서 덱 섹션을 빼거나(`SKIP`), 합치거나, 문구를 바꾸는 코드가 주석과 함께 있습니다.
- 공유(오픈그래프) 제목·설명·이미지: `build_intro.py` 의 `title`·`desc`·`og_title`·`og_img`. 공유 이미지는 `tools/intro/og-intro.html` 을 1200×630으로 캡처해 `creatives/og-intro.png` 로 저장하고, 바꾸면 `og_img` 끝의 `?v=` 숫자를 올립니다(카카오톡·링크드인 캐시 갱신용).
- 스크립트가 만드는 웹 전용 요소: 매체 3곳 휴대폰 목업 섹션(`PHONE_H2`), AX 4단계 자동 넘김(ax-receipt에서 가져옴), 비용 비교 영수증, 고객사·투자사 로고 띠, 상단 "상담 신청하기" 팝업과 문의 장 신청 폼.

## 공유(오픈그래프) 정보

카카오톡·링크드인에 링크를 붙였을 때 뜨는 제목·설명·이미지입니다. 버전마다 자기 첫 화면 문구에 맞춰 둡니다.
- intro.html: `tools/intro/build_intro.py` 의 `title`·`desc`·`og_title`·`og_img` (위 참고)
- 나머지 버전: `tools/og/set_meta.py` 의 표를 고친 뒤 `python3 tools/og/set_meta.py`. head의 제목·설명·OG·트위터 태그만 다시 쓰고 본문은 건드리지 않습니다.
- 공유 이미지(1200×630): 원본은 `tools/og/make_og.py` 의 문구 표 → `python3 tools/og/make_og.py` → 로컬 서버를 띄운 상태에서 `node tools/og/shot.mjs og-이름` 으로 `creatives/og-이름.png` 저장. `og.png`(네이버)·`og-kisa.png`·`og-ax-promo.png` 는 따로 만든 이미지라 이 스크립트로 다시 만들지 않습니다.
- 이미지를 바꾸면 `set_meta.py` 의 `V` 숫자(또는 intro의 `?v=`)를 올려야 카카오톡·링크드인이 예전 이미지를 계속 보여 주지 않습니다.

## 신청 폼(리드)

- 모든 랜딩의 신청 폼은 같은 구글 시트로 보냅니다(`LEAD_ENDPOINT`, 앱스스크립트). intro는 `src: '소개서 웹페이지'`, 카톡 채널 친구 수 구간은 `kf` 로 보냅니다.
- **실제 주소로 테스트 전송하지 않습니다.** 시트에 줄이 생기고 슬랙 알림이 갑니다. 폼 동작은 브라우저 자동화에서 전송 요청을 가로채서 확인합니다.
- 시트 칸을 바꿔야 하면 앱스스크립트를 고쳐야 하므로 Neo에게 요청합니다(이 저장소에 없음).

## 문구 규칙

- 존댓말(합쇼체), 번역투·AI 티 없이 자연스러운 한국어. 줄 바꿈은 문장이나 의미 단위로.
- em dash(—) 쓰지 않음.
- "도달 100%", "모든 고객에게 닿음" 같은 과장 금지. 발송 대상 조건으로 씁니다.
- 비회원 발송이 "종료된다·바뀐다"는 문구 금지(사실 아님).
- 단가 3층: 정가 22/25/10원, 상시 20/22원(브랜드메시지 친구/비친구)·스마트 톡톡 광고성 4원·정보성 3원·알림톡 4.5원, 프로모션 16/22/4원. 할인율은 정가 기준. 프로모션 대상은 카카오톡 채널 친구 20만 명 이상 브랜드.
- 요청받지 않은 설명 문구·각주·로고를 마음대로 더하거나 바꾸지 않습니다.
