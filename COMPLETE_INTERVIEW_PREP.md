# Pocket FM Interview Guide: AI Research Intern

This is your comprehensive preparation guide for the 20-minute chat with Ashi Mehta (Growth Manager at Pocket FM). The interview is designed to test three things:
1. **Did you actually build the assignment?**
2. **Do you understand how to use AI tools for messy, real-world problems?**
3. **Are you genuinely curious and high-agency?**

---

## 🎯 Section 1: The Pocket FM Business Context (Why this role exists)

Before answering any questions, you need to understand *why* they gave you this assignment.
*   **What is Pocket FM?** It's an audio series platform (think "Netflix for Audio"). They specialize in serialized, binge-worthy fiction shows.
*   **Their Biggest Problem:** Producing a show costs money. They need to figure out *which* stories to produce next. By scraping Amazon, Wattpad, and RoyalRoad, they can use data to predict which books have viral momentum, buy the rights, and turn them into successful audio shows.
*   **Your Role:** They need an intern who can build clever AI workflows to scrape this messy data, clean it, and help them evaluate IP (Intellectual Property/stories) at scale.

---

## 🛠️ Section 2: Walk Us Through Your Assignment

**Q: "Walk us through your assignment. How did you approach it?"**
*Answer (Keep it under 90 seconds):*
"I broke the assignment into three parts: Extraction, Browser Automation, and Cleaning.
First, I used an AI coding assistant to fetch the raw HTML of the Amazon Bestsellers listing page. We extracted the structured data—rank, title, author, rating, reviews, price, and URL for all 50 books across two pages.

For Part 2 (getting book descriptions), I hit a wall. Amazon blocks direct HTTP requests to individual product pages with CAPTCHAs. So, I pivoted and used browser automation to render the JavaScript and extract the publisher and dates.

For Part 3, I wrote Python functions to clean the messy data—converting text ratings into floats, formatting large review numbers, and standardizing dates. I then exported it cleanly to both CSV and an Excel file. I also pulled 3 business observations that showed how Elle Kennedy dominates 24% of the list, and how rank is driven by recent sales velocity, not total reviews."

**Q: "What tools did you use and why?"**
*Answer:*
"I used an AI coding assistant (like Claude/Cursor) as my pair programmer. I used Python for the data processing (Regex, Pandas, openpyxl). When standard requests failed, I adapted and used browser automation to bypass Amazon's anti-bot blocks. This taught me that real-world scraping is never a simple API call—you always have to adapt."

**Q: "How would you scale this workflow to thousands of pages?"**
*Answer:*
"That’s the most exciting part of this role for me. To scale this workflow:
1.  **Extraction:** I’d swap from simple scripts to **Playwright** (headless browser automation) to handle Javascript rendering.
2.  **Anti-Bot:** I'd use **rotating proxies** and randomized delays to bypass Amazon’s detection.
3.  **Storage:** I’d move away from CSVs and push the data into a **PostgreSQL database** so we can run SQL queries across different categories over time.
4.  **Automation:** I'd set up cron jobs or **Airflow** to run the pipeline daily. If we track velocity over 30 days, we can predict which independent books are going viral before anyone else finds them."

---

## 🧠 Section 3: About You & Your Skills

**Q: "Tell me about yourself."**
*Answer:*
"I'm a BTech student with a very strong technical foundation. I love problem-solving, which is why I’ve successfully solved over 500 problems on LeetCode. It taught me how to break down complex algorithms systematically.
But what I realize I love even more is applying that logical mindset to messy, real-world problems—like web scraping and data processing. I spend a lot of time experimenting with AI tools like Claude, ChatGPT, and Cursor. I build clever workflows, deal with edge cases, and figure things out from first principles. That’s exactly why this role stood out to me."

**Q: "Why do you want to work at Pocket FM?"**
*Answer:*
"Two main reasons. First, the intersection of AI and consumer entertainment is exactly where I want to be. You aren't just scraping data; you are using data to make creative decisions about what stories millions of people will listen to next.
Second, your job description specifically asked for a 'high-agency' person who figures things out from first principles. That is how I work. When Amazon blocked my script during the assignment, I didn't give up; I pivoted to browser automation. I want an internship where experimentation is valued over just following a fixed playbook."

**Q: "How do you use AI tools in your day-to-day life?"**
*Answer:*
"I don't just use them as Google search replacements; I use them as thought partners. For example, in this assignment, I asked the AI to analyze the DOM structure of the Amazon page. But the AI wasn't perfect—it hit anti-bot blocks. I had to step in, recognize the failure, and tell the AI to build a browser automation script instead. I think the real skill is knowing what to ask the AI, and having the engineering judgment to fix its mistakes."

---

## 💡 Section 4: Deep Dive & Curveball Questions

**Q: "If our team gave you an unformatted, messy sheet of 10,000 user comments, how would you use AI to find the best stories for a new audio show?"**
*Answer:*
"I wouldn't feed all 10,000 rows into an LLM at once because of token limits and context hallucinations. My workflow would be:
1.  **Pre-processing:** Clean the data using Python/Pandas to remove nulls, spam, and extremely short comments.
2.  **Batch Processing:** Break the comments into chunks (say, 50 at a time) and send them to an API (like OpenAI or Anthropic).
3.  **The Prompt:** I'd write a very specific prompt: *'Score this comment 1-10 on emotional engagement, and extract the main trope (e.g., enemies to lovers, mystery) the user is talking about.'*
4.  **Aggregation:** I'd pull those AI-generated tags back into a database, sort by the highest emotional engagement, and present the top 5% to the IP team to review."

**Q: "What do you do when your code fails and the AI can't fix it?"**
*Answer:*
"That happens all the time. Since I have a strong foundation in Data Structures and Algorithms (from the 500+ LeetCode problems), I know how to trace logic. When the AI fails, I stop prompting and start debugging. I isolate the exact function that is failing, print the variables, read the raw documentation, and rewrite the logic myself. AI is a great accelerator, but you still need core engineering fundamentals to drive the car."

---

## ❓ Section 5: Questions You MUST Ask Them at the End

*When Ashi asks, "Do you have any questions for me?" ALWAYS ask 2 of these to show you are high-agency and curious.*

1.  "Ashi, since this role sits at the intersection of AI and IP discovery, what is the biggest bottleneck for your team right now? Is it *finding* the data, *cleaning* the data, or making *sense* of it?"
2.  "The job description mentions looking for someone who figures things out from first principles. Can you give me an example of a messy, ambiguous problem a recent intern or junior hire had to solve on your team?"
3.  "If I were to join the team, what is the #1 workflow or project you would want me to have fully built and running by the end of my 8 weeks?"

---

### ✅ Pre-Interview Checklist (Day of the Call)
*   [ ] Open `scraper.py` on your computer (be ready to share your screen if they ask).
*   [ ] Open `Kindle_Bestsellers_Dataset.xlsx` so you can point to the clean data.
*   [ ] Test your camera, microphone, and internet connection.
*   [ ] Remember to smile. High-agency individuals are enthusiastic about solving hard problems!
