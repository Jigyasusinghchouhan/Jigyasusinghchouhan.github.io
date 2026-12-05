# Jigyasu Singh Chouhan - DevOps Engineer Portfolio

![Portfolio Preview](https://img.shields.io/badge/Status-Live-success)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen)
![License](https://img.shields.io/badge/License-MIT-blue)

## 🚀 Overview

A premium, modern, dark-themed portfolio website showcasing my expertise as a DevOps Engineer specializing in Cloud Infrastructure, Kubernetes, CI/CD, and AWS. Built with pure HTML, CSS, and Vanilla JavaScript - no frameworks, no build tools, just clean, performant code.

**Live Site:** [https://jigyasusinghchouhan.github.io/](https://jigyasusinghchouhan.github.io/)

## ✨ Features

- **🌙 Dark Futuristic Theme** - Neon cyan and electric purple accents
- **⚡ High Performance** - Lightweight, no dependencies, Lighthouse score 90+
- **📱 Fully Responsive** - Mobile-first design, works on all devices
- **🎨 Smooth Animations** - Typing effects, scroll reveals, parallax
- **🔍 SEO Optimized** - Meta tags, semantic HTML5
- **♿ Accessible** - WCAG compliant, keyboard navigation
- **🎯 Interactive** - Project filtering, form handling, 3D card effects

## 🛠️ Tech Stack

- **HTML5** - Semantic markup
- **CSS3** - Custom properties, Flexbox, Grid, Animations
- **Vanilla JavaScript** - ES6+, IntersectionObserver, smooth scrolling
- **Google Fonts** - Space Grotesk (headings), Inter (body)

### No Frameworks Used ✅
- ❌ No React, Vue, or Angular
- ❌ No Tailwind, Bootstrap, or CSS frameworks
- ❌ No jQuery or other JavaScript libraries
- ❌ No build tools (Webpack, Vite, etc.)
- ❌ No Node.js dependencies

## 📂 Project Structure

```
.
├── index.html          # Main HTML file
├── style.css          # All styles (organized in sections)
├── script.js          # Vanilla JavaScript functionality
└── README.md          # This file
```

## 🎨 Design System

### Color Palette
```css
--bg-primary: #0B0F19      /* Background */
--bg-secondary: #111827    /* Card surfaces */
--accent-cyan: #00F5D4     /* Primary accent */
--accent-purple: #7C3AED   /* Secondary accent */
--text-primary: #F9FAFB    /* Primary text */
--text-secondary: #9CA3AF  /* Secondary text */
```

### Typography
- **Headings:** Space Grotesk (700)
- **Body:** Inter (400/500)

## 📄 Sections

1. **Hero** - Full-height landing with animated typing effect
2. **About** - Professional summary with animated skill bars
3. **Skills** - Categorized skill cards with hover effects
4. **Projects** - Filterable project grid with live demos
5. **Experience** - Vertical animated timeline
6. **Contact** - Glass-style form with social links
7. **Footer** - Back to top button and copyright

## 🚀 Deployment

### GitHub Pages Setup

1. **Fork or Clone** this repository
2. **Enable GitHub Pages:**
   - Go to repository Settings
   - Navigate to Pages section
   - Select `main` branch as source
   - Save

3. **Access your site** at: `https://[username].github.io/`

### Local Development

```bash
# Clone the repository
git clone https://github.com/Jigyasusinghchouhan/Jigyasusinghchouhan.github.io.git

# Navigate to directory
cd Jigyasusinghchouhan.github.io

# Open in browser (or use a local server)
open index.html

# Or use Python's built-in server
python3 -m http.server 8000
```

Then visit `http://localhost:8000`

## ⚙️ Customization Guide

### Update Personal Information

1. **Edit `index.html`:**
   - Update name, title, and contact information
   - Modify projects, experience, and education details
   - Update social media links

2. **Edit `style.css`:**
   - Change colors in CSS variables at the top
   - Adjust spacing, typography, or animations

3. **Edit `script.js`:**
   - Modify typing animation phrases
   - Customize animation timings
   - Add analytics tracking

## 🎯 Performance Optimization

- **Minimal HTTP Requests** - Only 3 external requests (Google Fonts)
- **No JavaScript Dependencies** - Pure vanilla JS
- **CSS Grid & Flexbox** - Modern layout techniques
- **IntersectionObserver** - Efficient scroll animations
- **Optimized Images** - Lazy loading support built-in
- **Mobile-First** - Responsive from the ground up

## 🔧 Browser Support

- ✅ Chrome (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Edge (latest)
- ✅ Mobile browsers

## 📊 Lighthouse Scores

Target scores (Desktop):
- 🟢 Performance: 90+
- 🟢 Accessibility: 95+
- 🟢 Best Practices: 95+
- 🟢 SEO: 100

## 👨‍💻 About Me

**Jigyasu Singh Chouhan**
- 🔧 DevOps Engineer | Cloud & Infrastructure Specialist
- 🌍 Location: Pune, India
- 📧 Email: jigyashu2001@gmail.com
- 💼 LinkedIn: [jigyasusinghchouahn](https://www.linkedin.com/in/jigyasusinghchouahn/)
- 🐙 GitHub: [Jigyasusinghchouhan](https://github.com/Jigyasusinghchouhan)

## 📞 Contact

Feel free to reach out for collaboration or opportunities:

- **Email:** jigyashu2001@gmail.com
- **Phone:** +91 8619708469
- **LinkedIn:** [linkedin.com/in/jigyasusinghchouahn](https://www.linkedin.com/in/jigyasusinghchouahn/)

---

**Built with ❤️ by Jigyasu Singh Chouhan**

⭐ Star this repo if you find it helpful!


## Projects page

`projects.html` and the featured grid in `index.html` are generated by `python3 scripts/build_projects.py`. Edit the `PROJECTS` list in that script and re-run it; do not hand-edit the generated sections. Only add metrics that have a stated evidence source.
