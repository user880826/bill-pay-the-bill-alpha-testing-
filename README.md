🐶 Bill pay the Bill (Accounting Doggo)

"Making money talk less awkward, more hilarious, and absolutely hassle-free."

Bill pay the Bill is a friction-free group expense splitting tool designed for trips and parties. Unlike traditional accounting apps that are too serious or require tedious downloads, Bill offers a web-based, instant-join experience guarded by our mascot Bill—a haggard Dachshund who works overtime to calculate your debts.

📖 The Story of Bill

Bill is a white, curly-haired Dachshund with heavy dark circles under his eyes. His day job is a spinning instructor (income is unstable), so he works part-time calculating debts for his friends to earn extra cash.

His long nose represents your never-ending receipts.

His exhausted look pays tribute to every group trip organizer.

✨ Key Features (Live Now)

We focus on the core pain points of group travel: Speed and Mathematics.

🚀 A. Frictionless Onboarding

No App Download: Pure Web/PWA experience.

No Registration: Start immediately. The system generates a "Ghost ID" for you, which you can claim later.

One-Click Join: Share a trip code, and friends are in instantly.

🧠 D. Debt Simplification Algorithm

Greedy Algorithm: Our backend (Python) automatically calculates the "Net Balance" for everyone.

Minimize Transfers: If A owes B $100, and B owes C $100, Bill tells A to pay C directly. It turns 10 confusing transfers into 3 simple ones.

📊 Visual "Pain" Statistics

Real-time Dashboard: See exactly who paid what.

Balance Visualization: A dynamic bar chart showing who is the "Sugar Daddy" (positive balance) and who is the "Debt Dog" (negative balance).

📝 Expense Management

Smart Recording: Support for splitting bills among specific members (not just even splits).

History Tracking: A clear timeline of all transactions.

🗺️ Roadmap (Future Development)

We are working hard to make Bill even more powerful (and funnier):

🐶 Feature B: The Growing Nose

Dynamic animation where Bill's nose grows longer as the total trip spending increases.

💡 Feature C: Smart Payer Suggestion

AI suggestion: "Let Leo pay for this meal, he owes the most right now." keeping the debt balanced during the trip.

🐕 Feature E: Debt Collection Mode

Generate a meme of a "Dog Biting Man" with the debtor's name on it for humorous pressure in group chats.

💱 Feature F: Currency Converter

Real-time exchange rate integration for international travel.

🛠️ Tech Stack

Frontend: Vanilla HTML5, CSS3, JavaScript (ES6+)

Backend: Python 3.10, FastAPI

Database: Supabase (PostgreSQL)

Server: Uvicorn (ASGI)

⚡️ Local Development Setup

Follow these steps to run Bill locally:

1. Clone the repository

git clone [https://github.com/YOUR_USERNAME/bill-pay-the-bill.git](https://github.com/YOUR_USERNAME/bill-pay-the-bill.git)
cd bill-pay-the-bill


2. Set up the environment

Create a virtual environment (recommended) and install dependencies using the provided requirements.txt.

# Create env (using Conda or venv)
conda create -n doggo-env python=3.10
conda activate doggo-env

# Install dependencies
pip install -r requirements.txt


3. Configure Environment Variables

Create a .env file in the root directory and add your Supabase credentials:

SUPABASE_URL=[https://your-project.supabase.co](https://your-project.supabase.co)
SUPABASE_ANON_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key


4. Run the Backend Server

uvicorn app.main:app --reload


The API will be available at http://127.0.0.1:8000.

5. Run the Frontend

Open index.html with Live Server (VS Code Extension) or simply open the file in your browser.

📄 License

This project is licensed under the MIT License.