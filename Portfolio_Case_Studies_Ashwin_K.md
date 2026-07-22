# Portfolio Case Studies — Ashwin K

## Voice Card
Direct, plain, technical when it matters, no fluff

---

## Bio
I'm a 3rd-semester engineering student at Crescent University (NIAT collaboration) in Chennai, with a 9.3 CGPA through my first year. I build full-stack apps with AI actually integrated into them — not just a chatbot bolted on, but AI doing real work: grounding answers in real data, automating workflows, understanding documents. I've shipped and deployed several projects end to end, including fixing real production issues like security vulnerabilities and deployment bugs, not just building demos that stay on localhost. Currently interning at FlyRank AI (Front-End AI Engineering) and actively looking for full-stack + AI-integration internship and full-time opportunities in Chennai or Bangalore.

---

## Case Study: AI Finance Advisor

**The problem**
Most budgeting apps just show you numbers — how much you spent, which category. But they don't tell you why you overspent or what to do next. I wanted to build something that actually explains things, not just shows a chart.

**What I did**
I built two main parts. First, a health score that looks at your spending and savings and turns it into one simple number. Second, a chat feature where you can ask something like "where did I overspend this month?" and it actually answers using your real data — not just a generic AI answer.

The hardest part was making sure the AI wasn't just guessing. I had to pull the real transaction data first (using Pandas) and give that to Gemini, so it was answering based on facts, not making things up. I also had to figure out the health score formula myself — what should count, what shouldn't — and set up JWT login so each user's data stayed private and separate.

Stack: FastAPI + SQLAlchemy for the backend, JWT for login, Pandas for handling the data, Gemini for the AI part, and React + TypeScript for the frontend.

**What came of it**
It's fully built and working, with demo data already loaded in so anyone can try it without needing to enter real numbers. It's not deployed live yet — that's the next step. Right now I'm actually building on top of this for my capstone project, adding more features and making it more solid.

---

## Case Study: NayePankh NGO Portal

**The problem**
The NGO had a basic site, but no way for visitors to get quick answers — if you had a question, you had to contact someone directly instead of just finding out on the spot.

**What I did**
I added a chatbot called Pankhi to the site, built with Claude, so visitors could ask questions and get answers right away instead of waiting to hear back from someone. The tricky part was deployment — getting it live on Netlify and making sure the API calls worked properly from a static site without exposing anything it shouldn't. The site itself is a single HTML/CSS/JS file, no framework, so I had to keep everything working cleanly without the shortcuts a framework usually gives you.

**What came of it**
It's built and deployed live on Netlify as part of my Vibe Coder internship deliverable. I'm not sure how much the NGO is actually using it day to day, but it's a real, working example of adding AI to an existing site instead of building something from scratch.

---

## Case Study: Twiller

**The problem**
This was my ElevanceSkills internship capstone. The goal wasn't solving some external problem — it was proving I could build and ship a full app end to end, not just a class project that never leaves localhost.

**What I did**
I built a Twitter-style social app — posting, following, a feed — with Razorpay payments layered on top. Stack was Next.js, Node/Express, MongoDB Atlas, and Firebase. The hardest parts were fixing TypeScript errors that kept surfacing during deployment, and patching a Next.js security CVE that came up — that one took real digging since it wasn't just a normal bug, it was an actual known vulnerability I had to understand and fix properly. I also dealt with CORS misconfiguration and getting Firebase set up correctly along the way.

**What came of it**
It's live on Vercel (twiller-app-main.vercel.app). It's mainly a portfolio/demo piece at this point rather than something with regular real usage, but it's proof I can take a project from broken deployment to a fully working, live app — including fixing a real security vulnerability, not just feature bugs.

---

## Contact
**Want to work together?**
I'm looking for full-stack + AI-integration internship and full-time roles. If my work looks like a fit, reach out — I'll respond fast.

📧 im.ashwinkk@gmail.com
💼 LinkedIn
💻 GitHub — imashwin-max
📄 Resume

---

## Before/After: Generic AI vs. Edited Voice

**Before (generic AI-polished line):**
"The hardest part wasn't wiring up an AI API — it was making sure the AI's answers were actually *grounded*."

**After (edited, in my own voice):**
"The hardest part was making sure the AI wasn't just guessing. I had to pull the real transaction data first (using Pandas) and give that to Gemini, so it was answering based on facts, not making things up."

The generic version leans on vague builder jargon ("wiring up," "grounded"). The edited version says the same thing in plain words I'd actually use, and names the real tool instead of hiding it behind abstraction.
