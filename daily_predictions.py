# Adjust these settings to your preferences

league_name = "Hepa 2.0"  # Name of your league, must be exact match, can be done via env or hardcoded
start_budget = 80_000_000               # Starting budget of your league, used to calculate current budgets of other managers
league_start_date = "2025-11-10"        # Start date of your league, used to filter activities, format: YYYY-MM-DD
email = os.getenv("johan.10@koerner-it.de")         # Email to send recommendations to, can be the same as EMAIL_USER or different

# ---------------------------------------------------

# Load environment variables and login to kickbase
USERNAME = os.getenv("KICK_USER") # DO NOT CHANGE THIS, YOU MUST SET THOSE IN GITHUB SECRETS OR A .env FILE
PASSWORD = os.getenv("KICK_PASS") # DO NOT CHANGE THIS, YOU MUST SET THOSE IN GITHUB SECRETS OR A .env FILE
token = login(USERNAME, PASSWORD)
print("\nLogged in to Kickbase.")

@@ -107,4 +107,4 @@
display(squad_recommendations_df)

# Send email with recommendations
send_mail(manager_budgets_df, market_recommendations_df, squad_recommendations_df, email)
send_mail(manager_budgets_df, market_recommendations_df, squad_recommendations_df, email)
