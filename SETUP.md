# Setup Instructions - Fixing the 404 Login Error

## The Problem
Students are getting a 404 error when they try to login with Google. This happens because the OAuth redirect URL isn't configured correctly in Supabase.

## The Solution

### Step 1: Configure Supabase OAuth Redirect URLs

1. Go to your Supabase Dashboard: https://app.supabase.com
2. Select your project: `wjkjmfixwhsnjpnbokzl`
3. Go to **Authentication** → **URL Configuration** in the left sidebar
4. Add your site URLs to the **Redirect URLs** list:

   **For local testing:**
   ```
   http://localhost:8000/index.html
   ```

   **For production (replace with your actual domain):**
   ```
   https://yourdomain.com/index.html
   https://www.yourdomain.com/index.html
   ```

5. Also add these to the **Site URL** field (your main production URL)

6. Click **Save**

### Step 2: Configure Google OAuth Provider

1. In Supabase Dashboard, go to **Authentication** → **Providers**
2. Find **Google** and enable it
3. Enter your Google OAuth credentials:
   - Client ID
   - Client Secret
4. Make sure the **Authorized redirect URIs** in your Google Cloud Console include:
   ```
   https://wjkjmfixwhsnjpnbokzl.supabase.co/auth/v1/callback
   ```

### Step 3: Test Locally

1. Open a terminal in this directory
2. Run the local server:
   ```bash
   python3 serve.py
   ```
3. Open your browser to: http://localhost:8000/index.html
4. Try logging in with Google
5. After successful authentication, you should be redirected back to `index.html` (not a 404)

### Step 4: Deploy to Production

**Option A: GitHub Pages**
1. Go to your repository settings
2. Enable GitHub Pages
3. Set source to main branch
4. Your URL will be: `https://yourusername.github.io/repository-name/index.html`
5. Add this URL to Supabase redirect URLs (Step 1 above)

**Option B: Netlify/Vercel**
1. Connect your repository
2. Deploy
3. Get your deployment URL (e.g., `https://your-site.netlify.app/`)
4. Add `https://your-site.netlify.app/index.html` to Supabase redirect URLs

**Option C: Your own web server**
1. Upload `index.html` and `teacher.html` to your web server
2. Make sure the server serves `.html` files correctly
3. Add your domain to Supabase redirect URLs

## Troubleshooting

### Still getting 404?

**Check 1: Is the redirect URL correct in Supabase?**
- It must be EXACTLY `https://yourdomain.com/index.html` (include the `/index.html`)
- Check for typos
- Make sure there's no trailing slash

**Check 2: Are you using the correct URL to access the site?**
- Don't use `file://` URLs (won't work with OAuth)
- Must use `http://` or `https://`
- For local testing, use `http://localhost:8000/index.html`

**Check 3: Clear your browser cache**
```bash
# Or open in incognito/private mode
```

**Check 4: Check browser console for errors**
1. Open Developer Tools (F12)
2. Go to Console tab
3. Look for errors related to authentication or redirects
4. Share any error messages for further help

### Teacher Dashboard Not Loading?

The teacher dashboard (`teacher.html`) uses a service role key and doesn't require OAuth login. It should work directly by opening `http://localhost:8000/teacher.html`

## What Changed

The fix modified `index.html` line 955 to use a complete redirect URL:
```javascript
// Before (caused 404):
redirectTo: window.location.origin

// After (fixed):
redirectTo: `${window.location.origin}/index.html`
```

This ensures students are redirected to the correct page after Google authentication.

## Need More Help?

If you're still experiencing issues:
1. Check the Supabase logs in your dashboard
2. Verify your Google OAuth credentials are correct
3. Make sure your domain is whitelisted in both Supabase AND Google Cloud Console
4. Try testing in incognito mode to rule out cache issues
