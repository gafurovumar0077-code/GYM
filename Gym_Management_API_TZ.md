# ТЗ — Gym Management API

## 1. Мақсад

Сохтани REST API барои идоракунии толори варзишӣ, мизоҷон, мураббиён, абонементҳо, ташрифҳо ва пардохтҳо.

## 2. Models

### CustomUser (AbstractUser)

| Field | Type |
|---|---|
| username | CharField (inherited) |
| email | EmailField |
| phone | CharField |
| photo | ImageField (optional) |
| role | CharField (choices) |

Role choices: `admin`, `client`, `trainer`.

### Trainer

| Field | Type |
|---|---|
| user | OneToOneField → CustomUser |
| specialization | CharField |
| experience | PositiveIntegerField |
| description | TextField |
| salary | DecimalField |
| is_active | BooleanField |

### MembershipPlan

| Field | Type |
|---|---|
| name | CharField |
| description | TextField |
| price | DecimalField |
| duration_days | PositiveIntegerField |
| visits_limit | PositiveIntegerField (null=True, blank=True) |
| is_active | BooleanField |

Намунаи тарифҳо:

| Name | Price | Duration | Visits |
|---|---:|---:|---:|
| Basic | 200 сомонӣ | 30 рӯз | 12 |
| Standard | 300 сомонӣ | 30 рӯз | 20 |
| Premium | 500 сомонӣ | 30 рӯз | Бемаҳдуд |

### Membership

| Field | Type |
|---|---|
| user | ForeignKey → CustomUser |
| plan | ForeignKey → MembershipPlan |
| trainer | ForeignKey → Trainer (optional) |
| start_date | DateField |
| end_date | DateField |
| price | DecimalField |
| visits_used | PositiveIntegerField (default=0) |
| status | CharField (choices) |
| created_at | DateTimeField |

Status choices: `active`, `expired`, `cancelled`.

### Attendance

| Field | Type |
|---|---|
| membership | ForeignKey → Membership |
| check_in | DateTimeField |
| check_out | DateTimeField (null=True, blank=True) |

### Payment

| Field | Type |
|---|---|
| membership | ForeignKey → Membership |
| amount | DecimalField |
| payment_method | CharField (choices) |
| status | CharField (choices) |
| created_at | DateTimeField |

Payment method choices: `cash`, `card`, `online`.

Status choices: `pending`, `paid`, `failed`.

## 3. Робитаи моделҳо

```mermaid
erDiagram
    CustomUser ||--o| Trainer : has
    CustomUser ||--o{ Membership : purchases
    MembershipPlan ||--o{ Membership : includes
    Trainer o|--o{ Membership : trains
    Membership ||--o{ Attendance : records
    Membership ||--o{ Payment : receives
```

## 4. Функсияҳо

### Accounts
- Registration
- Login
- Logout
- JWT refresh
- Profile

### Trainers
- Илова, таҳрир, рӯйхат ва ғайрифаъол кардани мураббиён.

### MembershipPlan
- Илова, таҳрир, рӯйхат ва ғайрифаъол кардани тарифҳо.

### Membership
- Харидан ва тамдид кардани абонемент.
- Ҳисоб кардани санаи анҷом ва нарх.
- Санҷидани статус.

### Attendance
- Check-in ва check-out.
- Санҷидани муҳлати абонемент ва лимити ташрифҳо.
- Таърихи ташрифҳо.

### Payments
- Сабти пардохт.
- Таърихи пардохтҳо.
- Ҳисоботи даромад аз пардохтҳои муваффақ.

## 5. Бизнес-логика

- Ҳангоми харидани абонемент нарх аз MembershipPlan гирифта шавад ва дар Membership нигоҳ дошта шавад.
- Санаи анҷом автоматӣ аз start_date ва duration_days ҳисоб карда шавад.
- Абонемент аз start_date то end_date (бе дохил кардани end_date) эътибор дошта бошад.
- Абонементи муҳлаташ гузашта ҳамчун expired нишон дода шавад.
- Танҳо абонементи фаъол ва пардохтшуда барои ташриф истифода шавад.
- Ҳангоми check-in visits_used як адад зиёд шавад.
- Агар visits_limit холӣ бошад, ташрифҳо бемаҳдуданд.
- Агар лимит тамом шавад, check-in-и нав иҷозат дода нашавад.
- Як мизоҷ дар як вақт танҳо як ташрифи кушода дошта бошад.
- check_out танҳо баъд аз check_in иҷозат дода шавад.
- Маблағи пардохт, нархи тариф ва муҳлати тариф мусбат бошанд.
- Тағйири нархи тариф ба нархи абонементҳои пештар харидашуда таъсир нарасонад.
- Мизоҷ набояд худ role, статус ё маблағи пардохти худро тағйир диҳад.

## 6. Permissions

- Admin: идоракунии ҳамаи маълумот, тарифҳо, мураббиён ва ҳисобот.
- Trainer: профили худ ва мизоҷони ба ӯ вобастаро бинад.
- Client: профили худ, тарифҳои фаъол, абонементҳо, ташрифҳо ва пардохтҳои худро бинад.

## 7. Технологияҳо

- Python
- Django REST Framework
- PostgreSQL
- Simple JWT
- Swagger / OpenAPI
- Docker
- Django Filter
- APIView
- Custom Permissions

## 8. Сохтори проект

```text
gym_management/
├── core/
├── accounts/
├── gym/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env
└── .gitignore
```

**Ҳамагӣ: 6 model.**

