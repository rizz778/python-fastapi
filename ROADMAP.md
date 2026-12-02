# Python OOP, Machine Coding & FastAPI Track

A hands-on roadmap designed for engineers who already build projects in other languages (TS/JS, Java, C++) and want to master **Pythonic OOP**, **Machine Coding (LLD)**, and **FastAPI**.

---

## How Everything Connects

In a strong machine-coding round—and in clean FastAPI backends—your **business logic should never depend on the web framework**:

```text
[ FastAPI Layer ]   Routers + Pydantic Schemas + Depends() + HTTPException
        |
        v  (calls)
[ Service Layer ]   Pure Python OOP + ABC/Protocol + Strategy/Factory + Domain Exceptions
        |
        v  (persists via interface)
[ Repository Layer ] In-Memory (dict/Lock) -> Swap cleanly to SQLite / Postgres later
```

---

## Curriculum

### Phase 1: Pythonic OOP for Machine Coding (`01_python_oop/`)
- **Lesson 1 (`01_dataclasses_and_models/`):** `self`, dunder methods (`__repr__`, `__eq__`), `Enum`, `@dataclass`, `field(default_factory=...)`, `@property`, type hints (`list[T]`, `X | None`), and custom domain exceptions.
- **Lesson 2 (`02_interfaces_and_patterns/`):** `ABC` vs `Protocol` (structural typing), Composition over Inheritance, Strategy & Factory patterns.
- **Lesson 3 (`03_services_and_repositories/`):** Separating Service vs Repository, `threading.RLock` for thread-safe in-memory state, and dependency injection in plain Python.

### Phase 2: Pure Python Machine Coding (`02_machine_coding/`)
- Build 1–2 classic LLD systems end-to-end with unit tests and zero external frameworks (e.g., **Parking Lot** or **In-Memory Rate Limiter / Wallet**).

### Phase 3: FastAPI Fundamentals (`03_fastapi_basics/`)
- Routing (`APIRouter`), Pydantic v2 validation (`BaseModel`, `Field`), status codes, `Depends()` dependency injection, and mapping domain exceptions to HTTP responses.

### Phase 4: Capstone — Machine Coding in FastAPI (`04_capstone_api/`)
- Wrap a clean OOP machine-coding engine in a production-style FastAPI service with automated `TestClient` tests.
