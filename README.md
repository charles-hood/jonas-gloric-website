# Jonas Gloric / Echoes of the Hollow Star Website

Official website for the science fiction novella 'Echoes of the Hollow Star' by Jonas Gloric.

## Website
Live at: https://jonasgloric.com

## Files
- Static HTML site with Tailwind CSS
- Chapter pages (chapter1.html through chapter10.html)
- Author bio page
- Book cover and chapter artwork

## Deployment
Hosted on DigitalOcean VPS at /var/www/jonas-gloric/

## Update Process
```bash
git push origin main
ssh -i ~/.ssh/reverse-proxy-key root@167.71.24.36 'cd /var/www/jonas-gloric && git pull'
```
