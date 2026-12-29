# Порт на Minecraft 26.3 (Fabric): НЕЗАВЕРШЕНО, ще не компілювалося

Основа: Java з гілки `26.1-indev` (Apollounknowndev/RegionsUnexplored, beta3, MIT), дані та ресурси з jar beta4.

## Зроблено
- Дані оновлено з jar 0.7.0 beta4 і переведено у формат 26.3 (`tools/convert.py`, `tools/apply.py`):
  генерація світу, шум, біоми, таблиці лута, досягнення, модифікатори Lithostitched.
  Конвертер звірено з ванільними даними 26.1.2/26.3. У грі дані не перевірялися.
- Налаштування збірки під 26.3 (лише Fabric), три перенесення імпортів, GitHub Actions.

## Залишилося (без цього мод не збереться і не запуститься)
- Java: виправити помилки компіляції (API 26.3 і Lithostitched 2.x).
- Surface rules описані в Java; їх треба переписати на material rules і згенерувати
  `regions_unexplored:overworld` та `regions_unexplored:nether`. Зараз модифікатори посилаються на ще не створені файли.
- Оновити datagen. До того НЕ запускати його: він перезапише сконвертовані файли.
- Перевірити рецепти, mixin-и, моделі та ресурси, запустити гру.

## Збірка
Потрібна Java 25: `./gradlew buildAndCollect` (Windows: `gradlew.bat buildAndCollect`).

## Стан на 29.12.2026
- Помилок компіляції: 1070 -> 384 (datagen виключено; список може ще зрости).
- Додано `compat/` (старі feature поверх нового інтерфейсу Feature) і `tools/migrate.py`.
- API 26.3 дивитися так: вписати класи в `tools/probe.txt`, запушити, прочитати лог workflow `probe`.

### Наступні кроки
1. `TreeConfiguration` -> `TreeFeature` у placers; новий конструктор `TreeGrower` (name, trees, mega, flowers, shortest).
2. Блоки: `simpleCodec`, конструктори листя, `EntityTypes`/`BlockEntityTypes`, стрипінг (`BlockTransformers`).
3. State providers реєструються як MapCodec у `BLOCK_STATE_PROVIDER_TYPE`.
4. Surface rules -> material rules (+ JSON).
