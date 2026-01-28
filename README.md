# Bill pay the Bill (Accounting Web APP) (Testing)

> "Making money talk less awkward, more hilarious, and absolutely hassle-free."

Bill pay the Bill is a friction-free group expense splitting tool designed specifically for trips and parties. Unlike traditional accounting apps that are often too serious or require tedious downloads, Bill offers a web-based, instant-join experience.

The platform is guarded by our mascot Bill—a haggard Dachshund who works overtime to calculate your debts. This tool aims to transform the typically "relationship-straining" task of talking about money into something casual and humorous.



---

## Key Features (Testing)

We focus on the core pain points of group travel: Speed and Mathematics.

### A. Frictionless Onboarding
* **No App Download:** A pure Web/PWA experience that works instantly in the browser.
* **No Registration Required:** Start immediately. The system generates a "Ghost ID" for you, which you can claim later.
* **One-Click Join:** Share a simple trip code or link, and friends are added instantly.

### B. Visual "Pain" Statistics
* **Real-time Dashboard:** See exactly who paid what at a glance.
* **Balance Visualization:** A dynamic bar chart showing the financial status of every member:
    * **Positive Balance:** The "Sugar Daddy" (Creditor).
    * **Negative Balance:** The "Debt Dog" (Debtor).

### C. Expense Management
* **Smart Recording:** Support for splitting bills among specific members (not just even splits).
* **History Tracking:** A clear, chronological timeline of all transactions.

### D. Debt Simplification Algorithm
* **Greedy Algorithm:** Our Python backend automatically calculates the "Net Balance" for everyone.
* **Minimize Transfers:** Instead of A paying B, and B paying C, Bill calculates the most efficient route.

> **Example:** If A owes B $100, and B owes C $100, Bill tells A to pay C directly. This turns 10 confusing transfers into 3 simple ones.

---

## Roadmap (Future Development)

We are working hard to make Bill even more powerful and entertaining. The following features are currently in development:

* [ ] **Feature B: The Growing Nose** - A dynamic animation where Bill's nose physically grows longer on the screen as the total trip spending increases.
* [ ] **Feature C: Smart Payer Suggestion** - AI-driven suggestions during the trip, such as: "Let Leo pay for this meal, he owes the most right now." This helps keep the debt balanced in real-time.
* [ ] **Feature E: Debt Collection Mode** - One-click generation of a meme image featuring a "Dog Biting Man" with the debtor's name on it. This allows for humorous peer pressure in group chats.
* [ ] **Feature F: Currency Converter** - Integration with real-time exchange rate APIs, essential for international travel.

---

## Tech Stack

* **Frontend:** Vanilla HTML5, CSS3, JavaScript (ES6+)
* **Backend:** Python 3.10, FastAPI
* **Database:** Supabase (PostgreSQL)
* **Server:** Uvicorn (ASGI)

---

## Local Development Setup

Follow these steps to run Bill locally on your machine.

### 1. Clone the repository

```bash
git clone [https://github.com/YOUR_USERNAME/bill-pay-the-bill.git](https://github.com/YOUR_USERNAME/bill-pay-the-bill.git)
cd bill-pay-the-bill
```

### 2. Set up the environment

Create a virtual environment (recommended) and install dependencies using the provided requirements.txt.

```Bash

# Create env (using Conda)
conda create -n doggo-env python=3.10
conda activate doggo-env

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a .env file in the root directory and add your Supabase credentials. Do not commit this file to version control.

```.env
SUPABASE_URL=[https://your-project.supabase.co](https://your-project.supabase.co)
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
```

### 4. Run the Backend Server
Start the Uvicorn server to host the API.

```Bash

uvicorn app.main:app --reload
```
The API will be available at: ```http://127.0.0.1:8000```

API Documentation (Swagger UI): ```http://127.0.0.1:8000/docs```

5. Run the Frontend
Open ```index.html``` using a local server to ensure CORS works correctly.

VS Code: Right-click the file and select "Open with Live Server".

Browser: Open the file directly (functionality might be limited depending on browser security settings).

## License
This project is licensed under the MIT License.
