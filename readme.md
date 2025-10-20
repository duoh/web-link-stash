# Stash: Your Personal Link Aggregator

"Stash" is a personal web application designed to help you save, categorize, and quickly understand web links. Forget endless browser tabs; simply stash a link, and the app will automatically read the article, generate a concise summary, and extract relevant tags for you. All your valuable links and their insights are securely stored in Google Cloud Firestore.

## 🌟 Features

*   **User Authentication:** Secure sign-up, sign-in, and sign-out functionality using Google OAuth 2.0.
*   **Link Aggregation:** Save and organize all your interesting web articles and resources.
*   **Automated Summarization:** Utilizes Natural Language Processing (NLP) to generate a concise summary of saved articles.
*   **Automatic Tagging:** Extracts relevant keywords to categorize and make your stashed links easily searchable.
*   **Cloud Firestore Integration:** All user data, including stashed links, summaries, and tags, is stored in a scalable NoSQL database.
*   **Containerized for Cloud:** Ready for deployment on platforms like Google Cloud Run using Docker.

## 🚀 Technology Stack

*   **Backend:** Python 3.x, Flask (web framework), Gunicorn (production WSGI server)
*   **Database:** Google Cloud Firestore (NoSQL Document Database)
*   **Authentication:** Google OAuth 2.0 (via `google-auth-oauthlib`)
*   **Web Scraping:** `requests` (HTTP requests), `BeautifulSoup4` (HTML parsing)
*   **Text Processing:** `sumy` (summarization), `nltk` (tokenization, language data)
*   **Containerization:** Docker
*   **Deployment:** Google Cloud Run

## 📋 Prerequisites

Before you begin, ensure you have the following:

*   **Python 3.8+** installed on your local machine.
*   **`pip`** (Python package installer).
*   **Google Cloud SDK (`gcloud`)** installed and configured. Make sure you've run `gcloud init` and authenticated with your Google account.
*   A **Google Cloud Project**. If you don't have one, follow the instructions in the "Google Cloud Setup" section.

## ⚙️ Google Cloud Setup

Follow these steps to configure your Google Cloud Project for the Stash application.

### 1. Create a Google Cloud Project

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Click the project dropdown at the top, then **"New Project"**.
3.  Give your project a name (e.g., `stash-project-123`). Note down your **Project ID**.
4.  Click **"Create"**.

### 2. Enable APIs and Create Firestore Database

1.  Ensure your new project is selected in the Cloud Console.
2.  **Enable Cloud Firestore API:** Use the search bar, type "Cloud Firestore API", and click **"Enable"**.
3.  **Create Firestore Database:**
    *   Navigate to **Firestore** (search for it in the console).
    *   Click **"Create Database"**.
    *   Select **"Native mode"**.
    *   Choose a region close to you (e.g., `us-central1`).
    *   Click **"Create"**.

### 3. Configure OAuth Consent Screen

This step defines what users see when they log in to your app with their Google account.

1.  In the Cloud Console search bar, type "OAuth consent screen" and select it.
2.  Choose **"External"** for User Type and click **"Create"**.
3.  **App name:** Enter "Stash".
4.  **User support email:** Select your email.
5.  **Developer contact information:** Enter your email.
6.  Click **"Save and Continue"** through "Scopes" and "Test users" (no need to add anything for now).
7.  Click **"Back to Dashboard"**.

### 4. Create OAuth Client ID and Download `client_secrets.json`

This creates the credentials your app uses to talk to Google's authentication servers.

1.  Navigate to **APIs & Services > Credentials**.
2.  Click **"+ CREATE CREDENTIALS"** and select **"OAuth client ID"**.
3.  For **Application type**, choose **"Web application"**.
4.  Give it a name (e.g., "Stash Web Client").
5.  Under **"Authorized redirect URIs"**:
    *   Click **"+ ADD URI"** and enter `http://localhost:5000/callback` (for local development).
    *   **(Important for Cloud Run):** Once deployed, you will need to add another URI here with your Cloud Run service URL: `https://[YOUR_CLOUD_RUN_URL]/callback`.
6.  Click **"Create"**.
7.  A pop-up will show your Client ID and Client Secret. On the right, click the **download icon** to download the `client_secrets.json` file.
8.  **Place this `client_secrets.json` file in the root directory of your Stash project.**

### 5. Grant Permissions for Cloud Run Service Account (Firestore Access)

Your deployed Cloud Run service needs permission to access Firestore.

1.  In the Cloud Console, navigate to **IAM & Admin > IAM**.
2.  Look for the service account that ends with **`@developer.gserviceaccount.com`** (e.g., `[PROJECT_NUMBER]-compute@developer.gserviceaccount.com`). This is the default service account for Cloud Run services.
3.  Click the **pencil icon** (Edit principal) next to this service account.
4.  Click **"+ ADD ANOTHER ROLE"**.
5.  Search for and select the **"Cloud Datastore User"** role.
6.  Click **"SAVE"**.

### 6. Enable Cloud Build and Artifact Registry APIs

These APIs are needed to build and store your Docker images.

1.  In the Cloud Console search bar, type "Cloud Build API" and click **"Enable"**.
2.  In the Cloud Console search bar, type "Artifact Registry API" and click **"Enable"**.
3.  **Grant Artifact Registry Writer Role to Cloud Build:**
    *   Navigate to **IAM & Admin > IAM**.
    *   Find the service account that ends with **`@cloudbuild.gserviceaccount.com`**.
    *   Click the **pencil icon** next to it.
    *   Click **"+ ADD ANOTHER ROLE"**.
    *   Search for and select **"Artifact Registry Writer"**.
    *   Click **"SAVE"**.

## 💻 Local Development Setup

To run the application on your local machine:

### 1. Clone the Repository

```bash
git clone <repository_url> # Replace with your repo URL, or just navigate to your folder
cd stash-app

