"""
Vercel Landing Page Generator - Complete Full Stack Setup
Production-ready landing page with deployment configuration
"""

import json
from dataclasses import dataclass, asdict, field
from typing import List, Dict, Any, Optional
from datetime import datetime


@dataclass
class HeroSection:
    """Hero section configuration"""
    title: str
    subtitle: str
    cta_text: str
    cta_link: str
    background_image: Optional[str] = None
    background_color: str = "#0F172A"
    text_color: str = "#FFFFFF"
    button_style: Dict[str, str] = field(default_factory=lambda: {
        "background": "#3B82F6",
        "hover": "#2563EB",
        "text": "white",
        "padding": "12px 32px"
    })


@dataclass
class FeatureCard:
    """Feature card component"""
    icon: str
    title: str
    description: str
    color: str = "#3B82F6"


@dataclass
class FeaturesSection:
    """Features section with multiple cards"""
    title: str
    subtitle: str
    features: List[FeatureCard] = field(default_factory=list)
    layout: str = "grid-3"  # grid-2, grid-3, grid-4


@dataclass
class PricingTier:
    """Pricing tier"""
    name: str
    price: str
    description: str
    features: List[str]
    cta_text: str
    highlighted: bool = False
    color: str = "#3B82F6"


@dataclass
class PricingSection:
    """Pricing section"""
    title: str
    subtitle: str
    tiers: List[PricingTier] = field(default_factory=list)
    billing_toggle: bool = True


@dataclass
class TestimonialCard:
    """Testimonial card"""
    author: str
    role: str
    company: str
    text: str
    avatar_url: Optional[str] = None
    rating: int = 5


@dataclass
class TestimonialsSection:
    """Testimonials section"""
    title: str
    testimonials: List[TestimonialCard] = field(default_factory=list)


@dataclass
class CTASection:
    """Call-to-action section"""
    title: str
    description: str
    button_text: str
    button_link: str
    background_color: str = "#0F172A"


class VercelLandingPageBuilder:
    """Builder for Vercel-hosted landing pages"""
    
    def __init__(self, project_name: str, domain: str):
        self.project_name = project_name
        self.domain = domain
        self.hero = None
        self.features = None
        self.pricing = None
        self.testimonials = None
        self.cta = None
        self.navigation = []
        self.footer_links = {}
    
    def set_hero(self, hero: HeroSection) -> 'VercelLandingPageBuilder':
        """Set hero section"""
        self.hero = hero
        return self
    
    def set_features(self, features: FeaturesSection) -> 'VercelLandingPageBuilder':
        """Set features section"""
        self.features = features
        return self
    
    def set_pricing(self, pricing: PricingSection) -> 'VercelLandingPageBuilder':
        """Set pricing section"""
        self.pricing = pricing
        return self
    
    def set_testimonials(self, testimonials: TestimonialsSection) -> 'VercelLandingPageBuilder':
        """Set testimonials section"""
        self.testimonials = testimonials
        return self
    
    def set_cta(self, cta: CTASection) -> 'VercelLandingPageBuilder':
        """Set CTA section"""
        self.cta = cta
        return self
    
    def add_nav_item(self, label: str, href: str) -> 'VercelLandingPageBuilder':
        """Add navigation item"""
        self.navigation.append({"label": label, "href": href})
        return self
    
    def add_footer_links(self, category: str, links: List[Dict[str, str]]) -> 'VercelLandingPageBuilder':
        """Add footer links"""
        self.footer_links[category] = links
        return self
    
    def generate_html(self) -> str:
        """Generate complete HTML"""
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.project_name} - Professional UI/UX Analysis & Cloning Tool</title>
    <meta name="description" content="Advanced UI/UX analysis, cloning, and professional design tools">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar">
        <div class="container">
            <div class="navbar-brand">
                <h1>{self.project_name}</h1>
            </div>
            <ul class="navbar-menu">
"""
        
        for item in self.navigation:
            html += f'                <li><a href="{item["href"]}">{item["label"]}</a></li>\n'
        
        html += """            </ul>
            <button class="navbar-toggle">☰</button>
        </div>
    </nav>

"""
        
        # Hero Section
        if self.hero:
            html += self._generate_hero_html()
        
        # Features Section
        if self.features:
            html += self._generate_features_html()
        
        # Pricing Section
        if self.pricing:
            html += self._generate_pricing_html()
        
        # Testimonials Section
        if self.testimonials:
            html += self._generate_testimonials_html()
        
        # CTA Section
        if self.cta:
            html += self._generate_cta_html()
        
        # Footer
        html += self._generate_footer_html()
        
        html += """
    <script src="script.js"></script>
</body>
</html>
"""
        return html
    
    def generate_css(self) -> str:
        """Generate complete CSS"""
        return """/* Global Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --primary: #3B82F6;
    --primary-hover: #2563EB;
    --dark: #0F172A;
    --light: #F8FAFC;
    --text: #1E293B;
    --text-light: #64748B;
    --border: #E2E8F0;
    --radius: 8px;
    --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    color: var(--text);
    line-height: 1.6;
    background: #FFFFFF;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Navigation */
.navbar {
    position: sticky;
    top: 0;
    background: white;
    border-bottom: 1px solid var(--border);
    z-index: 1000;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 20px;
}

.navbar-brand h1 {
    font-size: 24px;
    font-weight: 700;
    color: var(--primary);
}

.navbar-menu {
    display: flex;
    list-style: none;
    gap: 32px;
}

.navbar-menu a {
    text-decoration: none;
    color: var(--text);
    font-weight: 500;
    transition: var(--transition);
}

.navbar-menu a:hover {
    color: var(--primary);
}

/* Hero Section */
.hero {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    color: white;
    padding: 100px 20px;
    text-align: center;
}

.hero .container {
    max-width: 900px;
}

.hero-title {
    font-size: 56px;
    font-weight: 700;
    margin-bottom: 24px;
    line-height: 1.2;
}

.hero-subtitle {
    font-size: 20px;
    color: #CBD5E1;
    margin-bottom: 40px;
    line-height: 1.6;
}

.hero-cta {
    display: inline-flex;
    gap: 16px;
}

.btn {
    padding: 12px 32px;
    border-radius: var(--radius);
    border: none;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: var(--transition);
    text-decoration: none;
    display: inline-block;
}

.btn-primary {
    background: var(--primary);
    color: white;
}

.btn-primary:hover {
    background: var(--primary-hover);
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(59, 130, 246, 0.3);
}

.btn-secondary {
    background: white;
    color: var(--primary);
    border: 2px solid white;
}

.btn-secondary:hover {
    background: transparent;
    color: white;
}

/* Features Section */
.features {
    padding: 80px 20px;
    background: var(--light);
}

.section-title {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 16px;
    color: var(--dark);
}

.section-subtitle {
    font-size: 18px;
    color: var(--text-light);
    text-align: center;
    margin-bottom: 60px;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 32px;
}

.feature-card {
    background: white;
    padding: 40px;
    border-radius: var(--radius);
    border: 1px solid var(--border);
    transition: var(--transition);
    text-align: center;
}

.feature-card:hover {
    border-color: var(--primary);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
    transform: translateY(-5px);
}

.feature-icon {
    font-size: 48px;
    margin-bottom: 24px;
}

.feature-card h3 {
    font-size: 20px;
    margin-bottom: 12px;
    color: var(--dark);
}

.feature-card p {
    color: var(--text-light);
    line-height: 1.6;
}

/* Pricing Section */
.pricing {
    padding: 80px 20px;
    background: white;
}

.pricing-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 32px;
    margin-top: 60px;
}

.pricing-card {
    background: white;
    border: 2px solid var(--border);
    border-radius: var(--radius);
    padding: 40px;
    transition: var(--transition);
    position: relative;
}

.pricing-card.highlighted {
    border-color: var(--primary);
    box-shadow: 0 20px 40px rgba(59, 130, 246, 0.15);
    transform: scale(1.05);
}

.pricing-badge {
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    background: var(--primary);
    color: white;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.pricing-name {
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 12px;
    color: var(--dark);
}

.pricing-price {
    font-size: 48px;
    font-weight: 700;
    color: var(--primary);
    margin-bottom: 12px;
}

.pricing-price span {
    font-size: 16px;
    color: var(--text-light);
    font-weight: 400;
}

.pricing-description {
    color: var(--text-light);
    margin-bottom: 32px;
    font-size: 14px;
}

.pricing-features {
    list-style: none;
    margin-bottom: 32px;
}

.pricing-features li {
    padding: 12px 0;
    color: var(--text-light);
    border-bottom: 1px solid var(--border);
    font-size: 14px;
}

.pricing-features li:before {
    content: "✓ ";
    color: var(--primary);
    font-weight: 700;
    margin-right: 8px;
}

/* Testimonials Section */
.testimonials {
    padding: 80px 20px;
    background: var(--light);
}

.testimonials-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 32px;
    margin-top: 60px;
}

.testimonial-card {
    background: white;
    padding: 32px;
    border-radius: var(--radius);
    border: 1px solid var(--border);
}

.testimonial-rating {
    color: #FFA500;
    margin-bottom: 16px;
    font-size: 18px;
}

.testimonial-text {
    color: var(--text-light);
    margin-bottom: 24px;
    line-height: 1.8;
    font-style: italic;
}

.testimonial-author {
    display: flex;
    align-items: center;
    gap: 12px;
}

.testimonial-avatar {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: var(--primary);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-weight: 700;
}

.testimonial-info h4 {
    font-size: 16px;
    color: var(--dark);
    margin-bottom: 2px;
}

.testimonial-info p {
    font-size: 14px;
    color: var(--text-light);
}

/* CTA Section */
.cta {
    padding: 80px 20px;
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    color: white;
    text-align: center;
}

.cta h2 {
    font-size: 44px;
    margin-bottom: 16px;
}

.cta p {
    font-size: 18px;
    color: #CBD5E1;
    margin-bottom: 40px;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
}

/* Footer */
.footer {
    background: #020617;
    color: #CBD5E1;
    padding: 60px 20px 20px;
    border-top: 1px solid #1E293B;
}

.footer-content {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 40px;
    margin-bottom: 40px;
}

.footer-section h3 {
    color: white;
    margin-bottom: 20px;
    font-size: 16px;
    font-weight: 600;
}

.footer-section ul {
    list-style: none;
}

.footer-section a {
    color: #CBD5E1;
    text-decoration: none;
    transition: var(--transition);
    font-size: 14px;
    line-height: 1.8;
}

.footer-section a:hover {
    color: var(--primary);
}

.footer-bottom {
    text-align: center;
    padding-top: 20px;
    border-top: 1px solid #1E293B;
    font-size: 14px;
}

/* Responsive */
@media (max-width: 768px) {
    .hero-title {
        font-size: 36px;
    }
    
    .hero-subtitle {
        font-size: 16px;
    }
    
    .navbar-menu {
        display: none;
    }
    
    .navbar-toggle {
        display: block;
        background: none;
        border: none;
        font-size: 24px;
        cursor: pointer;
    }
    
    .pricing-card.highlighted {
        transform: scale(1);
    }
    
    .section-title {
        font-size: 32px;
    }
}
"""
    
    def generate_javascript(self) -> str:
        """Generate JavaScript"""
        return """// Navigation Toggle
const navToggle = document.querySelector('.navbar-toggle');
const navMenu = document.querySelector('.navbar-menu');

if (navToggle) {
    navToggle.addEventListener('click', () => {
        navMenu.style.display = navMenu.style.display === 'flex' ? 'none' : 'flex';
    });
}

// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Intersection Observer for animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.animation = 'fadeInUp 0.6s ease forwards';
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

document.querySelectorAll('.feature-card, .pricing-card, .testimonial-card').forEach(el => {
    observer.observe(el);
});

// Analytics tracking
window.trackEvent = (eventName, eventData = {}) => {
    if (window.gtag) {
        gtag('event', eventName, eventData);
    }
};

// CTA Button tracking
document.querySelectorAll('.btn-primary').forEach(btn => {
    btn.addEventListener('click', () => {
        trackEvent('cta_click', {
            button_text: btn.textContent
        });
    });
});

// Page load performance
window.addEventListener('load', () => {
    const perfData = window.performance.timing;
    const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
    console.log(`Page load time: ${pageLoadTime}ms`);
    trackEvent('page_load', { load_time: pageLoadTime });
});
"""
    
    def generate_nextjs_config(self) -> str:
        """Generate Next.js configuration"""
        return """{
  "name": "%s",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "export": "next export"
  },
  "dependencies": {
    "next": "^14.0.0",
    "react": "^18.0.0",
    "react-dom": "^18.0.0"
  },
  "devDependencies": {
    "autoprefixer": "^10.4.0",
    "postcss": "^8.4.0",
    "tailwindcss": "^3.3.0"
  }
}
""" % self.project_name
    
    def generate_vercel_config(self) -> str:
        """Generate Vercel configuration"""
        return """{
  "version": 2,
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/next"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/$1"
    }
  ],
  "env": {
    "NEXT_PUBLIC_DOMAIN": "%s"
  },
  "regions": ["iad1"],
  "functions": {
    "api/**/*.js": {
      "maxDuration": 60
    }
  }
}
""" % self.domain
    
    def generate_deployment_guide(self) -> str:
        """Generate Vercel deployment guide"""
        guide = f"""# Vercel Deployment Guide - {self.project_name}

## Overview
This landing page is configured for production deployment on Vercel.

## Prerequisites
- Node.js 16.x or higher
- Git repository (GitHub, GitLab, or Bitbucket)
- Vercel account

## Step 1: Prepare Repository

```bash
# Clone or create your repository
git init
git add .
git commit -m "Initial landing page commit"
git push origin main
```

## Step 2: Deploy to Vercel

### Option A: Using Vercel CLI

```bash
npm i -g vercel
vercel login
vercel
```

### Option B: Using Vercel Dashboard

1. Go to https://vercel.com/new
2. Import your GitHub repository
3. Select project settings:
   - Framework: Next.js (if using Next.js)
   - Build Command: `next build`
   - Output Directory: `.next`
4. Click Deploy

### Option C: Using Git Integration

1. Connect your repository to Vercel
2. Vercel automatically deploys on every push to main

## Step 3: Configure Domain

1. Go to Vercel Dashboard
2. Select your project
3. Click Settings → Domains
4. Add your custom domain: {self.domain}
5. Follow DNS configuration instructions

## Environment Variables

Add to Vercel project settings:

```
NEXT_PUBLIC_DOMAIN={self.domain}
NEXT_PUBLIC_GA_ID=your_google_analytics_id
```

## Optimization Checklist

✓ Image optimization (Next.js Image)
✓ Code splitting and lazy loading
✓ Minification and compression
✓ Performance monitoring (Vercel Analytics)
✓ SEO optimization (Meta tags, sitemap)
✓ Security headers (CSP, X-Frame-Options)
✓ SSL/TLS certificates (auto-enabled)

## Performance Targets

- First Contentful Paint (FCP): < 1.8s
- Largest Contentful Paint (LCP): < 2.5s
- Cumulative Layout Shift (CLS): < 0.1
- Time to Interactive (TTI): < 3.8s

## Monitoring

Monitor your deployment:
1. Vercel Analytics Dashboard
2. Google Search Console
3. Google Analytics
4. Sentry (error tracking)

## Rollback

To rollback to a previous deployment:

```bash
vercel rollback
```

Or through Vercel Dashboard:
1. Settings → Deployments
2. Click three dots on previous deployment
3. Select "Promote to Production"

## Custom API Routes (Optional)

Add serverless functions in `api/` directory:

```javascript
// api/contact.js
export default async (req, res) => {
    if (req.method === 'POST') {
        // Handle form submission
        res.status(200).json({ success: true });
    }
};
```

## SSL/TLS Certificate

Vercel automatically provides:
- Free SSL certificates
- Auto-renewal
- HTTPS everywhere

## CDN & Caching

Vercel Edge Network:
- Automatic global CDN
- Cache on 200+ edge locations
- Instant cache purge on deployments

## Support & Resources

- Vercel Documentation: https://vercel.com/docs
- GitHub Issues: https://github.com/{self.project_name}/issues
- Community Forum: https://github.com/vercel/next.js/discussions

---
Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        return guide
    
    def _generate_hero_html(self) -> str:
        """Generate hero section HTML"""
        if not self.hero:
            return ""
        
        return f"""    <!-- Hero Section -->
    <section class="hero" style="background-color: {self.hero.background_color};">
        <div class="container">
            <h1 class="hero-title">{self.hero.title}</h1>
            <p class="hero-subtitle">{self.hero.subtitle}</p>
            <div class="hero-cta">
                <a href="{self.hero.cta_link}" class="btn btn-primary">{self.hero.cta_text}</a>
                <a href="#features" class="btn btn-secondary">Learn More</a>
            </div>
        </div>
    </section>

"""
    
    def _generate_features_html(self) -> str:
        """Generate features section HTML"""
        if not self.features:
            return ""
        
        html = f"""    <!-- Features Section -->
    <section class="features" id="features">
        <div class="container">
            <h2 class="section-title">{self.features.title}</h2>
            <p class="section-subtitle">{self.features.subtitle}</p>
            <div class="features-grid">
"""
        
        for feature in self.features.features:
            html += f"""                <div class="feature-card">
                    <div class="feature-icon" style="color: {feature.color};">{feature.icon}</div>
                    <h3>{feature.title}</h3>
                    <p>{feature.description}</p>
                </div>
"""
        
        html += """            </div>
        </div>
    </section>

"""
        return html
    
    def _generate_pricing_html(self) -> str:
        """Generate pricing section HTML"""
        if not self.pricing:
            return ""
        
        html = f"""    <!-- Pricing Section -->
    <section class="pricing" id="pricing">
        <div class="container">
            <h2 class="section-title">{self.pricing.title}</h2>
            <p class="section-subtitle">{self.pricing.subtitle}</p>
            <div class="pricing-grid">
"""
        
        for tier in self.pricing.tiers:
            highlighted_class = "highlighted" if tier.highlighted else ""
            badge_html = '<div class="pricing-badge">POPULAR</div>' if tier.highlighted else ""
            
            html += f"""                <div class="pricing-card {highlighted_class}">
                    {badge_html}
                    <h3 class="pricing-name">{tier.name}</h3>
                    <div class="pricing-price">{tier.price}<span>/month</span></div>
                    <p class="pricing-description">{tier.description}</p>
                    <ul class="pricing-features">
"""
            
            for feature in tier.features:
                html += f"""                        <li>{feature}</li>
"""
            
            html += f"""                    </ul>
                    <a href="#" class="btn btn-primary" style="width: 100%;">{tier.cta_text}</a>
                </div>
"""
        
        html += """            </div>
        </div>
    </section>

"""
        return html
    
    def _generate_testimonials_html(self) -> str:
        """Generate testimonials section HTML"""
        if not self.testimonials:
            return ""
        
        html = f"""    <!-- Testimonials Section -->
    <section class="testimonials" id="testimonials">
        <div class="container">
            <h2 class="section-title">{self.testimonials.title}</h2>
            <div class="testimonials-grid">
"""
        
        for testimonial in self.testimonials.testimonials:
            stars = "⭐" * testimonial.rating
            html += f"""                <div class="testimonial-card">
                    <div class="testimonial-rating">{stars}</div>
                    <p class="testimonial-text">"{testimonial.text}"</p>
                    <div class="testimonial-author">
                        <div class="testimonial-avatar">{testimonial.author[0]}</div>
                        <div class="testimonial-info">
                            <h4>{testimonial.author}</h4>
                            <p>{testimonial.role} at {testimonial.company}</p>
                        </div>
                    </div>
                </div>
"""
        
        html += """            </div>
        </div>
    </section>

"""
        return html
    
    def _generate_cta_html(self) -> str:
        """Generate CTA section HTML"""
        if not self.cta:
            return ""
        
        return f"""    <!-- CTA Section -->
    <section class="cta" style="background-color: {self.cta.background_color};">
        <div class="container">
            <h2>{self.cta.title}</h2>
            <p>{self.cta.description}</p>
            <a href="{self.cta.button_link}" class="btn btn-secondary">{self.cta.button_text}</a>
        </div>
    </section>

"""
    
    def _generate_footer_html(self) -> str:
        """Generate footer HTML"""
        html = """    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
"""
        
        for category, links in self.footer_links.items():
            html += f"""                <div class="footer-section">
                    <h3>{category}</h3>
                    <ul>
"""
            for link in links:
                html += f"""                        <li><a href="{link.get('href', '#')}">{link.get('label', '')}</a></li>
"""
            html += """                    </ul>
                </div>
"""
        
        html += f"""            </div>
            <div class="footer-bottom">
                <p>&copy; {datetime.now().year} UI-UX Analysis Platform. All rights reserved.</p>
            </div>
        </div>
    </footer>
"""
        return html


def main():
    """Generate complete landing page"""
    
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║        Vercel Landing Page Generator - UI/UX Platform         ║")
    print("╚════════════════════════════════════════════════════════════════╝\n")
    
    # Initialize builder
    builder = VercelLandingPageBuilder("UI-UX Analysis Platform", "ui-ux-platform.vercel.app")
    
    # Add navigation
    builder.add_nav_item("Features", "#features")
    builder.add_nav_item("Pricing", "#pricing")
    builder.add_nav_item("Testimonials", "#testimonials")
    builder.add_nav_item("Docs", "https://docs.example.com")
    builder.add_nav_item("GitHub", "https://github.com/sukhee-2626/UI-")
    
    # Hero Section
    hero = HeroSection(
        title="Professional UI/UX Analysis & Component Cloning",
        subtitle="Analyze, clone, and optimize UI components from any website. Powered by advanced Chrome agent technology.",
        cta_text="Get Started Free",
        cta_link="https://app.example.com/signup",
        background_color="#0F172A"
    )
    builder.set_hero(hero)
    
    # Features Section
    features = FeaturesSection(
        title="Powerful Features",
        subtitle="Everything you need to analyze and clone UI components",
        features=[
            FeatureCard(
                icon="🔍",
                title="Deep Page Analysis",
                description="Scan pages for colors, typography, spacing, and accessibility compliance"
            ),
            FeatureCard(
                icon="🔄",
                title="Component Cloning",
                description="Clone components with full HTML, CSS, and responsive design support"
            ),
            FeatureCard(
                icon="📊",
                title="Design System Export",
                description="Export complete design systems and component libraries as JSON"
            ),
            FeatureCard(
                icon="♿",
                title="Accessibility Audit",
                description="WCAG compliance checking and accessibility recommendations"
            ),
            FeatureCard(
                icon="⚡",
                title="Performance Scoring",
                description="Get performance metrics and optimization suggestions"
            ),
            FeatureCard(
                icon="🎨",
                title="Design Comparison",
                description="Compare color schemes and typography across multiple pages"
            ),
        ]
    )
    builder.set_features(features)
    
    # Pricing Section
    pricing = PricingSection(
        title="Simple, Transparent Pricing",
        subtitle="Choose the plan that's right for you",
        tiers=[
            PricingTier(
                name="Starter",
                price="$29",
                description="Perfect for individuals",
                features=[
                    "5 pages/month analysis",
                    "50 component clones",
                    "Basic design system export",
                    "Email support"
                ],
                cta_text="Start Free Trial"
            ),
            PricingTier(
                name="Professional",
                price="$99",
                description="For design teams",
                features=[
                    "Unlimited analysis",
                    "Unlimited clones",
                    "Advanced design system",
                    "Priority support",
                    "API access",
                    "Team collaboration"
                ],
                cta_text="Start Free Trial",
                highlighted=True
            ),
            PricingTier(
                name="Enterprise",
                price="Custom",
                description="For large organizations",
                features=[
                    "Everything in Professional",
                    "Dedicated support",
                    "Custom integrations",
                    "SLA guarantee",
                    "On-premise option"
                ],
                cta_text="Contact Sales"
            ),
        ]
    )
    builder.set_pricing(pricing)
    
    # Testimonials Section
    testimonials = TestimonialsSection(
        title="Loved by Design Professionals",
        testimonials=[
            TestimonialCard(
                author="Sarah Chen",
                role="Product Designer",
                company="TechCorp",
                text="This tool completely transformed our design workflow. We can now analyze competitor sites and clone designs in minutes instead of hours."
            ),
            TestimonialCard(
                author="David Martinez",
                role="UI Engineer",
                company="StartupXYZ",
                text="The component cloning feature is incredibly accurate. It captures all the CSS properties and accessibility attributes perfectly."
            ),
            TestimonialCard(
                author="Emma Johnson",
                role="Design Lead",
                company="CreativeStudio",
                text="The accessibility audit helped us improve our WCAG score significantly. Highly recommended for any design team."
            ),
        ]
    )
    builder.set_testimonials(testimonials)
    
    # CTA Section
    cta = CTASection(
        title="Ready to Transform Your Design Workflow?",
        description="Join hundreds of design professionals using our platform",
        button_text="Start Your Free Trial",
        button_link="https://app.example.com/signup"
    )
    builder.set_cta(cta)
    
    # Footer Links
    builder.add_footer_links("Product", [
        {"label": "Features", "href": "#features"},
        {"label": "Pricing", "href": "#pricing"},
        {"label": "Security", "href": "/security"},
        {"label": "Status", "href": "https://status.example.com"},
    ])
    builder.add_footer_links("Company", [
        {"label": "About", "href": "/about"},
        {"label": "Blog", "href": "/blog"},
        {"label": "Careers", "href": "/careers"},
        {"label": "Contact", "href": "/contact"},
    ])
    builder.add_footer_links("Resources", [
        {"label": "Documentation", "href": "https://docs.example.com"},
        {"label": "API Reference", "href": "https://api.example.com"},
        {"label": "GitHub", "href": "https://github.com/sukhee-2626/UI-"},
        {"label": "Community", "href": "/community"},
    ])
    builder.add_footer_links("Legal", [
        {"label": "Privacy", "href": "/privacy"},
        {"label": "Terms", "href": "/terms"},
        {"label": "License", "href": "/license"},
        {"label": "Compliance", "href": "/compliance"},
    ])
    
    # Generate files
    print("📝 Generating landing page files...\n")
    
    # HTML
    html_content = builder.generate_html()
    with open("index.html", "w") as f:
        f.write(html_content)
    print("✅ Generated: index.html")
    
    # CSS
    css_content = builder.generate_css()
    with open("styles.css", "w") as f:
        f.write(css_content)
    print("✅ Generated: styles.css")
    
    # JavaScript
    js_content = builder.generate_javascript()
    with open("script.js", "w") as f:
        f.write(js_content)
    print("✅ Generated: script.js")
    
    # Package.json
    pkg_content = builder.generate_nextjs_config()
    with open("package.json", "w") as f:
        f.write(pkg_content)
    print("✅ Generated: package.json")
    
    # Vercel.json
    vercel_content = builder.generate_vercel_config()
    with open("vercel.json", "w") as f:
        f.write(vercel_content)
    print("✅ Generated: vercel.json")
    
    # Deployment Guide
    guide_content = builder.generate_deployment_guide()
    with open("VERCEL_DEPLOYMENT_GUIDE.md", "w") as f:
        f.write(guide_content)
    print("✅ Generated: VERCEL_DEPLOYMENT_GUIDE.md")
    
    # Configuration summary
    config_summary = {
        "project_name": builder.project_name,
        "domain": builder.domain,
        "files_generated": 6,
        "sections": {
            "hero": True,
            "features": len(builder.features.features) if builder.features else 0,
            "pricing_tiers": len(builder.pricing.tiers) if builder.pricing else 0,
            "testimonials": len(builder.testimonials.testimonials) if builder.testimonials else 0,
            "cta": True
        },
        "navigation_items": len(builder.navigation),
        "footer_categories": len(builder.footer_links),
        "timestamp": datetime.now().isoformat()
    }
    
    with open("landing_page_config.json", "w") as f:
        json.dump(config_summary, f, indent=2)
    print("✅ Generated: landing_page_config.json")
    
    print(f"\n{json.dumps(config_summary, indent=2)}")
    
    print("\n🚀 Next Steps:")
    print("  1. Review files: index.html, styles.css, script.js")
    print("  2. Read: VERCEL_DEPLOYMENT_GUIDE.md")
    print("  3. Push to GitHub: git push origin main")
    print("  4. Deploy: vercel --prod")
    print("\n📍 Your site will be live at: https://" + builder.domain)


if __name__ == "__main__":
    main()
