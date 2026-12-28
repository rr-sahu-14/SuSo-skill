# Requirements and installation

## Choose hosting first
- World Bank cloud server: request at https://mysurvey.solutions. Check current eligibility and terms.
- Own server (physical or cloud VM): you handle installation, updates, security and backups.

## Server (own hosting)
Source: https://docs.mysurvey.solutions/faq/server-requirements/
- Minimum: 4 physical 64-bit cores, 16 GB RAM, 500 GB SSD, for up to 100,000 interviews. Double these for new hardware meant to last.
- Larger surveys, several surveys or multimedia need more. Contact support first.
- OS: Windows Server 2016 or newer (desktop editions are not supported), or Linux able to run Docker.
- Database: PostgreSQL, latest version recommended (installation page states 10.0 as the floor).
- Windows web server: IIS.
- Version 26.11 added .NET 10 support.

## Windows installation
Source: https://docs.mysurvey.solutions/headquarters/config/server-installation/
1. Install PostgreSQL, note the port and superuser password, apply production tuning. It must be running before step 2.
2. Download the installer from https://mysurvey.solutions/Download and run SurveySolutions.exe. Default folder: `C:\Survey Solutions\`. Enter the PostgreSQL port and password.
3. Create the administrator on the page that opens in the browser.
4. Check `http://localhost:9700/.hc` returns `Healthy`.

### After installation
- IIS listens on port 9700. Add bindings for 80/443 in `inetmgr`. SSL needs a domain name and certificate.
- Firewall: allow inbound on the bound port; outbound to designer.mysurvey.solutions and mysurvey.solutions; access to Google Maps (and CAPTCHA servers if used). Any WAF must allow multi-MB requests.
- Load balancer: sticky sessions and WebSockets. If SSL ends there, set `CookiesSecurePolicyAlways=true` under `[Policies]`.
- Edit `Site\appsettings.production.ini` (kept on upgrade):
  - `[Headquarters]` `BaseUrl=https://your.domain` (no trailing slash). Without it, exports, QR links and web invitations break.
  - `[GoogleMap]` `ApiKey=...` for GPS questions.
- Server updates are manual. Back up the database and files and test restoring before fieldwork.

Linux/Docker: fetch the current instructions from the documentation; they are not reproduced here.

## Tablets
Source: https://docs.mysurvey.solutions/faq/what-tablets-should-i-buy-/
- Android 8.0 minimum. Tablets that cannot update to Android 13 are considered unsafe for World Bank projects.
- 2 GB RAM minimum; 16 GB storage with at least 1 GB free for the app.
- Wi-Fi for setup and sync; 3G/4G for field sync.
- x86 devices cannot show maps.
- 7-8 inch screens are often suitable. Plan about one spare per 20 interviewers.

## Apps
- Designer (browser): https://designer.mysurvey.solutions. Tested on current Windows versions of Chrome, Firefox and Edge.
- Tester: Android, for testing questionnaires.
- Interviewer and Supervisor: Android apps downloaded from your Headquarters server.

## Connectivity
Interviews work offline. Tablets need a connection to the server to sync, or Bluetooth to a Supervisor tablet that syncs later.
