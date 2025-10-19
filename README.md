# FastAPI Function Mapper

A FastAPI application that maps natural language queries to pre-defined function calls.

## Features

- Maps natural language queries to function calls
- Extracts parameters from query text
- Returns structured JSON responses
- CORS enabled for cross-origin requests

## Supported Functions

1. **get_ticket_status** - Check ticket status
   - Query: "What is the status of ticket 83742?"

2. **schedule_meeting** - Schedule a meeting
   - Query: "Schedule a meeting on 2025-02-15 at 14:00 in Room A."

3. **get_expense_balance** - Check expense balance
   - Query: "Show my expense balance for employee 10056."

4. **calculate_performance_bonus** - Calculate performance bonus
   - Query: "Calculate performance bonus for employee 10056 for 2025."

5. **report_office_issue** - Report an office issue
   - Query: "Report office issue 45321 for the Facilities department."

## Local Development

### Installation

```bash
pip install -r requirements.txt
```

### Run Locally

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://127.0.0.1:8000`

### Test Endpoints

Root endpoint:
```bash
curl http://127.0.0.1:8000/
```

Execute query:
```bash
curl "http://127.0.0.1:8000/execute?q=What%20is%20the%20status%20of%20ticket%2083742?"
```

## Railway Deployment

### Prerequisites

1. Create a [Railway](https://railway.app) account
2. Install Railway CLI (optional):
   ```bash
   npm i -g @railway/cli
   ```

### Deploy to Railway

#### Option 1: Using Railway Dashboard (Recommended)

1. **Create New Project**:
   - Go to [Railway Dashboard](https://railway.app/dashboard)
   - Click "New Project"
   - Select "Deploy from GitHub repo"

2. **Connect Repository**:
   - Connect your GitHub account if not already connected
   - Select the repository containing this code
   - Railway will automatically detect the FastAPI application

3. **Configure Environment** (if needed):
   - Railway should auto-detect Python and use Nixpacks builder
   - No additional environment variables are required for basic operation

4. **Deploy**:
   - Railway will automatically build and deploy
   - You'll get a public URL like: `https://your-app-name.up.railway.app`

5. **Test Your Deployment**:
   ```bash
   curl "https://your-app-name.up.railway.app/execute?q=What%20is%20the%20status%20of%20ticket%2083742?"
   ```

#### Option 2: Using Railway CLI

1. **Login to Railway**:
   ```bash
   railway login
   ```

2. **Initialize Project**:
   ```bash
   railway init
   ```

3. **Deploy**:
   ```bash
   railway up
   ```

4. **Get URL**:
   ```bash
   railway domain
   ```

### Deployment Files

The following files are configured for Railway deployment:

- **requirements.txt**: Python dependencies
- **Procfile**: Start command for the application
- **railway.json**: Railway-specific configuration
- **main.py**: FastAPI application code

### Railway Configuration Details

**Build Command**: Automatically handled by Nixpacks (installs dependencies from requirements.txt)

**Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Railway automatically provides the $PORT environment variable
- The app binds to 0.0.0.0 to accept external connections

**Runtime**: Python 3.x (auto-detected)

### Troubleshooting

1. **Build Fails**:
   - Check that all files (main.py, requirements.txt, Procfile, railway.json) are committed to your repository
   - Verify requirements.txt has correct package versions

2. **App Not Responding**:
   - Check Railway logs in the dashboard
   - Ensure the app is binding to 0.0.0.0 and using $PORT variable

3. **CORS Issues**:
   - The app is configured to allow all origins ("*")
   - If you need to restrict origins, modify the CORS settings in main.py

## API Response Format

All responses follow this structure:

```json
{
  "name": "function_name",
  "arguments": "{...JSON encoded parameters...}"
}
```

### Example Responses

**Ticket Status**:
```json
{
  "name": "get_ticket_status",
  "arguments": "{\"ticket_id\": 83742}"
}
```

**Schedule Meeting**:
```json
{
  "name": "schedule_meeting",
  "arguments": "{\"date\": \"2025-02-15\", \"time\": \"14:00\", \"meeting_room\": \"Room A\"}"
}
```

**Expense Balance**:
```json
{
  "name": "get_expense_balance",
  "arguments": "{\"employee_id\": 10056}"
}
```

**Performance Bonus**:
```json
{
  "name": "calculate_performance_bonus",
  "arguments": "{\"employee_id\": 10056, \"current_year\": 2025}"
}
```

**Office Issue**:
```json
{
  "name": "report_office_issue",
  "arguments": "{\"issue_code\": 45321, \"department\": \"Facilities\"}"
}
```

## Project Structure

```
.
├── main.py           # FastAPI application
├── requirements.txt  # Python dependencies
├── Procfile         # Process file for Railway
├── railway.json     # Railway configuration
└── README.md        # This file
```

## License

MIT License - Feel free to use this for your projects!
