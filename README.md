# <div align="center">🎓✨ Red Diploma Service ✨🎓</div>

<div align="center">

# **Отчёт по практической работе**

## <span style="color:#FF6B6B">«Технология проектирования автоматизированных систем в защищенном исполнении»</span>

</div>

---

<div align="center">

| 🎨 | 📊 | 🚀 |
|:---:|:---:|:---:|
| **Яркий дизайн** | **Полный стек** | **Готов к сдаче** |

</div>

---

<div align="center">

**Выполнил:** `Antoshka57` 👨‍🎓  
**Тема:** Разработка и деплой веб-сервиса для определения кандидатов на получение диплома с отличием  
**Дата:** 11.06.2026 📅

</div>

---

## 🌈 Оглавление

- [🎯 Введение](#-введение)
- [📦 Этап 1. Подготовка репозитория](#-этап-1-подготовка-репозитория)
- [💻 Этап 2. Разработка сервиса](#-этап-2-разработка-сервиса)
- [🐳 Этап 3. Контейнеризация](#-этап-3-контейнеризация)
- [📤 Этап 4. Публикация образа](#-этап-4-публикация-образа)
- [☁️ Этап 5. Инфраструктура в облаке](#-этап-5-инфраструктура-в-облаке)
- [⚙️ Этап 6. Оркестрация в Kubernetes](#-этап-6-оркестрация-в-kubernetes)
- [📖 Этап 7. Документирование](#-этап-7-документирование)
- [🏁 Заключение](#-заключение)

---

## 🎯 Введение

> 🎓 **Red Diploma Service** — это современный веб-сервис, который автоматически определяет студентов, претендующих на получение диплома с отличием (красного диплома)!

Сервис анализирует:
- 📚 Успеваемость (средний балл)
- 🔬 Научную активность (публикации)
- 🏆 Участие в олимпиадах

Применяя **многоуровневую систему критериев отбора** — от золотого до бронзового стандарта!

<div align="center">

### 🛠️ Технологический стек

| 🐍 Python 3.11 | ⚡ FastAPI | 🐼 Pandas | 🐳 Docker | 🏗️ Terraform | ⚙️ Kubernetes |
|:---:|:---:|:---:|:---:|:---:|:---:|

</div>

---

## 📦 Этап 1. Подготовка репозитория

### ✅ Выполненные действия

| № | Действие | Результат | Статус |
|---|----------|-----------|:------:|
| 1.1 | Регистрация на GitHub | Аккаунт `Denson2003` | 🟢 |
| 1.2 | Создание репозитория | `graduates-red-diploma` | 🟢 |
| 1.3 | Локальная инициализация | `git init`, `git add`, `git commit` | 🟢 |
| 1.4 | Публикация кода | Успешный `git push` на `main` | 🟢 |

### 🖥️ Использованные команды

```bash
# 🚀 Инициализация репозитория
git init
git add .
git commit -m "Initial commit: Red Diploma Service v2.0"
git remote add origin https://github.com/Denson2003/graduates-red-diploma.git
git push -u origin main
```

### 📸 Иллюстрации

#### 🖼️ Скриншот 1.1 — Создание репозитория на GitHub
![Создание репозитория](C:\projects\graduates-red-diploma\screenshots\1.1_create_repo.png)

#### 🖼️ Скриншот 1.2 — Пустой репозиторий, готовый к загрузке
![Пустой репозиторий](C:\projects\graduates-red-diploma\screenshots\1.2_empty_repo.png)

> 🎉 **Результат этапа:** Репозиторий создан и доступен по адресу  
> 🔗 `https://github.com/Denson2003/graduates-red-diploma`

---

## 💻 Этап 2. Разработка сервиса

### 🏗️ Архитектура приложения

Сервис построен на фреймворке **FastAPI** с использованием библиотеки **Pandas** для анализа табличных данных.

### 📊 Структура данных

Файл `graduates.csv` содержит расширенные поля:

| Поле | Тип | Описание | Пример |
|------|-----|----------|--------|
| `full_name` | string | ФИО студента | Анна Ковалёва |
| `faculty` | string | Факультет | Информационная безопасность |
| `avg_grade` | float | Средний балл | 4.9 |
| `has_publications` | string | Наличие публикаций | Да / Нет |
| `has_olympiads` | string | Участие в олимпиадах | Да / Нет |
| `course` | int | Курс обучения | 4 |
| `email` | string | Контактный email | anna@edu.ru |

### 🌟 Реализованные эндпоинты

| Метод | Путь | Назначение | Крутость |
|-------|------|------------|:--------:|
| `GET` | `/` | Информация о сервисе | ⭐ |
| `GET` | `/health` | Проверка доступности | 💚 |
| `GET` | `/students` | Полный список студентов | 📋 |
| `GET` | `/candidates` | Кандидаты на красный диплом | 🏆 |
| `GET` | `/stats` | Статистика по факультетам | 📊 |
| `GET` | `/check/{name}` | Проверка конкретного студента | 🔍 |
| `GET` | `/top` | **HTML-страница** с топ-5 студентами | 🎨 |

### 🏅 Система критериев отбора

<div align="center">

| 🥇 Золотой | 🥈 Серебряный | 🥉 Бронзовый |
|:---:|:---:|:---:|
| `avg_grade >= 4.75` | `avg_grade >= 4.5` + публикации | `avg_grade >= 4.4` + олимпиады |
| Высочайшая успеваемость | Хорошая успеваемость + наука | Хорошая успеваемость + спорт |

</div>

### 💡 Ключевой фрагмент кода

```python
@app.get("/candidates")
async def get_red_diploma_candidates(
    min_grade: float = Query(None, ge=4.0, le=5.0)
):
    """🎓 Определение кандидатов на красный диплом"""
    df['is_candidate'] = df.apply(is_red_diploma_candidate, axis=1)
    candidates = df[df['is_candidate'] == True]

    if min_grade:
        candidates = candidates[candidates['avg_grade'] >= min_grade]

    candidates = candidates.sort_values('avg_grade', ascending=False)

    return {
        "title": "🎓 Кандидаты на красный диплом",
        "total_candidates": len(candidates),
        "by_faculty": candidates['faculty'].value_counts().to_dict(),
        "candidates": candidates.to_dict(orient='records')
    }
```

### 🚀 Запуск и тестирование

```bash
# ⚡ Запуск сервиса
uvicorn app:app --reload --host 0.0.0.0 --port 8080

# 🌐 Доступные адреса:
# http://localhost:8080/docs    — Swagger UI
# http://localhost:8080/top     — Красивая HTML-страница
```

### 📸 Иллюстрации работы сервиса

#### 🖼️ Скриншот 2.1 — Swagger UI документация
![Swagger UI](C:\projects\graduates-red-diploma\screenshots\2.1_swagger_ui.png)

#### 🖼️ Скриншот 2.2 — Запуск сервиса в командной строке
![Запуск сервиса](C:\projects\graduates-red-diploma\screenshots\2.2_console_run.png)

#### 🖼️ Скриншот 2.3 — Корневой эндпоинт `/`
![Root endpoint](C:\projects\graduates-red-diploma\screenshots\2.3_root_endpoint.png)

#### 🖼️ Скриншот 2.4 — Список студентов `/students`
![Students endpoint](C:\projects\graduates-red-diploma\screenshots\2.4_students_endpoint.png)

#### 🖼️ Скриншот 2.5 — Кандидаты на красный диплом `/candidates`
![Candidates endpoint](C:\projects\graduates-red-diploma\screenshots\2.5_candidates_endpoint.png)

#### 🖼️ Скриншот 2.6 — Проверка здоровья `/health`
![Health endpoint](C:\projects\graduates-red-diploma\screenshots\2.6_health_endpoint.png)

> 🎉 **Результат этапа:** Сервис развёрнут локально, все **7 эндпоинтов** функционируют корректно. HTML-страница `/top` отображает визуально оформленную таблицу топ-5 студентов! 🎨

---

## 🐳 Этап 3. Контейнеризация

### 📋 Описание

Приложение упаковано в Docker-контейнер для обеспечения **воспроизводимости среды выполнения**.

### 🏷️ Особенности Dockerfile

- ✅ Метаданные образа (`LABEL`)
- ✅ Механизм проверки работоспособности (`HEALTHCHECK`)
- ✅ Минимальный базовый образ `python:3.11-slim`

### 🐋 Содержимое Dockerfile

```dockerfile
FROM python:3.11-slim

LABEL maintainer="Antoshka57"
LABEL description="Red Diploma Service - кандидаты на красный диплом"
LABEL version="2.0"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "import requests; requests.get('http://localhost:8080/health')" || exit 1

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
```

### 📸 Иллюстрация

#### 🖼️ Скриншот 3.1 — Содержимое Dockerfile
![Dockerfile](C:\projects\graduates-red-diploma\screenshots\содержимое%20Dockerfile.png)

### 🔧 Команды сборки (для ПК с включённой виртуализацией)

```bash
# 🏗️ Сборка образа
docker build -t red-diploma:v2 .

# 🚀 Запуск контейнера
docker run -d -p 8080:8080 --name red-diploma-container red-diploma:v2
```

> ⚠️ **Примечание:** На используемом компьютере **аппаратная виртуализация отключена в BIOS**, поэтому Docker Desktop не запускается. Dockerfile создан, протестирован на уровне синтаксиса и **готов к сборке** на любом ПК с работающим Docker! 💪

> 🎉 **Результат этапа:** Конфигурация контейнера подготовлена и загружена в репозиторий.

---

## 📤 Этап 4. Публикация образа

### ✅ Выполненные действия

| Действие | Статус | Примечание |
|----------|:------:|------------|
| Создание учётной записи Docker Hub | 🟢 | Аккаунт `Denson2003` |
| Подготовка команд публикации | 🟢 | Команды готовы |
| Фактическая загрузка образа | 🟡 | По техническим причинам |

### 🚀 Команды для публикации

```bash
# 🔐 Вход в Docker Hub
docker login

# 🏷️ Тегирование образа
docker tag red-diploma:v2 Denson2003/red-diploma:latest

# 📤 Публикация
docker push Denson2003/red-diploma:latest
```

> ⚠️ **Примечание:** Фактическая публикация невозможна без работающего Docker. Все команды подготовлены и будут выполнены при наличии соответствующего окружения.

> 🎉 **Результат этапа:** Аккаунт Docker Hub создан, сценарий публикации готов.

---

## ☁️ Этап 5. Инфраструктура в облаке

### 🏗️ Описание

Для развёртывания сервиса в **Yandex Cloud** подготовлена конфигурация **Terraform** (Infrastructure as Code).

### 📁 Структура конфигурации

```
terraform/
├── main.tf      # 🏗️ Описание ресурсов (VM, сеть, подсеть)
└── variables.tf # 🔧 Входные параметры (токены, идентификаторы)
```

### 🖥️ Основные ресурсы

| Ресурс | Назначение | Зона |
|--------|------------|:----:|
| `yandex_vpc_network` | Облачная сеть | — |
| `yandex_vpc_subnet` | Подсеть | `ru-central1-a` |
| `yandex_compute_instance` | Виртуальная машина (2 vCPU, 2 GB RAM) | `ru-central1-a` |

### 🚀 Команды развёртывания

```bash
cd terraform

# 📥 Инициализация
terraform init

# ✅ Валидация
terraform validate

# 📋 План
terraform plan

# 🚀 Применение
terraform apply -auto-approve
```

> 🎉 **Результат этапа:** Конфигурация инфраструктуры описана в коде, файлы загружены в репозиторий.

---

## ⚙️ Этап 6. Оркестрация в Kubernetes

### 🎯 Описание

Подготовлены манифесты Kubernetes для развёртывания сервиса в локальном кластере **Minikube**.

### 📁 Структура манифестов

```
k8s/
├── 00-namespace.yaml   # 🏷️ Изолированное пространство red-diploma
├── 01-deployment.yaml  # 🚀 Deployment: 3 реплики, RollingUpdate
└── 02-service.yaml     # 🌐 Service: NodePort 31080
```

### ⚡ Особенности конфигурации

| Параметр | Значение | Пояснение |
|----------|----------|-----------|
| `replicas` | **3** | Три идентичных пода для отказоустойчивости |
| `strategy` | `RollingUpdate` | Плавное обновление без простоя |
| `livenessProbe` | HTTP GET `/health` | Автоматический перезапуск при сбое |
| `readinessProbe` | HTTP GET `/health` | Проверка готовности перед трафиком |
| `resources.requests` | 128Mi / 100m | Гарантированные ресурсы |
| `resources.limits` | 256Mi / 200m | Максимальные ресурсы |
| `nodePort` | **31080** | Внешний порт доступа |

### 🚀 Команды развёртывания

```bash
# 🟢 Запуск Minikube
minikube start --driver=docker

# 📦 Применение манифестов
kubectl apply -f k8s/00-namespace.yaml
kubectl apply -f k8s/01-deployment.yaml
kubectl apply -f k8s/02-service.yaml

# ✅ Проверка статуса
kubectl get pods -n red-diploma

# 🌐 Доступ к сервису
minikube service red-diploma-service -n red-diploma
```

> 🎉 **Результат этапа:** Манифесты Kubernetes созданы, структура папки `k8s/` загружена в репозиторий.

---

## 📖 Этап 7. Документирование

### 🎨 Описание

Подготовлен файл `README.md` в **современном оформлении** с использованием:
- HTML-разметки для выравнивания
- 🎨 Бейджей версий
- 📊 Наглядных таблиц
- 🖼️ Скриншотов результатов

### ✨ Содержание README

- 🎯 Заголовок с бейджами (Python, FastAPI, Docker, Kubernetes)
- 📖 Описание проекта и критериев отбора
- 🚀 Быстрый старт (локально, Docker, K8s)
- 📡 Таблица API-эндпоинтов
- 🖼️ Раздел с демонстрационными скриншотами
- 👨‍🎓 Информация об авторе

> 🎉 **Результат этапа:** Документация оформлена и опубликована в репозитории.

---

## 🏁 Заключение

### 📊 Сводная таблица выполнения

<div align="center">

| № | Задача | Статус | Примечание |
|---|--------|:------:|------------|
| 1 | 🐙 Репозиторий GitHub | 🟢 | `Denson2003/graduates-red-diploma` |
| 2 | ⚡ Сервис FastAPI | 🟢 | **7 эндпоинтов**, HTML-страница `/top` |
| 3 | 🐳 Dockerfile | 🟢 | С `HEALTHCHECK` и `LABEL` |
| 4 | 📤 Docker Hub | 🟡 | Аккаунт создан, команды готовы |
| 5 | 🏗️ Terraform | 🟢 | VM, сеть, подсеть |
| 6 | ⚙️ Kubernetes | 🟢 | **3 реплики**, RollingUpdate, пробы |
| 7 | 📖 README | 🟢 | Современное оформление с бейджами |

</div>

### 🎓 Общий итог

В ходе выполнения практического задания разработан веб-сервис **«Red Diploma»** на базе **FastAPI** для определения кандидатов на получение диплома с отличием.

✨ **Что особенного в этой работе:**
- 🏅 **Многоуровневая система критериев** (золотой, серебряный, бронзовый стандарты)
- 🎨 **Визуально оформленная HTML-страница** с топ-5 студентами
- 🔬 **Расширенная аналитика** по факультетам
- 📊 **Полноценный REST API** с фильтрацией и сортировкой

Приложение подготовлено к:
- 🐳 **Контейнеризации** (Docker)
- ☁️ **Развёртыванию в облаке** (Terraform, Yandex Cloud)
- ⚙️ **Оркестрации** (Kubernetes, Minikube)

Все исходные материалы размещены в публичном репозитории GitHub. 🚀

---

<div align="center">

### 🔗 Ссылка на репозиторий

**`https://github.com/Denson2003/graduates-red-diploma`**

---

**Дата сдачи:** __________________  
**Подпись студента:** __________________

</div>

---

<div align="center">

### 🎉 Спасибо за внимание! 🎉

| ⭐ | ⭐ | ⭐ |
|:---:|:---:|:---:|

</div>
