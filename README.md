# QA Automation Demo

UI and API automated tests written with Python, pytest and Playwright.

- UI under test: https://www.saucedemo.com
- API under test: https://restful-booker.herokuapp.com

## Test coverage

| Area | Scenario | Type |
|---|---|---|
| Login | Valid user reaches the inventory page | Positive |
| Login | Locked user, wrong password, empty username (3 cases) | Negative |
| Cart | Add and remove an item | Positive |
| Catalog | Sort by price, low to high | Positive |
| Checkout | Complete an order | Positive |
| Checkout | Missing postal code | Negative |
| Booking API | Created booking can be read back | Positive |
| Booking API | Wrong password returns no token | Negative |
| Booking API | Delete without token is forbidden | Negative |
| Booking API | Delete with token removes the booking | Positive |

## Structure

- `pages/`: page objects (locators and actions)
- `tests/ui/`, `tests/api/`: test cases and fixtures
- `.github/workflows/tests.yml`: runs the suite on every push

## Run

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
playwright install chromium
pytest                          # all tests
pytest -m ui --headed           # UI only, visible browser
pytest -m api                   # API only
```

Both targets are public practice sites, so a failure can also come from the site being slow or down.
