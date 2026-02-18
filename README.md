# 📝 My To-Do App

Prosta aplikacja typu To‑Do zbudowana w Pythonie przy użyciu Streamlit.

Aplikacja pozwala na:

* Dodawanie nowych zadań
* Usuwanie zadań poprzez zaznaczenie checkboxa
* Zapisywanie danych do pliku tekstowego
* Automatyczne odświeżanie interfejsu po zmianach

---

## 🚀 Technologie

* Python 3
* Streamlit

---

## 📂 Struktura projektu

```
project/
│
├── web.py          # Główna aplikacja Streamlit
├── functions.py    # Logika odczytu i zapisu pliku
├── todos.txt       # Plik przechowujący zadania
└── README.md
```

---

## ⚙️ Installation & Setup (uv)

Projekt korzysta z nowoczesnego menedżera pakietów **uv** oraz pliku `pyproject.toml`.

### 1️⃣ Clone repository

```
git clone https://github.com/YOUR_USERNAME/my-todo-app.git
cd my-todo-app
```

---

### 2️⃣ Install dependencies

Projekt zawiera `pyproject.toml`, dlatego wystarczy wykonać:

```
uv sync
```

To polecenie:

* tworzy wirtualne środowisko
* instaluje wszystkie zależności
* synchronizuje lockfile

---

### 3️⃣ Run the application

```
uv run streamlit run web.py
```

Po uruchomieniu aplikacja będzie dostępna pod adresem wyświetlonym w terminalu (domyślnie [http://localhost:8501](http://localhost:8501)).

---

### 📦 Example `pyproject.toml`

```toml
[project]
name = "my-todo-app"
version = "0.1.0"
description = "Simple To-Do app built with Streamlit"
requires-python = ">=3.10"
dependencies = [
    "streamlit"
]
```

Dzięki temu projekt jest w pełni reprodukowalny i gotowy do publikacji na GitHub lub deploymentu.

---

## 🧠 Jak działa aplikacja

### functions.py

* `get_todos()` – odczytuje zadania z pliku `todos.txt`
* `write_todos()` – zapisuje aktualną listę zadań do pliku

### web.py

* Wyświetla listę zadań jako checkboxy
* Po zaznaczeniu checkboxa zadanie jest usuwane
* Nowe zadania dodawane są przez pole tekstowe
* Dane przechowywane są w pliku tekstowym

---

## 📌 Możliwe ulepszenia

* Dodanie unikalnych identyfikatorów (UUID)
* Przycisk "Clear All"
* Przechowywanie danych w bazie danych
* Deployment na Streamlit Cloud
* Stylowanie UI (ciemny motyw, layout kolumnowy)

---

## 🎯 Cel projektu

Projekt powstał jako ćwiczenie praktyczne do nauki:

* Streamlit
* Zarządzania stanem aplikacji (session_state)
* Operacji na plikach w Pythonie

---

## 📄 Licencja

Projekt edukacyjny – do dowolnego użytku i modyfikacji.
