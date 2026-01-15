# VSCode 활용법 - Python 개발 환경 구축 가이드

> VSCode를 활용한 Python 개발 환경을 구축하는 방법을 학습합니다.

## 목차

1. [VSCode 설치 및 기본 설정](#1-vscode-설치-및-기본-설정)
2. [Extension 설치](#2-extension-설치)
3. [편리한 기능 설정](#3-편리한-기능-설정)
4. [VSCode 설정 동기화](#4-vscode-설정-동기화)
5. [핵심 단축키 모음](#5-핵심-단축키-모음)
6. [Jupyter Notebook in VSCode](#6-jupyter-notebook-in-vscode)
7. [디버깅 (Debugging)](#7-디버깅-debugging)

---

## 1. VSCode 설치 및 기본 설정

### 1.1 VSCode 다운로드 및 설치

1. [https://code.visualstudio.com/Download](https://code.visualstudio.com/Download) 접속
2. 운영체제에 맞는 버전 다운로드 (Windows/Mac/Linux)
3. 설치 파일 실행 → 기본 옵션으로 설치 진행

### 1.2 터미널 설정 (Git Bash / zsh)

> **왜 터미널 설정이 필요한가요?**
>
> Windows와 Mac 및 Linux에서 **동일한 명령어**로 실습을 진행하기 위해 기본 터미널을 설정합니다.
> Git을 설치하면 Windows에서도 Linux/Mac과 같은 명령어(ls, cd, pwd 등)를 사용할 수 있어요!

⚠️ **Git 설치 필수!** 터미널 설정 전에 Git이 설치되어 있어야 합니다.

**Windows - Git Bash 설정:**

1. `Ctrl + ,` → 설정(Settings) 열기
2. 검색창에 `terminal default profile windows` 입력
3. **Terminal > Integrated > Default Profile: Windows** 에서 `Git Bash` 선택

**Mac - zsh 설정 (기본값):**

Mac은 기본적으로 zsh가 설정되어 있어 별도 설정이 필요 없습니다.

만약 다른 터미널로 변경되어 있다면:
1. `Cmd + ,` → 설정(Settings) 열기
2. 검색창에 `terminal default profile osx` 입력
3. **Terminal > Integrated > Default Profile: Osx** 에서 `zsh` 선택

### 1.3 한글 설정 (Korean Language Pack)

VSCode를 한글로 사용하고 싶다면:

1. Extensions 열기 `Ctrl + Shift + X` (Mac: `Cmd + Shift + X`)
2. 검색창에 `Korean` 입력
3. **Korean Language Pack for Visual Studio Code** 설치
4. VSCode 재시작 → 한글 메뉴 적용

---

## 2. Extension 설치

Python 개발에 필요한 필수 Extension을 설치합니다.

### 필수 Extension 목록

| Extension | 설명 |
|-----------|------|
| Python | Python 언어 지원 (IntelliSense, 디버깅 등) |
| Jupyter | Jupyter Notebook 지원 |
| Pylance | 고급 Python 언어 서버 |

### 설치 방법

1. `Ctrl + Shift + X` (Mac: `Cmd + Shift + X`) → Extensions 열기
2. Extension 이름 검색
3. Install 버튼 클릭

---

## 3. 편리한 기능 설정

### 3.1 마우스 휠로 글자 크기 조절 (Zoom)

**설정 방법:**
1. `Ctrl + ,` (Mac: `Cmd + ,`) → 설정(Settings) 열기
2. 검색창에 `mouse wheel zoom` 입력
3. **Editor: Mouse Wheel Zoom** 체크박스 ✅ 활성화

**사용법:**
- `Ctrl` + 마우스 휠 위로 → 글자 크게
- `Ctrl` + 마우스 휠 아래로 → 글자 작게

### 3.2 자동 저장 설정

1. `Ctrl + ,` → 설정 열기
2. 검색창에 `auto save` 입력
3. **Files: Auto Save** → `afterDelay` 선택
4. **Files: Auto Save Delay** → `1000` (1초)

---

## 4. VSCode 설정 동기화

VSCode 설정, Extension, 단축키 등을 **클라우드에 저장**하면 다른 컴퓨터에서도 동일한 환경을 바로 사용할 수 있어요!

### 동기화되는 항목:
- 설치한 Extension 목록
- 사용자 설정 (settings.json)
- 키보드 단축키
- UI 상태 (사이드바 위치 등)
- 사용자 스니펫

### 설정 방법:
1. 좌측 하단 **⚙️ (톱니바퀴)** 클릭
2. **Backup and Sync Settings** 클릭
3. 동기화할 항목 선택 (기본값 전체 선택 권장)
4. **Sign in** 클릭
5. **GitHub** 계정으로 로그인

### 다른 컴퓨터에서 설정 가져오기:
1. 새 컴퓨터에 VSCode 설치
2. 동일하게 **Backup and Sync Settings** 켜기
3. 같은 계정으로 로그인하면 **자동으로 설정 복원!**

> 💡 **Tip**: 포맷하거나 새 컴퓨터를 사도 Extension 다시 설치할 필요 없이 로그인만 하면 끝!

---

## 5. 핵심 단축키 모음

### 5.1 기본 단축키

| 기능 | Windows | Mac |
|------|---------|-----|
| 설정 열기 | `Ctrl + ,` | `Cmd + ,` |
| 명령 팔레트 | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| 터미널 열기 | `` Ctrl + ` `` | `` Cmd + ` `` |
| 파일 탐색기 | `Ctrl + Shift + E` | `Cmd + Shift + E` |

### 5.2 코드 편집 단축키 ⭐

| 기능 | Windows | Mac |
|------|---------|-----|
| 줄 복사 | `Shift + Alt + ↓` | `Shift + Option + ↓` |
| 줄 이동 | `Alt + ↓/↑` | `Option + ↓/↑` |
| 줄 삭제 | `Ctrl + Shift + K` | `Cmd + Shift + K` |
| 주석 토글 | `Ctrl + /` | `Cmd + /` |

> 💡 **꿀팁**: `Shift + Alt + ↓`로 줄 복사, `Alt + ↓`로 줄 이동! 이 두 가지만 외워도 코딩 속도가 확 빨라져요!

### 5.3 다중 선택 단축키

| 기능 | Windows | Mac |
|------|---------|-----|
| 다중 커서 (위/아래) | `Ctrl + Alt + ↑/↓` | `Cmd + Option + ↑/↓` |
| 같은 단어 선택 | `Ctrl + D` | `Cmd + D` |
| 모든 같은 단어 선택 | `Ctrl + Shift + L` | `Cmd + Shift + L` |

> 💡 **활용 예시**: 여러 줄에 동시에 같은 텍스트 추가

### 5.4 검색 단축키

| 기능 | Windows | Mac |
|------|---------|-----|
| 파일 내 검색 | `Ctrl + F` | `Cmd + F` |
| 전체 검색 | `Ctrl + Shift + F` | `Cmd + Shift + F` |
| 파일 빠른 열기 | `Ctrl + P` | `Cmd + P` |

### 5.5 Jupyter Notebook 단축키

| 기능 | Windows/Mac |
|------|-------------|
| 셀 실행 | `Shift + Enter` |
| 위에 셀 추가 | `A` (명령 모드) |
| 아래에 셀 추가 | `B` (명령 모드) |
| 셀 삭제 | `D, D` (명령 모드) |
| Markdown 셀로 변경 | `M` (명령 모드) |
| Code 셀로 변경 | `Y` (명령 모드) |

> 💡 **명령 모드 vs 편집 모드**
> - **편집 모드**: 셀 안에서 코드를 작성하는 상태 (셀을 클릭하거나 `Enter`)
> - **명령 모드**: 셀 자체를 조작하는 상태 (`Esc` 누름)
> - `A`, `B`, `D, D`, `M`, `Y` 등은 **명령 모드에서만** 작동합니다!

---

## 6. Jupyter Notebook in VSCode

### 6.1 Jupyter Notebook 생성

**방법 1: 명령 팔레트 사용**
1. `Ctrl + Shift + P` (Mac: `Cmd + Shift + P`) → 명령 팔레트 열기
2. `Create: New Jupyter Notebook` 입력 후 선택

**방법 2: 파일 직접 생성**
1. 새 파일 생성
2. 파일명을 `파일명.ipynb`로 저장

### 6.2 커널(Kernel) 선택

1. 노트북 우측 상단의 **Select Kernel** 클릭
2. **Select Another Kernel** 클릭
3. **Python Environments** 선택
4. 원하는 Python 환경 선택

> ⚠️ **커널이 안 보이면**: VSCode 재시작 후 프로젝트 폴더 경로에서 폴더 열기

### 6.3 변수 탐색기 (Variable Explorer)

실행 중인 변수를 확인하려면:
1. 노트북 상단 툴바에서 **Jupyter Variables** 버튼 클릭
2. 변수 이름, 타입, 값을 표 형태로 확인

---

## 7. 디버깅 (Debugging)

VSCode의 강력한 디버깅 기능을 활용하여 코드의 버그를 효과적으로 찾고 수정할 수 있습니다.

### 기본 디버깅 방법

1. 코드 왼쪽 줄 번호 영역을 클릭하여 **브레이크포인트** 설정
2. `F5` 키를 눌러 디버깅 시작
3. 디버그 툴바에서 실행 제어:
   - **Continue (F5)**: 다음 브레이크포인트까지 실행
   - **Step Over (F10)**: 현재 줄 실행 후 다음 줄로 이동
   - **Step Into (F11)**: 함수 내부로 들어가기
   - **Step Out (Shift + F11)**: 현재 함수에서 나가기

### 변수 확인

- **Variables** 패널: 현재 스코프의 변수 값 확인
- **Watch**: 특정 표현식의 값을 지속적으로 모니터링
- **Call Stack**: 함수 호출 순서 확인

---

## 참고 자료

- [VSCode 공식 문서](https://code.visualstudio.com/docs)
- [Python in Visual Studio Code](https://code.visualstudio.com/docs/languages/python)
- [Jupyter Notebooks in VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)

