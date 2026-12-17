# ⚙️ Dotfiles & Dev Setup

내 개발 환경(macOS, WSL/Linux, Windows, AI CLI, Vim 등) 설정을 관리하기 위한 개인 저장소입니다.
어떤 컴퓨터(Mac, WSL 등)에서든 `git clone` 후 각 도구의 `install.sh`만 실행하면 즉시 동일한 개발 환경이 세팅됩니다.

---

## 📂 Directory Structure

```text
dotfiles/
├── README.md             # 저장소 가이드 및 단축키/기능 문서
├── AGENTS.md             # 🤖 AI 에이전트(Gemini) 전역 개발 및 자동 테스트 지침
├── install.sh            # 🚀 macOS / WSL / Linux 원클릭 자동 설치 스크립트
├── install.bat           # 🚀 Windows CMD 원클릭 자동 설치 배치 파일
├── install.ps1           # 🚀 Windows PowerShell 전체 설치 스크립트
├── lib/                  # 🧰 설치 스크립트 공통 헬퍼 (링크 생성 및 비파괴 백업)
│   ├── common.sh         # macOS/WSL/Linux용 link_file, backup_existing
│   └── common.ps1        # Windows용 Install-Link (Symlink → Junction/Copy Fallback)
├── shell/                # 🐚 셸(zsh / bash / PowerShell / CMD) 설정 모듈
│   ├── install.sh        # macOS/WSL 심볼릭 링크 연결
│   ├── install.ps1       # Windows PowerShell $PROFILE & CMD doskey 매크로 자동 등록
│   ├── aliases.sh        # 🌟 macOS & WSL 공통 별칭(Aliases)
│   ├── aliases.ps1       # 🌟 Windows PowerShell 별칭
│   ├── macros.doskey     # 🌟 Windows CMD doskey 매크로
│   ├── .zshrc            # macOS zsh 설정 (경로, vi 모드, git prompt 등)
│   └── .bashrc           # WSL/Linux bash 설정
├── macos/                # 🍎 macOS 전용 설정 디렉터리
├── wsl/                  # 🐧 WSL 전용 설정 디렉터리
├── antigravity/          # Antigravity CLI 설정 및 상태바
│   ├── install.sh        # macOS/WSL 설치 및 설정 병합 스크립트
│   ├── install.ps1       # Windows 설치 및 settings.json 병합 스크립트
│   ├── merge_settings.py # 🌟 크로스 플랫폼 settings.json 3단계 Deep Merge 유틸리티
│   ├── config.json       # 🌟 공통 기본 설정 (새 기능/설정 추가 시 여기만 수정)
│   ├── config.mac.json   # macOS 전용 오버라이드
│   ├── config.wsl.json   # WSL/Linux 전용 오버라이드
│   ├── config.win.json   # Windows 전용 오버라이드 (python3 -> python)
│   ├── statusline.py     # 상태바 스크립트 (컨텍스트 및 모델 / Gemini / 서드파티 사용량)
│   └── rules.md          # Antigravity 전역 룰
└── vim/                  # Vim & IdeaVim 통합 설정
    ├── install.sh        # macOS/WSL 심볼릭 링크 자동 생성
    ├── install.ps1       # Windows 홈 디렉터리 링크/복사/정션 생성
    ├── .vimrc            # Vim 메인 진입점 (OS 감지 클립보드 연동)
    ├── .ideavimrc        # IntelliJ / JetBrains IdeaVim 전용 설정
    └── .vim/
        ├── options.vim   # 에디터 전역 옵션 (set, lets 통합)
        ├── keymaps.vim   # 단축키 및 축약어 (mappings, abbrevs 통합)
        ├── ui.vim        # 하이라이트 및 상태바 (highlights, statusline 통합)
        ├── functions.vim # 유틸리티 함수 및 커스텀 커맨드 (:Vrc 등)
        ├── autocmds.vim  # augroup 기반 전역 이벤트
        ├── autoload/     # 필요 시 로딩되는 공용 함수 (clipboard.vim: 클립보드, pairs.vim: smart Enter, tagcomplete.vim: 태그 자동 닫기)
        ├── ftplugin/     # 언어별 지연 로딩 (HTML, React, Java 등)
        ├── plugin/       # 커스텀 유틸리티 플러그인들
        └── snippets/     # 코드 스켈레톤 템플릿 파일들
```

---

## 🚀 빠른 시작 (설치 방법)

macOS, WSL(Linux), Windows(CMD/PowerShell)를 모두 지원하며, OS를 자동 감지하여 기존 설정을 백업한 뒤 안전하게 설치합니다.

**백업 규칙** (`lib/common.sh`, `lib/common.ps1`)
- 기존 파일이 있으면 `<파일>.bak`으로 옮깁니다. `.bak`이 이미 있으면 **덮어쓰지 않고** `<파일>.bak.<YYYYmmdd-HHMMSS>`로 새로 만듭니다.
- 이미 올바르게 연결된 항목은 건너뛰므로 여러 번 실행해도 안전합니다 (저장소를 심볼릭 링크 경로로 실행해도 동일).
- 저장소를 옮긴 뒤 남은 깨진 심볼릭 링크는 데이터가 없으므로 백업 없이 제거 후 다시 연결합니다.

> ⚠️ `shell/install.sh`는 기존 `~/.bashrc`를 백업하고 저장소의 `.bashrc`로 교체합니다.
> 기본 설정(히스토리, bash-completion, nvm)은 포함되어 있으며, 머신별 설정은 `~/.bashrc.local`(zsh는 `~/.zshrc.local`)에 작성하세요.

### 🍎 macOS & 🐧 WSL / Linux

```bash
# 1. 저장소 클론
git clone https://github.com/typoscript/dotfiles.git ~/dotfiles
cd ~/dotfiles

# 2. 전체 원클릭 자동 설치
./install.sh

# 또는 원하는 모듈만 개별 설치 가능:
# ./shell/install.sh        # 셸 설정 (macOS: ~/.zshrc, WSL: ~/.bashrc)
# ./vim/install.sh          # Vim & IdeaVim 설정
# ./antigravity/install.sh  # Antigravity CLI 상태바 및 설정
```

### 🪟 Windows (CMD 또는 PowerShell)

```cmd
:: 1. 저장소 클론 및 이동
git clone https://github.com/typoscript/dotfiles.git %USERPROFILE%\dotfiles
cd /d %USERPROFILE%\dotfiles

:: 2. 전체 원클릭 자동 설치 (CMD 실행 시)
install.bat

:: 또는 PowerShell에서 실행 시:
:: powershell -ExecutionPolicy Bypass -File .\install.ps1
```

> 💡 Windows에서 관리자 권한·개발자 모드가 꺼져 있으면 심볼릭 링크 대신 파일 복사로 설치됩니다. 이 경우 추후 `git pull` 후 `install.bat`을 한 번 더 실행하면 변경 사항이 안전하게 반영됩니다.

---

## 📝 Vim & IdeaVim 상세 가이드

Vim 표준 디렉터리 구조를 준수하며, 파일타입별 지연 로딩(Lazy Loading) 및 OS별 클립보드 동기화를 지원합니다.

### 1. 주요 특징
- **크로스 플랫폼 클립보드**: 
  - Windows: 네이티브 클립보드(`unnamed,unnamedplus`) 자동 연동
  - WSL: `clip.exe` 연동으로 Windows 클립보드 복사. 텍스트를 UTF-16LE로 변환해 stdin으로 넘기므로 한글이 깨지지 않고 큰 yank도 안전 (`autoload/clipboard.vim`)
  - `+clipboard`가 없는 터미널 Vim에서도 `:ShowCurrentFilePath`, `:CopyCurrentFileName`이 시스템 클립보드(clip.exe / pbcopy / wl-copy / xclip)로 복사
  - macOS: `pbcopy`/`pbpaste`(`unnamed,unnamedplus`)와 자동 연동
- **IdeaVim 연동**: IntelliJ, WebStorm 등 JetBrains IDE에서도 동일한 에디터 경험 제공 (`~/.ideavimrc`)
- **버퍼 누적 방지**: `augroup`을 적용하여 `:source ~/.vimrc` 실행 시 이벤트가 중복 실행되지 않음
- **한글 인코딩 자동 감지**: UTF-8이 아닌 파일은 `cp949`(euc-kr)로 열고, 상태바에 실제 파일 인코딩을 표시 (`fileencodings=ucs-bom,utf-8,cp949,latin1`)

### 2. 주요 단축키 (Leader Key: `<Space>`)

| 모드 | 단축키 | 설명 |
| :--- | :--- | :--- |
| **Normal** | `<Space>e` | Netrw 파일 탐색기 토글 (`:Lex`) |
| **Normal** | `-` | 현재 파일이 위치한 디렉터리를 Netrw로 열기 |
| **Normal** | `<Space>nh` | 검색 하이라이트 끄기 (`:noh`) |
| **Normal** | `<Space>l` / `<Space>nl` | 공백/탭/개행 특수문자 표시 켜기 / 끄기 |
| **Normal** | `<Space>qq` / `<Space>qa` | 창 닫기 (`:q`) / 전체 종료 (`:confirm qa`, 저장 안 된 버퍼가 있으면 저장 여부 확인) |
| **Insert** | `jk` | Normal 모드로 복귀 (`<Esc>`) |
| **Insert** | `<C-e>` | 줄 끝으로 이동 (Vim / IdeaVim 공통) |
| **Normal** | `d_` | 클립보드(레지스터)를 오염시키지 않고 현재 줄 삭제 |
| **Normal** | `Y` | 현재 커서부터 행 끝까지 복사 (`y$`) |
| **Normal** | `sw"` / `sw'` / `sw(` / `sw[` / `sw{` | 현재 단어를 따옴표/괄호로 감싸기 (`ciw`) |
| **Normal** | `sa"` / `sa'` / `sa(` / `sa[` / `sa{` | 공백 포함 단어를 따옴표/괄호로 감싸기 (`caw`) |
| **Normal** | `<C-h>` / `<C-j>` / `<C-k>` / `<C-l>` | 창(Window) 간 이동 |
| **Normal** | `<Left>` / `<Down>` / `<Up>` / `<Right>` | 창 크기 조절 |
| **Normal / Visual** | `<Space>x` | 체크리스트 토글 (`[ ]` ↔ `[x]`) 또는 선택 영역 체크박스 변환 |
| **Normal / Visual** | `<Space>//` | 현재 줄 또는 선택 영역 주석 추가 (HTML/CSS 등은 `<!-- -->`, `/* */`로 줄마다 닫음) |
| **Normal / Visual** | `<Space>??` | 현재 줄 또는 선택 영역 주석 제거 |

### 3. 코드 스니펫 및 약어 (Snippets)

| 단축키 / 약어 | 모드 | 설명 |
| :--- | :--- | :--- |
| `snp.html` | Normal | HTML5 기본 스켈레톤 템플릿 삽입 |
| `snp.java` | Normal | Java 기본 클래스 스켈레톤 템플릿 삽입 |
| `snp.rfc` | Normal | React Functional Component 템플릿 삽입 |
| `:vrc` | Command | 새 탭에서 `~/.vimrc` 열기 |
| `:th <명령어>` | Command | 새 탭에서 도움말 열기 (`:tab help`) |
| `:vt <명령어>` | Command | 명령 앞에 `vert` 붙이기 (예: `:vt new`, `:vt sb 2`) |
| `qq` | Command | `:` 명령줄 입력 취소 (검색 `/` `?`에서는 그대로 입력됨) |
| `:Compile` | Command | 현재 파일 저장 후 해당 언어 런타임/컴파일러로 실행 |
| `sysout` / `sout` + `<Space>`/`<Tab>` | Insert | Java 파일에서 `System.out.println();`로 확장 (커서 괄호 내부 위치, 단어로 입력했을 때만) |
| `<Enter>` / `<Tab>` | Insert | HTML / React 파일에서 열린 태그 직후 닫는 태그 자동 완성 (개행 블록 / 인라인). TSX/JSX에서 `Array<string>` 같은 제네릭은 무시 |
| `<Enter>` | Insert | 빈 괄호 쌍 `{}` `()` `[]` 사이에서 블록 열기 (모든 파일, HTML/React/Markdown 포함) |
| `<Enter>` | Insert | Markdown/텍스트 파일에서 체크리스트(`- [ ]`) 자동 개행 및 빈 항목 정리 |

---

## 🖥️ Antigravity CLI 설정 및 Statusline

### 1. 완전 자동 승인 (Auto-approve) 모드
프롬프트 실행 시마다 반복되는 터미널 명령어 실행 수락 팝업을 건너뛰고 자율적으로 실행되도록 설정되어 있습니다:
- `toolPermission: "always-proceed"`: 도구 실행 권한 프롬프트 자동 패스
- `agentMode: "auto"`: 자율 실행 모드
- `permissions.allow: ["command(*)"]`: 터미널 명령어 전체 자동 승인

`merge_settings.py`는 `config.json` → OS 오버라이드 → 기존 `settings.json` 순서로 병합합니다:
- 스칼라 값(`toolPermission` 등)은 config 값으로 **강제 적용**됩니다.
- 리스트(`permissions.allow`, `deny` 등)는 기존 항목을 유지하고 없는 항목만 추가합니다. config에서 항목을 지워도 기존 settings에서는 제거되지 않습니다.
- 내용이 바뀔 때만 기존 `settings.json`을 백업하고, 기존 파일이나 config가 깨진 JSON이면 **아무것도 쓰지 않고 실패**합니다.

### 2. Statusline (상태바)
`agy` 하단에 토큰 및 쿼터 현황을 미니 게이지 바와 정렬된 3줄 레이아웃으로 표시합니다.

```text
[Context]      █░░░░░  12.4% (124.0k/1.0M)  │  Gemini 4 Neon (High)
[Gemini]    5h ░░░░░░   3.4% (4h 0m)        │  Wk ░░░░░░   5.1% (4d 20h)
[3rd-Party] 5h ░░░░░░   0.0%                │  Wk ██████  98.4% (4d 18h)
```

- **1행**: 현재 컨텍스트 사용량 게이지 / 비율 / 토큰(`사용량/전체`) 및 활성화된 모델명
- **2행**: Gemini의 5시간(`5h`) 및 주간(`Wk`) 사용량 게이지와 초기화 잔여 시간
- **3행**: 서드파티 모델의 5시간(`5h`) 및 주간(`Wk`) 사용량 게이지와 초기화 잔여 시간

---

## 🐚 Shell 설정 가이드 (`shell/`)

macOS(zsh)와 WSL/Linux(bash) 설정을 분리하여 관리하며, OS 감지를 통해 적절한 셸 설정 파일이 홈 디렉터리에 심볼릭 링크로 연결됩니다.

### 주요 별칭 (Aliases)

| 별칭 | 명령어 | 설명 |
| :--- | :--- | :--- |
| `ll` | `ls -la` | 숨김 파일 포함 전체 목록 상세 출력 |
| `cls` | `clear` | 터미널 화면 정리 |
| `py` | `python3` | python3 실행 단축어 |
| `gpm` | `git push origin main` | git main 브랜치 푸시 |
| `wd` | `cd ~/Desktop` | 데스크톱 디렉터리로 이동 (macOS) |
| `vrc` | `vi ~/.vimrc` | Vim 설정 파일 열기 |

### 주요 특징
- **Vi 키바인딩 모드**: macOS zsh에서 터미널 커맨드라인 Vi 편집 모드 활성화 (`bindkey -v`)
- **Git 프롬프트 연동**: `vcs_info`를 이용해 현재 작업 디렉터리의 활성 git 브랜치 명을 우측 프롬프트(RPROMPT)에 실시간 표시
- **JAVA_HOME 자동 설정**: macOS에서 JDK가 있을 때만 설정 (`microsoft-11.jdk` 우선, 없으면 `/usr/libexec/java_home`)
- **Windows PowerShell 프로필**: Windows PowerShell 5.1과 PowerShell 7 프로필 모두에 별칭을 등록합니다. 5.1의 실행 정책이 `Restricted`이면 프로필이 로드되지 않으므로, 설치 스크립트가 안내하는 `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`를 직접 실행하세요.

---

## 🤖 AI 에이전트(Gemini) 협업 지침

새로운 설정이나 기능을 추가할 때 모든 AI 에이전트는 [AGENTS.md](./AGENTS.md)를 참조하여 개발합니다:
1. **단일 소스 원칙**: 공통 설정 우선, 플랫폼 차이점만 오버라이드
2. **자체 테스트 의무**: 기능 추가 후 WSL 및 macOS 가상 시뮬레이션 환경에서 자동 검증
3. **문서 동기화**: 추가된 기능은 반드시 `README.md`에 단축키 및 사용법을 문서화
