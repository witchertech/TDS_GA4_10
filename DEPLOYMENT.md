# Quick Deployment Guide for Railway

## Step-by-Step Instructions

### Option 1: Deploy via GitHub (Recommended)

1. **Push code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - FastAPI function mapper"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Railway**:
   - Go to https://railway.app
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Authorize Railway to access your GitHub
   - Select your repository
   - Railway will automatically:
     * Detect Python application
     * Install dependencies from requirements.txt
     * Start the app using the Procfile command

3. **Get your URL**:
   - Go to Settings → Domains
   - Click "Generate Domain"
   - Your API will be available at: `https://your-app.up.railway.app`

4. **Test your API**:
   ```bash
   curl "https://your-app.up.railway.app/execute?q=What%20is%20the%20status%20of%20ticket%2083742?"
   ```

### Option 2: Deploy via Railway CLI

1. **Install Railway CLI**:
   ```bash
   npm i -g @railway/cli
   ```

2. **Login**:
   ```bash
   railway login
   ```

3. **Initialize and deploy**:
   ```bash
   railway init
   railway up
   ```

4. **Generate domain**:
   ```bash
   railway domain
   ```

### Option 3: Deploy from Local Directory (No GitHub)

1. **Login to Railway**:
   ```bash
   railway login
   ```

2. **Create new project**:
   ```bash
   railway init
   ```

3. **Deploy**:
   ```bash
   railway up
   ```

4. **Set up domain**:
   - Go to your Railway dashboard
   - Open your project
   - Go to Settings → Domains
   - Click "Generate Domain"

## Files Required for Deployment

Make sure all these files are in your project directory:

- ✅ **main.py** - Your FastAPI application
- ✅ **requirements.txt** - Python dependencies
- ✅ **Procfile** - Start command
- ✅ **railway.json** - Railway configuration (optional but recommended)

## Testing Your Deployment

Once deployed, test all endpoints:

```bash
# Base URL (replace with your Railway URL)
BASE_URL="https://your-app.up.railway.app"

# Test root endpoint
curl "$BASE_URL/"

# Test ticket status
curl "$BASE_URL/execute?q=What%20is%20the%20status%20of%20ticket%2083742?"

# Test meeting scheduling
curl "$BASE_URL/execute?q=Schedule%20a%20meeting%20on%202025-02-15%20at%2014:00%20in%20Room%20A."

# Test expense balance
curl "$BASE_URL/execute?q=Show%20my%20expense%20balance%20for%20employee%2010056."

# Test performance bonus
curl "$BASE_URL/execute?q=Calculate%20performance%20bonus%20for%20employee%2010056%20for%202025."

# Test office issue
curl "$BASE_URL/execute?q=Report%20office%20issue%2045321%20for%20the%20Facilities%20department."
```

## Common Issues and Solutions

### Issue 1: Build Fails
**Solution**: Make sure all files are committed to Git and pushed to GitHub

### Issue 2: App crashes on startup
**Solution**: Check Railway logs in the dashboard. Ensure Procfile has correct command.

### Issue 3: 404 or 503 errors
**Solution**: 
- Check if the app is running in Railway dashboard
- Verify the domain is correctly generated
- Check Railway logs for errors

### Issue 4: CORS errors
**Solution**: The app already has CORS enabled for all origins. If you still face issues, check browser console.

## Environment Variables (if needed in future)

Currently, no environment variables are required. If you need to add them:

1. Go to Railway Dashboard → Your Project
2. Click on Variables tab
3. Add your environment variables
4. Railway will automatically restart your app

## Monitoring Your App

- **Logs**: Railway Dashboard → Your Project → Deployments → View Logs
- **Metrics**: Railway Dashboard → Your Project → Metrics
- **Restarts**: App will auto-restart on failure (configured in railway.json)

## Cost

Railway offers:
- **Free Tier**: $5 of usage per month
- **Pro Plan**: $20/month for more resources

Your app should easily run on the free tier for development/testing.

## Next Steps

1. Deploy your app following one of the options above
2. Test all endpoints
3. Share your Railway URL (it will look like: `https://your-app-name.up.railway.app`)
4. Use the URL in your assignment submission

## Support

If you encounter issues:
1. Check Railway documentation: https://docs.railway.app
2. Check Railway community: https://discord.gg/railway
3. Review logs in Railway dashboard
