# opp_python

파이썬 객체지향 프로그래밍(OOP) 학습 기록입니다.

## 학습 일지

| 날짜 | 학습 내용 | 폴더 |
|------|-----------|------|
| 11/16 | 클래스와 객체 + 객체 실습 | [class_object](class_object/), [object_ex](object_ex/) |
| 11/17 | 생성자/소멸자, 접근제어 + 실습과제 | [생성자소멸자](생성자소멸자/), [접근제어](접근제어/) |
| 11/18 | 상속 + RPG 게임 과제 | [상속](상속/), [game](game/) |
| 11/19 | 다형성, SOLID, 디자인 패턴 | [다형성](다형성/) |

---

## 11/16 — 클래스와 객체

### 배운 내용
- `class`는 설계도(붕어빵 틀), `object`는 그 설계도로 만든 실체(붕어빵)
- 속성(attribute)과 메서드(method), `self`의 의미, `__init__` 맛보기
- 클래스 변수와 인스턴스 변수의 차이 (챗봇 기록이 섞이는 버그 고치기)
- 객체끼리 협력하기: `Bank`가 여러 `Account`를 관리
- **object_ex**: 같은 성적표 문제를 `딕셔너리 → 함수 → 클래스` 순서로 리팩터링 (`object_ex01~05.py`)
- **company.py**: `Employee`가 `Salary`, `WorkHistory` 객체를 가지는 구조 (컴포지션) — 실수령액·경력 연수 계산

### 실무 적용
- 흩어진 데이터 + 함수를 하나의 클래스로 묶어 도메인 모델(회원, 상품, 주문) 만들기
- 급여/경력 관리처럼 "객체가 다른 객체를 가지는" 구조로 HR·ERP 데이터 모델링

### 파일
- `class_object/1_class_object_실습.ipynb`, `class_object/class_object_복습테스트.ipynb`
- `object_ex/object_ex01.py` ~ `object_ex05.py`, `company.py`, `employees.py`, `salary.py`, `workhistory.py`

---

## 11/17 — 생성자/소멸자, 접근제어

### 배운 내용
- **생성자 `__init__`**: 객체가 만들어질 때 자동 실행, 기본값 매개변수, 생성 시 값 검사
- **소멸자 `__del__`**: 객체가 사라질 때 자동 실행, 참조 개수와 실행 시점
- 실습: 정삼각형 `Figure`, API 클라이언트 흉내, `DBConnection`, 접속자 수 세기 `Session`, 파일 로거 `FileLogger`(자원 정리)
- **접근제어**: public(`name`) / protected(`_name`) / private(`__name`), 이름 맹글링
- getter/setter와 `@property`로 값을 안전하게 읽고 쓰기
- 실습: 잔액을 보호하는 `BankAccount`, API 키를 숨기는 `ApiClient`, 대화 기록을 보호하는 챗봇 v3

### 실무 적용
- DB 연결·파일 핸들 등 자원을 생성 시 열고 정리 시 닫기 (실무에서는 `with` 문/컨텍스트 매니저로 발전)
- 생성자에서 입력값 검증 → 잘못된 객체가 아예 만들어지지 않게 하기
- API 키, 비밀번호, 잔액처럼 민감하거나 함부로 바뀌면 안 되는 값을 private + `@property`로 보호

### 파일
- `생성자소멸자/2_생성자소멸자_실습.ipynb`, `생성자소멸자/생성자소멸자_복습학습지.ipynb`
- `접근제어/3_접근제어_실습.ipynb`

---

## 11/18 — 상속 (+ RPG 게임 과제)

### 배운 내용
- 상속으로 복사-붙여넣기 중복 제거 (`OpenAIClient`, `GeminiClient` → 공통 부모 `ApiClient`)
- 자식만의 기능 추가, 메서드 오버라이딩, `super().__init__()`으로 부모 초기화 재사용
- 상속에서 `_`와 `__`의 동작 차이, `isinstance()` / `issubclass()`, MRO(메서드 탐색 순서)
- 상속 남용 주의 — "is-a" 관계일 때만 상속

### 과제: RPG 게임 (`game/`)
- `GameObject → Character → Warrior/Wizard`, `GameObject → Monster → Dragon/Slime/Golem` 계층 설계
- `HP`, `Weapon`, `Armor`, `Skill`, `Element`, `Inventory`를 별도 클래스로 분리하고 캐릭터가 가지도록 구성 (상속 + 컴포지션)
- 방어력 반영 데미지, 무기 교체/강화, 속성 상성 배율 등 구현
- `Game.py`(기본 계층 뼈대) → `Game_proto.py`(무기·방어구·스킬) → `Game_proto_v2.py`(아이템·속성·몬스터 확장, 인벤토리는 미완성)

### 실무 적용
- 여러 외부 API 클라이언트의 공통 로직(인증, 요청, 에러 처리)을 부모 클래스로 묶기
- 공통 필드를 가진 모델 계층 (예: `User → Admin/Customer`) 설계
- "상속할지(is-a) vs 가지게 할지(has-a)" 판단하는 설계 감각

### 파일
- `상속/상속_실습.ipynb`, `상속/상속_실습과제.ipynb`
- `game/Game_proto.py`, `game/Game_proto_v2.py`, `game/Game.py`

---

## 11/19 — 다형성, SOLID, 디자인 패턴

### 배운 내용
- **다형성**: 하나의 명령, 여러 결과 → `if/elif` 지옥을 "리스트 + for 문 하나"로 대체
- 자식에게 구현 강제: `NotImplementedError` → `abc` 모듈의 추상 클래스(`ABC`, `@abstractmethod`)
- **덕 타이핑**: 상속이 없어도 같은 메서드만 있으면 동작, `hasattr()` 확인
- `__str__` / `__repr__`로 객체 출력 모습 정의
- 실습: 도형 면적 계산기, AI 라우터 리팩터링(OpenAI/Gemini/Claude), 통합 챗봇 매니저
- **제품 도메인**: 캠퍼스몰 상품(전자제품·의류·식품·도서) 가격 계산 리팩터링, 할인 정책 추상 클래스, 주문 영수증 시스템
- **결제수단 정산**: 카드·간편결제·계좌이체·포인트 → 반복문 수정 0줄로 결제 수단 추가
- **SOLID**: SRP, OCP, LSP, ISP, DIP (가짜 DB로 테스트하는 의존성 주입 포함)
- **디자인 패턴**: Singleton, Builder, Factory, Adapter, Decorator, Observer, Strategy

### 실무 적용
- 결제 수단, 알림 채널(이메일/SMS/푸시/카카오), LLM 제공자처럼 "종류가 늘어나는 것"을 인터페이스로 추상화 → 새 종류 추가 시 기존 코드 수정 없음 (OCP)
- 할인·배송비 정책을 Strategy로 교체 가능하게 설계
- 외부 결제 API를 Adapter로 감싸 우리 인터페이스에 맞추기
- DIP로 DB·외부 API를 주입받아 테스트에서 가짜 객체로 바꿔 끼우기
- 설정/로거는 Singleton, 가격 변동 알림은 Observer

### 파일
- `다형성/9_다형성_실습.ipynb`, `다형성/다형성_실습.ipynb`
- `다형성/다형성_제품도메인.ipynb`, `다형성/실습_결제수단정산.ipynb`
- `다형성/10_SOLID_클래스설계원칙.ipynb`, `다형성/11_디자인패턴.ipynb`
