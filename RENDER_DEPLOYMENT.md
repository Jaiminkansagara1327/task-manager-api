# 🚀 Deploying Task Manager API to Render

This guide will walk you through deploying your Django Task Manager API to Render.

## 📋 Prerequisites

- GitHub account with your code pushed
- Render account (sign up at https://render.com - it's free!)
- Your code should be committed and pushed to GitHub

## 🔐 Step 1: Generate a New SECRET_KEY

**IMPORTANT:** Never use your development SECRET_KEY in production!

Generate a new secret key using Python:

```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Copy the output - you'll need it in Step 4.

## 📦 Step 2: Create PostgreSQL Database on Render

1. Go to https://dashboard.render.com
2. Click **"New +"** → **"PostgreSQL"**
3. Configure:
   - **Name**: `task-manager-db` (or any name you prefer)
   - **Database**: `taskmanager`
   - **User**: `taskmanager` (or leave default)
   - **Region**: Choose closest to you
   - **Plan**: **Free** (for testing)
4. Click **"Create Database"**
5. Wait for it to be created (takes ~1 minute)
6. **IMPORTANT**: Copy the **"Internal Database URL"** - you'll need this in Step 4

## 🌐 Step 3: Create Web Service on Render

1. Go to https://dashboard.render.com
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository:
   - Click **"Connect account"** if not connected
   - Find and select your `task-manager-api` repository
4. Configure the web service:
   - **Name**: `task-manager-api` (or your preferred name)
   - **Region**: Same as your database
   - **Branch**: `main`
   - **Root Directory**: Leave blank
   - **Runtime**: **Python 3**
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `./start.sh`
   - **Plan**: **Free**

## 🔧 Step 4: Set Environment Variables

In the web service configuration, scroll down to **"Environment Variables"** and add:

### Required Variables:

| Key | Value | Notes |
|-----|-------|-------|
| `SECRET_KEY` | `your-generated-secret-key` | Use the key from Step 1 |
| `DEBUG` | `False` | **MUST be False in production** |
| `ALLOWED_HOSTS` | `your-app-name.onrender.com` | Replace with your actual Render URL |
| `DATABASE_URL` | `postgresql://...` | Paste the Internal Database URL from Step 2 |
| `PYTHON_VERSION` | `3.10.0` | Specify Python version |

### How to Add Variables:
1. Click **"Add Environment Variable"**
2. Enter the **Key** and **Value**
3. Repeat for each variable
4. Click **"Save Changes"**

## 🎯 Step 5: Deploy!

1. Click **"Create Web Service"**
2. Render will automatically:
   - Clone your repository
   - Install dependencies
   - Run migrations
   - Collect static files
   - Start your application
3. Watch the logs for any errors
4. Wait for "Your service is live 🎉" message

## ✅ Step 6: Verify Deployment

Once deployed, test your API:

### Get Your URL
Your app will be at: `https://your-app-name.onrender.com`

### Test Endpoints

```bash
# Replace YOUR_APP_URL with your actual Render URL

# Test registration
curl -X POST https://YOUR_APP_URL/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"testpass123"}'

# Test login
curl -X POST https://YOUR_APP_URL/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

## 🔄 Step 7: Create a Superuser (Optional)

To access the Django admin panel:

1. Go to your Render dashboard
2. Click on your web service
3. Click **"Shell"** tab
4. Run:
```bash
python manage.py createsuperuser
```
5. Follow the prompts
6. Access admin at: `https://your-app-name.onrender.com/admin/`

## 🐛 Troubleshooting

### Build Failed
- Check the build logs in Render dashboard
- Ensure all dependencies are in `requirements.txt`
- Verify `start.sh` has execute permissions (should be committed with `chmod +x`)

### Database Connection Errors
- Verify `DATABASE_URL` is set correctly
- Use the **Internal Database URL**, not External
- Ensure database is in the same region as web service

### Static Files Not Loading
- Check that `whitenoise` is in `requirements.txt`
- Verify `STATIC_ROOT` is set in `settings.py`
- Check build logs for `collectstatic` errors

### 500 Internal Server Error
- Check logs: Click your service → **"Logs"** tab
- Verify `DEBUG=False` is set
- Ensure `ALLOWED_HOSTS` includes your Render domain
- Check `SECRET_KEY` is set

### Application Not Starting
- Verify `start.sh` is executable: `ls -la start.sh` should show `-rwxr-xr-x`
- Check that `gunicorn` is in `requirements.txt`
- Verify the start command: `./start.sh`

## 📊 Monitoring Your App

### View Logs
1. Go to Render dashboard
2. Click your web service
3. Click **"Logs"** tab
4. See real-time logs

### View Metrics
1. Click **"Metrics"** tab
2. See CPU, Memory, and Request metrics

## 🔄 Updating Your App

When you push changes to GitHub:

1. Commit your changes:
```bash
git add .
git commit -m "Your commit message"
git push origin main
```

2. Render will **automatically**:
   - Detect the changes
   - Rebuild your app
   - Deploy the new version

### Manual Deploy
If auto-deploy is disabled:
1. Go to Render dashboard
2. Click your web service
3. Click **"Manual Deploy"** → **"Deploy latest commit"**

## 🎉 Success Checklist

- [ ] PostgreSQL database created on Render
- [ ] Web service created and connected to GitHub
- [ ] All environment variables set correctly
- [ ] `SECRET_KEY` is unique and not from development
- [ ] `DEBUG=False` in production
- [ ] `ALLOWED_HOSTS` includes your Render domain
- [ ] `DATABASE_URL` points to your Render database
- [ ] Build completed successfully
- [ ] Application is running (status shows "Live")
- [ ] API endpoints respond correctly
- [ ] Can register and login users

## 🔒 Security Reminders

✅ **DO:**
- Use a unique `SECRET_KEY` for production
- Set `DEBUG=False` in production
- Use environment variables for sensitive data
- Keep your `.env` file out of Git (it's in `.gitignore`)
- Use HTTPS (Render provides this automatically)

❌ **DON'T:**
- Commit `.env` files to Git
- Use the same `SECRET_KEY` as development
- Set `DEBUG=True` in production
- Hardcode passwords or secrets in code
- Use `ALLOWED_HOSTS = ["*"]` in production (update it to your domain)

## 📚 Additional Resources

- [Render Documentation](https://render.com/docs)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/)
- [Render Community Forum](https://community.render.com/)

## 💡 Tips

1. **Free Tier Limitations**: 
   - App sleeps after 15 minutes of inactivity
   - First request after sleep takes ~30 seconds
   - 750 hours/month free (enough for one app running 24/7)

2. **Keep App Awake** (Optional):
   - Use a service like UptimeRobot to ping your app every 5 minutes
   - Or upgrade to a paid plan

3. **Environment Variables**:
   - Can be updated anytime in Render dashboard
   - Changes trigger automatic redeploy

4. **Database Backups**:
   - Free tier doesn't include automatic backups
   - Consider upgrading for production apps

---

**Need Help?** Check the Render logs first - they usually show exactly what went wrong!
